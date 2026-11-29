export const meta = {
  name: 'certify-ramanujan-loop',
  description: 'Haiku-driven review and formalization loop toward a certified Lean 4 repository for Ramanujan work (AGENTS.md R1-R5). Math sign-off escalates to T2; nothing is auto-marked Tier A.',
  phases: [
    { title: 'Inventory' },
    { title: 'Gate' },
    { title: 'Review' },
    { title: 'Formalize' },
    { title: 'Triage' },
  ],
}

// Tier routing (AGENTS.md section 2):
//  - Layer 0 (shell gates) costs 0 LLM tokens and runs first each round.
//  - Haiku does review, packaging, and T1 engineering from explicit specs.
//  - Any math soundness, proof strategy, sign, or tier decision goes to a
//    T2 queue file. Haiku never signs off on math.
// Haiku is only the default for review/formalization here. Confirm the
// `model` option name against the workflow-authoring reference before running.

const MAX_ROUNDS = 2
const REPO = '.'
// Model overrides omitted: agents inherit the session model (names unverified).
const MODEL = undefined
const MATH_MODEL = undefined
// Lean toolchain lives on the second disk: ~/.elan -> /mnt/data/home/xavkal/.elan
// (lean 4.33.1 per dualscale/lean/lean-toolchain pin). Kernel checks run `lean`
// on standalone files only; `lake build` stays forbidden (Mathlib .lake absent).
const LEAN_BIN = '/mnt/data/home/xavkal/.elan/bin/lean'
const T2_QUEUE = 'docs/elenchus/T2_QUEUE.md'
const LOOP_LEDGER = 'docs/elenchus/CERTIFICATION_LOOP.json'

const GUARDRAILS = [
  'Read AGENTS.md first.',
  'NEVER read lean4/verify_*.lean, dualscale/lean/DualScale/Discovery/verify_*.lean, .lake/, inputs/, input/, docs/**/*.pdf, *.log, or namagiri.db.',
  'Lean builds: run `lake build <Module>` from dualscale/lean (Mathlib is precompiled in .lake on the second disk). NEVER run lake update, lake clean, or `lake exe cache get` (they would replace the shared Mathlib build). NEVER run git commit or git rm.',
  'Rules: R1 no custom axioms. R2 any sorry marks the target OPEN, never Tier A. R3 no Prop := True, no by trivial, no bare rfl tautologies, no unused primary hypotheses, no sign-inverted constants. R4 citations must resolve in dualscale/refs/bib/dualscale.bib. R5 certificates use exact arithmetic.',
  'If math soundness, a proof strategy, a sign, or a tier is in doubt, do NOT decide it. Write it to the T2 queue instead.',
].join('\n')

const FINDING_SCHEMA = {
  type: 'object',
  properties: {
    file: { type: 'string' },
    issues: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          rule: { type: 'string' },
          line: { type: 'number' },
          summary: { type: 'string' },
          needs_t2: { type: 'boolean' },
        },
        required: ['rule', 'summary', 'needs_t2'],
      },
    },
  },
  required: ['file', 'issues'],
}

// 1. Inventory: Lean files plus lost-notebook page images to transcribe.
phase('Inventory')
const inventory = await agent(
  `${GUARDRAILS}\nList (do not read contents of excluded paths): (a) Lean files under dualscale/lean/DualScale/ and lean4/ that are NOT verify_*.lean; (b) image files in inputs/ whose names match "ramanujans-letters" or "lost" (the lost-notebook page scans). Return JSON {leanFiles:[...], notebookImages:[...]}.`,
  { label: 'inventory', phase: 'Inventory', model: MODEL, schema: { type: 'object', properties: { leanFiles: { type: 'array', items: { type: 'string' } }, notebookImages: { type: 'array', items: { type: 'string' } } }, required: ['leanFiles', 'notebookImages'] } },
)

// Shard Lean files into batches so the round stays inside the medium
// workflow size guideline (under 10 agents per round).
const shards = []
const SHARD = 8
for (let i = 0; i < inventory.leanFiles.length; i += SHARD) {
  shards.push(inventory.leanFiles.slice(i, i + SHARD))
}

let ledger = { rounds: [] }

for (let round = 1; round <= MAX_ROUNDS; round++) {
  // 2. Gate: zero-token shell preflight first.
  phase('Gate')
  const gate = await agent(
    `${GUARDRAILS}\nRun: python3 .agents/skills/rigorous-math-workflow/scripts/preflight_audit.py --summary . Then from dualscale/lean run: lake build $(find DualScale -name '*.lean' ! -name 'verify_*' | sed 's#\\.lean$##; s#/#.#g') and record every failing module (lines starting with ✖) and any "declaration uses 'sorry'" warning in leanFailures. Return JSON {summary:string, leanFailures:[string], clean:boolean}. clean is true only if axioms=0, sorry=0, verify_* count=0, no certificate contradictions, no vacuous DB rows, and leanFailures is empty.`,
    { label: `gate:r${round}`, phase: 'Gate', model: MODEL, schema: { type: 'object', properties: { summary: { type: 'string' }, leanFailures: { type: 'array', items: { type: 'string' } }, clean: { type: 'boolean' } }, required: ['summary', 'leanFailures', 'clean'] } },
  )

  // 3. Review: parallel Haiku skeptics, one per shard, disjoint file sets.
  phase('Review')
  const reviews = await parallel(
    shards.map((files, i) => () => agent(
      `${GUARDRAILS}\nYou are a skeptical Lean 4 reviewer. Review ONLY these files: ${files.join(', ')}. Flag R1-R3 violations and any proof that looks vacuous. Mark needs_t2 true for anything about mathematical correctness, sign, or proof strategy. Do not edit files.`,
      { label: `review:r${round}:s${i}`, phase: 'Review', model: MODEL, schema: { type: 'object', properties: { findings: { type: 'array', items: FINDING_SCHEMA } }, required: ['findings'] } },
    )),
  )
  const issues = reviews.filter(Boolean).flatMap(r => (r.findings || []).flatMap(f => (f.issues || []).map(i => ({ ...i, file: f.file }))))

  // Repair: T1 fixes for issues that need no math judgment. Without this step
  // the fixable count never falls and the loop always hits MAX_ROUNDS.
  const fixable = issues.filter(i => !i.needs_t2)
  if (fixable.length) {
    await agent(
      `${GUARDRAILS}\nFix ONLY these non-mathematical issues (hygiene, imports, docstring labels that overclaim, unused-hypothesis lint). Do not change any theorem or definition statement, do not change any number, and do not touch anything that needs T2 judgment. After editing, run lake build on each touched module from dualscale/lean and revert any edit that does not build. Return a short list of what you fixed and what you left. Issues: ${JSON.stringify(fixable)}`,
      { label: `repair:r${round}`, phase: 'Review', model: MODEL },
    )
  }

  // 4. Formalize: T1 Haiku work from the explicit spec in the notebook
  // transcriptions. Output is a candidate in the Elenchus area only,
  // never a Discovery/ file that claims a result.
  phase('Formalize')
  const formal = await agent(
    `${GUARDRAILS}\nFor each image in ${inventory.notebookImages.join(', ')} that does not yet have a transcription under docs/elenchus/transcriptions/, transcribe the page to a Markdown spec. For each stated identity, write a Lean 4 candidate in dualscale/lean/DualScale/Elenchus/Candidates/ with a conditional theorem (explicit hypotheses, no axioms, no sorry). Do not mark anything verified. Return JSON {candidates:[{file, identity, needs_t2:boolean}]}.`,
    { label: `formalize:r${round}`, phase: 'Formalize', model: MATH_MODEL, schema: { type: 'object', properties: { candidates: { type: 'array', items: { type: 'object', properties: { file: { type: 'string' }, identity: { type: 'string' }, needs_t2: { type: 'boolean' } }, required: ['file', 'identity', 'needs_t2'] } } }, required: ['candidates'] } },
  )

  // 5. Triage: send everything needing math judgment to the T2 queue.
  phase('Triage')
  const t2Items = [...issues.filter(i => i.needs_t2), ...formal.candidates.filter(c => c.needs_t2)]
  if (t2Items.length) {
    // T2 adjudication by Opus: records a verdict per item. It never marks
    // anything Tier A on its own; a human signs off on Tier A.
    await agent(
      `${GUARDRAILS}\nYou are the T2 mathematical reviewer (final authority on math sign-off per AGENTS.md section 2). For each item, check soundness, signs, and proof strategy. Append to ${T2_QUEUE} as Markdown: item, verdict (SOUND | UNSOUND | NEEDS_HUMAN), reasoning. Do not change Lean files. Items: ${JSON.stringify(t2Items)}`,
      { label: `t2adjudicate:r${round}`, phase: 'Triage', model: MATH_MODEL },
    )
  }
  ledger.rounds.push({ round, gate: gate.summary, clean: gate.clean, issues: issues.length, candidates: formal.candidates.length, t2: t2Items.length })

  // Stop when the gate is clean and nothing remains for Haiku to fix.
  // T2 items remain open by design, so the loop never reports "certified".
  if (gate.clean && fixable.length === 0) break
}

// Status is computed here, not left to an agent. Candidates are statements
// without proofs, so nothing reaches "certified" through this loop.
const last = ledger.rounds[ledger.rounds.length - 1]
ledger.status = last && last.clean && last.t2 === 0 ? 'READY_FOR_T2' : 'OPEN'

await agent(
  `${GUARDRAILS}\nWrite ${LOOP_LEDGER} as JSON with this exact content: ${JSON.stringify(ledger)}. Do not claim certification. Final status must be one of OPEN or READY_FOR_T2.`,
  { label: 'ledger', phase: 'Triage', model: MODEL },
)

return { rounds: ledger.rounds.length, t2QueueFile: T2_QUEUE, ledgerFile: LOOP_LEDGER }
