# program.md: autoresearch loop for exact mathematics

Status: protocol, written 2026-11-30 by an AI agent. Nothing here is a result. No human has
reviewed it. It follows the repository rules R1-R5 (`AGENTS.md`).

## 1. What Karpathy's autoresearch does (confirmed online in this session)

Source read: the README of `github.com/karpathy/autoresearch` (public page, fetched this session).
What it states:

- A small single-GPU setup where an AI agent runs LLM-training experiments on its own.
- The agent edits one file, `train.py` (model, optimizer, training loop; "everything is fair game").
  `prepare.py` (data, tokenizer, evaluation utilities) is fixed and not modified.
- Each run has a fixed wall-clock budget of 5 minutes (about 12 runs per hour, about 100 overnight),
  so that runs are comparable whatever the change.
- The metric is `val_bpb` (validation bits per byte), lower is better, independent of vocabulary size.
- The agent keeps the change if the metric improves, otherwise discards it, then repeats.
- `program.md` is the human-edited "lightweight skill" that tells the agent how to run the loop.
- The human wakes up to a log of experiments.

Not confirmed (the page did not say): the exact keep threshold, the exact log format (a
`results.tsv` is commonly described but was not seen on the page), how the loop terminates.
We therefore define these ourselves below. We do not claim to reproduce Karpathy's code.

## 2. Adaptation to mathematics

| autoresearch | here |
|---|---|
| `train.py`, the one edited file | one experiment script `experiments/hNN.py` per hypothesis |
| `prepare.py`, fixed harness | `tools/lost_notebook/qcheck.py` (exact `Fraction` series) and the rules in this file; not edited by the loop |
| 5-minute training budget | 300 s wall clock, single process, CPU, per run |
| `val_bpb` | integer score 0-10 (section 4) |
| keep if better, else discard | keep / discard / known / false / inconclusive (section 5) |
| experiment log | `results/hNN.json` per hypothesis plus an append-only `log.tsv` line per run |
| `program.md` | this file |

Unit of work, per hypothesis `NN` (two digits, `01`, `02`, ...):

1. `hypotheses/HNN.md`: the statement in ONE precise sentence; subject area; why it is plausible;
   falsification plan (which controls, which adversarial variants, which ranges).
2. `experiments/hNN.py`: exact arithmetic only (`fractions.Fraction`, Python integers, sympy exact,
   or mpmath with certified interval precision). No floating-point evidence. Runs in at most 300 s,
   one process. Prints exactly one JSON line on stdout:
   `{"id":"HNN","ok":bool,"range":..., "cases":int,"controls_failed":int,"controls_total":int,"seconds":float,"detail":...}`.
   The script must contain the perturbed-statement controls itself, so the run reports them.
3. `results/HNN.json` written after the run, fields:
   `{id, status, score, evidence, controls, novelty_search, lean_plan}` with
   `status` in `keep | discard | known | false | inconclusive`.
   `score` is the integer from section 4 with the four sub-scores explained inside `evidence`.
   `novelty_search` states which sources were queried, with which queries, on which date, and the
   result. `lean_plan` is a short plan (statement, lemmas, Mathlib entry points) or `null`.

Subjects: the preferred ones of this repository, mainly partitions and q-series (Rogers-Ramanujan
type, crank, mock theta functions), modular forms and Eisenstein/quasimodular series (1/E_6,
Ramanujan congruences), and integer sequences from the lost-notebook ledger (`SEQUENCES.md`).
Existing knowledge to build on: `docs/elenchus/lost_notebook/` and `docs/elenchus/autoresearch/LITERATURE_REVIEW.md`
with its three sub-reviews.

## 3. The loop

Round 1 (screening). All hypotheses (target 21). For each: write `HNN.md`, write `hNN.py`, run it
for at most 300 s, run the novelty search, score, decide keep or discard. Append to `log.tsv`.
Do not tune a statement after seeing a failure and keep the same id: a changed statement is a NEW
hypothesis with a new id, and counts in the number of statements tried (section 6).

Round 2 (deeper). The best 8 by score (ties: higher formalisability, then higher evidence).
Re-run with a larger range or more cases, more adversarial variants, and a serious literature
attempt (two or more independent sources: OEIS by formula and by initial terms, arXiv or
zbMATH-style title searches, the Andrews-Berndt volumes where accessible). Rescore.

Final 5 go to Lean 4. Choose the 5 with the highest round-2 score whose `lean_plan` is feasible.
The Lean file must be free of `axiom` (R1), of `sorry` (R2) and of vacuity (R3). The kernel is the
judge. A Lean proof of a general statement upgrades the hypothesis from "evidence" to "proved";
a `decide` check of a finite range does not (it is still only a finite check). A proved statement
that turns out to be known stays `known`.

Stop conditions: all rounds done, or a wall-clock or token budget set by the human. Never run
more than one Lean or heavy computation at a time.

Per-run procedure for the agent (single pass):

```
1. read hypotheses/HNN.md
2. python3 docs/elenchus/autoresearch/experiments/hNN.py     # <= 300 s, prints one JSON line
3. append one line to log.tsv:  id  date  status  score  seconds  one-line note
4. write results/HNN.json
5. keep: leave files; discard: set status, keep the files (the record of a failure is a result)
```

Discarded and false hypotheses are not deleted: they are the evidence that the loop was honest.

## 4. Metric: integer score 0-10

Score = E + N + V + F, each an integer in its range.

**E, evidence strength, 0-3**
- 0: a finite check inside the small-number range, one test case, no controls.
- 1: exact check well beyond the range where small coincidences occur (rule of thumb: at least 10 times
  past the last coefficient where the statement was first noticed, and past any natural length such as
  the first few primes), or several independent cases, but no controls.
- 2: as 1, plus controls: perturbed statements (changed sign, shifted index, changed modulus) FAIL,
  and random or adversarial variants of the same shape fail at the expected rate.
- 3: as 2, plus a serious attempt to falsify (search for a counterexample over a family, boundary and
  degenerate cases, an independent second computation by a different method, e.g. a recurrence versus
  a product expansion).

**N, non-triviality, 0-2**
- 0: a corollary of a known identity, or true for a trivial reason (e.g. forced by degree, parity,
  vanishing of both sides), or the control statements also pass.
- 1: not an obvious corollary; controls fail; but a short derivation from known results may exist.
- 2: no derivation from known results found after a stated attempt; controls fail; the statement
  is not explained by an obvious structure.

**V, novelty status, 0-2** (after the literature and OEIS search, which must have been done)
- 0: known (found in the literature or in the OEIS), or the search was not done.
- 1: not found in the searched sources (list them). This is NOT a claim of novelty.
- 2: additionally looks unsolved (an open-looking question or conjecture form). Almost never awarded.

**F, formalisability, 0-3**
- 0: only a finite check; no general statement; Lean proof not realistic.
- 1: a general statement exists, but its proof needs machinery absent from Mathlib (e.g. modular forms
  beyond the basics, Rogers-Ramanujan-type deep theory).
- 2: a general statement whose proof looks feasible in Lean 4 with Mathlib in days.
- 3: a general statement whose proof looks feasible in a few hours (induction, generating function
  algebra with `PowerSeries`, finite combinatorics, `Nat`/`ZMod` arithmetic, `decide`/`norm_num` for
  the base cases).

A score of 8 or more with V = 0 is possible and means "a good, true, formalisable, known fact". That is
a valid outcome; it can still go to Lean as a verification exercise, labelled `known`.

## 5. Status values and decisions

- `keep`: the statement survived; score is at least 5 and V is at least 1 (not found known); goes on to round 2.
- `known`: found in the literature or the OEIS. Record the reference in `novelty_search`. May still
  advance on formalisability alone, always labelled known.
- `false`: a counterexample was found. Record it exactly (the integer, the coefficient).
- `discard`: true or plausible but score below the cut, or not worth more time.
- `inconclusive`: the 300 s budget or the data did not settle it. Say what would.

## 6. Failure modes to avoid

1. **Small-number coincidences.** Agreement for the first 10 to 30 terms is common for unrelated
   series (the law of small numbers). Test far beyond the range of discovery; report the range.
2. **p-hacking over statements.** Trying many related statements and reporting the one that holds
   inflates the evidence. Count every statement tried, including variants; report that count; do not
   re-use an id after changing the claim. A pattern found after testing K statements needs a fresh
   test on data not used to find it.
3. **Confusing finite agreement with proof.** A match to q^N or to n < N is evidence, never a theorem.
   Say "verified to N" and nothing stronger. Only a Lean proof of a general statement, or a published
   proof, is a proof.
4. **Absence of a search hit is not novelty.** Andrews-Berndt contain identities no engine indexes at
   formula level. At most "not found in the searched sources".
5. **Statements true for a trivial reason** (sparse support, forced parity, a degree bound). Check the
   control statements; if they also pass, the statement is trivial.
6. **Floating-point evidence.** Not allowed. Exact integers, `Fraction`, sympy exact, or certified
   interval arithmetic only.
7. **Vacuous Lean.** `: Prop := True`, `by trivial`, `x = x := by rfl` tautologies, unused primary
   hypotheses, shadowed core types (R3). A `decide` on a finite range is labelled as such.
8. **Axioms and `sorry`** (R1, R2). A `sorry` marks the target OPEN.
9. **Over-claiming context.** No claim that Ramanujan anticipated physics; string theory and
   moonshine statements stay unconfirmed; no claim of a discovery without a human expert.
10. **Silent threshold drift.** Do not change the score rubric or the cut after seeing results.

## 7. Machine facts and Lean rules

- CPU only, 8 cores shared with other jobs; no GPU (`nvidia-smi` is absent). Each computation is
  single-process and at most 300 s. Python 3 with the standard library and, where installed, sympy
  and mpmath.
- Neither a JEPA LeanLM nor DeepSeek-Prover is installed on this machine, so neither was used. The
  Lean 4 kernel with Mathlib is the judge; proof search is done by the agent by hand and by tactics
  (`norm_num`, `decide`, `omega`, `ring`, `simp`, `PowerSeries` lemmas). If one of these models
  is installed later, its output is only a proposal; the kernel decides.
- Lean runs are serialised across all agents with the lock:

```bash
cd dualscale/lean && flock /mnt/data/xdev-cache/tmp/lean.lock lake env lean <file>
```

- Do not read or ingest `verify_*.lean`, `.lake/`, `input/`, `inputs/`, `data/`, `docs/**/*.pdf`, `*.log`.
- Web requests: mathematics only (public paper and book titles, sequences, formulas). Never the
  repository name or personal details.
- The loop does not commit, push, switch branches or stash; a human does.

## 8. Directory layout

```
docs/elenchus/autoresearch/
  program.md               this file (human-edited; the loop does not change the rubric)
  LITERATURE_REVIEW.md     literature review of the lost-notebook findings (+ literature_*.md)
  hypotheses/HNN.md        one precise sentence, subject, why plausible, falsification plan
  experiments/hNN.py       exact, <= 300 s, prints one JSON line
  results/HNN.json         {id, status, score, evidence, controls, novelty_search, lean_plan}
  log.tsv                  append-only: id, date, status, score, seconds, note
```

Prior to keep in mind: almost everything here will turn out to be known. "Known" and "false" are
valid, valuable results of the loop.
