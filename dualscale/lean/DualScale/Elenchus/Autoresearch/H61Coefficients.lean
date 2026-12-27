/-
H61, coefficient relations. Written 2026-12-27 by an AI agent; compiled, not reviewed by a human.

`H61Full.lean` proves, for the double series of the hypothesis H61, that the unique zero `D(u) = 1 + O(u)` in
`S⟦x⟧⟦u⟧` satisfies the law `D(u) * D(-u / D(u)) = 1`. The result file of H61 lists, as a consequence found by exact
computation, relations between the coefficients of `D`: with `y_k = -[u^k] D`,
`y_2 = 0`, `y_4 = y_1 y_3`, `y_6 = 2 y_1 y_5 + y_3^2 - y_1^3 y_3`. This file proves them from the law alone, in every
commutative ring where `2` is not a zero divisor, together with the next one,
`y_8 = 3 y_1 y_7 + 3 y_3 y_5 - 5 y_1^3 y_5 - 6 y_1^2 y_3^2 + 3 y_1^5 y_3`.

What is proved (with `d_k = [u^k] D = -y_k`, and no hypothesis on `2`):
  * `law_involution`, `involution_law`: the law holds if and only if `u ↦ -u / D(u)` is its own inverse under
    substitution;
  * `coeff_two_four`: `2 d_2 = 0` and `2 d_4 + 7 d_2^2 + 2 d_1 d_3 + 9 d_1^2 d_2 = 0`;
  * `coeff_six`: if `d_2 = 0` and `d_4 = -d_1 d_3` then `2 d_6 + 2 d_3^2 + 4 d_1 d_5 - 2 d_1^3 d_3 = 0`;
  * `coeff_eight`: if moreover `d_6 = -2 d_1 d_5 - d_3^2 + d_1^3 d_3` then
    `2 d_8 + 6 d_3 d_5 + 6 d_1 d_7 - 12 d_1^2 d_3^2 - 10 d_1^3 d_5 + 6 d_1^5 d_3 = 0`;
  * `coeff_tower`: the four closed forms when `2` is not a zero divisor in `S⟦x⟧`;
  * `rogersRamanujan_coeff_tower`: the same for the series of H61 over `ℤ`;
  * `affine_branch`: `D = 1 - y u` satisfies the law, so the odd coefficients are not constrained by it.

Method. Write `D = 1 + d_1 u + ... + d_N u^N + u^(N+1) r` (`decomp`), push it through the substitution
(`subst_decomp`), multiply the law by `D^N` (`clearedN`): no inverse is left, and
`D^(N+1) - D^N + ∑_k (-1)^k d_k u^k D^(N+1-k)` is divisible by `u^(N+1)`. The coefficient of `u^N` on the left is a
polynomial in `d_1, ..., d_N`, computed here through the table of the coefficients of `D^K`, `K ≤ N + 1`
(`relN`; each entry is one product of truncated series and one call of `ring`). The tables were produced by an exact
computation in Python and are checked by the kernel; nothing is trusted from the script.

What is NOT proved here: that these relations continue in every even degree (that is the statement "an involution
`-u + ...` is determined by its coefficients of even degree", classical for formal involutions, not formalised);
any link with the Euler expansion of the series.
-/
import Mathlib.Tactic
import Mathlib.RingTheory.PowerSeries.Substitution
import Mathlib.RingTheory.PowerSeries.Inverse
import DualScale.Elenchus.Autoresearch.H61Full

namespace DualScale.Elenchus.Autoresearch.H61Coefficients

open PowerSeries
open DualScale.Elenchus.Autoresearch.H61Full

section Algebra

variable {A : Type*} [CommRing A]

/-- The law `D * D(-x e) = 1` with `D e = 1`, multiplied by `D ^ 4`: every inverse disappears. -/
theorem cleared4 (D e x s a0 a1 a2 a3 a4 : A) (h0 : a0 = 1) (hDe : D * e = 1)
    (law : D * ((0 + a0 * (-x * e) ^ 0 + a1 * (-x * e) ^ 1 + a2 * (-x * e) ^ 2 + a3 * (-x * e) ^ 3 + a4 * (-x * e) ^ 4) + (-x * e) ^ 5 * s) = 1) :
    D ^ 5 - D ^ 4 - x ^ 1 * (a1 * D ^ 4) + x ^ 2 * (a2 * D ^ 3) - x ^ 3 * (a3 * D ^ 2) + x ^ 4 * (a4 * D ^ 1) = x ^ 5 * s := by
  subst h0
  have h1 : (D * e) ^ 1 = 1 := by rw [hDe, one_pow]
  have h2 : (D * e) ^ 2 = 1 := by rw [hDe, one_pow]
  have h3 : (D * e) ^ 3 = 1 := by rw [hDe, one_pow]
  have h4 : (D * e) ^ 4 = 1 := by rw [hDe, one_pow]
  have h5 : (D * e) ^ 5 = 1 := by rw [hDe, one_pow]
  linear_combination D ^ 4 * law - a1 * (-x) ^ 1 * D ^ 4 * h1 - a2 * (-x) ^ 2 * D ^ 3 * h2 - a3 * (-x) ^ 3 * D ^ 2 * h3 - a4 * (-x) ^ 4 * D ^ 1 * h4 - (-x) ^ 5 * s * h5

/-- The law `D * D(-x e) = 1` with `D e = 1`, multiplied by `D ^ 6`: every inverse disappears. -/
theorem cleared6 (D e x s a0 a1 a2 a3 a4 a5 a6 : A) (h0 : a0 = 1) (hDe : D * e = 1)
    (law : D * ((0 + a0 * (-x * e) ^ 0 + a1 * (-x * e) ^ 1 + a2 * (-x * e) ^ 2 + a3 * (-x * e) ^ 3 + a4 * (-x * e) ^ 4 + a5 * (-x * e) ^ 5 + a6 * (-x * e) ^ 6) + (-x * e) ^ 7 * s) = 1) :
    D ^ 7 - D ^ 6 - x ^ 1 * (a1 * D ^ 6) + x ^ 2 * (a2 * D ^ 5) - x ^ 3 * (a3 * D ^ 4) + x ^ 4 * (a4 * D ^ 3) - x ^ 5 * (a5 * D ^ 2) + x ^ 6 * (a6 * D ^ 1) = x ^ 7 * s := by
  subst h0
  have h1 : (D * e) ^ 1 = 1 := by rw [hDe, one_pow]
  have h2 : (D * e) ^ 2 = 1 := by rw [hDe, one_pow]
  have h3 : (D * e) ^ 3 = 1 := by rw [hDe, one_pow]
  have h4 : (D * e) ^ 4 = 1 := by rw [hDe, one_pow]
  have h5 : (D * e) ^ 5 = 1 := by rw [hDe, one_pow]
  have h6 : (D * e) ^ 6 = 1 := by rw [hDe, one_pow]
  have h7 : (D * e) ^ 7 = 1 := by rw [hDe, one_pow]
  linear_combination D ^ 6 * law - a1 * (-x) ^ 1 * D ^ 6 * h1 - a2 * (-x) ^ 2 * D ^ 5 * h2 - a3 * (-x) ^ 3 * D ^ 4 * h3 - a4 * (-x) ^ 4 * D ^ 3 * h4 - a5 * (-x) ^ 5 * D ^ 2 * h5 - a6 * (-x) ^ 6 * D ^ 1 * h6 - (-x) ^ 7 * s * h7

/-- The law `D * D(-x e) = 1` with `D e = 1`, multiplied by `D ^ 8`: every inverse disappears. -/
theorem cleared8 (D e x s a0 a1 a2 a3 a4 a5 a6 a7 a8 : A) (h0 : a0 = 1) (hDe : D * e = 1)
    (law : D * ((0 + a0 * (-x * e) ^ 0 + a1 * (-x * e) ^ 1 + a2 * (-x * e) ^ 2 + a3 * (-x * e) ^ 3 + a4 * (-x * e) ^ 4 + a5 * (-x * e) ^ 5 + a6 * (-x * e) ^ 6 + a7 * (-x * e) ^ 7 + a8 * (-x * e) ^ 8) + (-x * e) ^ 9 * s) = 1) :
    D ^ 9 - D ^ 8 - x ^ 1 * (a1 * D ^ 8) + x ^ 2 * (a2 * D ^ 7) - x ^ 3 * (a3 * D ^ 6) + x ^ 4 * (a4 * D ^ 5) - x ^ 5 * (a5 * D ^ 4) + x ^ 6 * (a6 * D ^ 3) - x ^ 7 * (a7 * D ^ 2) + x ^ 8 * (a8 * D ^ 1) = x ^ 9 * s := by
  subst h0
  have h1 : (D * e) ^ 1 = 1 := by rw [hDe, one_pow]
  have h2 : (D * e) ^ 2 = 1 := by rw [hDe, one_pow]
  have h3 : (D * e) ^ 3 = 1 := by rw [hDe, one_pow]
  have h4 : (D * e) ^ 4 = 1 := by rw [hDe, one_pow]
  have h5 : (D * e) ^ 5 = 1 := by rw [hDe, one_pow]
  have h6 : (D * e) ^ 6 = 1 := by rw [hDe, one_pow]
  have h7 : (D * e) ^ 7 = 1 := by rw [hDe, one_pow]
  have h8 : (D * e) ^ 8 = 1 := by rw [hDe, one_pow]
  have h9 : (D * e) ^ 9 = 1 := by rw [hDe, one_pow]
  linear_combination D ^ 8 * law - a1 * (-x) ^ 1 * D ^ 8 * h1 - a2 * (-x) ^ 2 * D ^ 7 * h2 - a3 * (-x) ^ 3 * D ^ 6 * h3 - a4 * (-x) ^ 4 * D ^ 5 * h4 - a5 * (-x) ^ 5 * D ^ 4 * h5 - a6 * (-x) ^ 6 * D ^ 3 * h6 - a7 * (-x) ^ 7 * D ^ 2 * h7 - a8 * (-x) ^ 8 * D ^ 1 * h8 - (-x) ^ 9 * s * h9

end Algebra

section Series

variable {R : Type*} [CommRing R]

/-- The series with the constant term removed, divided by `X`. -/
noncomputable def shift (f : PowerSeries R) : PowerSeries R := PowerSeries.mk fun p => coeff (p + 1) f

theorem coeff_shift (f : PowerSeries R) (n : ℕ) : coeff n (shift f) = coeff (n + 1) f := by
  rw [shift, coeff_mk]

theorem shift_spec (f : PowerSeries R) : f = C (coeff 0 f) + X * shift f := by
  have h := eq_X_mul_shift_add_const f
  rw [coeff_zero_eq_constantCoeff_apply, add_comm (C (constantCoeff f)) (X * shift f)]
  exact h

theorem coeff_shift_iterate (f : PowerSeries R) (m : ℕ) :
    ∀ n : ℕ, coeff n (shift^[m] f) = coeff (n + m) f := by
  induction m with
  | zero => intro n; rfl
  | succ m ih =>
    intro n
    rw [Function.iterate_succ_apply', coeff_shift, ih, show n + 1 + m = n + (m + 1) by omega]

/-- `∑_{k < m} C (coeff k f) * a ^ k`. -/
noncomputable def lowPartAt (f a : PowerSeries R) : ℕ → PowerSeries R
  | 0 => 0
  | m + 1 => lowPartAt f a m + C (coeff m f) * a ^ m

/-- `f = (its first m terms) + X ^ m * (the rest)`. -/
theorem decomp (f : PowerSeries R) (m : ℕ) : f = lowPartAt f X m + X ^ m * shift^[m] f := by
  induction m with
  | zero => simp [lowPartAt]
  | succ m ih =>
    have hs := shift_spec (shift^[m] f)
    rw [coeff_shift_iterate, zero_add] at hs
    rw [Function.iterate_succ_apply']
    calc f = lowPartAt f X m + X ^ m * shift^[m] f := ih
      _ = lowPartAt f X m + X ^ m * (C (coeff m f) + X * shift (shift^[m] f)) := by rw [← hs]
      _ = lowPartAt f X (m + 1) + X ^ (m + 1) * shift (shift^[m] f) := by
          simp only [lowPartAt]; ring

theorem cm0 (f g : PowerSeries R) : coeff 0 (f * g) = coeff 0 f * coeff 0 g := by
  rw [coeff_mul, Finset.Nat.sum_antidiagonal_eq_sum_range_succ_mk]
  simp

theorem cm1 (f g : PowerSeries R) : coeff 1 (f * g) = coeff 0 f * coeff 1 g + coeff 1 f * coeff 0 g := by
  rw [coeff_mul, Finset.Nat.sum_antidiagonal_eq_sum_range_succ_mk]
  simp [Finset.sum_range_succ]

theorem cm2 (f g : PowerSeries R) : coeff 2 (f * g) = coeff 0 f * coeff 2 g + coeff 1 f * coeff 1 g + coeff 2 f * coeff 0 g := by
  rw [coeff_mul, Finset.Nat.sum_antidiagonal_eq_sum_range_succ_mk]
  simp [Finset.sum_range_succ]

theorem cm3 (f g : PowerSeries R) : coeff 3 (f * g) = coeff 0 f * coeff 3 g + coeff 1 f * coeff 2 g + coeff 2 f * coeff 1 g + coeff 3 f * coeff 0 g := by
  rw [coeff_mul, Finset.Nat.sum_antidiagonal_eq_sum_range_succ_mk]
  simp [Finset.sum_range_succ]

theorem cm4 (f g : PowerSeries R) : coeff 4 (f * g) = coeff 0 f * coeff 4 g + coeff 1 f * coeff 3 g + coeff 2 f * coeff 2 g + coeff 3 f * coeff 1 g + coeff 4 f * coeff 0 g := by
  rw [coeff_mul, Finset.Nat.sum_antidiagonal_eq_sum_range_succ_mk]
  simp [Finset.sum_range_succ]

theorem cm5 (f g : PowerSeries R) : coeff 5 (f * g) = coeff 0 f * coeff 5 g + coeff 1 f * coeff 4 g + coeff 2 f * coeff 3 g + coeff 3 f * coeff 2 g + coeff 4 f * coeff 1 g + coeff 5 f * coeff 0 g := by
  rw [coeff_mul, Finset.Nat.sum_antidiagonal_eq_sum_range_succ_mk]
  simp [Finset.sum_range_succ]

theorem cm6 (f g : PowerSeries R) : coeff 6 (f * g) = coeff 0 f * coeff 6 g + coeff 1 f * coeff 5 g + coeff 2 f * coeff 4 g + coeff 3 f * coeff 3 g + coeff 4 f * coeff 2 g + coeff 5 f * coeff 1 g + coeff 6 f * coeff 0 g := by
  rw [coeff_mul, Finset.Nat.sum_antidiagonal_eq_sum_range_succ_mk]
  simp [Finset.sum_range_succ]

theorem cm7 (f g : PowerSeries R) : coeff 7 (f * g) = coeff 0 f * coeff 7 g + coeff 1 f * coeff 6 g + coeff 2 f * coeff 5 g + coeff 3 f * coeff 4 g + coeff 4 f * coeff 3 g + coeff 5 f * coeff 2 g + coeff 6 f * coeff 1 g + coeff 7 f * coeff 0 g := by
  rw [coeff_mul, Finset.Nat.sum_antidiagonal_eq_sum_range_succ_mk]
  simp [Finset.sum_range_succ]

theorem cm8 (f g : PowerSeries R) : coeff 8 (f * g) = coeff 0 f * coeff 8 g + coeff 1 f * coeff 7 g + coeff 2 f * coeff 6 g + coeff 3 f * coeff 5 g + coeff 4 f * coeff 4 g + coeff 5 f * coeff 3 g + coeff 6 f * coeff 2 g + coeff 7 f * coeff 1 g + coeff 8 f * coeff 0 g := by
  rw [coeff_mul, Finset.Nat.sum_antidiagonal_eq_sum_range_succ_mk]
  simp [Finset.sum_range_succ]

theorem coeff_X_pow_C_mul (k n m : ℕ) (a : R) (g : PowerSeries R) (h : m + k = n) :
    coeff n (X ^ k * (C a * g)) = a * coeff m g := by
  subst h
  rw [coeff_X_pow_mul', coeff_C_mul]
  simp

theorem coeff_X_pow_mul_lt (k n : ℕ) (g : PowerSeries R) (h : n < k) : coeff n (X ^ k * g) = 0 := by
  rw [coeff_X_pow_mul']
  simp [Nat.not_le.mpr h]

/-- Degree 4: the coefficients of `u^2` and of `u^4` in the cleared law. -/
theorem rel4 (D s : PowerSeries R) (d1 d2 d3 d4 : R) (c0 : coeff 0 D = 1) (c1 : coeff 1 D = d1) (c2 : coeff 2 D = d2) (c3 : coeff 3 D = d3) (c4 : coeff 4 D = d4)
    (h : D ^ 5 - D ^ 4 - X ^ 1 * (C d1 * D ^ 4) + X ^ 2 * (C d2 * D ^ 3) - X ^ 3 * (C d3 * D ^ 2) + X ^ 4 * (C d4 * D ^ 1) = X ^ 5 * s) :
    2 * d2 = 0 ∧ 2 * d4 + 7 * d2 ^ 2 + 2 * d1 * d3 + 9 * d1 ^ 2 * d2 = 0 := by
  have t1_0 : coeff 0 (D ^ 1) = 1 := by rw [pow_one]; exact c0
  have t1_1 : coeff 1 (D ^ 1) = d1 := by rw [pow_one]; exact c1
  have t1_2 : coeff 2 (D ^ 1) = d2 := by rw [pow_one]; exact c2
  have t1_3 : coeff 3 (D ^ 1) = d3 := by rw [pow_one]; exact c3
  have t1_4 : coeff 4 (D ^ 1) = d4 := by rw [pow_one]; exact c4
  have p2 : D ^ 2 = D ^ 1 * D := pow_succ D 1
  have t2_0 : coeff 0 (D ^ 2) = 1 := by
    rw [p2, cm0, t1_0, c0]; ring
  have t2_1 : coeff 1 (D ^ 2) = 2 * d1 := by
    rw [p2, cm1, t1_0, t1_1, c0, c1]; ring
  have t2_2 : coeff 2 (D ^ 2) = 2 * d2 + d1 ^ 2 := by
    rw [p2, cm2, t1_0, t1_1, t1_2, c0, c1, c2]; ring
  have t2_3 : coeff 3 (D ^ 2) = 2 * d3 + 2 * d1 * d2 := by
    rw [p2, cm3, t1_0, t1_1, t1_2, t1_3, c0, c1, c2, c3]; ring
  have t2_4 : coeff 4 (D ^ 2) = 2 * d4 + d2 ^ 2 + 2 * d1 * d3 := by
    rw [p2, cm4, t1_0, t1_1, t1_2, t1_3, t1_4, c0, c1, c2, c3, c4]; ring
  have p3 : D ^ 3 = D ^ 2 * D := pow_succ D 2
  have t3_0 : coeff 0 (D ^ 3) = 1 := by
    rw [p3, cm0, t2_0, c0]; ring
  have t3_1 : coeff 1 (D ^ 3) = 3 * d1 := by
    rw [p3, cm1, t2_0, t2_1, c0, c1]; ring
  have t3_2 : coeff 2 (D ^ 3) = 3 * d2 + 3 * d1 ^ 2 := by
    rw [p3, cm2, t2_0, t2_1, t2_2, c0, c1, c2]; ring
  have t3_3 : coeff 3 (D ^ 3) = 3 * d3 + 6 * d1 * d2 + d1 ^ 3 := by
    rw [p3, cm3, t2_0, t2_1, t2_2, t2_3, c0, c1, c2, c3]; ring
  have t3_4 : coeff 4 (D ^ 3) = 3 * d4 + 3 * d2 ^ 2 + 6 * d1 * d3 + 3 * d1 ^ 2 * d2 := by
    rw [p3, cm4, t2_0, t2_1, t2_2, t2_3, t2_4, c0, c1, c2, c3, c4]; ring
  have p4 : D ^ 4 = D ^ 3 * D := pow_succ D 3
  have t4_0 : coeff 0 (D ^ 4) = 1 := by
    rw [p4, cm0, t3_0, c0]; ring
  have t4_1 : coeff 1 (D ^ 4) = 4 * d1 := by
    rw [p4, cm1, t3_0, t3_1, c0, c1]; ring
  have t4_2 : coeff 2 (D ^ 4) = 4 * d2 + 6 * d1 ^ 2 := by
    rw [p4, cm2, t3_0, t3_1, t3_2, c0, c1, c2]; ring
  have t4_3 : coeff 3 (D ^ 4) = 4 * d3 + 12 * d1 * d2 + 4 * d1 ^ 3 := by
    rw [p4, cm3, t3_0, t3_1, t3_2, t3_3, c0, c1, c2, c3]; ring
  have t4_4 : coeff 4 (D ^ 4) = 4 * d4 + 6 * d2 ^ 2 + 12 * d1 * d3 + 12 * d1 ^ 2 * d2 + d1 ^ 4 := by
    rw [p4, cm4, t3_0, t3_1, t3_2, t3_3, t3_4, c0, c1, c2, c3, c4]; ring
  have p5 : D ^ 5 = D ^ 4 * D := pow_succ D 4
  have t5_0 : coeff 0 (D ^ 5) = 1 := by
    rw [p5, cm0, t4_0, c0]; ring
  have t5_1 : coeff 1 (D ^ 5) = 5 * d1 := by
    rw [p5, cm1, t4_0, t4_1, c0, c1]; ring
  have t5_2 : coeff 2 (D ^ 5) = 5 * d2 + 10 * d1 ^ 2 := by
    rw [p5, cm2, t4_0, t4_1, t4_2, c0, c1, c2]; ring
  have t5_3 : coeff 3 (D ^ 5) = 5 * d3 + 20 * d1 * d2 + 10 * d1 ^ 3 := by
    rw [p5, cm3, t4_0, t4_1, t4_2, t4_3, c0, c1, c2, c3]; ring
  have t5_4 : coeff 4 (D ^ 5) = 5 * d4 + 10 * d2 ^ 2 + 20 * d1 * d3 + 30 * d1 ^ 2 * d2 + 5 * d1 ^ 4 := by
    rw [p5, cm4, t4_0, t4_1, t4_2, t4_3, t4_4, c0, c1, c2, c3, c4]; ring
  have k2 := congrArg (coeff 2) h
  simp only [map_add, map_sub] at k2
  rw [coeff_X_pow_C_mul 1 2 1 d1 (D ^ 4) rfl, coeff_X_pow_C_mul 2 2 0 d2 (D ^ 3) rfl, coeff_X_pow_mul_lt 3 2 (C d3 * D ^ 2) (by norm_num), coeff_X_pow_mul_lt 4 2 (C d4 * D ^ 1) (by norm_num), coeff_X_pow_mul_lt 5 2 s (by norm_num)] at k2
  rw [t5_2, t4_2, t4_1, t3_0] at k2
  have k4 := congrArg (coeff 4) h
  simp only [map_add, map_sub] at k4
  rw [coeff_X_pow_C_mul 1 4 3 d1 (D ^ 4) rfl, coeff_X_pow_C_mul 2 4 2 d2 (D ^ 3) rfl, coeff_X_pow_C_mul 3 4 1 d3 (D ^ 2) rfl, coeff_X_pow_C_mul 4 4 0 d4 (D ^ 1) rfl, coeff_X_pow_mul_lt 5 4 s (by norm_num)] at k4
  rw [t5_4, t4_4, t4_3, t3_2, t2_1, t1_0] at k4
  exact ⟨by linear_combination k2, by linear_combination k4⟩

/-- Degree 6, when `d_2 = 0` and `d_4 = -d_1 d_3`. -/
theorem rel6 (D s : PowerSeries R) (d1 d2 d3 d4 d5 d6 : R) (c0 : coeff 0 D = 1) (c1 : coeff 1 D = d1) (c2 : coeff 2 D = d2) (c3 : coeff 3 D = d3) (c4 : coeff 4 D = d4) (c5 : coeff 5 D = d5) (c6 : coeff 6 D = d6) (e2 : d2 = 0) (e4 : d4 = -(d1 * d3))
    (h : D ^ 7 - D ^ 6 - X ^ 1 * (C d1 * D ^ 6) + X ^ 2 * (C d2 * D ^ 5) - X ^ 3 * (C d3 * D ^ 4) + X ^ 4 * (C d4 * D ^ 3) - X ^ 5 * (C d5 * D ^ 2) + X ^ 6 * (C d6 * D ^ 1) = X ^ 7 * s) :
    2 * d6 + 2 * d3 ^ 2 + 4 * d1 * d5 - 2 * d1 ^ 3 * d3 = 0 := by
  subst e2 e4
  have t1_0 : coeff 0 (D ^ 1) = 1 := by rw [pow_one]; exact c0
  have t1_1 : coeff 1 (D ^ 1) = d1 := by rw [pow_one]; exact c1
  have t1_2 : coeff 2 (D ^ 1) = (0) := by rw [pow_one]; exact c2
  have t1_3 : coeff 3 (D ^ 1) = d3 := by rw [pow_one]; exact c3
  have t1_4 : coeff 4 (D ^ 1) = (-(d1 * d3)) := by rw [pow_one]; exact c4
  have t1_5 : coeff 5 (D ^ 1) = d5 := by rw [pow_one]; exact c5
  have t1_6 : coeff 6 (D ^ 1) = d6 := by rw [pow_one]; exact c6
  have p2 : D ^ 2 = D ^ 1 * D := pow_succ D 1
  have t2_0 : coeff 0 (D ^ 2) = 1 := by
    rw [p2, cm0, t1_0, c0]; ring
  have t2_1 : coeff 1 (D ^ 2) = 2 * d1 := by
    rw [p2, cm1, t1_0, t1_1, c0, c1]; ring
  have t2_2 : coeff 2 (D ^ 2) = d1 ^ 2 := by
    rw [p2, cm2, t1_0, t1_1, t1_2, c0, c1, c2]; ring
  have t2_3 : coeff 3 (D ^ 2) = 2 * d3 := by
    rw [p2, cm3, t1_0, t1_1, t1_2, t1_3, c0, c1, c2, c3]; ring
  have t2_4 : coeff 4 (D ^ 2) = 0 := by
    rw [p2, cm4, t1_0, t1_1, t1_2, t1_3, t1_4, c0, c1, c2, c3, c4]; ring
  have t2_5 : coeff 5 (D ^ 2) = 2 * d5 - 2 * d1 ^ 2 * d3 := by
    rw [p2, cm5, t1_0, t1_1, t1_2, t1_3, t1_4, t1_5, c0, c1, c2, c3, c4, c5]; ring
  have t2_6 : coeff 6 (D ^ 2) = 2 * d6 + d3 ^ 2 + 2 * d1 * d5 := by
    rw [p2, cm6, t1_0, t1_1, t1_2, t1_3, t1_4, t1_5, t1_6, c0, c1, c2, c3, c4, c5, c6]; ring
  have p3 : D ^ 3 = D ^ 2 * D := pow_succ D 2
  have t3_0 : coeff 0 (D ^ 3) = 1 := by
    rw [p3, cm0, t2_0, c0]; ring
  have t3_1 : coeff 1 (D ^ 3) = 3 * d1 := by
    rw [p3, cm1, t2_0, t2_1, c0, c1]; ring
  have t3_2 : coeff 2 (D ^ 3) = 3 * d1 ^ 2 := by
    rw [p3, cm2, t2_0, t2_1, t2_2, c0, c1, c2]; ring
  have t3_3 : coeff 3 (D ^ 3) = 3 * d3 + d1 ^ 3 := by
    rw [p3, cm3, t2_0, t2_1, t2_2, t2_3, c0, c1, c2, c3]; ring
  have t3_4 : coeff 4 (D ^ 3) = 3 * d1 * d3 := by
    rw [p3, cm4, t2_0, t2_1, t2_2, t2_3, t2_4, c0, c1, c2, c3, c4]; ring
  have t3_5 : coeff 5 (D ^ 3) = 3 * d5 - 3 * d1 ^ 2 * d3 := by
    rw [p3, cm5, t2_0, t2_1, t2_2, t2_3, t2_4, t2_5, c0, c1, c2, c3, c4, c5]; ring
  have t3_6 : coeff 6 (D ^ 3) = 3 * d6 + 3 * d3 ^ 2 + 6 * d1 * d5 - 3 * d1 ^ 3 * d3 := by
    rw [p3, cm6, t2_0, t2_1, t2_2, t2_3, t2_4, t2_5, t2_6, c0, c1, c2, c3, c4, c5, c6]; ring
  have p4 : D ^ 4 = D ^ 3 * D := pow_succ D 3
  have t4_0 : coeff 0 (D ^ 4) = 1 := by
    rw [p4, cm0, t3_0, c0]; ring
  have t4_1 : coeff 1 (D ^ 4) = 4 * d1 := by
    rw [p4, cm1, t3_0, t3_1, c0, c1]; ring
  have t4_2 : coeff 2 (D ^ 4) = 6 * d1 ^ 2 := by
    rw [p4, cm2, t3_0, t3_1, t3_2, c0, c1, c2]; ring
  have t4_3 : coeff 3 (D ^ 4) = 4 * d3 + 4 * d1 ^ 3 := by
    rw [p4, cm3, t3_0, t3_1, t3_2, t3_3, c0, c1, c2, c3]; ring
  have t4_4 : coeff 4 (D ^ 4) = 8 * d1 * d3 + d1 ^ 4 := by
    rw [p4, cm4, t3_0, t3_1, t3_2, t3_3, t3_4, c0, c1, c2, c3, c4]; ring
  have t4_5 : coeff 5 (D ^ 4) = 4 * d5 := by
    rw [p4, cm5, t3_0, t3_1, t3_2, t3_3, t3_4, t3_5, c0, c1, c2, c3, c4, c5]; ring
  have t4_6 : coeff 6 (D ^ 4) = 4 * d6 + 6 * d3 ^ 2 + 12 * d1 * d5 - 8 * d1 ^ 3 * d3 := by
    rw [p4, cm6, t3_0, t3_1, t3_2, t3_3, t3_4, t3_5, t3_6, c0, c1, c2, c3, c4, c5, c6]; ring
  have p5 : D ^ 5 = D ^ 4 * D := pow_succ D 4
  have t5_0 : coeff 0 (D ^ 5) = 1 := by
    rw [p5, cm0, t4_0, c0]; ring
  have t5_1 : coeff 1 (D ^ 5) = 5 * d1 := by
    rw [p5, cm1, t4_0, t4_1, c0, c1]; ring
  have t5_2 : coeff 2 (D ^ 5) = 10 * d1 ^ 2 := by
    rw [p5, cm2, t4_0, t4_1, t4_2, c0, c1, c2]; ring
  have t5_3 : coeff 3 (D ^ 5) = 5 * d3 + 10 * d1 ^ 3 := by
    rw [p5, cm3, t4_0, t4_1, t4_2, t4_3, c0, c1, c2, c3]; ring
  have t5_4 : coeff 4 (D ^ 5) = 15 * d1 * d3 + 5 * d1 ^ 4 := by
    rw [p5, cm4, t4_0, t4_1, t4_2, t4_3, t4_4, c0, c1, c2, c3, c4]; ring
  have t5_5 : coeff 5 (D ^ 5) = 5 * d5 + 10 * d1 ^ 2 * d3 + d1 ^ 5 := by
    rw [p5, cm5, t4_0, t4_1, t4_2, t4_3, t4_4, t4_5, c0, c1, c2, c3, c4, c5]; ring
  have t5_6 : coeff 6 (D ^ 5) = 5 * d6 + 10 * d3 ^ 2 + 20 * d1 * d5 - 10 * d1 ^ 3 * d3 := by
    rw [p5, cm6, t4_0, t4_1, t4_2, t4_3, t4_4, t4_5, t4_6, c0, c1, c2, c3, c4, c5, c6]; ring
  have p6 : D ^ 6 = D ^ 5 * D := pow_succ D 5
  have t6_0 : coeff 0 (D ^ 6) = 1 := by
    rw [p6, cm0, t5_0, c0]; ring
  have t6_1 : coeff 1 (D ^ 6) = 6 * d1 := by
    rw [p6, cm1, t5_0, t5_1, c0, c1]; ring
  have t6_2 : coeff 2 (D ^ 6) = 15 * d1 ^ 2 := by
    rw [p6, cm2, t5_0, t5_1, t5_2, c0, c1, c2]; ring
  have t6_3 : coeff 3 (D ^ 6) = 6 * d3 + 20 * d1 ^ 3 := by
    rw [p6, cm3, t5_0, t5_1, t5_2, t5_3, c0, c1, c2, c3]; ring
  have t6_4 : coeff 4 (D ^ 6) = 24 * d1 * d3 + 15 * d1 ^ 4 := by
    rw [p6, cm4, t5_0, t5_1, t5_2, t5_3, t5_4, c0, c1, c2, c3, c4]; ring
  have t6_5 : coeff 5 (D ^ 6) = 6 * d5 + 30 * d1 ^ 2 * d3 + 6 * d1 ^ 5 := by
    rw [p6, cm5, t5_0, t5_1, t5_2, t5_3, t5_4, t5_5, c0, c1, c2, c3, c4, c5]; ring
  have t6_6 : coeff 6 (D ^ 6) = 6 * d6 + 15 * d3 ^ 2 + 30 * d1 * d5 + d1 ^ 6 := by
    rw [p6, cm6, t5_0, t5_1, t5_2, t5_3, t5_4, t5_5, t5_6, c0, c1, c2, c3, c4, c5, c6]; ring
  have p7 : D ^ 7 = D ^ 6 * D := pow_succ D 6
  have t7_0 : coeff 0 (D ^ 7) = 1 := by
    rw [p7, cm0, t6_0, c0]; ring
  have t7_1 : coeff 1 (D ^ 7) = 7 * d1 := by
    rw [p7, cm1, t6_0, t6_1, c0, c1]; ring
  have t7_2 : coeff 2 (D ^ 7) = 21 * d1 ^ 2 := by
    rw [p7, cm2, t6_0, t6_1, t6_2, c0, c1, c2]; ring
  have t7_3 : coeff 3 (D ^ 7) = 7 * d3 + 35 * d1 ^ 3 := by
    rw [p7, cm3, t6_0, t6_1, t6_2, t6_3, c0, c1, c2, c3]; ring
  have t7_4 : coeff 4 (D ^ 7) = 35 * d1 * d3 + 35 * d1 ^ 4 := by
    rw [p7, cm4, t6_0, t6_1, t6_2, t6_3, t6_4, c0, c1, c2, c3, c4]; ring
  have t7_5 : coeff 5 (D ^ 7) = 7 * d5 + 63 * d1 ^ 2 * d3 + 21 * d1 ^ 5 := by
    rw [p7, cm5, t6_0, t6_1, t6_2, t6_3, t6_4, t6_5, c0, c1, c2, c3, c4, c5]; ring
  have t7_6 : coeff 6 (D ^ 7) = 7 * d6 + 21 * d3 ^ 2 + 42 * d1 * d5 + 35 * d1 ^ 3 * d3 + 7 * d1 ^ 6 := by
    rw [p7, cm6, t6_0, t6_1, t6_2, t6_3, t6_4, t6_5, t6_6, c0, c1, c2, c3, c4, c5, c6]; ring
  have k6 := congrArg (coeff 6) h
  simp only [map_add, map_sub] at k6
  rw [coeff_X_pow_C_mul 1 6 5 d1 (D ^ 6) rfl, coeff_X_pow_C_mul 2 6 4 (0) (D ^ 5) rfl, coeff_X_pow_C_mul 3 6 3 d3 (D ^ 4) rfl, coeff_X_pow_C_mul 4 6 2 (-(d1 * d3)) (D ^ 3) rfl, coeff_X_pow_C_mul 5 6 1 d5 (D ^ 2) rfl, coeff_X_pow_C_mul 6 6 0 d6 (D ^ 1) rfl, coeff_X_pow_mul_lt 7 6 s (by norm_num)] at k6
  rw [t7_6, t6_6, t6_5, t5_4, t4_3, t3_2, t2_1, t1_0] at k6
  linear_combination k6

/-- Degree 8, when moreover `d_6 = -2 d_1 d_5 - d_3^2 + d_1^3 d_3`. -/
theorem rel8 (D s : PowerSeries R) (d1 d2 d3 d4 d5 d6 d7 d8 : R) (c0 : coeff 0 D = 1) (c1 : coeff 1 D = d1) (c2 : coeff 2 D = d2) (c3 : coeff 3 D = d3) (c4 : coeff 4 D = d4) (c5 : coeff 5 D = d5) (c6 : coeff 6 D = d6) (c7 : coeff 7 D = d7) (c8 : coeff 8 D = d8) (e2 : d2 = 0) (e4 : d4 = -(d1 * d3)) (e6 : d6 = -(2 * (d1 * d5)) - d3 ^ 2 + d1 ^ 3 * d3)
    (h : D ^ 9 - D ^ 8 - X ^ 1 * (C d1 * D ^ 8) + X ^ 2 * (C d2 * D ^ 7) - X ^ 3 * (C d3 * D ^ 6) + X ^ 4 * (C d4 * D ^ 5) - X ^ 5 * (C d5 * D ^ 4) + X ^ 6 * (C d6 * D ^ 3) - X ^ 7 * (C d7 * D ^ 2) + X ^ 8 * (C d8 * D ^ 1) = X ^ 9 * s) :
    2 * d8 + 6 * d3 * d5 + 6 * d1 * d7 - 12 * d1 ^ 2 * d3 ^ 2 - 10 * d1 ^ 3 * d5 + 6 * d1 ^ 5 * d3 = 0 := by
  subst e2 e4 e6
  have t1_0 : coeff 0 (D ^ 1) = 1 := by rw [pow_one]; exact c0
  have t1_1 : coeff 1 (D ^ 1) = d1 := by rw [pow_one]; exact c1
  have t1_2 : coeff 2 (D ^ 1) = (0) := by rw [pow_one]; exact c2
  have t1_3 : coeff 3 (D ^ 1) = d3 := by rw [pow_one]; exact c3
  have t1_4 : coeff 4 (D ^ 1) = (-(d1 * d3)) := by rw [pow_one]; exact c4
  have t1_5 : coeff 5 (D ^ 1) = d5 := by rw [pow_one]; exact c5
  have t1_6 : coeff 6 (D ^ 1) = (-(2 * (d1 * d5)) - d3 ^ 2 + d1 ^ 3 * d3) := by rw [pow_one]; exact c6
  have t1_7 : coeff 7 (D ^ 1) = d7 := by rw [pow_one]; exact c7
  have t1_8 : coeff 8 (D ^ 1) = d8 := by rw [pow_one]; exact c8
  have p2 : D ^ 2 = D ^ 1 * D := pow_succ D 1
  have t2_0 : coeff 0 (D ^ 2) = 1 := by
    rw [p2, cm0, t1_0, c0]; ring
  have t2_1 : coeff 1 (D ^ 2) = 2 * d1 := by
    rw [p2, cm1, t1_0, t1_1, c0, c1]; ring
  have t2_2 : coeff 2 (D ^ 2) = d1 ^ 2 := by
    rw [p2, cm2, t1_0, t1_1, t1_2, c0, c1, c2]; ring
  have t2_3 : coeff 3 (D ^ 2) = 2 * d3 := by
    rw [p2, cm3, t1_0, t1_1, t1_2, t1_3, c0, c1, c2, c3]; ring
  have t2_4 : coeff 4 (D ^ 2) = 0 := by
    rw [p2, cm4, t1_0, t1_1, t1_2, t1_3, t1_4, c0, c1, c2, c3, c4]; ring
  have t2_5 : coeff 5 (D ^ 2) = 2 * d5 - 2 * d1 ^ 2 * d3 := by
    rw [p2, cm5, t1_0, t1_1, t1_2, t1_3, t1_4, t1_5, c0, c1, c2, c3, c4, c5]; ring
  have t2_6 : coeff 6 (D ^ 2) = -d3 ^ 2 - 2 * d1 * d5 + 2 * d1 ^ 3 * d3 := by
    rw [p2, cm6, t1_0, t1_1, t1_2, t1_3, t1_4, t1_5, t1_6, c0, c1, c2, c3, c4, c5, c6]; ring
  have t2_7 : coeff 7 (D ^ 2) = 2 * d7 - 4 * d1 * d3 ^ 2 - 4 * d1 ^ 2 * d5 + 2 * d1 ^ 4 * d3 := by
    rw [p2, cm7, t1_0, t1_1, t1_2, t1_3, t1_4, t1_5, t1_6, t1_7, c0, c1, c2, c3, c4, c5, c6, c7]; ring
  have t2_8 : coeff 8 (D ^ 2) = 2 * d8 + 2 * d3 * d5 + 2 * d1 * d7 + d1 ^ 2 * d3 ^ 2 := by
    rw [p2, cm8, t1_0, t1_1, t1_2, t1_3, t1_4, t1_5, t1_6, t1_7, t1_8, c0, c1, c2, c3, c4, c5, c6, c7, c8]; ring
  have p3 : D ^ 3 = D ^ 2 * D := pow_succ D 2
  have t3_0 : coeff 0 (D ^ 3) = 1 := by
    rw [p3, cm0, t2_0, c0]; ring
  have t3_1 : coeff 1 (D ^ 3) = 3 * d1 := by
    rw [p3, cm1, t2_0, t2_1, c0, c1]; ring
  have t3_2 : coeff 2 (D ^ 3) = 3 * d1 ^ 2 := by
    rw [p3, cm2, t2_0, t2_1, t2_2, c0, c1, c2]; ring
  have t3_3 : coeff 3 (D ^ 3) = 3 * d3 + d1 ^ 3 := by
    rw [p3, cm3, t2_0, t2_1, t2_2, t2_3, c0, c1, c2, c3]; ring
  have t3_4 : coeff 4 (D ^ 3) = 3 * d1 * d3 := by
    rw [p3, cm4, t2_0, t2_1, t2_2, t2_3, t2_4, c0, c1, c2, c3, c4]; ring
  have t3_5 : coeff 5 (D ^ 3) = 3 * d5 - 3 * d1 ^ 2 * d3 := by
    rw [p3, cm5, t2_0, t2_1, t2_2, t2_3, t2_4, t2_5, c0, c1, c2, c3, c4, c5]; ring
  have t3_6 : coeff 6 (D ^ 3) = 0 := by
    rw [p3, cm6, t2_0, t2_1, t2_2, t2_3, t2_4, t2_5, t2_6, c0, c1, c2, c3, c4, c5, c6]; ring
  have t3_7 : coeff 7 (D ^ 3) = 3 * d7 - 9 * d1 * d3 ^ 2 - 9 * d1 ^ 2 * d5 + 6 * d1 ^ 4 * d3 := by
    rw [p3, cm7, t2_0, t2_1, t2_2, t2_3, t2_4, t2_5, t2_6, t2_7, c0, c1, c2, c3, c4, c5, c6, c7]; ring
  have t3_8 : coeff 8 (D ^ 3) = 3 * d8 + 6 * d3 * d5 + 6 * d1 * d7 - 6 * d1 ^ 2 * d3 ^ 2 - 6 * d1 ^ 3 * d5 + 3 * d1 ^ 5 * d3 := by
    rw [p3, cm8, t2_0, t2_1, t2_2, t2_3, t2_4, t2_5, t2_6, t2_7, t2_8, c0, c1, c2, c3, c4, c5, c6, c7, c8]; ring
  have p4 : D ^ 4 = D ^ 3 * D := pow_succ D 3
  have t4_0 : coeff 0 (D ^ 4) = 1 := by
    rw [p4, cm0, t3_0, c0]; ring
  have t4_1 : coeff 1 (D ^ 4) = 4 * d1 := by
    rw [p4, cm1, t3_0, t3_1, c0, c1]; ring
  have t4_2 : coeff 2 (D ^ 4) = 6 * d1 ^ 2 := by
    rw [p4, cm2, t3_0, t3_1, t3_2, c0, c1, c2]; ring
  have t4_3 : coeff 3 (D ^ 4) = 4 * d3 + 4 * d1 ^ 3 := by
    rw [p4, cm3, t3_0, t3_1, t3_2, t3_3, c0, c1, c2, c3]; ring
  have t4_4 : coeff 4 (D ^ 4) = 8 * d1 * d3 + d1 ^ 4 := by
    rw [p4, cm4, t3_0, t3_1, t3_2, t3_3, t3_4, c0, c1, c2, c3, c4]; ring
  have t4_5 : coeff 5 (D ^ 4) = 4 * d5 := by
    rw [p4, cm5, t3_0, t3_1, t3_2, t3_3, t3_4, t3_5, c0, c1, c2, c3, c4, c5]; ring
  have t4_6 : coeff 6 (D ^ 4) = 2 * d3 ^ 2 + 4 * d1 * d5 - 4 * d1 ^ 3 * d3 := by
    rw [p4, cm6, t3_0, t3_1, t3_2, t3_3, t3_4, t3_5, t3_6, c0, c1, c2, c3, c4, c5, c6]; ring
  have t4_7 : coeff 7 (D ^ 4) = 4 * d7 - 12 * d1 * d3 ^ 2 - 12 * d1 ^ 2 * d5 + 8 * d1 ^ 4 * d3 := by
    rw [p4, cm7, t3_0, t3_1, t3_2, t3_3, t3_4, t3_5, t3_6, t3_7, c0, c1, c2, c3, c4, c5, c6, c7]; ring
  have t4_8 : coeff 8 (D ^ 4) = 4 * d8 + 12 * d3 * d5 + 12 * d1 * d7 - 24 * d1 ^ 2 * d3 ^ 2 - 20 * d1 ^ 3 * d5 + 12 * d1 ^ 5 * d3 := by
    rw [p4, cm8, t3_0, t3_1, t3_2, t3_3, t3_4, t3_5, t3_6, t3_7, t3_8, c0, c1, c2, c3, c4, c5, c6, c7, c8]; ring
  have p5 : D ^ 5 = D ^ 4 * D := pow_succ D 4
  have t5_0 : coeff 0 (D ^ 5) = 1 := by
    rw [p5, cm0, t4_0, c0]; ring
  have t5_1 : coeff 1 (D ^ 5) = 5 * d1 := by
    rw [p5, cm1, t4_0, t4_1, c0, c1]; ring
  have t5_2 : coeff 2 (D ^ 5) = 10 * d1 ^ 2 := by
    rw [p5, cm2, t4_0, t4_1, t4_2, c0, c1, c2]; ring
  have t5_3 : coeff 3 (D ^ 5) = 5 * d3 + 10 * d1 ^ 3 := by
    rw [p5, cm3, t4_0, t4_1, t4_2, t4_3, c0, c1, c2, c3]; ring
  have t5_4 : coeff 4 (D ^ 5) = 15 * d1 * d3 + 5 * d1 ^ 4 := by
    rw [p5, cm4, t4_0, t4_1, t4_2, t4_3, t4_4, c0, c1, c2, c3, c4]; ring
  have t5_5 : coeff 5 (D ^ 5) = 5 * d5 + 10 * d1 ^ 2 * d3 + d1 ^ 5 := by
    rw [p5, cm5, t4_0, t4_1, t4_2, t4_3, t4_4, t4_5, c0, c1, c2, c3, c4, c5]; ring
  have t5_6 : coeff 6 (D ^ 5) = 5 * d3 ^ 2 + 10 * d1 * d5 - 5 * d1 ^ 3 * d3 := by
    rw [p5, cm6, t4_0, t4_1, t4_2, t4_3, t4_4, t4_5, t4_6, c0, c1, c2, c3, c4, c5, c6]; ring
  have t5_7 : coeff 7 (D ^ 5) = 5 * d7 - 10 * d1 * d3 ^ 2 - 10 * d1 ^ 2 * d5 + 5 * d1 ^ 4 * d3 := by
    rw [p5, cm7, t4_0, t4_1, t4_2, t4_3, t4_4, t4_5, t4_6, t4_7, c0, c1, c2, c3, c4, c5, c6, c7]; ring
  have t5_8 : coeff 8 (D ^ 5) = 5 * d8 + 20 * d3 * d5 + 20 * d1 * d7 - 50 * d1 ^ 2 * d3 ^ 2 - 40 * d1 ^ 3 * d5 + 25 * d1 ^ 5 * d3 := by
    rw [p5, cm8, t4_0, t4_1, t4_2, t4_3, t4_4, t4_5, t4_6, t4_7, t4_8, c0, c1, c2, c3, c4, c5, c6, c7, c8]; ring
  have p6 : D ^ 6 = D ^ 5 * D := pow_succ D 5
  have t6_0 : coeff 0 (D ^ 6) = 1 := by
    rw [p6, cm0, t5_0, c0]; ring
  have t6_1 : coeff 1 (D ^ 6) = 6 * d1 := by
    rw [p6, cm1, t5_0, t5_1, c0, c1]; ring
  have t6_2 : coeff 2 (D ^ 6) = 15 * d1 ^ 2 := by
    rw [p6, cm2, t5_0, t5_1, t5_2, c0, c1, c2]; ring
  have t6_3 : coeff 3 (D ^ 6) = 6 * d3 + 20 * d1 ^ 3 := by
    rw [p6, cm3, t5_0, t5_1, t5_2, t5_3, c0, c1, c2, c3]; ring
  have t6_4 : coeff 4 (D ^ 6) = 24 * d1 * d3 + 15 * d1 ^ 4 := by
    rw [p6, cm4, t5_0, t5_1, t5_2, t5_3, t5_4, c0, c1, c2, c3, c4]; ring
  have t6_5 : coeff 5 (D ^ 6) = 6 * d5 + 30 * d1 ^ 2 * d3 + 6 * d1 ^ 5 := by
    rw [p6, cm5, t5_0, t5_1, t5_2, t5_3, t5_4, t5_5, c0, c1, c2, c3, c4, c5]; ring
  have t6_6 : coeff 6 (D ^ 6) = 9 * d3 ^ 2 + 18 * d1 * d5 + 6 * d1 ^ 3 * d3 + d1 ^ 6 := by
    rw [p6, cm6, t5_0, t5_1, t5_2, t5_3, t5_4, t5_5, t5_6, c0, c1, c2, c3, c4, c5, c6]; ring
  have t6_7 : coeff 7 (D ^ 6) = 6 * d7 := by
    rw [p6, cm7, t5_0, t5_1, t5_2, t5_3, t5_4, t5_5, t5_6, t5_7, c0, c1, c2, c3, c4, c5, c6, c7]; ring
  have t6_8 : coeff 8 (D ^ 6) = 6 * d8 + 30 * d3 * d5 + 30 * d1 * d7 - 75 * d1 ^ 2 * d3 ^ 2 - 60 * d1 ^ 3 * d5 + 36 * d1 ^ 5 * d3 := by
    rw [p6, cm8, t5_0, t5_1, t5_2, t5_3, t5_4, t5_5, t5_6, t5_7, t5_8, c0, c1, c2, c3, c4, c5, c6, c7, c8]; ring
  have p7 : D ^ 7 = D ^ 6 * D := pow_succ D 6
  have t7_0 : coeff 0 (D ^ 7) = 1 := by
    rw [p7, cm0, t6_0, c0]; ring
  have t7_1 : coeff 1 (D ^ 7) = 7 * d1 := by
    rw [p7, cm1, t6_0, t6_1, c0, c1]; ring
  have t7_2 : coeff 2 (D ^ 7) = 21 * d1 ^ 2 := by
    rw [p7, cm2, t6_0, t6_1, t6_2, c0, c1, c2]; ring
  have t7_3 : coeff 3 (D ^ 7) = 7 * d3 + 35 * d1 ^ 3 := by
    rw [p7, cm3, t6_0, t6_1, t6_2, t6_3, c0, c1, c2, c3]; ring
  have t7_4 : coeff 4 (D ^ 7) = 35 * d1 * d3 + 35 * d1 ^ 4 := by
    rw [p7, cm4, t6_0, t6_1, t6_2, t6_3, t6_4, c0, c1, c2, c3, c4]; ring
  have t7_5 : coeff 5 (D ^ 7) = 7 * d5 + 63 * d1 ^ 2 * d3 + 21 * d1 ^ 5 := by
    rw [p7, cm5, t6_0, t6_1, t6_2, t6_3, t6_4, t6_5, c0, c1, c2, c3, c4, c5]; ring
  have t7_6 : coeff 6 (D ^ 7) = 14 * d3 ^ 2 + 28 * d1 * d5 + 42 * d1 ^ 3 * d3 + 7 * d1 ^ 6 := by
    rw [p7, cm6, t6_0, t6_1, t6_2, t6_3, t6_4, t6_5, t6_6, c0, c1, c2, c3, c4, c5, c6]; ring
  have t7_7 : coeff 7 (D ^ 7) = 7 * d7 + 21 * d1 * d3 ^ 2 + 21 * d1 ^ 2 * d5 + 7 * d1 ^ 4 * d3 + d1 ^ 7 := by
    rw [p7, cm7, t6_0, t6_1, t6_2, t6_3, t6_4, t6_5, t6_6, t6_7, c0, c1, c2, c3, c4, c5, c6, c7]; ring
  have t7_8 : coeff 8 (D ^ 7) = 7 * d8 + 42 * d3 * d5 + 42 * d1 * d7 - 84 * d1 ^ 2 * d3 ^ 2 - 70 * d1 ^ 3 * d5 + 42 * d1 ^ 5 * d3 := by
    rw [p7, cm8, t6_0, t6_1, t6_2, t6_3, t6_4, t6_5, t6_6, t6_7, t6_8, c0, c1, c2, c3, c4, c5, c6, c7, c8]; ring
  have p8 : D ^ 8 = D ^ 7 * D := pow_succ D 7
  have t8_0 : coeff 0 (D ^ 8) = 1 := by
    rw [p8, cm0, t7_0, c0]; ring
  have t8_1 : coeff 1 (D ^ 8) = 8 * d1 := by
    rw [p8, cm1, t7_0, t7_1, c0, c1]; ring
  have t8_2 : coeff 2 (D ^ 8) = 28 * d1 ^ 2 := by
    rw [p8, cm2, t7_0, t7_1, t7_2, c0, c1, c2]; ring
  have t8_3 : coeff 3 (D ^ 8) = 8 * d3 + 56 * d1 ^ 3 := by
    rw [p8, cm3, t7_0, t7_1, t7_2, t7_3, c0, c1, c2, c3]; ring
  have t8_4 : coeff 4 (D ^ 8) = 48 * d1 * d3 + 70 * d1 ^ 4 := by
    rw [p8, cm4, t7_0, t7_1, t7_2, t7_3, t7_4, c0, c1, c2, c3, c4]; ring
  have t8_5 : coeff 5 (D ^ 8) = 8 * d5 + 112 * d1 ^ 2 * d3 + 56 * d1 ^ 5 := by
    rw [p8, cm5, t7_0, t7_1, t7_2, t7_3, t7_4, t7_5, c0, c1, c2, c3, c4, c5]; ring
  have t8_6 : coeff 6 (D ^ 8) = 20 * d3 ^ 2 + 40 * d1 * d5 + 120 * d1 ^ 3 * d3 + 28 * d1 ^ 6 := by
    rw [p8, cm6, t7_0, t7_1, t7_2, t7_3, t7_4, t7_5, t7_6, c0, c1, c2, c3, c4, c5, c6]; ring
  have t8_7 : coeff 7 (D ^ 8) = 8 * d7 + 56 * d1 * d3 ^ 2 + 56 * d1 ^ 2 * d5 + 56 * d1 ^ 4 * d3 + 8 * d1 ^ 7 := by
    rw [p8, cm7, t7_0, t7_1, t7_2, t7_3, t7_4, t7_5, t7_6, t7_7, c0, c1, c2, c3, c4, c5, c6, c7]; ring
  have t8_8 : coeff 8 (D ^ 8) = 8 * d8 + 56 * d3 * d5 + 56 * d1 * d7 - 56 * d1 ^ 2 * d3 ^ 2 - 56 * d1 ^ 3 * d5 + 56 * d1 ^ 5 * d3 + d1 ^ 8 := by
    rw [p8, cm8, t7_0, t7_1, t7_2, t7_3, t7_4, t7_5, t7_6, t7_7, t7_8, c0, c1, c2, c3, c4, c5, c6, c7, c8]; ring
  have p9 : D ^ 9 = D ^ 8 * D := pow_succ D 8
  have t9_0 : coeff 0 (D ^ 9) = 1 := by
    rw [p9, cm0, t8_0, c0]; ring
  have t9_1 : coeff 1 (D ^ 9) = 9 * d1 := by
    rw [p9, cm1, t8_0, t8_1, c0, c1]; ring
  have t9_2 : coeff 2 (D ^ 9) = 36 * d1 ^ 2 := by
    rw [p9, cm2, t8_0, t8_1, t8_2, c0, c1, c2]; ring
  have t9_3 : coeff 3 (D ^ 9) = 9 * d3 + 84 * d1 ^ 3 := by
    rw [p9, cm3, t8_0, t8_1, t8_2, t8_3, c0, c1, c2, c3]; ring
  have t9_4 : coeff 4 (D ^ 9) = 63 * d1 * d3 + 126 * d1 ^ 4 := by
    rw [p9, cm4, t8_0, t8_1, t8_2, t8_3, t8_4, c0, c1, c2, c3, c4]; ring
  have t9_5 : coeff 5 (D ^ 9) = 9 * d5 + 180 * d1 ^ 2 * d3 + 126 * d1 ^ 5 := by
    rw [p9, cm5, t8_0, t8_1, t8_2, t8_3, t8_4, t8_5, c0, c1, c2, c3, c4, c5]; ring
  have t9_6 : coeff 6 (D ^ 9) = 27 * d3 ^ 2 + 54 * d1 * d5 + 261 * d1 ^ 3 * d3 + 84 * d1 ^ 6 := by
    rw [p9, cm6, t8_0, t8_1, t8_2, t8_3, t8_4, t8_5, t8_6, c0, c1, c2, c3, c4, c5, c6]; ring
  have t9_7 : coeff 7 (D ^ 9) = 9 * d7 + 108 * d1 * d3 ^ 2 + 108 * d1 ^ 2 * d5 + 198 * d1 ^ 4 * d3 + 36 * d1 ^ 7 := by
    rw [p9, cm7, t8_0, t8_1, t8_2, t8_3, t8_4, t8_5, t8_6, t8_7, c0, c1, c2, c3, c4, c5, c6, c7]; ring
  have t9_8 : coeff 8 (D ^ 9) = 9 * d8 + 72 * d3 * d5 + 72 * d1 * d7 + 36 * d1 ^ 2 * d3 ^ 2 + 126 * d1 ^ 5 * d3 + 9 * d1 ^ 8 := by
    rw [p9, cm8, t8_0, t8_1, t8_2, t8_3, t8_4, t8_5, t8_6, t8_7, t8_8, c0, c1, c2, c3, c4, c5, c6, c7, c8]; ring
  obtain ⟨w6, hw6⟩ : ∃ w : R, w = -(2 * (d1 * d5)) - d3 ^ 2 + d1 ^ 3 * d3 := ⟨_, rfl⟩
  rw [← hw6] at h
  have k8 := congrArg (coeff 8) h
  simp only [map_add, map_sub] at k8
  rw [coeff_X_pow_C_mul 1 8 7 d1 (D ^ 8) rfl, coeff_X_pow_C_mul 2 8 6 (0) (D ^ 7) rfl, coeff_X_pow_C_mul 3 8 5 d3 (D ^ 6) rfl, coeff_X_pow_C_mul 4 8 4 (-(d1 * d3)) (D ^ 5) rfl, coeff_X_pow_C_mul 5 8 3 d5 (D ^ 4) rfl, coeff_X_pow_C_mul 6 8 2 w6 (D ^ 3) rfl, coeff_X_pow_C_mul 7 8 1 d7 (D ^ 2) rfl, coeff_X_pow_C_mul 8 8 0 d8 (D ^ 1) rfl, coeff_X_pow_mul_lt 9 8 s (by norm_num)] at k8
  rw [t9_8, t8_8, t8_7, t7_6, t6_5, t5_4, t4_3, t3_2, t2_1, t1_0] at k8
  subst hw6
  linear_combination k8

end Series

section Law

variable {S : Type*} [CommRing S]

local notation "𝔅" => PowerSeries (PowerSeries S)

theorem map_lowPartAt {a : 𝔅} (ha : HasSubst a) (f : 𝔅) (m : ℕ) :
    substEndo ha (lowPartAt f X m) = lowPartAt f a m := by
  induction m with
  | zero => simp [lowPartAt]
  | succ m ih => simp only [lowPartAt, map_add, map_mul, map_pow, substEndo_C, substEndo_X, ih]

/-- The decomposition of `decomp`, after the substitution `X ↦ a`. -/
theorem subst_decomp {a : 𝔅} (ha : HasSubst a) (f : 𝔅) (m : ℕ) :
    f.subst a = lowPartAt f a m + a ^ m * (shift^[m] f).subst a := by
  have h := congrArg (substEndo ha) (decomp f m)
  rw [map_add, map_mul, map_pow, substEndo_X, map_lowPartAt] at h
  exact h

/-- **The law of H61 is an involution**: `φ(u) = -u / D(u)` satisfies `φ(φ(u)) = u`. -/
theorem law_involution (D : 𝔅ˣ)
    (law : (D : 𝔅) * (D : 𝔅).subst (-X * ((D⁻¹ : 𝔅ˣ) : 𝔅)) = 1) :
    (-X * ((D⁻¹ : 𝔅ˣ) : 𝔅)).subst (-X * ((D⁻¹ : 𝔅ˣ) : 𝔅)) = X := by
  have ha : HasSubst (-X * ((D⁻¹ : 𝔅ˣ) : 𝔅)) := HasSubst.of_constantCoeff_zero' (by simp)
  have h1 : substEndo ha (D : 𝔅) * substEndo ha ((D⁻¹ : 𝔅ˣ) : 𝔅) = 1 := by
    rw [← map_mul, Units.mul_inv, map_one]
  have h2 : (D : 𝔅) * substEndo ha (D : 𝔅) = 1 := law
  have h3 : substEndo ha ((D⁻¹ : 𝔅ˣ) : 𝔅) = (D : 𝔅) := by
    linear_combination (D : 𝔅) * h1 - substEndo ha ((D⁻¹ : 𝔅ˣ) : 𝔅) * h2
  have h4 : substEndo ha (-X * ((D⁻¹ : 𝔅ˣ) : 𝔅)) = X := by
    rw [map_mul, map_neg, substEndo_X, h3]
    linear_combination (X : 𝔅) * Units.inv_mul D
  exact h4

/-- In a ring of power series, `X` is not a zero divisor. -/
theorem eq_zero_of_X_mul_eq_zero (f : 𝔅) (h : X * f = 0) : f = 0 := by
  refine PowerSeries.ext fun n => ?_
  have hn := congrArg (coeff (n + 1)) h
  rw [coeff_succ_X_mul, map_zero] at hn
  rw [map_zero]
  exact hn

/-- **Converse**: if `φ(u) = -u / D(u)` is its own inverse, then `D(u) * D(φ(u)) = 1`. -/
theorem involution_law (D : 𝔅ˣ)
    (hinv : (-X * ((D⁻¹ : 𝔅ˣ) : 𝔅)).subst (-X * ((D⁻¹ : 𝔅ˣ) : 𝔅)) = X) :
    (D : 𝔅) * (D : 𝔅).subst (-X * ((D⁻¹ : 𝔅ˣ) : 𝔅)) = 1 := by
  have ha : HasSubst (-X * ((D⁻¹ : 𝔅ˣ) : 𝔅)) := HasSubst.of_constantCoeff_zero' (by simp)
  have h1 : substEndo ha (D : 𝔅) * substEndo ha ((D⁻¹ : 𝔅ˣ) : 𝔅) = 1 := by
    rw [← map_mul, Units.mul_inv, map_one]
  have hDE : (D : 𝔅) * ((D⁻¹ : 𝔅ˣ) : 𝔅) = 1 := Units.mul_inv D
  have h4 : substEndo ha (-X * ((D⁻¹ : 𝔅ˣ) : 𝔅)) = X := hinv
  rw [map_mul, map_neg, substEndo_X] at h4
  have hE : ((D⁻¹ : 𝔅ˣ) : 𝔅) * substEndo ha ((D⁻¹ : 𝔅ˣ) : 𝔅) = 1 := by
    have hz : X * (((D⁻¹ : 𝔅ˣ) : 𝔅) * substEndo ha ((D⁻¹ : 𝔅ˣ) : 𝔅) - 1) = 0 := by
      linear_combination h4
    exact sub_eq_zero.mp (eq_zero_of_X_mul_eq_zero _ hz)
  show (D : 𝔅) * substEndo ha (D : 𝔅) = 1
  linear_combination (-((D : 𝔅) * substEndo ha (D : 𝔅))) * hE
    + (substEndo ha (D : 𝔅) * substEndo ha ((D⁻¹ : 𝔅ˣ) : 𝔅)) * hDE + h1

/-- The affine branch: `D = 1 - y u` satisfies the law, whatever `y` is. -/
theorem affine_branch (D : 𝔅ˣ) (y : PowerSeries S) (hD : (D : 𝔅) = 1 - C y * X) :
    (D : 𝔅) * (D : 𝔅).subst (-X * ((D⁻¹ : 𝔅ˣ) : 𝔅)) = 1 := by
  have ha : HasSubst (-X * ((D⁻¹ : 𝔅ˣ) : 𝔅)) := HasSubst.of_constantCoeff_zero' (by simp)
  have h : substEndo ha (D : 𝔅) = 1 - C y * (-X * ((D⁻¹ : 𝔅ˣ) : 𝔅)) := by
    rw [hD, map_sub, map_one, map_mul, substEndo_C, substEndo_X]
  have hDe : (D : 𝔅) * ((D⁻¹ : 𝔅ˣ) : 𝔅) = 1 := Units.mul_inv D
  show (D : 𝔅) * substEndo ha (D : 𝔅) = 1
  rw [h]
  linear_combination hD + C y * X * hDe

theorem cleared_of_law4 (D : 𝔅ˣ) (h0 : constantCoeff (D : 𝔅) = 1)
    (law : (D : 𝔅) * (D : 𝔅).subst (-X * ((D⁻¹ : 𝔅ˣ) : 𝔅)) = 1) :
    ∃ s : 𝔅, (D : 𝔅) ^ 5 - (D : 𝔅) ^ 4 - X ^ 1 * (C (coeff 1 (D : 𝔅)) * (D : 𝔅) ^ 4) + X ^ 2 * (C (coeff 2 (D : 𝔅)) * (D : 𝔅) ^ 3) - X ^ 3 * (C (coeff 3 (D : 𝔅)) * (D : 𝔅) ^ 2) + X ^ 4 * (C (coeff 4 (D : 𝔅)) * (D : 𝔅) ^ 1) = X ^ 5 * s := by
  have ha : HasSubst (-X * ((D⁻¹ : 𝔅ˣ) : 𝔅)) := HasSubst.of_constantCoeff_zero' (by simp)
  rw [subst_decomp ha (D : 𝔅) 5] at law
  simp only [lowPartAt] at law
  exact ⟨_, cleared4 (D : 𝔅) ((D⁻¹ : 𝔅ˣ) : 𝔅) X _ (C (coeff 0 (D : 𝔅))) (C (coeff 1 (D : 𝔅))) (C (coeff 2 (D : 𝔅))) (C (coeff 3 (D : 𝔅))) (C (coeff 4 (D : 𝔅)))
    (by rw [coeff_zero_eq_constantCoeff_apply, h0, map_one]) (Units.mul_inv D) law⟩

theorem cleared_of_law6 (D : 𝔅ˣ) (h0 : constantCoeff (D : 𝔅) = 1)
    (law : (D : 𝔅) * (D : 𝔅).subst (-X * ((D⁻¹ : 𝔅ˣ) : 𝔅)) = 1) :
    ∃ s : 𝔅, (D : 𝔅) ^ 7 - (D : 𝔅) ^ 6 - X ^ 1 * (C (coeff 1 (D : 𝔅)) * (D : 𝔅) ^ 6) + X ^ 2 * (C (coeff 2 (D : 𝔅)) * (D : 𝔅) ^ 5) - X ^ 3 * (C (coeff 3 (D : 𝔅)) * (D : 𝔅) ^ 4) + X ^ 4 * (C (coeff 4 (D : 𝔅)) * (D : 𝔅) ^ 3) - X ^ 5 * (C (coeff 5 (D : 𝔅)) * (D : 𝔅) ^ 2) + X ^ 6 * (C (coeff 6 (D : 𝔅)) * (D : 𝔅) ^ 1) = X ^ 7 * s := by
  have ha : HasSubst (-X * ((D⁻¹ : 𝔅ˣ) : 𝔅)) := HasSubst.of_constantCoeff_zero' (by simp)
  rw [subst_decomp ha (D : 𝔅) 7] at law
  simp only [lowPartAt] at law
  exact ⟨_, cleared6 (D : 𝔅) ((D⁻¹ : 𝔅ˣ) : 𝔅) X _ (C (coeff 0 (D : 𝔅))) (C (coeff 1 (D : 𝔅))) (C (coeff 2 (D : 𝔅))) (C (coeff 3 (D : 𝔅))) (C (coeff 4 (D : 𝔅))) (C (coeff 5 (D : 𝔅))) (C (coeff 6 (D : 𝔅)))
    (by rw [coeff_zero_eq_constantCoeff_apply, h0, map_one]) (Units.mul_inv D) law⟩

theorem cleared_of_law8 (D : 𝔅ˣ) (h0 : constantCoeff (D : 𝔅) = 1)
    (law : (D : 𝔅) * (D : 𝔅).subst (-X * ((D⁻¹ : 𝔅ˣ) : 𝔅)) = 1) :
    ∃ s : 𝔅, (D : 𝔅) ^ 9 - (D : 𝔅) ^ 8 - X ^ 1 * (C (coeff 1 (D : 𝔅)) * (D : 𝔅) ^ 8) + X ^ 2 * (C (coeff 2 (D : 𝔅)) * (D : 𝔅) ^ 7) - X ^ 3 * (C (coeff 3 (D : 𝔅)) * (D : 𝔅) ^ 6) + X ^ 4 * (C (coeff 4 (D : 𝔅)) * (D : 𝔅) ^ 5) - X ^ 5 * (C (coeff 5 (D : 𝔅)) * (D : 𝔅) ^ 4) + X ^ 6 * (C (coeff 6 (D : 𝔅)) * (D : 𝔅) ^ 3) - X ^ 7 * (C (coeff 7 (D : 𝔅)) * (D : 𝔅) ^ 2) + X ^ 8 * (C (coeff 8 (D : 𝔅)) * (D : 𝔅) ^ 1) = X ^ 9 * s := by
  have ha : HasSubst (-X * ((D⁻¹ : 𝔅ˣ) : 𝔅)) := HasSubst.of_constantCoeff_zero' (by simp)
  rw [subst_decomp ha (D : 𝔅) 9] at law
  simp only [lowPartAt] at law
  exact ⟨_, cleared8 (D : 𝔅) ((D⁻¹ : 𝔅ˣ) : 𝔅) X _ (C (coeff 0 (D : 𝔅))) (C (coeff 1 (D : 𝔅))) (C (coeff 2 (D : 𝔅))) (C (coeff 3 (D : 𝔅))) (C (coeff 4 (D : 𝔅))) (C (coeff 5 (D : 𝔅))) (C (coeff 6 (D : 𝔅))) (C (coeff 7 (D : 𝔅))) (C (coeff 8 (D : 𝔅)))
    (by rw [coeff_zero_eq_constantCoeff_apply, h0, map_one]) (Units.mul_inv D) law⟩

/-- **Degree 2 and 4**, no hypothesis on the ring. -/
theorem coeff_two_four (D : 𝔅ˣ) (h0 : constantCoeff (D : 𝔅) = 1)
    (law : (D : 𝔅) * (D : 𝔅).subst (-X * ((D⁻¹ : 𝔅ˣ) : 𝔅)) = 1) :
    2 * coeff 2 (D : 𝔅) = 0 ∧
      2 * coeff 4 (D : 𝔅) + 7 * coeff 2 (D : 𝔅) ^ 2 + 2 * coeff 1 (D : 𝔅) * coeff 3 (D : 𝔅)
        + 9 * coeff 1 (D : 𝔅) ^ 2 * coeff 2 (D : 𝔅) = 0 := by
  obtain ⟨s, hs⟩ := cleared_of_law4 D h0 law
  exact rel4 (D : 𝔅) s _ _ _ _ (by rw [coeff_zero_eq_constantCoeff_apply, h0]) rfl rfl rfl rfl hs

/-- **Degree 6.** -/
theorem coeff_six (D : 𝔅ˣ) (h0 : constantCoeff (D : 𝔅) = 1)
    (law : (D : 𝔅) * (D : 𝔅).subst (-X * ((D⁻¹ : 𝔅ˣ) : 𝔅)) = 1)
    (e2 : coeff 2 (D : 𝔅) = 0) (e4 : coeff 4 (D : 𝔅) = -(coeff 1 (D : 𝔅) * coeff 3 (D : 𝔅))) :
    2 * coeff 6 (D : 𝔅) + 2 * coeff 3 (D : 𝔅) ^ 2 + 4 * coeff 1 (D : 𝔅) * coeff 5 (D : 𝔅)
      - 2 * coeff 1 (D : 𝔅) ^ 3 * coeff 3 (D : 𝔅) = 0 := by
  obtain ⟨s, hs⟩ := cleared_of_law6 D h0 law
  exact rel6 (D : 𝔅) s _ _ _ _ _ _ (by rw [coeff_zero_eq_constantCoeff_apply, h0]) rfl rfl rfl rfl rfl rfl
    e2 e4 hs

/-- **Degree 8.** -/
theorem coeff_eight (D : 𝔅ˣ) (h0 : constantCoeff (D : 𝔅) = 1)
    (law : (D : 𝔅) * (D : 𝔅).subst (-X * ((D⁻¹ : 𝔅ˣ) : 𝔅)) = 1)
    (e2 : coeff 2 (D : 𝔅) = 0) (e4 : coeff 4 (D : 𝔅) = -(coeff 1 (D : 𝔅) * coeff 3 (D : 𝔅)))
    (e6 : coeff 6 (D : 𝔅) = -(2 * (coeff 1 (D : 𝔅) * coeff 5 (D : 𝔅))) - coeff 3 (D : 𝔅) ^ 2
      + coeff 1 (D : 𝔅) ^ 3 * coeff 3 (D : 𝔅)) :
    2 * coeff 8 (D : 𝔅) + 6 * coeff 3 (D : 𝔅) * coeff 5 (D : 𝔅) + 6 * coeff 1 (D : 𝔅) * coeff 7 (D : 𝔅)
      - 12 * coeff 1 (D : 𝔅) ^ 2 * coeff 3 (D : 𝔅) ^ 2 - 10 * coeff 1 (D : 𝔅) ^ 3 * coeff 5 (D : 𝔅)
      + 6 * coeff 1 (D : 𝔅) ^ 5 * coeff 3 (D : 𝔅) = 0 := by
  obtain ⟨s, hs⟩ := cleared_of_law8 D h0 law
  exact rel8 (D : 𝔅) s _ _ _ _ _ _ _ _ (by rw [coeff_zero_eq_constantCoeff_apply, h0])
    rfl rfl rfl rfl rfl rfl rfl rfl e2 e4 e6 hs

/-- **The relations of H61, degrees 2 to 8**, when `2` is not a zero divisor in `S⟦x⟧`. -/
theorem coeff_tower (h2 : ∀ r : PowerSeries S, 2 * r = 0 → r = 0) (D : 𝔅ˣ)
    (h0 : constantCoeff (D : 𝔅) = 1)
    (law : (D : 𝔅) * (D : 𝔅).subst (-X * ((D⁻¹ : 𝔅ˣ) : 𝔅)) = 1) :
    coeff 2 (D : 𝔅) = 0 ∧
    coeff 4 (D : 𝔅) = -(coeff 1 (D : 𝔅) * coeff 3 (D : 𝔅)) ∧
    coeff 6 (D : 𝔅) = -(2 * (coeff 1 (D : 𝔅) * coeff 5 (D : 𝔅))) - coeff 3 (D : 𝔅) ^ 2
      + coeff 1 (D : 𝔅) ^ 3 * coeff 3 (D : 𝔅) ∧
    coeff 8 (D : 𝔅) = -(3 * (coeff 3 (D : 𝔅) * coeff 5 (D : 𝔅))) - 3 * (coeff 1 (D : 𝔅) * coeff 7 (D : 𝔅))
      + 6 * (coeff 1 (D : 𝔅) ^ 2 * coeff 3 (D : 𝔅) ^ 2) + 5 * (coeff 1 (D : 𝔅) ^ 3 * coeff 5 (D : 𝔅))
      - 3 * (coeff 1 (D : 𝔅) ^ 5 * coeff 3 (D : 𝔅)) := by
  have r4 := coeff_two_four D h0 law
  have e2 : coeff 2 (D : 𝔅) = 0 := h2 _ r4.1
  have e4 : coeff 4 (D : 𝔅) = -(coeff 1 (D : 𝔅) * coeff 3 (D : 𝔅)) := by
    have h := r4.2
    rw [e2] at h
    have h' : 2 * (coeff 4 (D : 𝔅) + coeff 1 (D : 𝔅) * coeff 3 (D : 𝔅)) = 0 := by linear_combination h
    linear_combination h2 _ h'
  have e6 : coeff 6 (D : 𝔅) = -(2 * (coeff 1 (D : 𝔅) * coeff 5 (D : 𝔅))) - coeff 3 (D : 𝔅) ^ 2
      + coeff 1 (D : 𝔅) ^ 3 * coeff 3 (D : 𝔅) := by
    have h := coeff_six D h0 law e2 e4
    have h' : 2 * (coeff 6 (D : 𝔅) + 2 * (coeff 1 (D : 𝔅) * coeff 5 (D : 𝔅)) + coeff 3 (D : 𝔅) ^ 2
        - coeff 1 (D : 𝔅) ^ 3 * coeff 3 (D : 𝔅)) = 0 := by linear_combination h
    linear_combination h2 _ h'
  refine ⟨e2, e4, e6, ?_⟩
  have h := coeff_eight D h0 law e2 e4 e6
  have h' : 2 * (coeff 8 (D : 𝔅) + 3 * (coeff 3 (D : 𝔅) * coeff 5 (D : 𝔅))
      + 3 * (coeff 1 (D : 𝔅) * coeff 7 (D : 𝔅)) - 6 * (coeff 1 (D : 𝔅) ^ 2 * coeff 3 (D : 𝔅) ^ 2)
      - 5 * (coeff 1 (D : 𝔅) ^ 3 * coeff 5 (D : 𝔅)) + 3 * (coeff 1 (D : 𝔅) ^ 5 * coeff 3 (D : 𝔅))) = 0 := by
    linear_combination h
  linear_combination h2 _ h'

end Law

/-- In `ℤ⟦x⟧`, `2 r = 0` forces `r = 0`. -/
theorem two_mul_eq_zero_int (r : PowerSeries ℤ) (h : 2 * r = 0) : r = 0 := by
  ext n
  have hn := congrArg (coeff n) h
  rw [two_mul, map_add, map_zero] at hn
  rw [map_zero]
  omega

/-- **The series of H61 over `ℤ`**: its unique zero satisfies the four relations. -/
theorem rogersRamanujan_coeff_tower :
    ∃ D : (PowerSeries (PowerSeries ℤ))ˣ,
      constantCoeff (D : PowerSeries (PowerSeries ℤ)) = 1 ∧ Gsum qpochInv D X = 0 ∧
      coeff 2 (D : PowerSeries (PowerSeries ℤ)) = 0 ∧
      coeff 4 (D : PowerSeries (PowerSeries ℤ)) =
        -(coeff 1 (D : PowerSeries (PowerSeries ℤ)) * coeff 3 (D : PowerSeries (PowerSeries ℤ))) := by
  obtain ⟨D, h0, hG, -, law⟩ := H61_rogersRamanujan (S := ℤ)
  have t := coeff_tower two_mul_eq_zero_int D h0 law
  exact ⟨D, h0, hG, t.1, t.2.1⟩

end DualScale.Elenchus.Autoresearch.H61Coefficients

section AxiomCheck
open DualScale.Elenchus.Autoresearch.H61Coefficients
#print axioms cleared8
#print axioms decomp
#print axioms rel4
#print axioms rel6
#print axioms rel8
#print axioms subst_decomp
#print axioms law_involution
#print axioms involution_law
#print axioms affine_branch
#print axioms coeff_two_four
#print axioms coeff_six
#print axioms coeff_eight
#print axioms coeff_tower
#print axioms rogersRamanujan_coeff_tower
end AxiomCheck
