/-
Hypothesis H71 of the autoresearch loop: the continued Dirichlet series of a Niemeier lattice has
a real zero in `(9, 10)` for Coxeter number 4, in `(10, 11)` for Coxeter number 5 and in
`(11, 12)` for every Coxeter number at least 6. Existence only: uniqueness is not proved.
-/
import Niemeier.RealZeros

/-!
# H71: a real zero in one unit interval, for each Coxeter number at least 4

`zExt h s = (65520/691) ζ(s) ζ(s - 11) + (24 h - 65520/691) L(Δ, s)` is the continuation to
`Re s > 7` of the Dirichlet series of a Niemeier lattice of Coxeter number `h`
(`Niemeier/RealZeros.lean`). There, `zExt h` has a real zero in `(9, 12)` when `h ≥ 4`. This file
finds a real zero in an interval of length 1; it does not say that this zero is the only one.
Frozen statement:
`docs/elenchus/autoresearch/hypotheses/H71.md`.

## What is proved

* `zExt_eight_re`, `zExt_ten_re`, `zExt_eleven_re`: the values at 8, 10, 11 are explicit, by
  `ζ(-3) = 1/120`, `ζ(-1) = -1/12`, `ζ(0) = -1/2`:
  `zExt h 10 = -(5460/691) ζ(10) + c L(Δ, 10)`, `zExt h 11 = -(32760/691) ζ(11) + c L(Δ, 11)`,
  `zExt h 8 = (546/691) ζ(8) + c L(Δ, 8)`, with `c = 24 h - 65520/691`.
* `riemannZeta_nat_re_bounds`: `1 ≤ ζ(k) ≤ 1 + 2^(-(k-2))` for a natural `k ≥ 3`.
* `norm_LSeries_tau_sub_two_terms_le`: `L(Δ, s) = 1 - 24 · 2^(-s) +` a tail bounded by Hecke's
  bound `|τ(n)| ≤ (6/5) n^6` and a telescoping sum. Hence `L(Δ, 8) ≥ 1 - 24/256 - 3/5` and
  `L(Δ, 11) ≥ 1 - 24/2048 - 1/60`.
* `zExt_ten_neg_iff`: `zExt h 10 < 0` if and only if `h ≤ 4`, for every natural `h`.
* `zExt_eleven_neg_iff`: `zExt h 11 < 0` if and only if `h ≤ 5`, for every natural `h`.
* `zExt_four_real_zero`, `zExt_five_real_zero`, `zExt_ge_six_real_zero`: a real zero in
  `(9, 10)` for `h = 4`, in `(10, 11)` for `h = 5`, in `(11, 12)` for `h ≥ 6`.
* `zExt_neg_of_le_three`: for `h ≤ 3` (Leech, `A₁²⁴`, `A₂¹²`) the four values at 8, 9, 10, 11
  are negative.
* `niemeier_real_zero_interval`: the same for the rows of the table, and
  `niemeier_any_continuation_real_zero_interval` for any analytic continuation `G` of the
  Dirichlet series of the lattice (no mention of `zExt`).
* `card_coxeter_eq_four`, `card_coxeter_eq_five`, `card_coxeter_ge_six`: one row has `h = 4`
  (`A₃⁸`), one has `h = 5` (`A₄⁶`), 19 have `h ≥ 6`.

## What is NOT proved

* Uniqueness of the zero in its interval, and that there is no other real zero in `(7, 12)`.
* Any real zero for `h = 0, 2, 3`: four negative values are not a proof that there is none.
* Nothing for `Re s ≤ 7`.

The mathematics is a short deduction from special values of `ζ`; nothing new is claimed.
No custom axiom, no unfinished proof.
-/

open PowerSeries LSeries Filter Topology

namespace DualScale.Niemeier

open DualScale.Elenchus.Autoresearch.TauCongruences
open DualScale.Elenchus.Autoresearch.Tau691
open TauCeti TauCeti.IntegralLattice

local notation "τℂ" => FrustratedOptimality.Leech.tau

/-! ## `ζ` at the integers that occur -/

/-- `ζ(-1) = -1/12`. -/
theorem riemannZeta_neg_one_eq : riemannZeta (-1) = -1 / 12 := by
  have h := riemannZeta_neg_nat_eq_bernoulli' 1
  rw [show (1 : ℕ) + 1 = 2 by norm_num, bernoulli'_two] at h
  rw [show (-1 : ℂ) = -((1 : ℕ) : ℂ) by norm_num, h]
  norm_num

/-- `ζ(-3) = 1/120`. -/
theorem riemannZeta_neg_three_eq : riemannZeta (-3) = 1 / 120 := by
  have h := riemannZeta_neg_nat_eq_bernoulli' 3
  rw [show (3 : ℕ) + 1 = 4 by norm_num, bernoulli'_four] at h
  rw [show (-3 : ℂ) = -((3 : ℕ) : ℂ) by norm_num, h]
  norm_num

/-- `1/(m+1)² ≤ 1/m - 1/(m+1)`. -/
theorem tail_step_square {m : ℝ} (hm : 0 < m) : 1 / (m + 1) ^ 2 ≤ 1 / m - 1 / (m + 1) := by
  have h1 : (0 : ℝ) < m + 1 := by linarith
  have e : 1 / m - 1 / (m + 1) = 1 / (m * (m + 1)) := by
    field_simp
    ring
  rw [e]
  exact one_div_le_one_div_of_le (by positivity) (by nlinarith)

/-- **`1 ≤ ζ(k) ≤ 1 + 2^(-(k-2))` for a natural `k ≥ 3`.** -/
theorem riemannZeta_nat_re_bounds {k : ℕ} (hk : 3 ≤ k) :
    1 ≤ (riemannZeta (k : ℂ)).re ∧ (riemannZeta (k : ℂ)).re ≤ 1 + 1 / 2 ^ (k - 2) := by
  have hk1 : 1 < k := by omega
  have hsum : Summable (fun n : ℕ => 1 / (n : ℝ) ^ k) := Real.summable_one_div_nat_pow.mpr hk1
  have hz : riemannZeta (k : ℂ) = ((∑' n : ℕ, 1 / (n : ℝ) ^ k : ℝ) : ℂ) := by
    rw [zeta_nat_eq_tsum_of_gt_one hk1, Complex.ofReal_tsum]
    exact tsum_congr fun n => by push_cast; rfl
  rw [hz, Complex.ofReal_re]
  have h01 : ∑ n ∈ Finset.range 2, 1 / (n : ℝ) ^ k = 1 := by
    rw [Finset.sum_range_succ, Finset.sum_range_one]
    simp [show k ≠ 0 by omega]
  have hsplit : ∑' n : ℕ, 1 / (n : ℝ) ^ k = 1 + ∑' i : ℕ, 1 / ((i + 2 : ℕ) : ℝ) ^ k := by
    rw [← Summable.sum_add_tsum_nat_add 2 hsum, h01]
  rw [hsplit]
  refine ⟨?_, ?_⟩
  · have h0 : 0 ≤ ∑' i : ℕ, 1 / ((i + 2 : ℕ) : ℝ) ^ k := tsum_nonneg fun i => by positivity
    linarith
  · have hpow : (2 : ℝ) ^ (k - 2) = 2 ^ (k - 3) * 2 := by
      rw [← pow_succ]
      congr 1
      omega
    have htail : ∑' i : ℕ, 1 / ((i + 2 : ℕ) : ℝ) ^ k ≤ 1 / 2 ^ (k - 2) := by
      refine Real.tsum_le_of_sum_range_le (fun n => by positivity) fun M => ?_
      set g : ℕ → ℝ := fun i => 1 / 2 ^ (k - 3) * (1 / (2 * ((i : ℝ) + 1) ^ 2)) with hg
      have h : ∀ i ∈ Finset.range M, 1 / ((i + 2 : ℕ) : ℝ) ^ k ≤ g i - g (i + 1) := by
        intro i _
        have hx : (2 : ℝ) ≤ ((i + 2 : ℕ) : ℝ) := by exact_mod_cast (by omega : 2 ≤ i + 2)
        have hx0 : (0 : ℝ) < ((i + 2 : ℕ) : ℝ) := by linarith
        have hsplitk : ((i + 2 : ℕ) : ℝ) ^ k =
            ((i + 2 : ℕ) : ℝ) ^ (k - 3) * ((i + 2 : ℕ) : ℝ) ^ 3 := by
          rw [← pow_add]
          congr 1
          omega
        have hp : (2 : ℝ) ^ (k - 3) ≤ ((i + 2 : ℕ) : ℝ) ^ (k - 3) :=
          pow_le_pow_left₀ (by norm_num) hx _
        have h1 : 1 / ((i + 2 : ℕ) : ℝ) ^ k ≤
            1 / 2 ^ (k - 3) * (1 / ((i + 2 : ℕ) : ℝ) ^ 3) := by
          rw [hsplitk, one_div_mul_one_div]
          exact one_div_le_one_div_of_le (by positivity)
            (mul_le_mul_of_nonneg_right hp (by positivity))
        have h2 := tail_step_cube (m := (i : ℝ) + 1) (by positivity)
        have e1 : (i : ℝ) + 1 + 1 = ((i + 2 : ℕ) : ℝ) := by push_cast; ring
        have e2 : ((i + 1 : ℕ) : ℝ) + 1 = ((i + 2 : ℕ) : ℝ) := by push_cast; ring
        rw [e1] at h2
        refine h1.trans ?_
        simp only [hg]
        rw [e2, ← mul_sub]
        exact mul_le_mul_of_nonneg_left h2 (by positivity)
      refine (Finset.sum_le_sum h).trans ?_
      rw [Finset.sum_range_sub']
      have h0 : (0 : ℝ) ≤ g M := by simp only [hg]; positivity
      have h00 : g 0 = 1 / 2 ^ (k - 2) := by
        simp only [hg, Nat.cast_zero, zero_add]
        rw [hpow]
        field_simp
      linarith
    linarith

/-! ## `L(Δ, s)` with its first two terms -/

/-- **`L(Δ, s) = 1 - 24 · 2^(-s) +` a tail.** If `Re s ≥ 6 + d` and `g` is a nonnegative sequence
with `1/(i+3)^d ≤ g i - g (i+1)`, then `‖L(Δ, s) - (1 - 24/2^s)‖ ≤ (6/5) g 0`. The tail is
bounded by Hecke's bound `|τ(n)| ≤ (6/5) n^6` of FrustratedOptimality. -/
theorem norm_LSeries_tau_sub_two_terms_le {s : ℂ} (d : ℕ) (hs : ((6 + d : ℕ) : ℝ) ≤ s.re)
    (h7 : 7 < s.re) (g : ℕ → ℝ) (hg0 : ∀ i, 0 ≤ g i)
    (hg : ∀ i : ℕ, 1 / ((i + 3 : ℕ) : ℝ) ^ d ≤ g i - g (i + 1)) :
    ‖LSeries τℂ s - (1 - 24 / (2 : ℂ) ^ s)‖ ≤ 6 / 5 * g 0 := by
  have hsum : LSeriesSummable τℂ s := FrustratedOptimality.Leech.tau_LSeriesSummable h7
  have hsn : Summable (fun n => ‖term τℂ s n‖) := Summable.norm hsum
  have hsn' : Summable (fun i => ‖term τℂ s (i + 3)‖) := (summable_nat_add_iff 3).mpr hsn
  have h012 : ∑ n ∈ Finset.range 3, term τℂ s n = 1 - 24 / (2 : ℂ) ^ s := by
    rw [Finset.sum_range_succ, Finset.sum_range_succ, Finset.sum_range_one, term_zero, zero_add,
      term_of_ne_zero one_ne_zero, term_of_ne_zero two_ne_zero, frustrated_tau, frustrated_tau,
      tau_one, tau_two]
    push_cast
    simp only [Complex.one_cpow, div_one]
    ring
  have e : LSeries τℂ s - (1 - 24 / (2 : ℂ) ^ s) = ∑' i, term τℂ s (i + 3) := by
    rw [LSeries, ← Summable.sum_add_tsum_nat_add 3 hsum, h012, add_sub_cancel_left]
  rw [e]
  refine (norm_tsum_le_tsum_norm hsn').trans ?_
  refine Real.tsum_le_of_sum_range_le (fun n => norm_nonneg _) fun M => ?_
  set G : ℕ → ℝ := fun i => 6 / 5 * g i with hG
  have h : ∀ i ∈ Finset.range M, ‖term τℂ s (i + 3)‖ ≤ G i - G (i + 1) := by
    intro i _
    have hn : i + 3 ≠ 0 := by omega
    have hx : (1 : ℝ) ≤ ((i + 3 : ℕ) : ℝ) := by exact_mod_cast (by omega : 1 ≤ i + 3)
    have hx0 : (0 : ℝ) < ((i + 3 : ℕ) : ℝ) := lt_of_lt_of_le one_pos hx
    have h1 : ‖term τℂ s (i + 3)‖ ≤ 6 / 5 * (1 / ((i + 3 : ℕ) : ℝ) ^ d) := by
      rw [term_of_ne_zero hn, norm_div, Complex.norm_natCast_cpow_of_pos (by omega)]
      have hp : ((i + 3 : ℕ) : ℝ) ^ (6 + d : ℕ) ≤ ((i + 3 : ℕ) : ℝ) ^ s.re := by
        rw [← Real.rpow_natCast]
        exact Real.rpow_le_rpow_of_exponent_le hx hs
      refine (div_le_div₀ (by positivity)
        (FrustratedOptimality.Leech.norm_tau_le (n := i + 3) (by omega)) (by positivity)
        hp).trans_eq ?_
      have hne : ((i + 3 : ℕ) : ℝ) ≠ 0 := hx0.ne'
      rw [pow_add]
      field_simp
    refine h1.trans ?_
    simp only [hG]
    rw [← mul_sub]
    exact mul_le_mul_of_nonneg_left (hg i) (by norm_num)
  refine (Finset.sum_le_sum h).trans ?_
  rw [Finset.sum_range_sub']
  have h0 : (0 : ℝ) ≤ G M := by simp only [hG]; exact mul_nonneg (by norm_num) (hg0 M)
  have h00 : G 0 = 6 / 5 * g 0 := rfl
  linarith

/-- `2/5 ≤ L(Δ, x) ≤ 8/5` for real `x ≥ 9`. -/
theorem LSeries_tau_re_bounds_of_nine {x : ℝ} (hx : 9 ≤ x) :
    2 / 5 ≤ (LSeries τℂ (x : ℂ)).re ∧ (LSeries τℂ (x : ℂ)).re ≤ 8 / 5 := by
  have h := norm_LSeries_tau_sub_one_le_of_nine (s := (x : ℂ)) (by simpa using hx)
  have h2 := (Complex.abs_re_le_norm (LSeries τℂ (x : ℂ) - 1)).trans h
  rw [Complex.sub_re, Complex.one_re] at h2
  exact ⟨by linarith [(abs_le.mp h2).1], by linarith [(abs_le.mp h2).2]⟩

/-- `L(Δ, 11) ≥ 1 - 24/2048 - 1/60`. -/
theorem LSeries_tau_eleven_re : 1 - 24 / 2048 - 1 / 60 ≤ (LSeries τℂ ((11 : ℝ) : ℂ)).re := by
  set g : ℕ → ℝ := fun i => 1 / 9 * (1 / (2 * ((i : ℝ) + 2) ^ 2)) with hg
  have hstep : ∀ i : ℕ, 1 / ((i + 3 : ℕ) : ℝ) ^ 5 ≤ g i - g (i + 1) := by
    intro i
    have hx : (3 : ℝ) ≤ ((i + 3 : ℕ) : ℝ) := by exact_mod_cast (by omega : 3 ≤ i + 3)
    have hx0 : (0 : ℝ) < ((i + 3 : ℕ) : ℝ) := by linarith
    have h1 : 1 / ((i + 3 : ℕ) : ℝ) ^ 5 ≤ 1 / 9 * (1 / ((i + 3 : ℕ) : ℝ) ^ 3) := by
      rw [one_div_mul_one_div]
      refine one_div_le_one_div_of_le (by positivity) ?_
      have h9 : (9 : ℝ) ≤ ((i + 3 : ℕ) : ℝ) ^ 2 := by nlinarith
      calc (9 : ℝ) * ((i + 3 : ℕ) : ℝ) ^ 3 ≤ ((i + 3 : ℕ) : ℝ) ^ 2 * ((i + 3 : ℕ) : ℝ) ^ 3 :=
            mul_le_mul_of_nonneg_right h9 (by positivity)
        _ = ((i + 3 : ℕ) : ℝ) ^ 5 := by ring
    have h2 := tail_step_cube (m := (i : ℝ) + 2) (by positivity)
    have e1 : (i : ℝ) + 2 + 1 = ((i + 3 : ℕ) : ℝ) := by push_cast; ring
    have e2 : ((i + 1 : ℕ) : ℝ) + 2 = ((i + 3 : ℕ) : ℝ) := by push_cast; ring
    rw [e1] at h2
    refine h1.trans ?_
    simp only [hg]
    rw [e2, ← mul_sub]
    exact mul_le_mul_of_nonneg_left h2 (by norm_num)
  have h := norm_LSeries_tau_sub_two_terms_le (s := ((11 : ℝ) : ℂ)) 5 (by norm_num)
    (by norm_num) g (fun i => by simp only [hg]; positivity) hstep
  have hg00 : g 0 = 1 / 72 := by simp only [hg, Nat.cast_zero, zero_add]; norm_num
  have hpow : (2 : ℂ) ^ ((11 : ℝ) : ℂ) = 2048 := by
    rw [show ((11 : ℝ) : ℂ) = ((11 : ℕ) : ℂ) by norm_num, Complex.cpow_natCast]
    norm_num
  rw [hg00, hpow] at h
  have h2 := (Complex.abs_re_le_norm _).trans h
  rw [Complex.sub_re] at h2
  have hre : ((1 : ℂ) - 24 / 2048).re = 1 - 24 / 2048 := by
    rw [show ((1 : ℂ) - 24 / 2048) = ((1 - 24 / 2048 : ℝ) : ℂ) by push_cast; ring,
      Complex.ofReal_re]
  rw [hre] at h2
  linarith [(abs_le.mp h2).1]

/-- `L(Δ, 8) ≥ 1 - 24/256 - 3/5`. -/
theorem LSeries_tau_eight_re : 1 - 24 / 256 - 3 / 5 ≤ (LSeries τℂ ((8 : ℝ) : ℂ)).re := by
  set g : ℕ → ℝ := fun i => 1 / ((i : ℝ) + 2) with hg
  have hstep : ∀ i : ℕ, 1 / ((i + 3 : ℕ) : ℝ) ^ 2 ≤ g i - g (i + 1) := by
    intro i
    have h2 := tail_step_square (m := (i : ℝ) + 2) (by positivity)
    have e1 : (i : ℝ) + 2 + 1 = ((i + 3 : ℕ) : ℝ) := by push_cast; ring
    have e2 : ((i + 1 : ℕ) : ℝ) + 2 = ((i + 3 : ℕ) : ℝ) := by push_cast; ring
    rw [e1] at h2
    simp only [hg]
    rw [e2]
    exact h2
  have h := norm_LSeries_tau_sub_two_terms_le (s := ((8 : ℝ) : ℂ)) 2 (by norm_num)
    (by norm_num) g (fun i => by simp only [hg]; positivity) hstep
  have hg00 : g 0 = 1 / 2 := by simp only [hg, Nat.cast_zero, zero_add]
  have hpow : (2 : ℂ) ^ ((8 : ℝ) : ℂ) = 256 := by
    rw [show ((8 : ℝ) : ℂ) = ((8 : ℕ) : ℂ) by norm_num, Complex.cpow_natCast]
    norm_num
  rw [hg00, hpow] at h
  have h2 := (Complex.abs_re_le_norm _).trans h
  rw [Complex.sub_re] at h2
  have hre : ((1 : ℂ) - 24 / 256).re = 1 - 24 / 256 := by
    rw [show ((1 : ℂ) - 24 / 256) = ((1 - 24 / 256 : ℝ) : ℂ) by push_cast; ring,
      Complex.ofReal_re]
  rw [hre] at h2
  linarith [(abs_le.mp h2).1]

/-! ## The values at 8, 10 and 11 -/

/-- At `s = 10`: `ζ(-1) = -1/12`. -/
theorem zExt_ten_re (h : ℕ) :
    (zExt h ((10 : ℝ) : ℂ)).re =
      -(5460 / 691) * (riemannZeta ((10 : ℝ) : ℂ)).re +
        (24 * (h : ℝ) - 65520 / 691) * (LSeries τℂ ((10 : ℝ) : ℂ)).re := by
  have hz : riemannZeta (((10 : ℝ) : ℂ) - 11) = ((-1 / 12 : ℝ) : ℂ) := by
    rw [show ((10 : ℝ) : ℂ) - 11 = -1 by norm_num, riemannZeta_neg_one_eq]
    push_cast
    ring
  rw [zExt_ofReal, Complex.ofReal_re, hz, Complex.ofReal_re]
  ring

/-- At `s = 11`: `ζ(0) = -1/2`. -/
theorem zExt_eleven_re (h : ℕ) :
    (zExt h ((11 : ℝ) : ℂ)).re =
      -(32760 / 691) * (riemannZeta ((11 : ℝ) : ℂ)).re +
        (24 * (h : ℝ) - 65520 / 691) * (LSeries τℂ ((11 : ℝ) : ℂ)).re := by
  have hz : riemannZeta (((11 : ℝ) : ℂ) - 11) = ((-1 / 2 : ℝ) : ℂ) := by
    rw [show ((11 : ℝ) : ℂ) - 11 = 0 by norm_num, riemannZeta_zero]
    push_cast
    ring
  rw [zExt_ofReal, Complex.ofReal_re, hz, Complex.ofReal_re]
  ring

/-- At `s = 8`: `ζ(-3) = 1/120`. -/
theorem zExt_eight_re (h : ℕ) :
    (zExt h ((8 : ℝ) : ℂ)).re =
      546 / 691 * (riemannZeta ((8 : ℝ) : ℂ)).re +
        (24 * (h : ℝ) - 65520 / 691) * (LSeries τℂ ((8 : ℝ) : ℂ)).re := by
  have hz : riemannZeta (((8 : ℝ) : ℂ) - 11) = ((1 / 120 : ℝ) : ℂ) := by
    rw [show ((8 : ℝ) : ℂ) - 11 = -3 by norm_num, riemannZeta_neg_three_eq]
    push_cast
    ring
  rw [zExt_ofReal, Complex.ofReal_re, hz, Complex.ofReal_re]
  ring

lemma zeta_eight_bounds :
    1 ≤ (riemannZeta ((8 : ℝ) : ℂ)).re ∧ (riemannZeta ((8 : ℝ) : ℂ)).re ≤ 1 + 1 / 64 := by
  have h := riemannZeta_nat_re_bounds (k := 8) (by norm_num)
  rw [show ((8 : ℕ) : ℂ) = ((8 : ℝ) : ℂ) by norm_num] at h
  norm_num at h ⊢
  exact h

lemma zeta_ten_bounds :
    1 ≤ (riemannZeta ((10 : ℝ) : ℂ)).re ∧ (riemannZeta ((10 : ℝ) : ℂ)).re ≤ 1 + 1 / 256 := by
  have h := riemannZeta_nat_re_bounds (k := 10) (by norm_num)
  rw [show ((10 : ℕ) : ℂ) = ((10 : ℝ) : ℂ) by norm_num] at h
  norm_num at h ⊢
  exact h

lemma zeta_eleven_bounds :
    1 ≤ (riemannZeta ((11 : ℝ) : ℂ)).re ∧ (riemannZeta ((11 : ℝ) : ℂ)).re ≤ 1 + 1 / 512 := by
  have h := riemannZeta_nat_re_bounds (k := 11) (by norm_num)
  rw [show ((11 : ℕ) : ℂ) = ((11 : ℝ) : ℂ) by norm_num] at h
  norm_num at h ⊢
  exact h

/-! ## The signs -/

/-- `zExt h 10 < 0` for `h ≤ 4`. -/
theorem zExt_ten_neg {h : ℕ} (hh : h ≤ 4) : (zExt h ((10 : ℝ) : ℂ)).re < 0 := by
  rw [zExt_ten_re]
  obtain ⟨hz1, -⟩ := zeta_ten_bounds
  obtain ⟨hL1, hL2⟩ := LSeries_tau_re_bounds_of_nine (x := 10) (by norm_num)
  have hc : 24 * (h : ℝ) - 65520 / 691 ≤ 816 / 691 := by
    have : (h : ℝ) ≤ 4 := by exact_mod_cast hh
    linarith
  nlinarith [mul_nonneg (sub_nonneg.mpr hc) (by linarith : (0 : ℝ) ≤ (LSeries τℂ ((10 : ℝ) : ℂ)).re)]

/-- `zExt h 10 > 0` for `h ≥ 5`. -/
theorem zExt_ten_pos {h : ℕ} (hh : 5 ≤ h) : 0 < (zExt h ((10 : ℝ) : ℂ)).re := by
  rw [zExt_ten_re]
  obtain ⟨-, hz2⟩ := zeta_ten_bounds
  obtain ⟨hL1, hL2⟩ := LSeries_tau_re_bounds_of_nine (x := 10) (by norm_num)
  have hc : 17400 / 691 ≤ 24 * (h : ℝ) - 65520 / 691 := by
    have : (5 : ℝ) ≤ h := by exact_mod_cast hh
    linarith
  nlinarith [mul_le_mul hc hL1 (by norm_num) (by linarith)]

/-- `zExt h 11 < 0` for `h ≤ 5`. -/
theorem zExt_eleven_neg {h : ℕ} (hh : h ≤ 5) : (zExt h ((11 : ℝ) : ℂ)).re < 0 := by
  rw [zExt_eleven_re]
  obtain ⟨hz1, -⟩ := zeta_eleven_bounds
  obtain ⟨hL1, hL2⟩ := LSeries_tau_re_bounds_of_nine (x := 11) (by norm_num)
  have hc : 24 * (h : ℝ) - 65520 / 691 ≤ 17400 / 691 := by
    have : (h : ℝ) ≤ 5 := by exact_mod_cast hh
    linarith
  nlinarith [mul_nonneg (sub_nonneg.mpr hc) (by linarith : (0 : ℝ) ≤ (LSeries τℂ ((11 : ℝ) : ℂ)).re)]

/-- `zExt h 11 > 0` for `h ≥ 6`. -/
theorem zExt_eleven_pos {h : ℕ} (hh : 6 ≤ h) : 0 < (zExt h ((11 : ℝ) : ℂ)).re := by
  rw [zExt_eleven_re]
  obtain ⟨-, hz2⟩ := zeta_eleven_bounds
  have hL1 := LSeries_tau_eleven_re
  have hc : 33984 / 691 ≤ 24 * (h : ℝ) - 65520 / 691 := by
    have : (6 : ℝ) ≤ h := by exact_mod_cast hh
    linarith
  nlinarith [mul_le_mul hc hL1 (by norm_num) (by linarith)]

/-- `zExt h 8 < 0` for `h ≤ 3`. -/
theorem zExt_eight_neg {h : ℕ} (hh : h ≤ 3) : (zExt h ((8 : ℝ) : ℂ)).re < 0 := by
  rw [zExt_eight_re]
  obtain ⟨-, hz2⟩ := zeta_eight_bounds
  have hL1 := LSeries_tau_eight_re
  have hc : 24 * (h : ℝ) - 65520 / 691 ≤ -(15768 / 691) := by
    have : (h : ℝ) ≤ 3 := by exact_mod_cast hh
    linarith
  nlinarith [mul_le_mul_of_nonneg_left hL1 (by linarith : (0 : ℝ) ≤ -(24 * (h : ℝ) - 65520 / 691))]

/-- **`zExt h 10 < 0` exactly for `h ≤ 4`.** -/
theorem zExt_ten_neg_iff (h : ℕ) : (zExt h ((10 : ℝ) : ℂ)).re < 0 ↔ h ≤ 4 := by
  refine ⟨fun hneg => ?_, zExt_ten_neg⟩
  by_contra hh
  have := zExt_ten_pos (h := h) (by omega)
  linarith

/-- **`zExt h 11 < 0` exactly for `h ≤ 5`.** -/
theorem zExt_eleven_neg_iff (h : ℕ) : (zExt h ((11 : ℝ) : ℂ)).re < 0 ↔ h ≤ 5 := by
  refine ⟨fun hneg => ?_, zExt_eleven_neg⟩
  by_contra hh
  have := zExt_eleven_pos (h := h) (by omega)
  linarith

/-- **For `h ≤ 3` the values at 8, 9, 10, 11 are negative.** -/
theorem zExt_neg_of_le_three {h : ℕ} (hh : h ≤ 3) :
    (zExt h ((8 : ℝ) : ℂ)).re < 0 ∧ (zExt h ((9 : ℝ) : ℂ)).re < 0 ∧
      (zExt h ((10 : ℝ) : ℂ)).re < 0 ∧ (zExt h ((11 : ℝ) : ℂ)).re < 0 :=
  ⟨zExt_eight_neg hh, zExt_nine_neg hh, zExt_ten_neg (by omega), zExt_eleven_neg (by omega)⟩

/-! ## The zeros -/

lemma continuousOn_zExt_re (h : ℕ) {a b : ℝ} (ha : 7 < a) (hb : b < 12) :
    ContinuousOn (fun x : ℝ => (zExt h (x : ℂ)).re) (Set.Icc a b) := by
  intro x hx
  have hx7 : 7 < ((x : ℂ)).re := by rw [Complex.ofReal_re]; linarith [hx.1]
  have hx12 : (x : ℂ) ≠ 12 := by
    intro e
    have e' : x = 12 := by exact_mod_cast e
    linarith [hx.2]
  have hc : ContinuousAt (zExt h) (x : ℂ) := (differentiableAt_zExt h hx7 hx12).continuousAt
  have hc2 : ContinuousAt (fun y : ℝ => zExt h (y : ℂ)) x :=
    ContinuousAt.comp (f := fun y : ℝ => (y : ℂ)) hc Complex.continuous_ofReal.continuousAt
  exact (Complex.continuous_re.continuousAt.comp hc2).continuousWithinAt

/-- A sign change of `zExt h` between two real points of `(7, 12)` gives a real zero between
them. -/
theorem zExt_zero_between (h : ℕ) {a b : ℝ} (ha : 7 < a) (hab : a ≤ b) (hb : b < 12)
    (hpos : 0 < (zExt h (a : ℂ)).re) (hneg : (zExt h (b : ℂ)).re < 0) :
    ∃ x : ℝ, a < x ∧ x < b ∧ zExt h (x : ℂ) = 0 := by
  have hcont := continuousOn_zExt_re h ha hb
  have hmem : (0 : ℝ) ∈ Set.Icc ((fun x : ℝ => (zExt h (x : ℂ)).re) b)
      ((fun x : ℝ => (zExt h (x : ℂ)).re) a) := ⟨hneg.le, hpos.le⟩
  obtain ⟨x, hx, hgx⟩ := intermediate_value_Icc' hab hcont hmem
  have hgx' : (zExt h (x : ℂ)).re = 0 := hgx
  have hxa : a < x := by
    rcases eq_or_lt_of_le hx.1 with e | e
    · exfalso
      rw [← e] at hgx'
      linarith
    · exact e
  have hxb : x < b := by
    rcases eq_or_lt_of_le hx.2 with e | e
    · exfalso
      rw [e] at hgx'
      linarith
    · exact e
  exact ⟨x, hxa, hxb,
    Complex.ext (by rw [hgx', Complex.zero_re]) (by rw [zExt_ofReal_im, Complex.zero_im])⟩

/-- A positive value at a real point `a` of `(7, 12)` gives a real zero in `(a, 12)`, because
`zExt h` is negative to the left of the pole at 12. -/
theorem zExt_zero_before_twelve (h : ℕ) {a : ℝ} (ha : 7 < a) (ha12 : a < 12)
    (hpos : 0 < (zExt h (a : ℂ)).re) :
    ∃ x : ℝ, a < x ∧ x < 12 ∧ zExt h (x : ℂ) = 0 := by
  obtain ⟨x₁, hx₁, hxa⟩ := ((eventually_zExt_re_neg h).and (Ioo_mem_nhdsLT ha12)).exists
  obtain ⟨x, h1, h2, h3⟩ := zExt_zero_between h ha hxa.1.le hxa.2 hpos hx₁
  exact ⟨x, h1, h2.trans hxa.2, h3⟩

/-- **Coxeter number 4: a real zero in `(9, 10)`.** -/
theorem zExt_four_real_zero : ∃ x : ℝ, 9 < x ∧ x < 10 ∧ zExt 4 (x : ℂ) = 0 :=
  zExt_zero_between 4 (by norm_num) (by norm_num) (by norm_num)
    (zExt_nine_pos (le_refl 4)) (zExt_ten_neg (le_refl 4))

/-- **Coxeter number 5: a real zero in `(10, 11)`.** -/
theorem zExt_five_real_zero : ∃ x : ℝ, 10 < x ∧ x < 11 ∧ zExt 5 (x : ℂ) = 0 :=
  zExt_zero_between 5 (by norm_num) (by norm_num) (by norm_num)
    (zExt_ten_pos (le_refl 5)) (zExt_eleven_neg (le_refl 5))

/-- **Coxeter number at least 6: a real zero in `(11, 12)`.** -/
theorem zExt_ge_six_real_zero {h : ℕ} (hh : 6 ≤ h) :
    ∃ x : ℝ, 11 < x ∧ x < 12 ∧ zExt h (x : ℂ) = 0 :=
  zExt_zero_before_twelve h (by norm_num) (by norm_num) (zExt_eleven_pos hh)

/-! ## The rows of the table -/

/-- **H71 for the rows of the table.** With `h` the Coxeter number of the row, `zExt h` has a real
zero in `(9, 10)` if `h = 4`, in `(10, 11)` if `h = 5`, in `(11, 12)` if `h ≥ 6`. -/
theorem niemeier_real_zero_interval (r : RootfulNiemeierType) :
    (r.coxeterNumber = 4 → ∃ x : ℝ, 9 < x ∧ x < 10 ∧ zExt r.coxeterNumber (x : ℂ) = 0) ∧
    (r.coxeterNumber = 5 → ∃ x : ℝ, 10 < x ∧ x < 11 ∧ zExt r.coxeterNumber (x : ℂ) = 0) ∧
    (6 ≤ r.coxeterNumber → ∃ x : ℝ, 11 < x ∧ x < 12 ∧ zExt r.coxeterNumber (x : ℂ) = 0) :=
  ⟨fun e => by rw [e]; exact zExt_four_real_zero,
    fun e => by rw [e]; exact zExt_five_real_zero, fun hh => zExt_ge_six_real_zero hh⟩

/-- Any analytic continuation of the Dirichlet series of the lattice to `{Re s > 7, s ≠ 12}` is
`zExt h` there. -/
theorem continuation_eqOn_zExt (r : RootfulNiemeierType) {G : ℂ → ℂ}
    (hG : AnalyticOnNhd ℂ G {s : ℂ | 7 < s.re ∧ s ≠ 12})
    (hGL : ∀ s : ℂ, 12 < s.re →
      G s = LSeries (fun n : ℕ => (r.lattice.representationNumber (2 * n) : ℂ)) s) :
    Set.EqOn G (zExt r.coxeterNumber) {s : ℂ | 7 < s.re ∧ s ≠ 12} := by
  have h13 : (13 : ℂ) ∈ {s : ℂ | 7 < s.re ∧ s ≠ 12} := ⟨by norm_num, by norm_num⟩
  have hev : G =ᶠ[𝓝 (13 : ℂ)] zExt r.coxeterNumber := by
    have hopen : IsOpen {s : ℂ | 12 < s.re} := isOpen_lt continuous_const Complex.continuous_re
    filter_upwards [hopen.mem_nhds (show (13 : ℂ) ∈ {s : ℂ | 12 < s.re} by norm_num)] with s hs
    rw [hGL s hs, niemeier_LSeries_eq_zExt r hs]
  exact hG.eqOn_of_preconnected_of_eventuallyEq (analyticOnNhd_zExt _)
    isPreconnected_domain h13 hev

/-- **H71 for any analytic continuation.** If `G` is analytic on `{Re s > 7, s ≠ 12}` and is the
Dirichlet series of the lattice of the row `r` for `Re s > 12`, then `G` has a real zero in
`(9, 10)` if the Coxeter number is 4, in `(10, 11)` if it is 5, in `(11, 12)` if it is at least
6. -/
theorem niemeier_any_continuation_real_zero_interval (r : RootfulNiemeierType) {G : ℂ → ℂ}
    (hG : AnalyticOnNhd ℂ G {s : ℂ | 7 < s.re ∧ s ≠ 12})
    (hGL : ∀ s : ℂ, 12 < s.re →
      G s = LSeries (fun n : ℕ => (r.lattice.representationNumber (2 * n) : ℂ)) s) :
    (r.coxeterNumber = 4 → ∃ x : ℝ, 9 < x ∧ x < 10 ∧ G (x : ℂ) = 0) ∧
    (r.coxeterNumber = 5 → ∃ x : ℝ, 10 < x ∧ x < 11 ∧ G (x : ℂ) = 0) ∧
    (6 ≤ r.coxeterNumber → ∃ x : ℝ, 11 < x ∧ x < 12 ∧ G (x : ℂ) = 0) := by
  have heq := continuation_eqOn_zExt r hG hGL
  have key : ∀ {a b : ℝ}, 7 < a → b ≤ 12 →
      (∃ x : ℝ, a < x ∧ x < b ∧ zExt r.coxeterNumber (x : ℂ) = 0) →
      ∃ x : ℝ, a < x ∧ x < b ∧ G (x : ℂ) = 0 := by
    intro a b ha hb ⟨x, h1, h2, h3⟩
    have hmem : (x : ℂ) ∈ {s : ℂ | 7 < s.re ∧ s ≠ 12} := by
      refine ⟨by rw [Complex.ofReal_re]; linarith, fun e => ?_⟩
      have e' : x = 12 := by exact_mod_cast e
      linarith
    exact ⟨x, h1, h2, by rw [heq hmem, h3]⟩
  obtain ⟨h4, h5, h6⟩ := niemeier_real_zero_interval r
  exact ⟨fun e => key (by norm_num) (by norm_num) (h4 e),
    fun e => key (by norm_num) (by norm_num) (h5 e),
    fun e => key (by norm_num) (by norm_num) (h6 e)⟩

/-- One row of the table has Coxeter number 4 (`A₃⁸`). -/
theorem card_coxeter_eq_four :
    (Finset.univ.filter fun r : RootfulNiemeierType => r.coxeterNumber = 4).card = 1 := by
  decide

/-- One row of the table has Coxeter number 5 (`A₄⁶`). -/
theorem card_coxeter_eq_five :
    (Finset.univ.filter fun r : RootfulNiemeierType => r.coxeterNumber = 5).card = 1 := by
  decide

/-- 19 rows of the table have Coxeter number at least 6. -/
theorem card_coxeter_ge_six :
    (Finset.univ.filter fun r : RootfulNiemeierType => 6 ≤ r.coxeterNumber).card = 19 := by
  decide

end DualScale.Niemeier

open DualScale.Niemeier in
#print axioms riemannZeta_neg_one_eq
open DualScale.Niemeier in
#print axioms riemannZeta_neg_three_eq
open DualScale.Niemeier in
#print axioms riemannZeta_nat_re_bounds
open DualScale.Niemeier in
#print axioms norm_LSeries_tau_sub_two_terms_le
open DualScale.Niemeier in
#print axioms LSeries_tau_eleven_re
open DualScale.Niemeier in
#print axioms LSeries_tau_eight_re
open DualScale.Niemeier in
#print axioms zExt_ten_re
open DualScale.Niemeier in
#print axioms zExt_eleven_re
open DualScale.Niemeier in
#print axioms zExt_eight_re
open DualScale.Niemeier in
#print axioms zExt_ten_neg_iff
open DualScale.Niemeier in
#print axioms zExt_eleven_neg_iff
open DualScale.Niemeier in
#print axioms zExt_neg_of_le_three
open DualScale.Niemeier in
#print axioms zExt_zero_between
open DualScale.Niemeier in
#print axioms zExt_four_real_zero
open DualScale.Niemeier in
#print axioms zExt_five_real_zero
open DualScale.Niemeier in
#print axioms zExt_ge_six_real_zero
open DualScale.Niemeier in
#print axioms niemeier_real_zero_interval
open DualScale.Niemeier in
#print axioms niemeier_any_continuation_real_zero_interval
open DualScale.Niemeier in
#print axioms card_coxeter_eq_four
open DualScale.Niemeier in
#print axioms card_coxeter_eq_five
open DualScale.Niemeier in
#print axioms card_coxeter_ge_six
