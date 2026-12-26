/-
Arithmetic of the shells of the 24 Niemeier lattices: common divisors, parity, the
congruence modulo 36, lattices with the same theta series, and the fact that the 24
lattices are pairwise non-isometric (TauCeti's theorem, restated for the axiom check).
-/
import Niemeier.Rootful
import Niemeier.Ramanujan
import TauCeti.LinearAlgebra.IntegralLattice.Rank24.ReferenceLattices

/-!
# Shells of the Niemeier lattices

`r_N(2m)` is the number of vectors of norm `2m` of the lattice `N`, `h` the Coxeter number of
a Niemeier lattice with roots, `Λ` the Leech lattice (TauCeti's definitions).

## What is proved

* `tau_three`, `leech_six`, `niemeier_six`: `τ(3) = 252`, `r_Λ(6) = 16773120`,
  `r_N(6) = 16773120 + 6048 h`.
* `leech_dvd_iff`: an integer divides every `r_Λ(2m)`, `m ≥ 1`, if and only if it divides
  `65520`. So `65520` is the greatest common divisor of the shells of the Leech lattice.
* `niemeier_dvd_iff` (round 4, H57): an integer divides every `r_N(2m)`, `m ≥ 1`, if and only
  if it divides `24 · gcd(h, 2730)`.
* `niemeier_parity` (round 4, H58): for `m ≥ 1`, `48 ∣ r_N(2m)` unless `h` is odd and `m` is
  an odd square; `niemeier_dvd24`: `24 ∣ r_N(2m)` for `m ≥ 1`. (Both fail at `m = 0`, where
  the number of vectors of norm `0` is `1`.)
* `int_mod_thirtysix`: for every positive definite even unimodular lattice of rank 24 and
  `m ≥ 1`, `r(2m) ≡ r(2) · m² σ₁(m) (mod 36)`. `niemeier_sub_leech_mod`: `864 h` divides
  `r_N(2m) - r_Λ(2m) - 24 h m² σ₁(m)`.
* `thetaZ_eq_iff`: two Niemeier lattices with roots have the same theta series if and only if
  they have the same Coxeter number. `e8Cubed_d16e8`: `E₈³` and `D₁₆E₈` have the same theta
  series and are not isometric. `card_coxeterNumber`: the 23 lattices have 18 Coxeter numbers.
* `niemeier_isometry_iff`, `niemeier_card`: the 24 lattices are pairwise non-isometric. This
  is TauCeti's `NiemeierType.nonempty_isometry_lattice_iff`; it is restated here only so that
  its axioms are printed with the others.

## What is NOT proved

* Completeness: that every positive definite even unimodular lattice of rank 24 is isometric
  to one of the 24 (Niemeier's theorem). TauCeti does not prove it either.
* That the lattice attached to a row is "the" Niemeier lattice with that root system in the
  sense of the literature: this needs the classical uniqueness theorem.

All statements here are corollaries of the weight-12 formula and of classical facts on `τ`.
No claim of novelty. No custom axiom, no unfinished proof.
-/

open PowerSeries
open scoped ArithmeticFunction.sigma

namespace DualScale.Niemeier

open DualScale.Elenchus.Autoresearch
open DualScale.Elenchus.Autoresearch.TauCongruences
open DualScale.Elenchus.Autoresearch.Tau691
open TauCeti TauCeti.IntegralLattice

/-! ## Small values -/

lemma sigma_one_one : ArithmeticFunction.sigma 1 1 = 1 := by
  rw [ArithmeticFunction.sigma_apply]; decide

lemma sigma_eleven_one : ArithmeticFunction.sigma 11 1 = 1 := by
  rw [ArithmeticFunction.sigma_apply]; decide

lemma sigma_eleven_three : ArithmeticFunction.sigma 11 3 = 177148 := by
  rw [ArithmeticFunction.sigma_apply, Nat.Prime.divisors Nat.prime_three]; decide

/-- `τ(3) = 252`, from the recurrence `(n - 1) τ(n) = -24 ∑ σ₁(k) τ(n - k)`. -/
theorem tau_three : tau 3 = 252 := by
  have h := TauDerivative.tau_recurrence 3
  rw [Finset.Nat.sum_antidiagonal_eq_sum_range_succ_mk] at h
  simp only [Finset.sum_range_succ, Finset.sum_range_zero] at h
  norm_num [tau_zero, tau_one, tau_two, TauDerivative.sigma_one_two, sigma_one_one] at h
  linarith

/-- The Leech lattice has `16773120` vectors of norm 6. -/
theorem leech_six : coeff 3 (thetaZ leechLattice) = 16773120 := by
  have h := coeff_theta leech_isNiemeierTheta 3
  rw [sigma_eleven_three, tau_three] at h
  norm_num at h
  linarith

/-- A Niemeier lattice with roots has `24 h` vectors of norm 2 (coefficient form). -/
theorem niemeier_two (r : RootfulNiemeierType) :
    coeff 1 (thetaZ r.lattice) = 24 * (r.coxeterNumber : ℤ) := by
  have h := coeff_theta (niemeier_isNiemeierTheta r) 1
  rw [sigma_eleven_one, tau_one] at h
  norm_num at h
  linarith

/-- A Niemeier lattice with roots has `16773120 + 6048 h` vectors of norm 6. -/
theorem niemeier_six (r : RootfulNiemeierType) :
    coeff 3 (thetaZ r.lattice) = 16773120 + 6048 * (r.coxeterNumber : ℤ) := by
  have h := coeff_theta (niemeier_isNiemeierTheta r) 3
  rw [sigma_eleven_three, tau_three] at h
  norm_num at h
  linarith

/-! ## Common divisors of the shells -/

/-- **The integers dividing every shell of the Leech lattice are the divisors of `65520`.** -/
theorem leech_dvd_iff (d : ℤ) :
    (∀ m : ℕ, m ≠ 0 → d ∣ (leechLattice.representationNumber (2 * m) : ℤ)) ↔ d ∣ 65520 := by
  constructor
  · intro h
    have h2 := h 2 (by norm_num)
    have h3 := h 3 (by norm_num)
    rw [← coeff_thetaZ, leech_four] at h2
    rw [← coeff_thetaZ, leech_six] at h3
    have e : (65520 : ℤ) = 16773120 - 85 * 196560 := by norm_num
    rw [e]
    exact dvd_sub h3 (Dvd.dvd.mul_left h2 85)
  · intro hd m hm
    exact hd.trans (leech_dvd hm)

/-- **Round 4, H57.** The integers dividing every shell `r_N(2m)`, `m ≥ 1`, of a Niemeier
lattice with Coxeter number `h` are the divisors of `24 · gcd(h, 2730)`. -/
theorem niemeier_dvd_iff (r : RootfulNiemeierType) (d : ℤ) :
    (∀ m : ℕ, m ≠ 0 → d ∣ (r.lattice.representationNumber (2 * m) : ℤ)) ↔
      d ∣ 24 * (Nat.gcd r.coxeterNumber 2730 : ℤ) := by
  have g1 : (Nat.gcd r.coxeterNumber 2730 : ℤ) ∣ (r.coxeterNumber : ℤ) :=
    Int.natCast_dvd_natCast.mpr (Nat.gcd_dvd_left _ _)
  have g2 : (Nat.gcd r.coxeterNumber 2730 : ℤ) ∣ 2730 := by
    exact_mod_cast Nat.gcd_dvd_right r.coxeterNumber 2730
  constructor
  · intro h
    have h1 := h 1 (by norm_num)
    have h2 := h 2 (by norm_num)
    have h3 := h 3 (by norm_num)
    rw [← coeff_thetaZ, niemeier_two] at h1
    rw [← coeff_thetaZ, niemeier_four] at h2
    rw [← coeff_thetaZ, niemeier_six] at h3
    have a2 : d ∣ (196560 : ℤ) := by
      have := dvd_add h2 (Dvd.dvd.mul_left h1 24)
      have e : (196560 : ℤ) - 576 * (r.coxeterNumber : ℤ) + 24 * (24 * (r.coxeterNumber : ℤ)) =
          196560 := by ring
      rwa [e] at this
    have a3 : d ∣ (16773120 : ℤ) := by
      have := dvd_sub h3 (Dvd.dvd.mul_left h1 252)
      have e : (16773120 : ℤ) + 6048 * (r.coxeterNumber : ℤ) -
          252 * (24 * (r.coxeterNumber : ℤ)) = 16773120 := by ring
      rwa [e] at this
    have a : d ∣ (65520 : ℤ) := by
      have e : (65520 : ℤ) = 16773120 - 85 * 196560 := by norm_num
      rw [e]
      exact dvd_sub a3 (Dvd.dvd.mul_left a2 85)
    have n1 : d.natAbs ∣ 24 * r.coxeterNumber := by
      have := Int.natAbs_dvd_natAbs.mpr h1
      rwa [Int.natAbs_mul, Int.natAbs_natCast] at this
    have n2 : d.natAbs ∣ 24 * 2730 := by
      have := Int.natAbs_dvd_natAbs.mpr a
      simpa using this
    have n := Nat.dvd_gcd n1 n2
    rw [Nat.gcd_mul_left] at n
    exact Int.natAbs_dvd.mp (by exact_mod_cast Int.natCast_dvd_natCast.mpr n)
  · intro hd m hm
    rw [niemeier_representationNumber r m, rootCount_eq]
    push_cast
    have h65 : (24 : ℤ) * 2730 ∣ (leechLattice.representationNumber (2 * m) : ℤ) := by
      have := leech_dvd hm
      norm_num
      exact this
    exact dvd_add (hd.trans ((mul_dvd_mul_left 24 g2).trans h65))
      (hd.trans (Dvd.dvd.mul_right (mul_dvd_mul_left 24 g1) _))

/-- Every shell of a Niemeier lattice with roots has a multiple of 24 vectors. -/
theorem niemeier_dvd24 (r : RootfulNiemeierType) {m : ℕ} (hm : m ≠ 0) :
    (24 : ℤ) ∣ (r.lattice.representationNumber (2 * m) : ℤ) :=
  (niemeier_dvd_iff r 24).mpr (Dvd.intro _ rfl) m hm

/-- **Round 4, H58.** `r_N(2m) / 24` is even, unless the Coxeter number is odd and `m` is an
odd square. -/
theorem niemeier_parity (r : RootfulNiemeierType) {m : ℕ} (hm : m ≠ 0) :
    (48 : ℤ) ∣ (r.lattice.representationNumber (2 * m) : ℤ) ↔
      ¬ (Odd r.coxeterNumber ∧ ∃ k : ℕ, m = (2 * k + 1) ^ 2) := by
  have hL : (48 : ℤ) ∣ (leechLattice.representationNumber (2 * m) : ℤ) :=
    (by norm_num : (48 : ℤ) ∣ 65520).trans (leech_dvd hm)
  rw [niemeier_representationNumber r m, rootCount_eq, dvd_add_right hL, ← tau_odd_iff]
  push_cast
  have e : (48 : ℤ) ∣ 24 * (r.coxeterNumber : ℤ) * tau m ↔
      (2 : ℤ) ∣ (r.coxeterNumber : ℤ) * tau m := by
    rw [show (48 : ℤ) = 24 * 2 by norm_num, mul_assoc]
    exact mul_dvd_mul_iff_left (by norm_num)
  rw [e, ← even_iff_two_dvd, Int.even_mul, ← Int.not_odd_iff_even, ← Int.not_odd_iff_even,
    Int.odd_natCast]
  tauto

/-! ## The congruence modulo 36 for lattices -/

section General

variable {V : Type*} [AddCommGroup V] [Module ℚ V] {M : IntegralLattice V}

/-- For every positive definite even unimodular rational lattice of rank 24,
`r(2m) ≡ r(2) · m² σ₁(m) (mod 36)`. -/
theorem int_mod_thirtysix (hM : M.IsPosDef) (hE : M.IsEven) (hU : M.IsUnimodular)
    (hr : Module.finrank ℤ M = 24) {m : ℕ} (hm : m ≠ 0) :
    (36 : ℤ) ∣ (M.representationNumber (2 * m) : ℤ) -
      (M.representationNumber 2 : ℤ) * ((m : ℤ) ^ 2 * ((σ 1 m : ℕ) : ℤ)) := by
  have h1 := int_sub_dvd hM hE hU hr hm
  have h2 := Ramanujan.tau_mod36 m
  have e : (M.representationNumber (2 * m) : ℤ) -
      (M.representationNumber 2 : ℤ) * ((m : ℤ) ^ 2 * ((σ 1 m : ℕ) : ℤ)) =
      ((M.representationNumber (2 * m) : ℤ) - (M.representationNumber 2 : ℤ) * tau m) +
        (M.representationNumber 2 : ℤ) * (tau m - (m : ℤ) ^ 2 * ((σ 1 m : ℕ) : ℤ)) := by ring
  rw [e]
  exact dvd_add ((by norm_num : (36 : ℤ) ∣ 65520).trans h1) (Dvd.dvd.mul_left h2 _)

end General

/-- The difference with the Leech lattice, modulo `864 h`. -/
theorem niemeier_sub_leech_mod (r : RootfulNiemeierType) (m : ℕ) :
    864 * (r.coxeterNumber : ℤ) ∣ (r.lattice.representationNumber (2 * m) : ℤ) -
      (leechLattice.representationNumber (2 * m) : ℤ) -
        24 * (r.coxeterNumber : ℤ) * ((m : ℤ) ^ 2 * ((σ 1 m : ℕ) : ℤ)) := by
  obtain ⟨c, hc⟩ := Ramanujan.tau_mod36 m
  refine ⟨c, ?_⟩
  rw [niemeier_representationNumber r m, rootCount_eq]
  push_cast
  linear_combination 24 * (r.coxeterNumber : ℤ) * hc

/-! ## Same theta series, different lattices -/

/-- Two Niemeier lattices with roots have the same theta series if and only if they have the
same Coxeter number. -/
theorem thetaZ_eq_iff (r s : RootfulNiemeierType) :
    thetaZ r.lattice = thetaZ s.lattice ↔ r.coxeterNumber = s.coxeterNumber := by
  constructor
  · intro h
    have a := niemeier_two r
    rw [h, niemeier_two s] at a
    have : (s.coxeterNumber : ℤ) = r.coxeterNumber := by linarith
    exact_mod_cast this.symm
  · intro h
    rw [niemeier_eq_leech_add r, niemeier_eq_leech_add s, h]

/-- The theta series does not separate the Niemeier lattices: two different rows with the
same Coxeter number have the same theta series and are not isometric. -/
theorem same_theta_not_isometric (r s : RootfulNiemeierType)
    (h : r.coxeterNumber = s.coxeterNumber) (hne : r ≠ s) :
    thetaZ r.lattice = thetaZ s.lattice ∧
      ¬ Nonempty (IntegralLattice.Isometry r.lattice s.lattice) :=
  ⟨(thetaZ_eq_iff r s).mpr h,
    fun hiso => hne (RootfulNiemeierType.nonempty_isometry_lattice_iff.mp hiso)⟩

/-- `E₈³` and `D₁₆E₈`: same theta series, not isometric. -/
theorem e8Cubed_d16e8 :
    thetaZ RootfulNiemeierType.e8Cubed.lattice = thetaZ RootfulNiemeierType.d16e8.lattice ∧
      ¬ Nonempty (IntegralLattice.Isometry RootfulNiemeierType.e8Cubed.lattice
        RootfulNiemeierType.d16e8.lattice) :=
  same_theta_not_isometric _ _ (by decide) (by decide)

/-- The 23 Niemeier lattices with roots have 18 distinct Coxeter numbers, hence, by
`thetaZ_eq_iff`, 18 distinct theta series (19 with the Leech lattice, which has no roots). -/
theorem card_coxeterNumber :
    (Finset.univ.image RootfulNiemeierType.coxeterNumber).card = 18 := by
  decide

/-- The count is not 19, the value first written in this file. This follows from
`card_coxeterNumber`; it is a record of the corrected error, not an independent control. -/
theorem neg_ctrl_card_coxeterNumber :
    (Finset.univ.image RootfulNiemeierType.coxeterNumber).card ≠ 19 := by
  decide

/-! ## The 24 lattices are pairwise non-isometric (TauCeti) -/

/-- TauCeti's theorem, restated: two rows of the table of 24 have isometric lattices only if
they are the same row. -/
theorem niemeier_isometry_iff (m n : NiemeierType) :
    Nonempty (IntegralLattice.Isometry m.lattice n.lattice) ↔ m = n :=
  NiemeierType.nonempty_isometry_lattice_iff

/-- The table has 24 rows. -/
theorem niemeier_card : Fintype.card NiemeierType = 24 := NiemeierType.card

/-- Every row is a positive definite even unimodular lattice of rank 24 (TauCeti). -/
theorem niemeier_row (n : NiemeierType) :
    n.lattice.IsPosDef ∧ n.lattice.IsEven ∧ n.lattice.IsUnimodular ∧
      Module.finrank ℤ n.lattice = 24 :=
  ⟨n.isPosDef_lattice, n.isEven_lattice, n.isUnimodular_lattice, n.finrank_lattice⟩

end DualScale.Niemeier

open DualScale.Niemeier in
#print axioms tau_three
open DualScale.Niemeier in
#print axioms leech_six
open DualScale.Niemeier in
#print axioms leech_dvd_iff
open DualScale.Niemeier in
#print axioms niemeier_dvd_iff
open DualScale.Niemeier in
#print axioms niemeier_dvd24
open DualScale.Niemeier in
#print axioms niemeier_parity
open DualScale.Niemeier in
#print axioms int_mod_thirtysix
open DualScale.Niemeier in
#print axioms niemeier_sub_leech_mod
open DualScale.Niemeier in
#print axioms thetaZ_eq_iff
open DualScale.Niemeier in
#print axioms e8Cubed_d16e8
open DualScale.Niemeier in
#print axioms card_coxeterNumber
open DualScale.Niemeier in
#print axioms neg_ctrl_card_coxeterNumber
open DualScale.Niemeier in
#print axioms niemeier_isometry_iff
open DualScale.Niemeier in
#print axioms niemeier_card
open DualScale.Niemeier in
#print axioms niemeier_row
