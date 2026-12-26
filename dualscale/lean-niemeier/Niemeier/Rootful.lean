/-
  Niemeier/Rootful.lean

  The 23 Niemeier lattices with roots, from TauCeti's table `RootfulNiemeierType`
  (Conway-Sloane glue words; lattices, evenness, unimodularity, rank and root counts are
  TauCeti's, commit d91980bd), joined to `Niemeier/Bridge.lean`.

  Written by an AI (Claude Code). No human review. Classical mathematics; no novelty claim.
-/
import Niemeier.Bridge
import TauCeti.LinearAlgebra.IntegralLattice.Rank24.Niemeier

open PowerSeries
open scoped ArithmeticFunction.sigma

namespace DualScale.Niemeier

open DualScale.Elenchus.Autoresearch.TauCongruences
open DualScale.Elenchus.Autoresearch.Tau691

/-! ## The 23 Niemeier lattices with roots -/

section Rootful

open TauCeti TauCeti.IntegralLattice

/-- The root count of each row is `24` times its Coxeter number. -/
lemma rootCount_eq (r : RootfulNiemeierType) : r.rootCount = 24 * r.coxeterNumber := by
  cases r <;> rfl

/-- **All 23 Niemeier lattices with roots have the Niemeier shape**, with `h` the Coxeter
number of the row. -/
theorem niemeier_isNiemeierTheta (r : RootfulNiemeierType) :
    IsNiemeierTheta (r.coxeterNumber : ℤ) (thetaZ r.lattice) :=
  isNiemeierTheta r.isPosDef_lattice r.isEven_lattice r.isUnimodular_lattice r.finrank_lattice
    r.coxeterNumber (by rw [r.representationNumber_lattice_two, rootCount_eq])

/-- Number of vectors of norm 4: `196560 - 576 h`. -/
theorem niemeier_four (r : RootfulNiemeierType) :
    coeff 2 (thetaZ r.lattice) = 196560 - 576 * (r.coxeterNumber : ℤ) :=
  theta_coeff_two (niemeier_isNiemeierTheta r)

/-- `r(2m) ≡ 24 h · τ(m) (mod 65520)` for every Niemeier lattice with roots. -/
theorem niemeier_sub_dvd (r : RootfulNiemeierType) {m : ℕ} (hm : m ≠ 0) :
    (65520 : ℤ) ∣ (r.lattice.representationNumber (2 * m) : ℤ) -
      (r.rootCount : ℤ) * tau m := by
  have h := int_sub_dvd r.isPosDef_lattice r.isEven_lattice r.isUnimodular_lattice
    r.finrank_lattice hm
  rw [r.representationNumber_lattice_two] at h
  exact h

/-- `r(2m) ≡ 24 h · m σ₁(m) (mod 5)` for every Niemeier lattice with roots. -/
theorem niemeier_mod_five (r : RootfulNiemeierType) {m : ℕ} (hm : m ≠ 0) :
    (5 : ℤ) ∣ (r.lattice.representationNumber (2 * m) : ℤ) -
      (r.rootCount : ℤ) * (m * ((σ 1 m : ℕ) : ℤ)) := by
  have h := int_mod_five r.isPosDef_lattice r.isEven_lattice r.isUnimodular_lattice
    r.finrank_lattice hm
  rw [r.representationNumber_lattice_two] at h
  exact h

/-- `r(2m) ≡ 24 h · m σ₃(m) (mod 7)` for every Niemeier lattice with roots. -/
theorem niemeier_mod_seven (r : RootfulNiemeierType) {m : ℕ} (hm : m ≠ 0) :
    (7 : ℤ) ∣ (r.lattice.representationNumber (2 * m) : ℤ) -
      (r.rootCount : ℤ) * (m * ((σ 3 m : ℕ) : ℤ)) := by
  have h := int_mod_seven r.isPosDef_lattice r.isEven_lattice r.isUnimodular_lattice
    r.finrank_lattice hm
  rw [r.representationNumber_lattice_two] at h
  exact h

/-- Two integer series of Niemeier shape differ by a multiple of `Δ`:
`Θ = Θ' + 24 (h - h') Δ`. -/
theorem isNiemeierTheta_sub {h h' : ℤ} {Θ Θ' : ℤ⟦X⟧} (hΘ : IsNiemeierTheta h Θ)
    (hΘ' : IsNiemeierTheta h' Θ') : Θ = Θ' + (24 * (h - h')) • tauSeries := by
  have e : (691 : ℤ) • Θ = E12num + (691 * 24 * h - 65520) • tauSeries := hΘ
  have e' : (691 : ℤ) • Θ' = E12num + (691 * 24 * h' - 65520) • tauSeries := hΘ'
  ext n
  have hn := congrArg (coeff n) e
  have hn' := congrArg (coeff n) e'
  simp only [map_add, coeff_zsmul', smul_eq_mul] at hn hn' ⊢
  apply mul_left_cancel₀ (by norm_num : (691 : ℤ) ≠ 0)
  linear_combination hn - hn'

/-- **Every Niemeier lattice with roots is the Leech lattice plus `24 h Δ`**, on theta series:
`Θ_N = Θ_Leech + 24 h Δ`. In Dirichlet-series terms, `Z_N(s) = Z_Leech(s) + 24 h L(Δ, s)`
coefficient by coefficient. -/
theorem niemeier_eq_leech_add (r : RootfulNiemeierType) :
    thetaZ r.lattice = thetaZ leechLattice + (24 * (r.coxeterNumber : ℤ)) • tauSeries := by
  have h := isNiemeierTheta_sub (niemeier_isNiemeierTheta r) leech_isNiemeierTheta
  simpa using h

/-- Shell by shell: `r_N(2m) = r_Leech(2m) + (number of roots of N) · τ(m)`. -/
theorem niemeier_representationNumber (r : RootfulNiemeierType) (m : ℕ) :
    (r.lattice.representationNumber (2 * m) : ℤ) =
      (leechLattice.representationNumber (2 * m) : ℤ) + (r.rootCount : ℤ) * tau m := by
  have h := congrArg (coeff m) (niemeier_eq_leech_add r)
  rw [map_add, coeff_zsmul', coeff_thetaZ, coeff_thetaZ, smul_eq_mul] at h
  have ht : coeff m tauSeries = tau m := rfl
  rw [h, ht, rootCount_eq]
  push_cast
  ring

/-- Roots cost vectors of norm 4: every Niemeier lattice with roots has fewer vectors of
norm 4 than the Leech lattice. -/
theorem niemeier_four_lt_leech (r : RootfulNiemeierType) :
    coeff 2 (thetaZ r.lattice) < coeff 2 (thetaZ leechLattice) := by
  rw [niemeier_four, leech_four]
  have hpos : (0 : ℤ) < (r.coxeterNumber : ℤ) := Nat.cast_pos.mpr (by cases r <;> decide)
  linarith

/-- Control on a value: `E₈³` has `196560 - 576 · 30 = 179280` vectors of norm 4. -/
theorem e8Cubed_four :
    coeff 2 (thetaZ RootfulNiemeierType.e8Cubed.lattice) = 179280 := by
  rw [niemeier_four]; norm_num [RootfulNiemeierType.coxeterNumber]

end Rootful

end DualScale.Niemeier

#print axioms DualScale.Niemeier.niemeier_isNiemeierTheta
#print axioms DualScale.Niemeier.niemeier_four
#print axioms DualScale.Niemeier.niemeier_sub_dvd
#print axioms DualScale.Niemeier.niemeier_mod_five
#print axioms DualScale.Niemeier.niemeier_mod_seven
#print axioms DualScale.Niemeier.e8Cubed_four
#print axioms DualScale.Niemeier.niemeier_eq_leech_add
#print axioms DualScale.Niemeier.niemeier_representationNumber
#print axioms DualScale.Niemeier.niemeier_four_lt_leech
