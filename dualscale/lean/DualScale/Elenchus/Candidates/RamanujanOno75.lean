import Mathlib

/-!
# Elenchus candidates: Ramanujan letter (Ono), page 75 (section VII)

Source transcription: docs/elenchus/transcriptions/ramanujan-ono-75.md

Status: OPEN CANDIDATES. Nothing here is verified or marked Tier A.
These are statements only. They assert nothing and have no placeholder proofs.

Stated: items (1), (5), (7).
Not stated:
* (2), (3), (6): the denominators, the range, or the continued fraction are illegible.
* (4): the leading coefficient is read as 3 but Euler-Maclaurin gives 2. This is
  already in the T2 queue.

WARNING on item (7). A Layer-0 exact-integer check of the literal "nearest integer"
reading against the coefficients of 1/(1 - 2x + 2x^4 - 2x^9 + ...) finds 143
mismatches for n in 1..200. The first is n = 20: the coefficient is 7336 and the
RHS is 7336.516..., which rounds to 7337. The candidate below is the literal
reading and is expected to be FALSE. T2 must decide the intended (asymptotic)
meaning. It must not be promoted.
-/

open Real Filter Topology

namespace DualScale.Elenchus.Candidates

/-- Item (1): sum_{k=1}^x k^2 log k minus
    [x(x+1)(2x+1)/6 log x - x^3/9 + zeta(3)/(4 pi^2) + x/12] tends to 0.
    Here zeta(3) is written as Ramanujan's 1/1^3 + 1/2^3 + ... . The "- 1/(360x) + &c."
    tail is o(1). Layer-0 check: with the -1/(360x) term included, the residual is
    1.3e-7, 1.3e-10, 1.3e-13 at x = 10, 100, 1000. -/
def ono75_item1_square_log_sum : Prop :=
  Tendsto
    (fun x : ℕ =>
      (∑ k ∈ Finset.Icc 1 x, (k : ℝ) ^ 2 * Real.log k)
        - ((x : ℝ) * (x + 1) * (2 * x + 1) / 6 * Real.log x - (x : ℝ) ^ 3 / 9
            + (1 / (4 * Real.pi ^ 2)) * (∑' n : ℕ, (1 : ℝ) / ((n : ℝ) + 1) ^ 3)
            + (x : ℝ) / 12))
    atTop (𝓝 0)

/-- Item (5): S = sum_{k >= 1} k^(k-2) / (1000 + k)^k (terms 1/1001, 1/1002^2,
    3/1003^3, 4^2/1004^4, ...). "1/1000 - S = 1.0125 x 10^-440 nearly" is read as:
    the deficit equals 1.0125e-440 to the 5 significant digits shown.
    Layer-0 check (mpmath, 520 digits, Euler-Maclaurin tail from k = 20000):
    deficit = 1.012494035e-440. The meaning of "nearly" is a T2 decision. -/
def ono75_item5_near_identity : Prop :=
  |((1 : ℝ) / 1000
      - ∑' k : ℕ, ((k : ℝ) + 1) ^ ((k : ℤ) - 1) / (1001 + (k : ℝ)) ^ (k + 1))
    - 10125 / 10000 * (10 : ℝ) ^ (-440 : ℤ)|
    ≤ 5 / 100000 * (10 : ℝ) ^ (-440 : ℤ)

/-- Coefficients of 1 - 2x + 2x^4 - 2x^9 + 2x^16 - ...: 1 at 0, 2(-1)^k at k^2 for
    k >= 1, and 0 elsewhere. -/
def ono75ThetaCoeff (j : ℕ) : ℤ :=
  if j = 0 then 1 else if Nat.sqrt j ^ 2 = j then 2 * (-1) ^ Nat.sqrt j else 0

/-- Item (7), LITERAL reading, expected FALSE (see the module warning).
    If c is the coefficient sequence of 1/(1 - 2x + 2x^4 - ...), then for every
    n >= 1, c n is the nearest integer to (1/(4n))(cosh(pi sqrt n) - sinh(pi sqrt n)/(pi sqrt n)).
    The hypotheses fix c uniquely: c 0 = 1, and the Cauchy product with the
    theta coefficients vanishes in every positive degree. -/
def ono75_item7_nearest_integer_literal : Prop :=
  ∀ c : ℕ → ℤ, c 0 = 1 →
    (∀ n : ℕ, 1 ≤ n → ∑ j ∈ Finset.range (n + 1), ono75ThetaCoeff j * c (n - j) = 0) →
    ∀ n : ℕ, 1 ≤ n →
      c n = round ((Real.cosh (Real.pi * Real.sqrt n)
                    - Real.sinh (Real.pi * Real.sqrt n) / (Real.pi * Real.sqrt n)) / (4 * n))

end DualScale.Elenchus.Candidates
