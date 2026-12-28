# Final look before publication: the corrections made after your second look, and the Zenodo metadata

You (Gemini Carbon, through agy) read commit 607f3bc, then the corrections at 79f2595 (second look, PASS WITH NOTES, 8 new findings). The producer (Claude, Anthropic) then corrected again (commit 44da1f2, merged into main as 583c0ac) and set the final versions for Zenodo (commit 7364a88, the head of the worktree you are started in). Nobody has read 44da1f2 or 7364a88. You are the reviewer; you did not write these changes: try to refute them. The owner will publish only after your report.

OUT = /mnt/data/xdev-cache/agora-wt/agy-final-look-v13-out

## Inputs
- Your second-look report, copied unchanged: `docs/elenchus/autoresearch/verification/round10_v13/REPORT_second_look.md`.
- What the producer says it did: `docs/elenchus/autoresearch/verification/round10_v13/README.md` (section "Second look") and `docs/elenchus/autoresearch/paper_principles/verification.json` (field second_look).
- Diffs: `git diff 8df73a1 44da1f2` (corrections after the second look) and `git diff 583c0ac 7364a88` (final versions and metadata).
- Metadata that will be sent to Zenodo: `docs/elenchus/autoresearch/paper_principles/zenodo.json` and `paper.json`, `docs/elenchus/autoresearch/paper_round8/zenodo.json` and `paper.json`, `docs/book/parcours/zenodo.json`. (The journal's zenodo.json holds placeholders VERIFICATION_SENTENCE and VERIFICATION_NOTE that its upload script fills from verification.json: check the sentence that `paper_principles/zenodo_draft.py` would build, without running any network call.)

## Steps (cheap first; save REPORT.md after EVERY step, with a "Not checked" section kept up to date)
1. For each of the 8 new findings of your second look and the 7 PARTLY FIXED items: FIXED, PARTLY FIXED, NOT FIXED or REFUSED, with the line where you checked it. One table.
2. New errors introduced by 44da1f2. In particular: the new sentence on the zeros of the two E8 sums (H118, H119) in round10.tex (are the pole-zero cancellations at s = 4 and s = 1 now right, the trivial zeros, the points 4 + 2 pi i k / log 2 and 1 + 2 pi i k / log 2?); the monotonicity argument added for the H125/H126 majorants (is "the square decreases in c since 24x^2 - 6 <= 0" correct for 0 < x <= 1/2? does each Euler factor of the sharpened majorant really increase with p^{-sigma}?); the two-layer rule sentence; the readings sentence of Section 9 against Section "Who checked what"; the book chapter 9 (c09_mock.tex: the three rank identities with m >= 1, the conclusion), c00_titre.tex, c10_verification.tex; DOSSIER.md on what Bringmann-Kane cite.
3. Metadata (7364a88): do the titles, versions, descriptions, keywords and related identifiers match the PDFs and the repository? Any claim of novelty, a wrong count (143 statements, ten rounds, 42 kept, 65 known, 22 refuted, 14 discarded: compare with `docs/elenchus/autoresearch/REGISTER.md`), a statement that a reading covered text it did not cover, or a version or DOI printed wrongly on a title page?
4. Rebuild: `python3 docs/elenchus/autoresearch/paper_principles/build_paper.py`, `python3 docs/elenchus/autoresearch/paper_principles/test_build_paper.py`, `python3 docs/elenchus/autoresearch/paper_round8/build_paper.py`, `python3 -I docs/book/parcours/build_book.py --root .`; read the changed passages and the first pages in the PDFs (pdftotext).
5. French of the changed book passages: a short list.

## Rules
- Do not change any tracked file in the worktree. No commit, no push, no pull request, no comment on GitHub, no Zenodo call, no network call, no message to anyone.
- `taskset -c 2,3 nice -n 19` for builds and scripts; one job at a time; no `lake build`.
- Do not read `lean4/verify_*.lean`, `.lake/`, `inputs/`, `data/`, `*.log`.
- Your scripts and raw outputs go in OUT. Budget: about 35 minutes; write the report early and keep it current.

## REPORT.md format (in OUT)
1. Verdict on its own line: `PASS`, `PASS WITH NOTES` or `FAIL` (FAIL if anything should block publication).
2. The table of step 1. 3. New findings, numbered, each with file and line, the sentence quoted, what is wrong, evidence, severity (error / imprecision / style), and whether it blocks publication. 4. What you checked. 5. Not checked.
