# Reading of the thread, of E₈ and of H45 by a model of another family (27 December 2026)

`REPORT.md` is the report of `agy` (Antigravity, model "Gemini Carbon (High)", Gemini family), run once, without
network, in an isolated worktree of `main` (commit `6ec79aa`) to which the files under review had been added
uncommitted, with a brief that asked it to try to refute the work; it could not commit, push or comment. The
producer of the work is Claude (another family). The report is copied unchanged; the only edit is the name of the
files of `lean/` (`*.out.txt` renamed `*_output.txt`). Its altered copies of the folders (`step7_copies/`, 4 MB)
are not copied; `step7_results.json` lists them.

Pieces: A, the thread from the congruences of τ to the designs of the Niemeier lattices
(`../../thread_tau_designs`); B, the 240 roots of E₈ (`../../open_item_o6b_e8`); C, hypothesis H45
(`../../hypothesis_h45`). Verdict: **accept with notes**. No error in a statement or a proof was found; every
theorem named was found to say what the README says, with the three standard axioms only (checked again by the
verifier with `#print axioms`), and its own recomputations (`recompute_step3.py`, `recompute_step6b_h45.py`) and
four mutants of its own (`lean/`, all refused by Lean) agree.

What it found, and what was done (each finding was checked again by the producer with one command or a reading
of the line named):

1. The three `make_report.py` scripts trusted the flag `as_expected` of each line, did not compare the file of
   exact arithmetic with the counts the run recorded, did not look at the raw logs, did not hash the files of
   this repository that the modules import (`SphericalDesign.lean`, `H45.lean`) nor, for the second route of the
   thread, the Lean sources, and read the ledger with a pattern that skipped malformed lines. On altered copies
   they exited with 0. **Done:** `dualscale/ci/evidence_check.py` decides every step, the exact file, the mutants
   and the ledger again from the fields and the raw files, and runs `check_axioms.py` again; the three reports
   use it; `run_checks.py` of E₈ and H45 hash the imported file; `lake_route.py` records the sha256 of the files
   of the thread. The runs were made again after these changes (see each RESULTS.md). Check of the correction,
   on copies of the folder of E₈ (`make_report.py` of the copy run against the repository): the exact file of H45
   in place of that of E₈, the build logs deleted, a build line set to exit code 1 with `sorry` (flag left at
   true), a refused mutant changed into an accepted one (flag left at true): exit code 1 in the four cases; the
   unchanged copy: exit code 0. The cases that alter a file of the repository itself (the ledger, an imported
   Lean file) were not repeated; they are covered by `check_axioms.py` run again and by the sha256 of the
   sources.
2. "No modular form is used in steps 4 to 7" was too broad: `tau_mul_rootSum_lattice` (step 6) uses step 3.
   **Corrected** in the README of the thread.
3. The report of the thread copied `niemeier_strength_le_three` where the README names
   `niemeier_isSphericalDesign_iff`, and checked the quoted Lean line by line. **Corrected:** both statements
   and `niemeier_exists_realisation` are copied; a quoted block must be a contiguous part of a source.
4. Minor wording: the hypotheses `B.IsSymm`, `B.Nondegenerate` of `card_mul_rootForm`; `rootCount_eq` is about
   TauCeti's number `rootCount`; "positive definite" for `not_isSphericalDesign_four_unitRoots`;
   `tau_mul_rootSum_lattice` holds for every `m`, not only `m ≥ 1`; the two controls of E₈ are stated in doubled
   coordinates. **Corrected.**

Not covered by this reading: the runs of mutants of A and C and the reports RESULTS.md of A and C (not yet
written when it ran), and every change made after it (the corrections above, the prior-art paragraphs added to
the README of E₈ and of the thread). The verifier did not read the tactic proofs line by line, nor TauCeti, nor
the printed literature.
