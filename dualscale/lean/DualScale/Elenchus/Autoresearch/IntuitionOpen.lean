/-
# Formal statements of what is still open in the candidates I03, I04, I05, I09

Written 2026-12-26 by an AI agent. No human review. No novelty is claimed.

This file **states** in Lean the parts of four candidates of `docs/elenchus/intuition/CANDIDATES.md` that
are not proved, so that a later proof has a fixed target.  A statement is a definition of type `Prop`:
it is not a theorem, not an axiom, and nothing in the repository assumes it.

* `JacobiSixSigned` (I03): the coefficients of the alternating theta series of Z^6 are given by the
  divisor sums of Jacobi's six-square formula with signs.  Mathlib has no six-square theorem.  Proved
  here: the statement for `1 ≤ n ≤ 12`, by evaluation in the kernel (`jacobiSixSigned_le_twelve`), and a
  control showing that the formula with 127 in place of 128 fails at `n = 2`.
* `HoneycombInequality`, `KagomeInequality` (I04, I05): the two inequalities between values of the
  theta series of the triangular lattice.  A proof needs the Poisson summation formula for that
  lattice, which Mathlib does not have.  Certified outside Lean by interval arithmetic, the Poisson
  formula being taken as known (H84, H85 of the autoresearch loop).
* `MordellEntrySeven`, `MordellEntryEight` (I09): the two entries (7) and (8) of page 9 of the lost
  notebook as the ledger reads them (status `NOT_CHECKED`; two exponent signs were chosen by a
  numerical test).  Parts (b) and (c) of I09 are about these two integrals.  Part (b) is not stated
  here: "the matrix is S up to the order and the signs of its rows and columns, plus theta terms" does
  not say which terms, and no computation has fixed them.  Part (c) is a remark on (b), not a statement.
  Proved here: the two integrands are well defined (`mordell_denominator_pos`).

Known weakness of the statements: `tsum` and `∫` return 0 when the series or the integral does not
converge.  Convergence holds on paper in every case (|q| < 1, Gaussian decay) and is not proved here,
so a proof of a statement below must come with it.
-/
import Mathlib

namespace DualScale.Elenchus.Autoresearch.IntuitionOpen

open Real

/-! ## I03: Jacobi's six-square formula with alternating signs -/

/-- Coefficient of `q^n` in `sum over integers m of (-1)^m q^(m^2)`. -/
def altTheta (n : ℕ) : ℤ :=
  ∑ k ∈ Finset.range (n + 1), if k ^ 2 = n then (if k = 0 then 1 else 2 * (-1) ^ k) else 0

/-- Product of power series, on coefficients. -/
def conv (f g : ℕ → ℤ) (n : ℕ) : ℤ := ∑ k ∈ Finset.range (n + 1), f k * g (n - k)

/-- Coefficients of the sixth power: the alternating-charge theta series of Z^6. -/
def altTheta6 : ℕ → ℤ := conv (conv (conv altTheta altTheta) (conv altTheta altTheta)) (conv altTheta altTheta)

/-- The odd character modulo 4. -/
def chi4 (n : ℕ) : ℤ := if n % 4 = 1 then 1 else if n % 4 = 3 then -1 else 0

/-- `sum_{d | n} chi4(n/d) d^2`: the coefficients of `L(s, chi4) zeta(s - 2)`. -/
def sigmaLeft (n : ℕ) : ℤ := ∑ d ∈ n.divisors, chi4 (n / d) * (d : ℤ) ^ 2

/-- `sum_{d | n} chi4(d) d^2`: the coefficients of `zeta(s) L(s - 2, chi4)`. -/
def sigmaRight (n : ℕ) : ℤ := ∑ d ∈ n.divisors, chi4 d * (d : ℤ) ^ 2

/-- The `n`-th Dirichlet coefficient of
`-16 (1 - 2^(3-s)) L(s, chi4) zeta(s-2) + 4 (1 - 2^(1-s)) zeta(s) L(s-2, chi4)`. -/
def jacobiSigned (n : ℕ) : ℤ :=
  -16 * sigmaLeft n + 4 * sigmaRight n +
    (if n % 2 = 0 then 128 * sigmaLeft (n / 2) - 8 * sigmaRight (n / 2) else 0)

/-- **Open in Lean** (classical on paper: Jacobi). The decomposition of candidate I03, for every `n`. -/
def JacobiSixSigned : Prop := ∀ n : ℕ, 1 ≤ n → altTheta6 n = jacobiSigned n

/-- The statement for `1 ≤ n ≤ 12`, evaluated in the kernel. -/
theorem jacobiSixSigned_le_twelve (n : ℕ) (h1 : 1 ≤ n) (h12 : n ≤ 12) :
    altTheta6 n = jacobiSigned n := by
  interval_cases n <;> decide +kernel

/-- The constant term is 1 (the formula is for `n ≥ 1` only). -/
theorem altTheta6_zero : altTheta6 0 = 1 := by decide +kernel

/-- Control: with 127 in place of 128 the formula fails at `n = 2`. -/
theorem jacobiSigned_control :
    altTheta6 2 ≠ -16 * sigmaLeft 2 + 4 * sigmaRight 2 + (127 * sigmaLeft 1 - 8 * sigmaRight 1) := by
  decide +kernel

/-! ## I04, I05: honeycomb and kagome against the triangular lattice -/

/-- Theta series of the triangular lattice at a real `p`: `sum over (m, n) of p^(m^2 + mn + n^2)`. -/
noncomputable def triTheta (p : ℝ) : ℝ :=
  ∑' v : ℤ × ℤ, p ^ (v.1 ^ 2 + v.1 * v.2 + v.2 ^ 2).toNat

/-- **Open in Lean.** Candidate I04 (H84 of the autoresearch loop). -/
def HoneycombInequality : Prop :=
  ∀ p : ℝ, 0 < p → p < 1 → 2 * triTheta (p ^ 3) < triTheta (p ^ 2) + triTheta (p ^ 6)

/-- **Open in Lean.** Candidate I05 (H85 of the autoresearch loop). -/
def KagomeInequality : Prop :=
  ∀ p : ℝ, 0 < p → p < 1 → 3 * triTheta (p ^ 4) < 2 * triTheta (p ^ 3) + triTheta (p ^ 12)

/-- The exponent is never negative, so `toNat` loses nothing. -/
theorem tri_form_nonneg (m n : ℤ) : 0 ≤ m ^ 2 + m * n + n ^ 2 := by nlinarith [sq_nonneg (m + n), sq_nonneg m, sq_nonneg n]

/-! ## I09: the two integrals of page 9 -/

/-- `phi(q) = sum_{n ≥ 0} q^(n(n+1)/2) / ((1 - q)(1 - q^3) ... (1 - q^(2n+1)))` (ledger entry p009-01). -/
noncomputable def phi10 (q : ℝ) : ℝ :=
  ∑' n : ℕ, q ^ (n * (n + 1) / 2) / ∏ i ∈ Finset.range (n + 1), (1 - q ^ (2 * i + 1))

/-- `psi(q) = sum_{n ≥ 0} q^((n+1)(n+2)/2) / ((1 - q) ... (1 - q^(2n+1)))` (ledger entry p009-02). -/
noncomputable def psi10 (q : ℝ) : ℝ :=
  ∑' n : ℕ, q ^ ((n + 1) * (n + 2) / 2) / ∏ i ∈ Finset.range (n + 1), (1 - q ^ (2 * i + 1))

/-- `int_0^inf e^(-pi n x^2) / (cosh(2 pi x / sqrt 5) + kappa) dx`. -/
noncomputable def mordellJ (kappa n : ℝ) : ℝ :=
  ∫ x in Set.Ioi (0 : ℝ), exp (-π * n * x ^ 2) / (cosh (2 * π * x / √5) + kappa)

/-- **Open in Lean.** Entry (7) of page 9 as the ledger reads it (p009-11, `NOT_CHECKED`). -/
def MordellEntrySeven : Prop :=
  ∀ n : ℝ, 0 < n →
    mordellJ ((1 + √5) / 4) n + 1 / √n * exp (π / (5 * n)) * psi10 (-exp (-π / n)) =
      √((5 + √5) / 2) * exp (-π * n / 5) * phi10 (-exp (-π * n))
        - (√5 + 1) / (2 * √n) * exp (-π / (5 * n)) * phi10 (-exp (-π / n))

/-- **Open in Lean.** Entry (8) of page 9 as the ledger reads it (p009-12, `NOT_CHECKED`). -/
def MordellEntryEight : Prop :=
  ∀ n : ℝ, 0 < n →
    mordellJ ((1 - √5) / 4) n + 1 / √n * exp (π / (5 * n)) * psi10 (-exp (-π / n)) =
      -√((5 - √5) / 2) * exp (π * n / 5) * psi10 (-exp (-π * n))
        + (√5 - 1) / (2 * √n) * exp (-π / (5 * n)) * phi10 (-exp (-π / n))

/-- Both denominators are positive: `(1 ± sqrt 5)/4 > -1 ≥ -cosh y`. -/
theorem mordell_denominator_pos (y : ℝ) :
    0 < cosh y + (1 + √5) / 4 ∧ 0 < cosh y + (1 - √5) / 4 := by
  have h5 : (√5) ^ 2 = 5 := Real.sq_sqrt (by norm_num)
  have hpos : 0 < √5 := Real.sqrt_pos.mpr (by norm_num)
  have hlt : √5 < 3 := by nlinarith [h5]
  have hc : 1 ≤ cosh y := Real.one_le_cosh y
  constructor <;> linarith

/-- The two constants are `cos(pi/5)` and `-cos(2 pi/5)`. -/
theorem mordell_constants :
    (1 + √5) / 4 = cos (π / 5) ∧ (1 - √5) / 4 = -cos (2 * π / 5) := by
  have h5 : (√5) ^ 2 = 5 := Real.sq_sqrt (by norm_num)
  have h2 : cos (2 * π / 5) = 2 * cos (π / 5) ^ 2 - 1 := by
    rw [← Real.cos_two_mul]; ring_nf
  refine ⟨Real.cos_pi_div_five.symm, ?_⟩
  rw [h2, Real.cos_pi_div_five]
  nlinarith [h5]

end DualScale.Elenchus.Autoresearch.IntuitionOpen

/-! ## Axioms -/

#print axioms DualScale.Elenchus.Autoresearch.IntuitionOpen.jacobiSixSigned_le_twelve
#print axioms DualScale.Elenchus.Autoresearch.IntuitionOpen.altTheta6_zero
#print axioms DualScale.Elenchus.Autoresearch.IntuitionOpen.jacobiSigned_control
#print axioms DualScale.Elenchus.Autoresearch.IntuitionOpen.tri_form_nonneg
#print axioms DualScale.Elenchus.Autoresearch.IntuitionOpen.mordell_denominator_pos
#print axioms DualScale.Elenchus.Autoresearch.IntuitionOpen.mordell_constants
