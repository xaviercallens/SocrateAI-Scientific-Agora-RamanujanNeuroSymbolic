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
  at c = 24 it is 4 pi sqrt n, at c = 2/5 it is 2 pi sqrt(n/15), and at
  c = 6 Q1 Q5 it is 2 pi sqrt(Q1 Q5 n) (Strominger-Vafa);
* Schwarzschild: S = 4 pi G M^2 from the area law, and dS/dM = 8 pi G M;
* Gamma(4) zeta(4) = pi^4/15 and 1^2 + ... + 24^2 = 70^2.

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

/-! ## Black holes: entropy, first law, and counting -/

open DualScale.Asymptotics in
/-- Lee-Yang minimal model (characters = Rogers-Ramanujan sums), c_eff = 2/5:
    the Cardy formula gives 2 pi sqrt(n/15). -/
theorem cardy_lee_yang (n : ℝ) : macroscopicEntropy (2 / 5) n = 2 * π * Real.sqrt (n / 15) := by
  unfold macroscopicEntropy; congr 2; ring

open DualScale.Asymptotics in
/-- Strominger-Vafa: for central charge c = 6 Q1 Q5 the Cardy formula gives
    2 pi sqrt(Q1 Q5 n), the Bekenstein-Hawking entropy of the D1-D5-P black hole.
    This is the algebra only; that the microstates form such a CFT is physics. -/
theorem cardy_strominger_vafa (Q1 Q5 n : ℝ) :
    macroscopicEntropy (6 * (Q1 * Q5)) n = 2 * π * Real.sqrt (Q1 * Q5 * n) := by
  unfold macroscopicEntropy; congr 2; ring

open DualScale.Asymptotics in
/-- Schwarzschild black hole (units c = hbar = k_B = 1): if the horizon area is
    A = 16 pi G^2 M^2 then S = A / (4G) = 4 pi G M^2. The hypothesis is used. -/
theorem schwarzschild_entropy (bh : BlackHoleMacroData) (M : ℝ)
    (hA : bh.horizonArea = 16 * π * bh.newtonG ^ 2 * M ^ 2) :
    bekensteinHawkingEntropy bh = 4 * π * bh.newtonG * M ^ 2 := by
  unfold bekensteinHawkingEntropy
  have := bh.hG_pos.ne'
  rw [hA]; field_simp; ring

/-- First law for Schwarzschild: dS/dM = 8 pi G M, so the Hawking temperature is
    T = (dS/dM)^(-1) = 1 / (8 pi G M). -/
theorem schwarzschild_first_law (G M : ℝ) :
    HasDerivAt (fun m : ℝ => 4 * π * G * m ^ 2) (8 * π * G * M) M := by
  have h := (hasDerivAt_pow 2 M).const_mul (4 * π * G)
  have e : 4 * π * G * (((2 : ℕ) : ℝ) * M ^ (2 - 1)) = 8 * π * G * M := by
    push_cast; ring
  rw [e] at h; exact h

/-- Stefan-Boltzmann / Planck constant: Gamma(4) zeta(4) = pi^4/15, the value of
    int_0^infty x^3/(e^x - 1) dx. (The integral identity itself is not proved here.)
    Hawking radiation is thermal, so this number sets a black hole's luminosity. -/
theorem stefan_boltzmann_constant :
    Complex.Gamma 4 * riemannZeta 4 = (π : ℂ) ^ 4 / 15 := by
  have hG : Complex.Gamma (4 : ℂ) = 6 := by
    rw [show (4 : ℂ) = ((3 : ℕ) : ℂ) + 1 by norm_num, Complex.Gamma_nat_eq_factorial]
    norm_num [Nat.factorial]
  rw [hG, riemannZeta_four]; ring

/-- The cannonball identity: 1^2 + 2^2 + ... + 24^2 = 70^2. It is the only
    nontrivial square pyramidal number that is a square (Watson 1918, not proved
    here), and it underlies the Lorentzian construction of the Leech lattice in
    26 dimensions. -/
theorem cannonball_24 : ∑ k ∈ Finset.range 25, k ^ 2 = 70 ^ 2 := by decide

end DualScale.Physics.RamanujanBridge
