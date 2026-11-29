import Mathlib
import DualScale.Elenchus.Candidates.RamanujanOno67
import DualScale.Asymptotics.BPSEntropy

/-!
# Ramanujan's regularized sums and the constants of string theory

This module proves the *arithmetic cores* behind several physical constants,
starting from the zeta values proved in `RamanujanOno67` (Ramanujan's
"1 + 2 + 3 + ... = -1/12" and "1^3 + 2^3 + ... = 1/120").

What is proved (Lean, Mathlib only, no hypotheses, no axioms):
* the zero-point constant (1/2) zeta(-1) = -1/24 (the 1/24 of eta and of c/24);
* zeta(-1, 1/2) = 1/24 (half-integer modes, Neveu-Schwarz fermions);
* the bosonic normal-ordering equation has the unique solution D = 26;
* the Neveu-Schwarz equation has the unique solution D = 10;
* the Casimir coefficient -(pi^2/6) zeta(-3) = -pi^2/720;
* the Cardy formula at c = 1 is the Hardy-Ramanujan exponent pi sqrt(2n/3),
  and at c = 24 it is 4 pi sqrt n.

What is NOT proved here (physics, stated in the docstrings as context only):
* that zeta regularization gives the physical vacuum energy;
* that Lorentz invariance of the light-cone string forces the intercept
  a = 1 (bosonic) or a = 1/2 (Neveu-Schwarz);
* any statement about black holes. The Cardy formula is used as a definition.
-/

open Real

namespace DualScale.Physics.RamanujanBridge

open DualScale.Elenchus.Candidates

/-- zeta(-1) = -1/12, restated from `RamanujanOno67`. -/
theorem zeta_neg_one : riemannZeta (-1 : ℂ) = -(1 / 12 : ℂ) :=
  ramanujan67_zeta_natural_sum_proof

/-- zeta(-3) = 1/120, restated from `RamanujanOno67`. -/
theorem zeta_neg_three : riemannZeta (-3 : ℂ) = (1 / 120 : ℂ) :=
  ramanujan67_zeta_cube_sum_proof

/-- Zero-point constant of one periodic boson: (1/2) "sum n" = (1/2) zeta(-1) = -1/24.
    The same 1/24 appears in eta(tau) = q^(1/24) prod (1 - q^n) and in L_0 - c/24. -/
theorem zero_point_boson : riemannZeta (-1 : ℂ) / 2 = -(1 / 24 : ℂ) := by
  rw [zeta_neg_one]; norm_num

/-- Hurwitz value for half-integer modes: zeta(-1, 1/2) = "1/2 + 3/2 + 5/2 + ..." = 1/24. -/
theorem hurwitz_half_neg_one :
    HurwitzZeta.hurwitzZeta ((1 / 2 : ℝ) : UnitAddCircle) (-1 : ℂ) = (1 / 24 : ℂ) := by
  have h := HurwitzZeta.hurwitzZeta_neg_nat (k := 1) one_ne_zero
    (x := (1 / 2 : ℝ)) ⟨by norm_num, by norm_num⟩
  have hB : ((Polynomial.bernoulli (1 + 1)).map (algebraMap ℚ ℂ)).eval (((1 / 2 : ℝ)) : ℂ)
      = -(1 / 12 : ℂ) := by
    rw [Polynomial.bernoulli_def]
    simp [Finset.sum_range_succ, bernoulli_one]
    norm_num
  rw [hB] at h
  rw [show (-1 : ℂ) = -((1 : ℕ) : ℂ) by norm_num, h]
  norm_num

/-- Bosonic string. With D - 2 transverse bosons the normal-ordering constant is
    a = -(D - 2)/2 * zeta(-1). The equation a = 1 holds iff D = 26.
    (That consistency requires a = 1 is physics and is not proved here.) -/
theorem bosonic_critical_dimension (D : ℂ) :
    -((D - 2) / 2 * riemannZeta (-1 : ℂ)) = 1 ↔ D = 26 := by
  rw [zeta_neg_one]
  constructor
  · intro h; linear_combination 24 * h
  · rintro rfl; norm_num

/-- Neveu-Schwarz superstring. Each transverse direction contributes
    (1/2) zeta(-1) from the boson and -(1/2) zeta(-1, 1/2) from the fermion, so
    a = (D - 2)/2 * (zeta(-1, 1/2) - zeta(-1)) = (D - 2)/16.
    The equation a = 1/2 holds iff D = 10.
    (That consistency requires a = 1/2 is physics and is not proved here.) -/
theorem superstring_critical_dimension (D : ℂ) :
    (D - 2) / 2 * (HurwitzZeta.hurwitzZeta ((1 / 2 : ℝ) : UnitAddCircle) (-1 : ℂ)
        - riemannZeta (-1 : ℂ)) = 1 / 2 ↔ D = 10 := by
  rw [zeta_neg_one, hurwitz_half_neg_one]
  constructor
  · intro h; linear_combination 16 * h
  · rintro rfl; norm_num

/-- Casimir coefficient. Zeta regularization of the parallel-plate vacuum energy
    gives E/A = -(hbar c pi^2 / (6 a^3)) zeta(-3); the number is -pi^2/720. -/
theorem casimir_coefficient :
    -((π : ℂ) ^ 2 / 6) * riemannZeta (-3 : ℂ) = -((π : ℂ) ^ 2 / 720) := by
  rw [zeta_neg_three]; ring

open DualScale.Asymptotics in
/-- The Cardy formula at c = 1 is the Hardy-Ramanujan exponent:
    2 pi sqrt(n/6) = pi sqrt(2n/3), the exponent in p(n) ~ exp(pi sqrt(2n/3)) / (4 n sqrt 3). -/
theorem cardy_c1_eq_hardy_ramanujan (n : ℝ) :
    macroscopicEntropy 1 n = π * Real.sqrt (2 * n / 3) := by
  unfold macroscopicEntropy
  have h : (2 * n / 3 : ℝ) = 2 ^ 2 * (1 * n / 6) := by ring
  rw [h, Real.sqrt_mul (by norm_num), Real.sqrt_sq (by norm_num)]
  ring

open DualScale.Asymptotics in
/-- The Cardy formula at c = 24 (24 transverse bosons, generating function 1/Delta):
    2 pi sqrt(24 n / 6) = 4 pi sqrt n. -/
theorem cardy_c24 (n : ℝ) : macroscopicEntropy 24 n = 4 * π * Real.sqrt n := by
  unfold macroscopicEntropy
  have h : (24 * n / 6 : ℝ) = 2 ^ 2 * n := by ring
  rw [h, Real.sqrt_mul (by norm_num), Real.sqrt_sq (by norm_num)]
  ring

end DualScale.Physics.RamanujanBridge
