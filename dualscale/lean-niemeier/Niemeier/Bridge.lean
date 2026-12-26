/-
  Niemeier/Bridge.lean

  Joins the formal `tau` of `../lean` (coefficients of `X ∏ (1 - Xⁿ)^24`, an integer power
  series) to the lattices of TauCeti.

  The modularity of the theta series of an even unimodular lattice, the rank-24 formula
  `r_L(2m) = (65520/691) σ₁₁(m) + (r_L(2) - 65520/691) τ(m)` and the Leech lattice are the
  work of TauCeti
  (https://github.com/TauCetiProject/TauCeti, commit d91980bd, Apache-2.0, a third-party
  library implemented by AI contributors). It is used as a dependency; none of its source is
  copied here. The
  pin and the build route are those of `lean-m5` in SocrateAI-Scientific-FrustratedOptimality.

  What this file adds: the statement over `ℤ` with the combinatorial `tau`, and the
  consequences obtained from the congruences proved in `../lean`.

  Written by an AI (Claude Code). No human review. Classical mathematics; no novelty claim.
-/
import DualScale.Elenchus.Autoresearch.TauDerivative
import TauCeti.NumberTheory.ModularForms.ThetaSeries.Leech

open PowerSeries
open scoped ArithmeticFunction.sigma

namespace DualScale.Niemeier

open DualScale.Elenchus.Autoresearch.TauCongruences
open DualScale.Elenchus.Autoresearch.Tau691
open DualScale.Elenchus.Autoresearch.TauDerivative (tau_mod5_full tau_mod7_full)

/-! ## Lattices in a real inner product space -/

section Real

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E] [FiniteDimensional ℝ E]
  {L : Submodule ℤ E} [DiscreteTopology L] [IsZLattice ℝ L]

/-- **Vector counts of an even unimodular lattice of rank 24, over `ℤ`.** For `m ≥ 1`,
`691 r_L(2m) = 65520 σ₁₁(m) + (691 r_L(2) - 65520) τ(m)`, where `τ` is the coefficient
function of the formal product `X ∏ (1 - Xⁿ)^24`. -/
theorem representationNumber_two_mul (hL : ZLattice.IsEven L) (hU : ZLattice.IsUnimodular L)
    (hr : Module.finrank ℝ E = 24) {m : ℕ} (hm : m ≠ 0) :
    (691 : ℤ) * (ZLattice.representationNumber L (2 * m : ℝ) : ℤ) =
      65520 * ((σ 11 m : ℕ) : ℤ) +
        (691 * (ZLattice.representationNumber L 2 : ℤ) - 65520) * tau m := by
  have h := hL.representationNumber_two_mul_of_finrank_eq_twenty_four hU hr hm
  rw [qExpansion_discriminant_coeff] at h
  have hc : ((691 * (ZLattice.representationNumber L (2 * m : ℝ) : ℤ) : ℤ) : ℂ) =
      ((65520 * ((σ 11 m : ℕ) : ℤ) +
        (691 * (ZLattice.representationNumber L 2 : ℤ) - 65520) * tau m : ℤ) : ℂ) := by
    push_cast
    rw [h]
    ring
  exact_mod_cast hc

/-- `r_L(2m) ≡ r_L(2) τ(m) (mod 65520)`: the 691-congruence of Ramanujan, read on a lattice. -/
theorem representationNumber_sub_dvd (hL : ZLattice.IsEven L) (hU : ZLattice.IsUnimodular L)
    (hr : Module.finrank ℝ E = 24) {m : ℕ} (hm : m ≠ 0) :
    (65520 : ℤ) ∣ (ZLattice.representationNumber L (2 * m : ℝ) : ℤ) -
      (ZLattice.representationNumber L 2 : ℤ) * tau m := by
  have h1 := representationNumber_two_mul hL hU hr hm
  obtain ⟨k, hk⟩ := ramanujan_tau_691 m
  refine ⟨-k, ?_⟩
  apply mul_left_cancel₀ (by norm_num : (691 : ℤ) ≠ 0)
  linear_combination h1 - 65520 * hk

end Real

/-! ## Rational integral lattices -/

section Rational

open TauCeti TauCeti.IntegralLattice

variable {V : Type*} [AddCommGroup V] [Module ℚ V] (M : IntegralLattice V)

/-- The theta series `∑ r_M(2m) Xᵐ` of a rational integral lattice, as an integer power
series. -/
noncomputable def thetaZ : ℤ⟦X⟧ :=
  PowerSeries.mk fun m : ℕ => (M.representationNumber (2 * m) : ℤ)

lemma coeff_thetaZ (m : ℕ) : coeff m (thetaZ M) = (M.representationNumber (2 * m) : ℤ) :=
  coeff_mk _ _

variable {M}

/-- The integer formula for a positive definite even unimodular rational lattice of rank 24. -/
theorem int_representationNumber (hM : M.IsPosDef) (hE : M.IsEven) (hU : M.IsUnimodular)
    (hr : Module.finrank ℤ M = 24) {m : ℕ} (hm : m ≠ 0) :
    (691 : ℤ) * (M.representationNumber (2 * m) : ℤ) =
      65520 * ((σ 11 m : ℕ) : ℤ) + (691 * (M.representationNumber 2 : ℤ) - 65520) * tau m := by
  have hr' : Module.finrank ℝ (M.RealModelSpace hM) = 24 := by
    rw [RealModelSpace.finrank_eq, hr]
  have h := representationNumber_two_mul ((M.isEven_realModel_iff hM).mpr hE)
    ((M.isUnimodular_realModel_iff hM).mpr hU) hr' hm
  have h2 := M.representationNumber_realModel hM 2
  have hq := M.representationNumber_realModel hM (2 * m)
  rw [Rat.cast_ofNat] at h2
  rw [Rat.cast_mul, Rat.cast_ofNat, Rat.cast_natCast] at hq
  rw [hq, h2] at h
  exact h

/-- `r_M(2m) ≡ r_M(2) τ(m) (mod 65520)`. -/
theorem int_sub_dvd (hM : M.IsPosDef) (hE : M.IsEven) (hU : M.IsUnimodular)
    (hr : Module.finrank ℤ M = 24) {m : ℕ} (hm : m ≠ 0) :
    (65520 : ℤ) ∣ (M.representationNumber (2 * m) : ℤ) - (M.representationNumber 2 : ℤ) * tau m := by
  have h1 := int_representationNumber hM hE hU hr hm
  obtain ⟨k, hk⟩ := ramanujan_tau_691 m
  refine ⟨-k, ?_⟩
  apply mul_left_cancel₀ (by norm_num : (691 : ℤ) ≠ 0)
  linear_combination h1 - 65520 * hk

/-- `r_M(2m) ≡ r_M(2) · m σ₁(m) (mod 5)`. -/
theorem int_mod_five (hM : M.IsPosDef) (hE : M.IsEven) (hU : M.IsUnimodular)
    (hr : Module.finrank ℤ M = 24) {m : ℕ} (hm : m ≠ 0) :
    (5 : ℤ) ∣ (M.representationNumber (2 * m) : ℤ) -
      (M.representationNumber 2 : ℤ) * (m * ((σ 1 m : ℕ) : ℤ)) := by
  obtain ⟨j, hj⟩ := int_sub_dvd hM hE hU hr hm
  obtain ⟨i, hi⟩ := tau_mod5_full m
  exact ⟨13104 * j + (M.representationNumber 2 : ℤ) * i, by linear_combination hj +
    (M.representationNumber 2 : ℤ) * hi⟩

/-- `r_M(2m) ≡ r_M(2) · m σ₃(m) (mod 7)`. -/
theorem int_mod_seven (hM : M.IsPosDef) (hE : M.IsEven) (hU : M.IsUnimodular)
    (hr : Module.finrank ℤ M = 24) {m : ℕ} (hm : m ≠ 0) :
    (7 : ℤ) ∣ (M.representationNumber (2 * m) : ℤ) -
      (M.representationNumber 2 : ℤ) * (m * ((σ 3 m : ℕ) : ℤ)) := by
  obtain ⟨j, hj⟩ := int_sub_dvd hM hE hU hr hm
  obtain ⟨i, hi⟩ := tau_mod7_full m
  exact ⟨9360 * j + (M.representationNumber 2 : ℤ) * i, by linear_combination hj +
    (M.representationNumber 2 : ℤ) * hi⟩

lemma representationNumber_zero' (hM : M.IsPosDef) : M.representationNumber 0 = 1 := by
  have h := M.representationNumber_realModel hM 0
  rw [Rat.cast_zero, ZLattice.representationNumber_zero] at h
  exact h.symm

/-- **The theta series has the Niemeier shape of `Tau691.lean`.** If `M` is positive definite,
even, unimodular of rank 24 and has `24 h` roots, then
`691 Θ_M = 691 E₁₂ + (691 · 24 h - 65520) Δ` as integer power series. -/
theorem isNiemeierTheta (hM : M.IsPosDef) (hE : M.IsEven) (hU : M.IsUnimodular)
    (hr : Module.finrank ℤ M = 24) (h : ℕ) (h2 : M.representationNumber 2 = 24 * h) :
    IsNiemeierTheta (h : ℤ) (thetaZ M) := by
  unfold IsNiemeierTheta
  ext m
  rw [coeff_zsmul', map_add, coeff_zsmul', coeff_E12num, coeff_thetaZ, smul_eq_mul, smul_eq_mul]
  rcases Nat.eq_zero_or_pos m with rfl | hm
  · have h0 : coeff 0 tauSeries = 0 := tau_zero
    rw [h0, Nat.cast_zero, mul_zero, representationNumber_zero' hM]
    simp
  · have h1 := int_representationNumber hM hE hU hr hm.ne'
    rw [h2] at h1
    have ht : coeff m tauSeries = tau m := rfl
    rw [ht, ite_eq_right hm.ne']
    push_cast at h1 ⊢
    linear_combination h1

end Rational

/-! ## The Leech lattice -/

section Leech

open TauCeti TauCeti.IntegralLattice

lemma leech_two : leechLattice.representationNumber 2 = 24 * 0 := by
  rw [representationNumber_def, vectorsOfNorm_two_leechLattice, Set.ncard_empty]

/-- The theta series of the Leech lattice is the Niemeier shape with `h = 0`. This is an
instance of the hypothesis `IsNiemeierTheta` of `Tau691.lean` on an actual lattice. -/
theorem leech_isNiemeierTheta : IsNiemeierTheta 0 (thetaZ leechLattice) := by
  have := isNiemeierTheta isPosDef_leechLattice isEven_leechLattice isUnimodular_leechLattice
    finrank_leechLattice 0 leech_two
  simpa using this

/-- Every shell of the Leech lattice has a number of vectors divisible by
`65520 = 2⁴ · 3² · 5 · 7 · 13`. -/
theorem leech_dvd {m : ℕ} (hm : m ≠ 0) :
    (65520 : ℤ) ∣ (leechLattice.representationNumber (2 * m) : ℤ) := by
  have h := int_sub_dvd isPosDef_leechLattice isEven_leechLattice isUnimodular_leechLattice
    finrank_leechLattice hm
  rw [leech_two] at h
  simpa using h

/-- The kissing number, from the formal `tau`: `r(4) = 196560`. -/
theorem leech_four : coeff 2 (thetaZ leechLattice) = 196560 := by
  rw [theta_coeff_two leech_isNiemeierTheta]; norm_num

end Leech

end DualScale.Niemeier

#print axioms DualScale.Niemeier.representationNumber_two_mul
#print axioms DualScale.Niemeier.representationNumber_sub_dvd
#print axioms DualScale.Niemeier.int_representationNumber
#print axioms DualScale.Niemeier.int_sub_dvd
#print axioms DualScale.Niemeier.int_mod_five
#print axioms DualScale.Niemeier.int_mod_seven
#print axioms DualScale.Niemeier.isNiemeierTheta
#print axioms DualScale.Niemeier.leech_isNiemeierTheta
#print axioms DualScale.Niemeier.leech_dvd
#print axioms DualScale.Niemeier.leech_four
