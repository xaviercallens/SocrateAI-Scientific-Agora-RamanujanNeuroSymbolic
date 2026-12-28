# Second look at the corrections (28 December 2026)

Reader: Gemini Carbon (High), through `agy`, in an isolated worktree made by the AgoraSwarmHermes worktree manager,
at commit `9ff8633` (branch `docs/review-fixes-before-publication`). Brief `brief.md`;
report, unchanged, `REPORT.md` (no path in them needed the home directory replaced). Verdict **PASS WITH NOTES**: of 39 findings, 34 fixed, 5 partly
fixed, 0 refused; 5 new errors. Each was checked and corrected in the next commit:

1. `zenodo_draft.py` could not name 24 modules (word list stopped at twenty): extended to twenty-nine.
2. The deposit texts said H45 holds "for every index" without the convention at index 0: completed, and in `results/H45.json`.
3. PRINCIPLES.md named the wrong section for the eight ledgers: corrected.
4. PRINCIPLES.md spliced two dates; the book said the journal was not read by another family: both corrected.
5. Straight quotation marks printed backwards in the journal's table of findings: curly quotation marks in `verification.json`.

The partial fixes (J-02, J-03 leftovers, J-11, J-18) were completed too. None of this last set has been read again.
