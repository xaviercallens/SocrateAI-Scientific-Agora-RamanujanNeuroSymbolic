# Verification brief, second run (continuation)

You are the same independent verifier as in `/mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-out/brief.md`.
Read that file first: every rule in it still holds (you did not write the work under review; try to refute it;
no commit, no push, no pull request, no comment anywhere; write only under
`/mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-out/`; compile only through the two wrappers, one Lean job at a time).

## Why a second run

Your first run was stopped by the 40-minute limit before `REPORT.md` was written. What it left is in the same
folder: `raw/` (compile outputs, axiom lists, the output of `check_axioms.py`, 15 mutant outputs), `lean/` (copies
and mutants), `scripts/`, and `stdout_run1.txt` (your own progress notes). `REPORT.md` is still the empty skeleton.

Do not repeat a compilation whose output is already in `raw/` and is complete. Check each raw file before you rely
on it: an empty file is not evidence.

## Time

You have 35 minutes. The report must be complete at minute 30. **Save `REPORT.md` after every numbered step
below**, so that a stop at any moment leaves a report that says what was done and what was not.

## Steps, in this order

1. **Within the first 5 minutes**, write `REPORT.md` with what the raw outputs already establish: the table of
   commands with exit codes, compile results and warnings per file, and the axiom lists (state the number of
   declarations checked per file and whether every list is inside `{propext, Classical.choice, Quot.sound}`;
   beware that long axiom lists wrap over several lines). Say plainly which items come from run 1.
2. **Mutants.** For each of the 15 mutants give: the claim you changed, whether it failed to compile, and the first
   error line. A mutant counts as killed only if the failure is on the mutated mathematical claim, not on a syntax,
   import or line-offset error. At the end of run 1 five mutants were being rebuilt (three for H65, `mut_H62_3`,
   `mut_H71_2`); `raw/mut_H65_1.txt` shows no error at all: find out whether that mutant compiled (a finding) or
   whether the run was cut. A mutant that survives must be explained by a computation.
3. **Statement adequacy**, in writing, one paragraph per file: does the Lean statement say what the frozen
   hypothesis in `docs/elenchus/autoresearch/hypotheses/H61.md`, `H62.md`, `H65.md`, `H71.md`, `H76.md` says? Are
   the definitions the intended ones (no vacuous hypothesis, no definition that makes the theorem trivial)? Say what
   each theorem does NOT prove.
4. **Your own exact recomputation**, with your own code (Python integers and `fractions` only), small budgets:
   H76 the three families by brute force up to 10^4; H62 the two displayed identities for n ≤ 60; H65 the norm
   computation in Q(√5)(c) exactly; H71 the signs at s = 8, 9, 10, 11 for h = 4, 5, 6, 30 with rational bounds;
   H61 the relation G(1/D, −v/D) = −D·G(D, v) on one finite window. Scripts must exit non-zero when a check fails.
5. **Wording.** Compare the sentences of `docs/elenchus/autoresearch/deep/H61.md`, `H62.md`, `H65.md`, `H71.md`,
   `H76.md` and of section (viii) of `docs/elenchus/autoresearch/DISCOVERIES.md` with the Lean statements and the
   outputs. List every sentence that claims more than what is proved or computed, with file and line.
6. **Verdict** per hypothesis: CONFIRMED, CONFIRMED WITH REMARKS, REFUTED or NOT CHECKED; then one overall line;
   then the list "Not checked".

Keep the format of the report asked for in `brief.md`. Negative results and things you could not do are part of the
report.
