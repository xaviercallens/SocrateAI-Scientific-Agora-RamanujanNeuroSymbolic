# Pre-registration: numerical look at I03, I04, I05 (written before any evaluation)

Written 2026-12-26 by an AI agent, before the script `explore.py` of this folder was run or written. No human review.
Everything this script prints is double-precision exploration (tier X): it proves nothing.

## Existing work looked for
- This repository: `CANDIDATES.md` (I03, I04, I05, frozen), `ENGINE_RUN.md` (the decomposition of the alternating
  sum of Z^6 agrees on 160 coefficients; no zero computed), autoresearch rounds 1 to 6 (no hypothesis on these).
- Literature: not searched in this turn. The decomposition is Jacobi's six-square formula with signs; the two
  inequalities are instances of the comparison of Gaussian energies at equal density, where the triangular
  lattice is known to be optimal among lattices (Montgomery 1988) and universally optimal results exist in
  dimension 2 only conjecturally among all configurations. No novelty is claimed.

## Does the method apply
- Z(s) = -16 (1 - 2^(3-s)) L(s, chi_-4) zeta(s-2) + 4 (1 - 2^(1-s)) zeta(s) L(s-2, chi_-4): taken from the fit on
  160 coefficients, not proved. Evaluator: Hurwitz zeta by Euler-Maclaurin. It is validated before use against
  zeta(2), L(1, chi_-4) = pi/4, L(3, chi_-4) = pi^3/32 and against the direct Dirichlet sum of the 160 exact
  coefficients at s = 9 + 4i (absolute convergence for Re s > 3).
- First-order formula delta_k = 3 zeta(s_k) L(s_k - 2) / (16 ln 2 L(s_k) zeta(s_k - 2)), s_k = 3 + 2 pi i k / ln 2:
  valid only if |delta_k| is small; each value is refined by Newton on Z and both are printed.
- I04, I05: a(p) by direct summation for p <= 0.6 and by the Poisson formula for p > 0.6; the two are compared at
  p = 0.6 before use.

## Standard estimate and predictions
- |delta_k| is of the size 3/(16 ln 2) = 0.27 times |L(1 + it)/zeta(1 + it)|, a quantity of order 1 with no
  preferred argument known to me. Prediction: among k = 1, ..., 20, between 6 and 14 have Re delta_k > 0 after
  refinement. The pasted analysis under review predicts Re delta_1 > 0 "very probably"; I give it one chance in two.
- At least one k <= 20 gives a refined zero with Re s > 3 (this is candidate I03): predicted yes.
- I04 and I05: the differences are positive on the whole grid p = j/2000, j = 1, ..., 1999: predicted yes.

## Controls
- Positive: the evaluator values above; for the zero finder, the zero of 1 - 2^(1-s) zeta-factor is not used;
  instead the refined zeros must make |Z| drop by at least 8 orders of magnitude.
- Negative: I04 with the triangular and honeycomb roles exchanged must be negative on the grid; the first-order
  formula with 2^(1-s_k) taken as 1/2 instead of 1/4 must not reproduce the refined zeros.
- Non-vacuity: Z(s) is not identically small near s_k (|Z| at s_k + 0.3 is printed).

## What would count as failure
- Fewer than 6 or more than 14 positive real parts: the prediction on the count fails (recorded, not repaired).
- No refined zero with Re s > 3 for k <= 20: I03 is not supported in this window (not refuted).
- A negative value of an I04 or I05 difference on the grid: the candidate is false as stated.
