/-
  Niemeier/Frustrated.lean

  Joins the formal `tau` of `../lean` to the Leech files of
  SocrateAI-Scientific-FrustratedOptimality (milestones M1b, M2e, M5 of that repository):

  * `FrustratedOptimality.Leech.tau`, defined there as a complex q-expansion coefficient of
    the discriminant, is the integer coefficient of `X ∏ (1 - Xⁿ)^24`;
  * its explicit Hecke bound `‖τ(n)‖ ≤ (6/5) n⁶` (M2e) therefore bounds the integer `tau`;
  * the Dirichlet coefficients of the 23 Niemeier lattices with roots are
    `leechCoeff + (number of roots) · τ`, and their Dirichlet series is
    `(65520/691) ζ(s) ζ(s-11) + (24 h - 65520/691) L(Δ, s)`;
  * every even norm `2m ≥ 4` is represented by the Leech lattice, and every even norm
    `2m ≥ 2` by each of the 23 lattices with roots.

  The files of FrustratedOptimality are imported, not copied, and none of their statements is
  changed. The lattices are TauCeti's (see `Bridge.lean`).

  Written by an AI (Claude Code). No human review. Classical mathematics; no novelty claim.
-/
import Niemeier.Rootful
import LeechM5.Bridge
import FrustratedOptimality.LeechHecke
import FrustratedOptimality.LeechZeta

open PowerSeries LSeries
open scoped ArithmeticFunction.sigma

namespace DualScale.Niemeier

open DualScale.Elenchus.Autoresearch.TauCongruences
open DualScale.Elenchus.Autoresearch.Tau691
open TauCeti TauCeti.IntegralLattice

/-! ## The two definitions of `τ` agree -/

/-- The `τ` of FrustratedOptimality (a complex q-expansion coefficient of the discriminant)
is the integer coefficient of the formal product `X ∏ (1 - Xⁿ)^24`. -/
theorem frustrated_tau (n : ℕ) : FrustratedOptimality.Leech.tau n = (tau n : ℂ) := by
  rw [FrustratedOptimality.Leech.tau, CuspForm.coe_discriminant]
  exact qExpansion_discriminant_coeff n

/-- **Explicit Hecke bound for the integer `tau`**: `|τ(n)| ≤ (6/5) n⁶` for `n ≥ 1`
(M2e of FrustratedOptimality, transported). -/
theorem abs_tau_le {n : ℕ} (hn : 1 ≤ n) : |(tau n : ℝ)| ≤ 6 / 5 * (n : ℝ) ^ 6 := by
  have h := FrustratedOptimality.Leech.norm_tau_le hn
  rw [frustrated_tau, Complex.norm_intCast] at h
  exact h

/-- The Leech coefficient `a(m)` of FrustratedOptimality (a σ-formula) is the coefficient of
the integer theta series of `Bridge.lean` (M5 of FrustratedOptimality, restated). -/
theorem leechCoeff_eq_coeff {m : ℕ} (hm : 1 ≤ m) :
    FrustratedOptimality.Leech.leechCoeff m = ((coeff m (thetaZ leechLattice) : ℤ) : ℂ) := by
  rw [FrustratedOptimality.Leech.leechCoeff_eq_representationNumber hm, coeff_thetaZ]
  push_cast
  rfl

/-! ## Every even norm is represented -/

section Positivity

variable {V : Type*} [AddCommGroup V] [Module ℚ V] {M : IntegralLattice V}

/-- The main term wins: if a positive definite even unimodular lattice of rank 24 has at
most 2623 roots, it has vectors of every even norm `2m ≥ 4`. The constant is what
`|τ(m)| ≤ (6/5) m⁶` gives; no classification is used. -/
theorem int_representationNumber_pos (hM : M.IsPosDef) (hE : M.IsEven) (hU : M.IsUnimodular)
    (hr : Module.finrank ℤ M = 24) (h2 : M.representationNumber 2 ≤ 2623) {m : ℕ}
    (hm : 2 ≤ m) : 0 < M.representationNumber (2 * m) := by
  have hm0 : m ≠ 0 := by omega
  have h := int_representationNumber hM hE hU hr hm0
  have ht := abs_le.mp (abs_tau_le (n := m) (by omega))
  have hσ : (m : ℝ) ^ 11 ≤ ((σ 11 m : ℕ) : ℝ) := by
    have h1 : m ^ 11 ≤ σ 11 m := by
      rw [ArithmeticFunction.sigma_apply]
      exact Finset.single_le_sum (f := fun d => d ^ 11) (fun _ _ => Nat.zero_le _)
        (Nat.mem_divisors_self m hm0)
    exact_mod_cast h1
  have hR : (691 : ℝ) * (M.representationNumber (2 * m) : ℝ) =
      65520 * ((σ 11 m : ℕ) : ℝ) +
        (691 * (M.representationNumber 2 : ℝ) - 65520) * (tau m : ℝ) := by
    exact_mod_cast h
  have hm2 : (2 : ℝ) ≤ m := by exact_mod_cast hm
  have hr2 : (M.representationNumber 2 : ℝ) ≤ 2623 := by exact_mod_cast h2
  have hr0 : (0 : ℝ) ≤ (M.representationNumber 2 : ℝ) := Nat.cast_nonneg _
  have hm6 : (0 : ℝ) < (m : ℝ) ^ 6 := by positivity
  have hm5 : (32 : ℝ) ≤ (m : ℝ) ^ 5 := by
    calc (32 : ℝ) = 2 ^ 5 := by norm_num
      _ ≤ (m : ℝ) ^ 5 := pow_le_pow_left₀ (by norm_num) hm2 5
  have hm11 : 32 * (m : ℝ) ^ 6 ≤ (m : ℝ) ^ 11 := by
    have : (m : ℝ) ^ 11 = (m : ℝ) ^ 5 * (m : ℝ) ^ 6 := by ring
    rw [this]
    exact mul_le_mul_of_nonneg_right hm5 hm6.le
  have hc : |691 * (M.representationNumber 2 : ℝ) - 65520| ≤ 1746973 := by
    rw [abs_le]
    constructor <;> linarith
  have hprod : |(691 * (M.representationNumber 2 : ℝ) - 65520) * (tau m : ℝ)| ≤
      1746973 * (6 / 5 * (m : ℝ) ^ 6) := by
    rw [abs_mul]
    exact mul_le_mul hc (abs_le.mpr ht) (abs_nonneg _) (by norm_num)
  have hlow := (abs_le.mp hprod).1
  have hpos : (0 : ℝ) < 691 * (M.representationNumber (2 * m) : ℝ) := by
    rw [hR]
    nlinarith
  have : (0 : ℝ) < (M.representationNumber (2 * m) : ℝ) := by linarith
  exact_mod_cast this

end Positivity

/-- The Leech lattice has vectors of every even norm `2m ≥ 4` (and none of norm 2). -/
theorem leech_pos {m : ℕ} (hm : 2 ≤ m) : 0 < leechLattice.representationNumber (2 * m) := by
  refine int_representationNumber_pos isPosDef_leechLattice isEven_leechLattice
    isUnimodular_leechLattice finrank_leechLattice ?_ hm
  rw [leech_two]
  norm_num

/-! ## The 23 Niemeier lattices with roots, in the vocabulary of FrustratedOptimality -/

/-- Dirichlet coefficients: `r_N(2m) = a(m) + (number of roots of N) · τ(m)` for `m ≥ 1`,
with `a = leechCoeff` and `τ` those of FrustratedOptimality. -/
theorem niemeier_coeff (r : RootfulNiemeierType) {m : ℕ} (hm : 1 ≤ m) :
    (r.lattice.representationNumber (2 * m) : ℂ) =
      FrustratedOptimality.Leech.leechCoeff m +
        (r.rootCount : ℂ) * FrustratedOptimality.Leech.tau m := by
  rw [FrustratedOptimality.Leech.leechCoeff_eq_representationNumber hm, frustrated_tau]
  have hc := congrArg (Int.cast : ℤ → ℂ) (niemeier_representationNumber r m)
  push_cast at hc
  exact hc

/-- **Dirichlet series of a Niemeier lattice with roots.** For `Re s > 12`,
`Σ r_N(2n) n^{-s} = (65520/691) ζ(s) ζ(s-11) + (24 h - 65520/691) Σ τ(n) n^{-s}`,
with `h` the Coxeter number. The Leech case (`h = 0`) is
`leech_LSeries_eq_zeta_sub_tau` of FrustratedOptimality. -/
theorem niemeier_LSeries (r : RootfulNiemeierType) {s : ℂ} (hs : 12 < s.re) :
    LSeries (fun n : ℕ => (r.lattice.representationNumber (2 * n) : ℂ)) s =
      65520 / 691 * (riemannZeta s * riemannZeta (s - 11)) +
        (24 * (r.coxeterNumber : ℂ) - 65520 / 691) *
          LSeries FrustratedOptimality.Leech.tau s := by
  have hτ := FrustratedOptimality.Leech.tau_LSeriesSummable (s := s) (by linarith)
  have ha := FrustratedOptimality.Leech.leechCoeff_LSeriesSummable hs
  have hcongr : LSeries (fun n : ℕ => (r.lattice.representationNumber (2 * n) : ℂ)) s =
      LSeries (FrustratedOptimality.Leech.leechCoeff +
        (r.rootCount : ℂ) • FrustratedOptimality.Leech.tau) s :=
    LSeries_congr (fun {n} hn => by
      simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul]
      exact niemeier_coeff r (Nat.one_le_iff_ne_zero.mpr hn)) s
  rw [hcongr, LSeries_add ha (hτ.smul _), LSeries_smul,
    FrustratedOptimality.Leech.leech_LSeries_eq_zeta_sub_tau hs, rootCount_eq]
  push_cast
  ring

/-- Each of the 23 Niemeier lattices with roots has vectors of every even norm `2m ≥ 2`. -/
theorem niemeier_pos (r : RootfulNiemeierType) {m : ℕ} (hm : 1 ≤ m) :
    0 < r.lattice.representationNumber (2 * m) := by
  have h46 : r.coxeterNumber ≤ 46 := by cases r <;> decide
  have h0 : 0 < r.coxeterNumber := by cases r <;> decide
  have h2 : r.lattice.representationNumber 2 = 24 * r.coxeterNumber := by
    rw [r.representationNumber_lattice_two, rootCount_eq]
  rcases Nat.eq_or_lt_of_le hm with rfl | hm2
  · simp only [Nat.cast_one, mul_one]
    rw [h2]
    omega
  · exact int_representationNumber_pos r.isPosDef_lattice r.isEven_lattice
      r.isUnimodular_lattice r.finrank_lattice (by rw [h2]; omega) hm2

end DualScale.Niemeier

#print axioms DualScale.Niemeier.niemeier_coeff
#print axioms DualScale.Niemeier.niemeier_LSeries
#print axioms DualScale.Niemeier.niemeier_pos
#print axioms DualScale.Niemeier.frustrated_tau
#print axioms DualScale.Niemeier.abs_tau_le
#print axioms DualScale.Niemeier.leechCoeff_eq_coeff
#print axioms DualScale.Niemeier.int_representationNumber_pos
#print axioms DualScale.Niemeier.leech_pos
