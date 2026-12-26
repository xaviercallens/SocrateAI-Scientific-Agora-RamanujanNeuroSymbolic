/-
Zeros of the Dirichlet series of the Niemeier lattices in the half-plane of absolute
convergence: `L(Δ, s)` does not vanish for `Re s ≥ 12`, so two lattices with different
Coxeter numbers have no common zero in `Re s > 12`, and no zero of the Leech series in that
half-plane, in particular the one certified in FrustratedOptimality (milestone M3), is a zero
of the series of one of the 23 lattices with roots.
-/
import Niemeier.Frustrated
import LeechM5.BridgeZero

/-!
# Zeros of the Dirichlet series of the Niemeier lattices, `Re s > 12`

`Z_N(s) = ∑ r_N(2m) m^{-s}`, `L(Δ, s) = ∑ τ(m) m^{-s}`. In the statements below `L(Δ, s)` is
`LSeries FrustratedOptimality.Leech.tau s`; that function takes the value of the integer
`tau` of `../lean` at every `n` (`frustrated_tau` in `Niemeier/Frustrated.lean`). No theorem
of this file is stated with the integer `tau` itself.

## What is proved

* `norm_LSeries_tau_sub_one_le`: `‖L(Δ, s) - 1‖ ≤ 6/25` for `Re s ≥ 12`. Same telescoping
  argument as `FrustratedOptimality.Zero1.norm_tau_tail`, cut after the first term instead
  of the thirtieth; it uses the Hecke bound `|τ(n)| ≤ (6/5) n⁶` (FrustratedOptimality, M2e)
  and `tail_step` of the same file.
* `LSeries_tau_ne_zero`: `L(Δ, s) ≠ 0` for `Re s ≥ 12`.
* `niemeier_LSeries_eq_leech_add`: `Z_N(s) = Z_Λ(s) + 24 h L(Δ, s)` for `Re s > 12`.
* `niemeier_zero_iff` (round 4, H60): `Z_N(s) = 0` if and only if
  `-Z_Λ(s) / (24 L(Δ, s)) = h`. The zeros of all the `Z_N` are the fibres of one function
  over the Coxeter numbers.
* `niemeier_no_common_zero`: two Niemeier lattices with different Coxeter numbers have no
  common zero in `Re s > 12`.
* `niemeier_ne_zero_of_leech_zero`: at a zero of `Z_Λ` with `Re s > 12`, no `Z_N` of a
  lattice with roots vanishes.
* `leech_zero_not_shared`: there is `s` with `12.384 < Re s < 12.385`,
  `23.3299 < Im s < 23.3300` and `Z_Λ(s) = 0` (FrustratedOptimality's certificate) such that
  `Z_N(s) ≠ 0` for each of the 23 lattices with roots. The statement is an existence
  statement: neither it nor the certificate says that the box contains one zero only.

## What is NOT proved

* Nothing about `Z_N` or `Z_Λ` for `Re s ≤ 12`: the series are not even defined there in
  this file (no analytic continuation is used). For `L(Δ, s)` the line `Re s = 12` is
  included, nothing to its left.
* That `Z_N` has a zero in `Re s > 12` for a lattice `N` with roots: not addressed.
* The bound `6/25` is far from sharp. The Euler product and Deligne's bound (bib key
  `Deligne1974`) give `L(Δ, s) ≠ 0` for `Re s > 13/2`; this is not proved here.

No custom axiom, no unfinished proof.
-/

open PowerSeries LSeries

namespace DualScale.Niemeier

open DualScale.Elenchus.Autoresearch.TauCongruences
open DualScale.Elenchus.Autoresearch.Tau691
open TauCeti TauCeti.IntegralLattice

local notation "τℂ" => FrustratedOptimality.Leech.tau

/-! ## `L(Δ, s)` does not vanish for `Re s ≥ 12` -/

/-- `‖L(Δ, s) - 1‖ ≤ 6/25` for `Re s ≥ 12`. -/
theorem norm_LSeries_tau_sub_one_le {s : ℂ} (hs : 12 ≤ s.re) :
    ‖LSeries τℂ s - 1‖ ≤ 6 / 25 := by
  have hsum : LSeriesSummable τℂ s :=
    FrustratedOptimality.Leech.tau_LSeriesSummable (by linarith)
  have hsn : Summable (fun n => ‖term τℂ s n‖) := Summable.norm hsum
  have hsn' : Summable (fun i => ‖term τℂ s (i + 2)‖) := (summable_nat_add_iff 2).mpr hsn
  have h01 : ∑ n ∈ Finset.range 2, term τℂ s n = 1 := by
    rw [Finset.sum_range_succ, Finset.sum_range_one, term_zero, zero_add,
      term_of_ne_zero one_ne_zero, frustrated_tau, tau_one]
    simp
  have e : LSeries τℂ s - 1 = ∑' i, term τℂ s (i + 2) := by
    rw [LSeries, ← Summable.sum_add_tsum_nat_add 2 hsum, h01, add_sub_cancel_left]
  rw [e]
  refine (norm_tsum_le_tsum_norm hsn').trans ?_
  refine Real.tsum_le_of_sum_range_le (fun n => norm_nonneg _) fun M => ?_
  set g : ℕ → ℝ := fun i => 6 / 5 * (1 / (5 * ((i : ℝ) + 1) ^ 5)) with hg
  have h : ∀ i ∈ Finset.range M, ‖term τℂ s (i + 2)‖ ≤ g i - g (i + 1) := by
    intro i _
    have hn : i + 2 ≠ 0 := by omega
    have hx : (1 : ℝ) ≤ ((i + 2 : ℕ) : ℝ) := by exact_mod_cast (by omega : 1 ≤ i + 2)
    have hx0 : (0 : ℝ) < ((i + 2 : ℕ) : ℝ) := lt_of_lt_of_le one_pos hx
    have h1 : ‖term τℂ s (i + 2)‖ ≤ 6 / 5 * (1 / ((i + 2 : ℕ) : ℝ) ^ 6) := by
      rw [term_of_ne_zero hn, norm_div, Complex.norm_natCast_cpow_of_pos (by omega)]
      have hp : ((i + 2 : ℕ) : ℝ) ^ (12 : ℕ) ≤ ((i + 2 : ℕ) : ℝ) ^ s.re := by
        rw [← Real.rpow_natCast]
        exact Real.rpow_le_rpow_of_exponent_le hx (by exact_mod_cast hs)
      refine (div_le_div₀ (by positivity)
        (FrustratedOptimality.Leech.norm_tau_le (n := i + 2) (by omega)) (by positivity)
        hp).trans_eq ?_
      have : ((i + 2 : ℕ) : ℝ) ≠ 0 := hx0.ne'
      field_simp
    have h2 := FrustratedOptimality.Zero1.tail_step (m := (i : ℝ) + 1) (by positivity)
    have e1 : (i : ℝ) + 1 + 1 = ((i + 2 : ℕ) : ℝ) := by push_cast; ring
    have e2 : ((i + 1 : ℕ) : ℝ) + 1 = ((i + 2 : ℕ) : ℝ) := by push_cast; ring
    rw [e1] at h2
    refine h1.trans ?_
    simp only [hg]
    rw [e2, ← mul_sub]
    exact mul_le_mul_of_nonneg_left h2 (by norm_num)
  refine (Finset.sum_le_sum h).trans ?_
  rw [Finset.sum_range_sub']
  have h0 : (0 : ℝ) ≤ g M := by simp only [hg]; positivity
  have h00 : g 0 = 6 / 25 := by
    simp only [hg, Nat.cast_zero, zero_add]
    norm_num
  linarith

/-- **`L(Δ, s) ≠ 0` for `Re s ≥ 12`.** -/
theorem LSeries_tau_ne_zero {s : ℂ} (hs : 12 ≤ s.re) : LSeries τℂ s ≠ 0 := by
  intro h0
  have h := norm_LSeries_tau_sub_one_le hs
  rw [h0, zero_sub, _root_.norm_neg, norm_one] at h
  norm_num at h

/-! ## The Dirichlet series of a Niemeier lattice -/

/-- `Z_N(s) = Z_Λ(s) + 24 h L(Δ, s)` for `Re s > 12`. -/
theorem niemeier_LSeries_eq_leech_add (r : RootfulNiemeierType) {s : ℂ} (hs : 12 < s.re) :
    LSeries (fun n : ℕ => (r.lattice.representationNumber (2 * n) : ℂ)) s =
      LSeries (fun n : ℕ => (leechLattice.representationNumber (2 * n) : ℂ)) s +
        24 * (r.coxeterNumber : ℂ) * LSeries τℂ s := by
  rw [niemeier_LSeries r hs,
    ← FrustratedOptimality.Leech.LSeries_leechCoeff_eq_representationNumber,
    FrustratedOptimality.Leech.leech_LSeries_eq_zeta_sub_tau hs]
  ring

/-- **Round 4, H60.** For `Re s > 12`, `Z_N(s) = 0` if and only if
`-Z_Λ(s) / (24 L(Δ, s)) = h`. -/
theorem niemeier_zero_iff (r : RootfulNiemeierType) {s : ℂ} (hs : 12 < s.re) :
    LSeries (fun n : ℕ => (r.lattice.representationNumber (2 * n) : ℂ)) s = 0 ↔
      -LSeries (fun n : ℕ => (leechLattice.representationNumber (2 * n) : ℂ)) s /
        (24 * LSeries τℂ s) = (r.coxeterNumber : ℂ) := by
  have hL := LSeries_tau_ne_zero (s := s) hs.le
  rw [niemeier_LSeries_eq_leech_add r hs, div_eq_iff (mul_ne_zero (by norm_num) hL)]
  constructor <;> intro h <;> linear_combination (-1 : ℂ) * h

/-- Two Niemeier lattices with different Coxeter numbers have no common zero in `Re s > 12`. -/
theorem niemeier_no_common_zero (r₁ r₂ : RootfulNiemeierType)
    (hne : r₁.coxeterNumber ≠ r₂.coxeterNumber) {s : ℂ} (hs : 12 < s.re) :
    ¬ (LSeries (fun n : ℕ => (r₁.lattice.representationNumber (2 * n) : ℂ)) s = 0 ∧
      LSeries (fun n : ℕ => (r₂.lattice.representationNumber (2 * n) : ℂ)) s = 0) := by
  rintro ⟨h1, h2⟩
  rw [niemeier_zero_iff r₁ hs] at h1
  rw [niemeier_zero_iff r₂ hs] at h2
  exact hne (by exact_mod_cast h1.symm.trans h2)

/-- At a zero of the Leech series with `Re s > 12`, no Niemeier lattice with roots
vanishes. -/
theorem niemeier_ne_zero_of_leech_zero (r : RootfulNiemeierType) {s : ℂ} (hs : 12 < s.re)
    (h0 : LSeries (fun n : ℕ => (leechLattice.representationNumber (2 * n) : ℂ)) s = 0) :
    LSeries (fun n : ℕ => (r.lattice.representationNumber (2 * n) : ℂ)) s ≠ 0 := by
  rw [niemeier_LSeries_eq_leech_add r hs, h0, zero_add]
  have hh : (r.coxeterNumber : ℂ) ≠ 0 := by
    exact_mod_cast (by cases r <;> decide : r.coxeterNumber ≠ 0)
  exact mul_ne_zero (mul_ne_zero (by norm_num) hh) (LSeries_tau_ne_zero hs.le)

/-- **The certified zero of the Leech series is not shared.** There is `s` with
`12.384 < Re s < 12.385`, `23.3299 < Im s < 23.3300`, `Z_Λ(s) = 0`, and `Z_N(s) ≠ 0` for each
of the 23 Niemeier lattices `N` with roots. The zero is FrustratedOptimality's
`leechLattice_LSeries_has_zero_beyond_abscissa`. -/
theorem leech_zero_not_shared :
    ∃ s : ℂ, 12.384 < s.re ∧ s.re < 12.385 ∧ 23.3299 < s.im ∧ s.im < 23.3300 ∧
      LSeries (fun n : ℕ => (leechLattice.representationNumber (2 * n) : ℂ)) s = 0 ∧
      ∀ r : RootfulNiemeierType,
        LSeries (fun n : ℕ => (r.lattice.representationNumber (2 * n) : ℂ)) s ≠ 0 := by
  obtain ⟨s, h1, h2, h3, h4, h0, -⟩ :=
    FrustratedOptimality.Leech.leechLattice_LSeries_has_zero_beyond_abscissa
  exact ⟨s, h1, h2, h3, h4, h0, fun r =>
    niemeier_ne_zero_of_leech_zero r (lt_trans (by norm_num) h1) h0⟩

end DualScale.Niemeier

open DualScale.Niemeier in
#print axioms norm_LSeries_tau_sub_one_le
open DualScale.Niemeier in
#print axioms LSeries_tau_ne_zero
open DualScale.Niemeier in
#print axioms niemeier_LSeries_eq_leech_add
open DualScale.Niemeier in
#print axioms niemeier_zero_iff
open DualScale.Niemeier in
#print axioms niemeier_no_common_zero
open DualScale.Niemeier in
#print axioms niemeier_ne_zero_of_leech_zero
open DualScale.Niemeier in
#print axioms leech_zero_not_shared
