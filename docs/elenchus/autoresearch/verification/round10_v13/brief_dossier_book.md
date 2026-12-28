# Review before publication: a dossier on H45 for a human reader, and the French book "De τ aux designs" (version 1.1 draft)

The owner wants to send the dossier to a mathematician and to publish a new version of the book, after an independent review by another model family. The producer is Claude (Anthropic). You are the reviewer. You did not write this: try to refute it.

OUT = /mnt/data/xdev-cache/agora-wt/agy-review-h45-book-out

## What to review (commit 607f3bc, branch docs/h45-dossier-round10, against main 295c771)
1. `docs/elenchus/autoresearch/hypothesis_h45/DOSSIER.md` (new, English): statement, rank form, proof, Lean section, literature table, conclusion, questions. With `rank_check.py` and `outputs/rank_check_output.txt`, and the Lean files it names: `dualscale/lean/DualScale/Elenchus/Autoresearch/H45.lean`, `H45Complete.lean`, `H45_COMPLETE_AXIOMS.txt`, and `RESULTS.md` of the same folder.
2. The book (French, XeLaTeX): new chapter `docs/book/parcours/chapitres/c09b_empilements.tex`; changes in `c00_titre.tex`, `c01_parcours.tex`, `c09_mock.tex` (second literature search on H45), `c10_verification.tex`, `c11_ouvert.tex`, `main.tex` (new environment `papier`), `build_book.py` (macros TourDix...). Build: `python3 -I docs/book/parcours/build_book.py --root .` (prints "0 problem(s)"); read `pdftotext docs/book/parcours/main.pdf -`.

## Steps (cheap first; save REPORT.md after EVERY step, with a "Not checked" section kept up to date)
1. DOSSIER.md: every number, list and first value against RESULTS.md, the outputs and your own computation (write your own code: coefficients of F0, F1 from n = 1, F2 up to m = 200; check parts 1 to 5 of the statement and the first values).
2. The rank form: recompute with your own method (e.g. enumerate partitions and Dyson ranks directly for n up to about 60) that a0(m) = N(0,7,7m) - N(2,7,7m), a1(m) = N(2,7,7m-1) - N(3,7,7m-1), a2(m) = N(1,7,7m+2) - N(2,7,7m+2). Then check on the web what Hickerson, Invent. Math. 94 (1988) 661-677, Theorem 5.0 actually states (and OEIS A053275-7).
3. The proof in the dossier and in chapter 9 of the book: correct? The Lean section: do the names exist, does `h45_complete` say what the dossier says, are the definitions described correctly (`P`, `Q`, `T0`, `T1`, `T2`, `a0`, `a1`, `a2`)? Is the convention at m = 0 stated correctly?
4. The literature table of DOSSIER.md: for each source with a URL or DOI that you can reach, does it say what the table says? Search yourself (arXiv, zbMATH, web) for any statement of a0 <= a1 <= a2, of the equality sets or of the zeros {2, 6}, or of the rank inequality N(0,7,7m) >= N(2,7,7m). Report anything found.
5. Chapter c09b of the book: the proof of the "énoncé démontré sur le papier" (stacking: the cubic word minimises sum_k (rho_k - [3|k]) x^(k^2) for every word, the hexagonal maximises when neighbours differ); test it numerically with your own code; check the E8 formula B(m) = 16 sigma_3(m) - 288 sigma_3(m/2) + 512 sigma_3(m/4) by enumerating E8 vectors of norm 2m for m <= 4 with v = (1,1,0,...,0); check every number of the chapter against `docs/elenchus/autoresearch/results/H1xx.json`.
6. Overclaims (novelty, "proved" where only computed) and contradictions between the dossier, the book, `hypothesis_h45/README.md` and `deep/H45.md`.
7. French language: a short list of errors or awkward sentences in the new and changed parts of the book.

## Rules
- Work in the worktree you are started in. Do not change any tracked file there.
- No commit, no push, no pull request, no comment on GitHub, no Zenodo call, no message to anyone.
- Resource rules: `taskset -c 2,3 nice -n 19` for builds and long scripts; one job at a time. Do not run `lake build`; reading Lean sources and `grep` are enough.
- Do not read `lean4/verify_*.lean`, `.lake/`, `inputs/`, `data/`, `*.log`.
- Your scripts and raw outputs go in OUT, not in the worktree.

## REPORT.md format (in OUT)
1. Verdict on its own line: `ACCEPT`, `ACCEPT WITH NOTES` or `REJECT`.
2. Findings, numbered, each with: file and line, the sentence quoted, what is wrong, the evidence (a command and its output, or a source), severity (error / imprecision / style).
3. What you checked and how. 4. Not checked.
