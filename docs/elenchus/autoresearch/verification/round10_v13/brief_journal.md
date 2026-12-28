# Review before publication: round 10 in the research journal "five principles" (version 1.3 draft)

The owner wants to publish a new version of this journal after an independent review by another model family. The producer is Claude (Anthropic). You are the reviewer. You did not write this: try to refute it.

OUT = /mnt/data/xdev-cache/agora-wt/agy-review-r10-journal-out

## What changed (commit 607f3bc, branch docs/h45-dossier-round10, against main 295c771): review these parts
1. `docs/elenchus/autoresearch/paper_principles/round10.tex` (new section on round 10, H110 to H143) and `round10_facts.py` (the numbers it prints and the checks that stop the build). Build: `python3 docs/elenchus/autoresearch/paper_principles/build_paper.py` (prints BUILD OK); read the PDF text with `pdftotext docs/elenchus/autoresearch/paper_principles/main.pdf -`. Tests: `python3 docs/elenchus/autoresearch/paper_principles/test_build_paper.py`.
2. In `paper_principles/main.tex`: the new abstract sentence on version 1.3, the paragraph "27 December 2026: round 10", the paragraph "this version (1.3)" (rank form of H45 via Hickerson's Theorem 5.0), the pointer to Tables open9/open10.
3. The new bibliography entry `CohnKumar2007` in `dualscale/refs/bib/dualscale.bib`.
4. `docs/elenchus/autoresearch/paper_round8/main.tex`: the one sentence marked "Version 0.3".

## Steps (cheap first; save REPORT.md after EVERY step, with a "Not checked" section kept up to date)
1. Every claim of round10.tex about a hypothesis against its result file `docs/elenchus/autoresearch/results/H1xx.json` and hypothesis file `hypotheses/H1xx.md`: statuses, numbers, ranges, which controls did not fail and why, what is said to be shown or not shown. Flag any sentence that says more than the result file.
2. Proposition `prop:stackfree` and its proof (it builds on Proposition `prop:stacking` of `round9.tex`): is it correct? Check the step "Theta is strictly increasing", the mean of nu, the equality case, and the claim after the proof that the word A repeated maximises and that the energy formula of Remark `rem:energy` does not use the condition on consecutive layers. Test it numerically with your own code (exact rationals or high precision, truncated sums with a tail bound): random words over three letters with equal neighbours allowed, several x; include a mutant (e.g. drop the monotonicity and find where the claim would fail if Theta were not increasing, or test the false variant with [2|k] for words with equal neighbours).
3. The rank form of H45: recompute with your own code (a different method from `docs/elenchus/autoresearch/hypothesis_h45/rank_check.py`, e.g. enumerating partitions and their Dyson ranks directly for small n) that a0(m) = N(0,7,7m) - N(2,7,7m), a1(m) = N(2,7,7m-1) - N(3,7,7m-1), a2(m) = N(1,7,7m+2) - N(2,7,7m+2) for m up to at least 8, with a0, a1, a2 the coefficients of F0, F1 (from n = 1), F2 as defined in main.tex.
4. Citations used in round10.tex (BorweinBorwein1991, Deligne1974, BeterminPetrache2017, FaulhuberPetersen2026, CohnKumar2007, Hickerson1988b): does each say what the text attributes to it? Use the web (arXiv abstracts/PDFs). In particular: does Cohn–Kumar 2007 prove the universal optimality of Z in dimension 1?
5. Overclaims (novelty, "proved" where only computed, tiers A/B/L/C/X/W) and contradictions with the rest of the journal, `REGISTER.md` and `round9.tex`.
6. A short list of language problems that would embarrass a publication.

## Rules
- Work in the worktree you are started in. Do not change any tracked file there.
- No commit, no push, no pull request, no comment on GitHub, no Zenodo call, no message to anyone.
- Resource rules: `taskset -c 2,3 nice -n 19` for builds and long scripts; one job at a time. Do not run `lake build`; no Lean is needed.
- Do not read `lean4/verify_*.lean`, `.lake/`, `inputs/`, `data/`, `*.log`.
- Your scripts and raw outputs go in OUT, not in the worktree.

## REPORT.md format (in OUT)
1. Verdict on its own line: `ACCEPT`, `ACCEPT WITH NOTES` or `REJECT`.
2. Findings, numbered, each with: file and line, the sentence quoted, what is wrong, the evidence (a command and its output, or a source), severity (error / imprecision / style).
3. What you checked and how. 4. Not checked.
