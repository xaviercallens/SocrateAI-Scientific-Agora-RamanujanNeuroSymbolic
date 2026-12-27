/-
Second version of the pasted specification "ThreeTierMath": what it adds and what was kept.
Written 2026-12-27 by an AI agent; compiled, not reviewed by a human.

The second version of the pasted text adds four statements to the first one (reviewed in
`docs/elenchus/intuition/REVIEW_3.md`, kept parts in `ThreeTierChecks.lean`):

  * a converse "involution implies the law" and an "affine branch", both for functions on a ring given by a
    structure of hypotheses. They are proved here for the power series themselves, in `H61Coefficients.lean`
    (`law_involution`, `involution_law`, `affine_branch`), which is the object of H61;
  * `h61_direct_y2_y4_y6_y8`, whose hypotheses are the four relations it concludes (divided by 2). The relations
    are DERIVED from the law in `H61Coefficients.lean` (`coeff_tower`); the pasted form of the degree-8 relation is
    the correct one;
  * a sign statement on the cusp coefficient of H71 (already in the first version), kept below as arithmetic:
    it says nothing about zeros;
  * a negative control for the lemma on squares of norms modulo 16, kept below in a form that contradicts the
    conclusion of `ThreeTierChecks.norm_sq_mod_sixteen` when the hypothesis "c odd" is dropped.
-/
import Mathlib

namespace DualScale.Elenchus.Autoresearch.ThreeTierChecks2

/-- The coefficient `24 (691 h - 2730) / 691` of H71 is positive exactly from `h = 4` on. Arithmetic only. -/
theorem cusp_coefficient_pos_iff (h : ℕ) : (0 : ℚ) < 24 * (691 * (h : ℚ) - 2730) / 691 ↔ 4 ≤ h := by
  constructor
  · intro hp
    by_contra hlt
    have h3 : h ≤ 3 := by omega
    have h3' : (h : ℚ) ≤ 3 := by exact_mod_cast h3
    have hneg : 24 * (691 * (h : ℚ) - 2730) / 691 < 0 := by
      apply div_neg_of_neg_of_pos <;> linarith
    linarith
  · intro h4
    have h4' : (4 : ℚ) ≤ h := by exact_mod_cast h4
    apply div_pos <;> linarith

theorem cusp_coefficient_neg (h : ℕ) (hh : h ≤ 3) : 24 * (691 * (h : ℚ) - 2730) / 691 < 0 := by
  have h3' : (h : ℚ) ≤ 3 := by exact_mod_cast hh
  apply div_neg_of_neg_of_pos <;> linarith

/-- The threshold `2730 / 691` lies strictly between 3 and 4. -/
theorem threshold_between : (3 : ℚ) < 2730 / 691 ∧ (2730 : ℚ) / 691 < 4 := by norm_num

/-- With `c = 2` the form `a^2 + a b + c b^2` takes the value 2, and `2^2 = 4` modulo 16. -/
theorem even_c_value : ((0 : ℤ) ^ 2 + 0 * 1 + 2 * 1 ^ 2) ^ 2 % 16 = 4 := by norm_num

/-- So the conclusion of `norm_sq_mod_sixteen` (squares of norms are 0, 1 or 9 modulo 16) is false for
`c = 2`: the hypothesis "c odd" of that lemma cannot be dropped. -/
theorem even_c_control :
    ¬ ∀ a b : ℤ, (a ^ 2 + a * b + 2 * b ^ 2) ^ 2 % 16 = 0 ∨ (a ^ 2 + a * b + 2 * b ^ 2) ^ 2 % 16 = 1 ∨
      (a ^ 2 + a * b + 2 * b ^ 2) ^ 2 % 16 = 9 := by
  intro h
  have h01 := h 0 1
  norm_num at h01

/-- 79 is not a sum of fewer than 19 terms taken in `{1, 16}`: if `79 = x + 16 y` then `x + y ≥ 19`. These are the
only squares of norms below 79 of the forms `a^2 + a b + c b^2` with `c = 11, 17, 41` (their norms below 9 are
0, 1 and 4), see `small_norms`. -/
theorem seventy_nine (x y : ℕ) (h : x + 16 * y = 79) : 19 ≤ x + y := by omega

/-- For `c ≥ 11` a value `a^2 + a b + c b^2` below 9 has `b = 0`, so it is a square `a^2`. -/
theorem small_norms {c a b : ℤ} (hc : 11 ≤ c) (h : a ^ 2 + a * b + c * b ^ 2 < 9) : b = 0 := by
  by_contra hb
  have hb' : b ≠ 0 := hb
  have hpos : 0 < b ^ 2 := by positivity
  have hb2 : 1 ≤ b ^ 2 := by omega
  nlinarith [sq_nonneg (2 * a + b), mul_nonneg (sub_nonneg.mpr hc) (sub_nonneg.mpr hb2)]

end DualScale.Elenchus.Autoresearch.ThreeTierChecks2

section AxiomCheck
open DualScale.Elenchus.Autoresearch.ThreeTierChecks2
#print axioms cusp_coefficient_pos_iff
#print axioms cusp_coefficient_neg
#print axioms threshold_between
#print axioms even_c_value
#print axioms even_c_control
#print axioms seventy_nine
#print axioms small_norms
end AxiomCheck
