# V2 result, relayed by the producer: Ramanujan repository, pull request 13

Commit reviewed: `3a4377e`. Request: `v2_request.md` of this folder.

## Cross-family verification

By: agy, Gemini Carbon (High): another model family, isolated worktree, same workstation.

Two runs on the reviewed commit (the first was cut by a time limit before it wrote a report). It compiled the five files, printed the axioms of their 175 theorems and lemmas (standard axioms only), compared each Lean statement with the frozen hypothesis, recomputed each of the five with its own exact scripts, wrote 15 mutants and compared the documents with the outputs. Verdict in its report: `PASS WITH NOTES`. It found no false or vacuous Lean statement. Lean rejected 12 mutants at the changed statement; the verifier did not count the other 3 (H65) because of an import error of its own. 8 findings: 2 errors in the script `check_axioms.py`, 1 gap in the written proof of H61, 5 remarks on counts and wording.

SHA-256 of the verifier's report as kept in the repository: `69d28d22e39873acb33c6cdec5852edf82fe880be213b73c462875e3437a499c`.

## What the producer did next

Each of the 8 findings was confirmed with one command and corrected after the reviewed commit: `check_axioms.py` (with 14 controls, all passing), one paragraph and one clause of the written proof of H61, the declaration counts of two files, one title, two comment headers of `Audit.lean`. `Audit.lean` was compiled again: 169 entries, identical to the ledger. The 3 H65 mutants were compiled again with the imports of `H65.lean`: Lean rejects 3 of 3 in the changed declaration. No second family has read these corrections.

## State

- The corrections are in the working tree of the producer workstation. They are not committed and not pushed.
- Nothing was merged, released or deposited on Zenodo.
- The verifier ran on the same workstation as the producer. A run on another machine, by a family other than
  Claude, is still asked for: the request stands.
- No human mathematician has read the statements or the proofs.
