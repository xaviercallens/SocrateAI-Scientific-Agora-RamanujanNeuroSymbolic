/-
# Exact pieces of the intuition candidates I03, I08, I09

Written 2026-12-26 by an AI agent. No human review. No novelty is claimed: every statement here is
elementary.  This file proves only the *exact algebraic pieces* of three candidates of
`docs/elenchus/intuition/CANDIDATES.md`; it proves none of the candidates.

Proved here:
* I09 (a): `sqrt (2 / (5 - sqrt 5)) = 2 / sqrt 5 * sin (2 pi / 5)`, and the matrix
  `S = (2 / sqrt 5) [[-sin (pi/5), sin (2 pi/5)], [sin (2 pi/5), sin (pi/5)]]` satisfies `S * S = 1`.
* I08: the integer matrix `M = [[1, 2], [1, -1]]` satisfies `M * M = 3` and preserves the diagonal form
  with weights `(1, 2)`; written for the functions `(a, c/3)` it does not preserve that form (it
  preserves the weights `(1, 18)`).
* I03: at `s_k = 3 + 2 pi i k / log 2` one has `2 ^ (3 - s_k) = 1` and `2 ^ (1 - s_k) = 1 / 4`, so the
  two elementary factors of the decomposition take the values `0` and `3 / 4` there.

Not proved here, and not in Lean anywhere in this repository:
* I03: the decomposition of the alternating sum of Z^6 (it needs Jacobi's six-square theorem), the
  first-order formula for the zeros, and the existence of any zero to the right of `Re s = 3`.
* I04, I05: the two inequalities between theta series.
* I08: that `M / sqrt 3` is the modular S matrix of the characters; identities (i) and (ii).
* I09 (b), (c): everything about the integrals of page 9.
-/
import Mathlib

namespace DualScale.Elenchus.Autoresearch.IntuitionChecks

open Real

/-! ## I09 (a): the Lee–Yang constant and `S * S = 1` -/

theorem cos_two_pi_div_five : cos (2 * π / 5) = (√5 - 1) / 4 := by
  have h5 : (√5) ^ 2 = 5 := Real.sq_sqrt (by norm_num)
  have h : cos (2 * π / 5) = 2 * cos (π / 5) ^ 2 - 1 := by
    rw [← Real.cos_two_mul]; ring_nf
  rw [h, Real.cos_pi_div_five]
  nlinarith [h5]

theorem sin_pi_div_five_sq : sin (π / 5) ^ 2 = (5 - √5) / 8 := by
  have h5 : (√5) ^ 2 = 5 := Real.sq_sqrt (by norm_num)
  have h := Real.sin_sq_add_cos_sq (π / 5)
  rw [Real.cos_pi_div_five] at h
  nlinarith [h5]

theorem sin_two_pi_div_five_sq : sin (2 * π / 5) ^ 2 = (5 + √5) / 8 := by
  have h5 : (√5) ^ 2 = 5 := Real.sq_sqrt (by norm_num)
  have h := Real.sin_sq_add_cos_sq (2 * π / 5)
  rw [cos_two_pi_div_five] at h
  nlinarith [h5]

theorem sin_two_pi_div_five_nonneg : 0 ≤ sin (2 * π / 5) :=
  Real.sin_nonneg_of_nonneg_of_le_pi (by positivity) (by nlinarith [Real.pi_pos])

/-- The constant of the ledger entry p127-04 is an entry of the matrix `S` below. -/
theorem lee_yang_constant : √(2 / (5 - √5)) = 2 / √5 * sin (2 * π / 5) := by
  have h5 : (√5) ^ 2 = 5 := Real.sq_sqrt (by norm_num)
  have hpos : 0 < √5 := Real.sqrt_pos.mpr (by norm_num)
  have hlt : √5 < 5 := by nlinarith [h5]
  have hy : 0 ≤ 2 / √5 * sin (2 * π / 5) := mul_nonneg (by positivity) sin_two_pi_div_five_nonneg
  rw [← Real.sqrt_sq hy]
  congr 1
  rw [mul_pow, div_pow, h5, sin_two_pi_div_five_sq]
  have hne : (5 : ℝ) - √5 ≠ 0 := by linarith
  field_simp
  nlinarith [h5]

/-- The matrix of candidate I09. -/
noncomputable def leeYangS : Matrix (Fin 2) (Fin 2) ℝ :=
  !![-(2 / √5 * sin (π / 5)), 2 / √5 * sin (2 * π / 5);
     2 / √5 * sin (2 * π / 5), 2 / √5 * sin (π / 5)]

theorem leeYangS_mul_self : leeYangS * leeYangS = 1 := by
  have h5 : (√5) ^ 2 = 5 := Real.sq_sqrt (by norm_num)
  have hpos : 0 < √5 := Real.sqrt_pos.mpr (by norm_num)
  have h1 := sin_pi_div_five_sq
  have h2 := sin_two_pi_div_five_sq
  have key : (2 / √5 * sin (π / 5)) ^ 2 + (2 / √5 * sin (2 * π / 5)) ^ 2 = 1 := by
    rw [mul_pow, mul_pow, div_pow, h5, h1, h2]; ring
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [leeYangS, Matrix.mul_apply, Fin.sum_univ_two] <;> nlinarith [key]

/-! ## I08: the matrix read from identities (i) and (ii) -/

/-- `(a(q), b(q)) = M (a(q^3), c(q^3))` in candidate I08. -/
def cubicM : Matrix (Fin 2) (Fin 2) ℚ := !![1, 2; 1, -1]

/-- The same map written for the functions `(a, c / 3)`. -/
def cubicMThird : Matrix (Fin 2) (Fin 2) ℚ := !![1, 6; 1 / 3, -1]

theorem cubicM_mul_self : cubicM * cubicM = 3 • (1 : Matrix (Fin 2) (Fin 2) ℚ) := by
  ext i j
  fin_cases i <;> fin_cases j <;> simp [cubicM, Matrix.mul_apply, Fin.sum_univ_two] <;> norm_num

theorem cubicM_preserves_one_two :
    cubicM.transpose * Matrix.diagonal ![1, 2] * cubicM = 3 • Matrix.diagonal ![1, 2] := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [cubicM, Matrix.mul_apply, Fin.sum_univ_two, Matrix.diagonal_apply] <;> norm_num

theorem cubicMThird_mul_self : cubicMThird * cubicMThird = 3 • (1 : Matrix (Fin 2) (Fin 2) ℚ) := by
  ext i j
  fin_cases i <;> fin_cases j <;> simp [cubicMThird, Matrix.mul_apply, Fin.sum_univ_two] <;> norm_num

/-- With the factor `1/3` on `c`, as written in I08, the form with weights `(1, 2)` is not preserved. -/
theorem cubicMThird_not_preserves_one_two :
    cubicMThird.transpose * Matrix.diagonal ![1, 2] * cubicMThird ≠ 3 • Matrix.diagonal ![1, 2] := by
  intro h
  have h00 := congrFun (congrFun h 0) 0
  simp [cubicMThird, Matrix.mul_apply, Fin.sum_univ_two, Matrix.diagonal_apply] at h00
  norm_num at h00

/-- It preserves the weights `(1, 18)`, that is `|a|^2 + 2 |c|^2`. -/
theorem cubicMThird_preserves_one_eighteen :
    cubicMThird.transpose * Matrix.diagonal ![1, 18] * cubicMThird = 3 • Matrix.diagonal ![1, 18] := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [cubicMThird, Matrix.mul_apply, Fin.sum_univ_two, Matrix.diagonal_apply] <;> norm_num

/-! ## I03: the elementary factors at `s_k = 3 + 2 pi i k / log 2` -/

/-- The points where `1 - 2 ^ (3 - s)` vanishes. -/
noncomputable def sK (k : ℤ) : ℂ := 3 + 2 * π * Complex.I * k / Real.log 2

theorem two_cpow_period (k : ℤ) :
    (2 : ℂ) ^ (-(2 * π * Complex.I * k / Real.log 2) : ℂ) = 1 := by
  have hlog : (Real.log 2 : ℂ) ≠ 0 := by
    exact_mod_cast (Real.log_pos (by norm_num : (1 : ℝ) < 2)).ne'
  have h2 : Complex.log 2 = (Real.log 2 : ℂ) := by
    have := Complex.ofReal_log (x := 2) (by norm_num)
    simp [this]
  rw [Complex.cpow_def_of_ne_zero (by norm_num), h2]
  have : (Real.log 2 : ℂ) * -(2 * π * Complex.I * k / Real.log 2) = ((-k : ℤ) : ℂ) * (2 * π * Complex.I) := by
    field_simp
    push_cast
    ring
  rw [this, Complex.exp_int_mul_two_pi_mul_I]

theorem two_cpow_three_sub_sK (k : ℤ) : (2 : ℂ) ^ (3 - sK k) = 1 := by
  have : 3 - sK k = -(2 * π * Complex.I * k / Real.log 2) := by unfold sK; ring
  rw [this, two_cpow_period]

theorem two_cpow_one_sub_sK (k : ℤ) : (2 : ℂ) ^ (1 - sK k) = 1 / 4 := by
  have : 1 - sK k = ((-2 : ℤ) : ℂ) + -(2 * π * Complex.I * k / Real.log 2) := by
    unfold sK; push_cast; ring
  rw [this, Complex.cpow_add _ _ (by norm_num), two_cpow_period, Complex.cpow_intCast]
  norm_num

/-- At `s_k` the first elementary factor of the decomposition vanishes and the second is `3/4`. -/
theorem elementary_factors_at_sK (k : ℤ) :
    1 - (2 : ℂ) ^ (3 - sK k) = 0 ∧ 1 - (2 : ℂ) ^ (1 - sK k) = 3 / 4 := by
  rw [two_cpow_three_sub_sK, two_cpow_one_sub_sK]
  constructor <;> norm_num

end DualScale.Elenchus.Autoresearch.IntuitionChecks

/-! ## Axioms -/

#print axioms DualScale.Elenchus.Autoresearch.IntuitionChecks.cos_two_pi_div_five
#print axioms DualScale.Elenchus.Autoresearch.IntuitionChecks.sin_pi_div_five_sq
#print axioms DualScale.Elenchus.Autoresearch.IntuitionChecks.sin_two_pi_div_five_sq
#print axioms DualScale.Elenchus.Autoresearch.IntuitionChecks.sin_two_pi_div_five_nonneg
#print axioms DualScale.Elenchus.Autoresearch.IntuitionChecks.lee_yang_constant
#print axioms DualScale.Elenchus.Autoresearch.IntuitionChecks.leeYangS_mul_self
#print axioms DualScale.Elenchus.Autoresearch.IntuitionChecks.cubicM_mul_self
#print axioms DualScale.Elenchus.Autoresearch.IntuitionChecks.cubicM_preserves_one_two
#print axioms DualScale.Elenchus.Autoresearch.IntuitionChecks.cubicMThird_mul_self
#print axioms DualScale.Elenchus.Autoresearch.IntuitionChecks.cubicMThird_not_preserves_one_two
#print axioms DualScale.Elenchus.Autoresearch.IntuitionChecks.cubicMThird_preserves_one_eighteen
#print axioms DualScale.Elenchus.Autoresearch.IntuitionChecks.two_cpow_period
#print axioms DualScale.Elenchus.Autoresearch.IntuitionChecks.two_cpow_three_sub_sK
#print axioms DualScale.Elenchus.Autoresearch.IntuitionChecks.two_cpow_one_sub_sK
#print axioms DualScale.Elenchus.Autoresearch.IntuitionChecks.elementary_factors_at_sK
