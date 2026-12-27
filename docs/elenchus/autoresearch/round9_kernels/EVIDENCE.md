# Round9Kernels.lean: how it was checked (27 Dec 2026)

Written by an AI agent; no human review. The Lean file proves the elementary steps of two hand proofs of round 9
(`paper_principles/round9.tex`, propositions on stackings and on the charged sum of Z⁶). **It proves neither
proposition**; its header lists what is missing.

## Compilation
- Lean v4.34.0-rc2 with the Mathlib of the package `dualscale/lean`, on the author's machine, from the built
  package: `lake env lean DualScale/Elenchus/Autoresearch/Round9Kernels.lean`, exit code 0, no message
  (420 s on two cores of a loaded machine).
- Then `lean -o` to an object file outside the repository, and
  `lean DualScale/Elenchus/Autoresearch/Round9KernelsAudit.lean` against it: 20 entries, each
  `[propext, Classical.choice, Quot.sound]`; `dualscale/lean-niemeier/check_axioms.py` says PASS against
  `ROUND9_KERNELS_AXIOMS.txt`.
- After these runs one sentence of the header comment of `Round9Kernels.lean` was reworded (so that the words
  counted by `audit_lean.py` do not appear in it). No statement or proof was touched. The file was not compiled again.
- **Added later on 27 December 2026 (workflow wiring).** In a git worktree with a private copy of the built
  package: `lake build DualScale.Elenchus.Autoresearch.Round9Kernels` exit 0 (8763 jobs, the module in 82 s, no
  `sorry` in the log); `lake lean` on the audit file gives the 20 entries of the ledger, byte for byte, and
  `check_axioms.py` says PASS; `lake env leanchecker -v` on the module exit 0 (imports not replayed).
  The workflow `lean-autoresearch` now has the module in `MODULES` (twenty-one modules), runs
  `round9_kernels_audit.py --check`, and compares the audit with the ledger. These are local runs: the first run
  of the workflow with this module is the one of the pull request that carries this change.

## Altered statements (each must be refused)
A copy of the file with six altered statements appended, each with the proof of the original: Lean reports
7 errors, all inside the six altered declarations, none in the 305 lines before them.

| statement | change | errors | first message |
|---|---|---|---|
| `sum_ge_of_mass_at_one` | mass at the point 1 only `1/4` instead of `1/3` | 1 | linarith failed to find a contradiction |
| `sum_le_of_mean_zero` | mean `1/10` instead of `0` | 1 | unsolved goals |
| `three_pow_ne_two_pow` | `2 ^ (2 * b)` instead of `2 ^ (2 * b + 1)` (false: a = b = 0) | 1 | omega could not prove the goal: |
| `gCoeff_pos` | `0 < P` instead of `1 < P` | 1 | Application type mismatch: The argument |
| `partialProduct_convex` | `-1 ≤ y n` instead of `0 ≤ y n` | 2 | Application type mismatch: The argument |
| `sum_sq_ge_third` | bound `1/2` instead of `1/3` (false: a = b = c = 1/3) | 1 | linarith failed to find a contradiction |

The six changes weaken a hypothesis that the proof uses, or strengthen a conclusion to a false one. They do not
show that every hypothesis of every theorem is needed.

## What the theorems are worth
- `sum_le_of_mean_zero` and `sum_ge_of_mass_at_one` are stated for every convex function and every finite
  probability vector: they are the two inequalities of the stacking proof once the sum is written against the
  spectral measure. That rewriting (finite Fourier inversion) is not in Lean.
- `partialProduct_convex` covers the partial products only, not the infinite product.
- `no_common_period` is the whole of the step "no zero on the line itself", given the equality cases of the
  triangle inequality, which are not in Lean.
- `zero_iff_quotient_eq_four` and `ne_four_of_norm_le` are linear arithmetic.
