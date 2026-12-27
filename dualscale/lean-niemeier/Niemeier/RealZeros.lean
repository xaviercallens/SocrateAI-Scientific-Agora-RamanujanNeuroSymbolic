/-
Real zeros of the Dirichlet series of the Niemeier lattices with roots, to the left of the
abscissa of convergence: the series continues analytically to `Re s > 7` (one pole, at 12), and
for a Coxeter number `h ≥ 4` the continuation has a real zero in `(9, 12)`.
-/
import Niemeier.Zeros
import Mathlib.NumberTheory.Harmonic.ZetaAsymp

/-!
# A real zero in `(9, 12)` for 21 of the 23 Niemeier lattices with roots

`Z_N(s) = ∑ r_N(2m) m^{-s}` converges for `Re s > 12` only. For `Re s > 12`
(`niemeier_LSeries`, `Niemeier/Frustrated.lean`)

`Z_N(s) = (65520/691) ζ(s) ζ(s - 11) + (24 h - 65520/691) L(Δ, s)`.

The right-hand side, `zExt h s`, makes sense for `Re s > 7`: `ζ` is Mathlib's `riemannZeta`,
defined on all of `ℂ`, and `L(Δ, s) = ∑ τ(n) n^{-s}` converges absolutely for `Re s > 7`
(FrustratedOptimality, from the Hecke bound).

## What is proved

* `analyticOnNhd_zExt`: `zExt h` is analytic on `{Re s > 7, s ≠ 12}`.
* `niemeier_LSeries_eq_zExt`, `leech_LSeries_eq_zExt`: it is `Z_N` for `Re s > 12`
  (`h = 0` for the Leech lattice).
* `norm_LSeries_tau_sub_one_le_of_nine`: `‖L(Δ, s) - 1‖ ≤ 3/5` for `Re s ≥ 9`; hence
  `L(Δ, s) ≠ 0` there (`LSeries_tau_ne_zero_of_nine`), which extends `LSeries_tau_ne_zero`
  of `Niemeier/Zeros.lean` from `Re s ≥ 12` to `Re s ≥ 9`.
* `zExt_nine_re`: at `s = 9` the zeta term vanishes, because `ζ(-2) = 0`:
  `zExt h 9 = (24 h - 65520/691) L(Δ, 9)`, which has the sign of `24 h - 65520/691`.
  That number is positive exactly when `h ≥ 4` (`65520/691 = 94.8…`, `24 · 3 = 72`).
* `eventually_zExt_re_neg`: `zExt h x < 0` for real `x < 12` close to 12 (the pole of
  `ζ(s - 11)` at `s = 12`, with `ζ(12) > 0`).
* `zExt_real_zero`: for `h ≥ 4` there is a real `x`, `9 < x < 12`, with `zExt h x = 0`.
* `niemeier_any_continuation_real_zero`: the same statement without `zExt`. If `G` is analytic
  on `{Re s > 7, s ≠ 12}` and equals `Z_N` for `Re s > 12`, and the Coxeter number of `N` is at
  least 4, then `G` has a real zero in `(9, 12)`. The domain is connected
  (`isPreconnected_domain`), so `G = zExt h` there.
* `card_coxeter_ge_four`: 21 of the 23 rows of the table have `h ≥ 4`; the two others are
  `A₁²⁴` (`h = 2`) and `A₂¹²` (`h = 3`).
* `zExt_nine_neg`: for `h ≤ 3` (Leech, `A₁²⁴`, `A₂¹²`) the value at 9 is negative, like the
  values near 12: the argument above gives no zero.

## What is NOT proved

* No zero of `Z_N` for `Re s > 12` in this file. Two zeros of the series of `A₁²⁴` in
  `Re s > 12` are certified in `Niemeier/ComplexZero.lean` (near `12.366 + 14.008 i` and
  `12.100 + 168.991 i`).
* No real zero for `A₁²⁴` and `A₂¹²`, and no zero of any kind for `A₂¹²`. A floating-point scan
  of `(7, 12)` shows no sign change for `h = 0, 2, 3`; this is not proved.
* Uniqueness of the real zero in `(9, 12)`, and its location (floating point: `9.29…` for
  `h = 4`, `11.91…` for `h = 46`).
* Nothing for `Re s ≤ 7`: that needs the analytic continuation of `L(Δ, s)`, which is not used.

No custom axiom, no unfinished proof.
-/

open PowerSeries LSeries Filter Topology

namespace DualScale.Niemeier

open DualScale.Elenchus.Autoresearch.TauCongruences
open DualScale.Elenchus.Autoresearch.Tau691
open TauCeti TauCeti.IntegralLattice

local notation "τℂ" => FrustratedOptimality.Leech.tau

/-- `(65520/691) ζ(s) ζ(s - 11) + (24 h - 65520/691) L(Δ, s)`: the Dirichlet series of a Niemeier
lattice of Coxeter number `h` for `Re s > 12`, and its analytic continuation to `Re s > 7`. -/
noncomputable def zExt (h : ℕ) (s : ℂ) : ℂ :=
  65520 / 691 * (riemannZeta s * riemannZeta (s - 11)) +
    (24 * (h : ℂ) - 65520 / 691) * LSeries τℂ s

/-- For `Re s > 12`, `zExt h` is the Dirichlet series of the lattice. -/
theorem niemeier_LSeries_eq_zExt (r : RootfulNiemeierType) {s : ℂ} (hs : 12 < s.re) :
    LSeries (fun n : ℕ => (r.lattice.representationNumber (2 * n) : ℂ)) s =
      zExt r.coxeterNumber s :=
  niemeier_LSeries r hs

/-- For `Re s > 12`, `zExt 0` is the Dirichlet series of the Leech lattice. -/
theorem leech_LSeries_eq_zExt {s : ℂ} (hs : 12 < s.re) :
    LSeries (fun n : ℕ => (leechLattice.representationNumber (2 * n) : ℂ)) s = zExt 0 s := by
  rw [← FrustratedOptimality.Leech.LSeries_leechCoeff_eq_representationNumber,
    FrustratedOptimality.Leech.leech_LSeries_eq_zeta_sub_tau hs, zExt]
  push_cast
  ring

/-! ## Analyticity -/

lemma abscissa_tau_le : abscissaOfAbsConv τℂ ≤ (7 : ℝ) :=
  abscissaOfAbsConv_le_of_forall_lt_LSeriesSummable fun y hy =>
    FrustratedOptimality.Leech.tau_LSeriesSummable (by simpa using hy)

lemma differentiableAt_LSeries_tau {s : ℂ} (hs : 7 < s.re) :
    DifferentiableAt ℂ (LSeries τℂ) s := by
  have h : abscissaOfAbsConv τℂ < s.re := lt_of_le_of_lt abscissa_tau_le (by exact_mod_cast hs)
  exact (LSeries_analyticOnNhd τℂ s h).differentiableAt

theorem differentiableAt_zExt (h : ℕ) {s : ℂ} (hs : 7 < s.re) (h12 : s ≠ 12) :
    DifferentiableAt ℂ (zExt h) s := by
  have h1 : s ≠ 1 := fun e => by rw [e] at hs; norm_num at hs
  have h2 : s - 11 ≠ 1 := fun e => h12 (by linear_combination e)
  have hz1 : DifferentiableAt ℂ riemannZeta s := differentiableAt_riemannZeta h1
  have hz2 : DifferentiableAt ℂ (fun w : ℂ => riemannZeta (w - 11)) s :=
    (differentiableAt_riemannZeta h2).comp s (differentiableAt_id.sub_const 11)
  exact ((hz1.mul hz2).const_mul _).add ((differentiableAt_LSeries_tau hs).const_mul _)

/-- **`zExt h` is analytic on `{Re s > 7, s ≠ 12}`.** -/
theorem analyticOnNhd_zExt (h : ℕ) : AnalyticOnNhd ℂ (zExt h) {s : ℂ | 7 < s.re ∧ s ≠ 12} := by
  have e : {s : ℂ | 7 < s.re ∧ s ≠ 12} = {s : ℂ | 7 < s.re} ∩ {12}ᶜ := by
    ext s; simp
  refine DifferentiableOn.analyticOnNhd
    (fun s hs => (differentiableAt_zExt h hs.1 hs.2).differentiableWithinAt) ?_
  rw [e]
  exact (isOpen_lt continuous_const Complex.continuous_re).inter isOpen_compl_singleton

/-- The domain `{Re s > 7, s ≠ 12}` is connected: it is the union of four convex sets. -/
theorem isPreconnected_domain : IsPreconnected {s : ℂ | 7 < s.re ∧ s ≠ 12} := by
  have hA : IsPreconnected ({s : ℂ | 7 < s.re} ∩ {s : ℂ | 0 < s.im}) :=
    ((convex_halfSpace_re_gt 7).inter (convex_halfSpace_im_gt 0)).isPreconnected
  have hB : IsPreconnected {s : ℂ | 12 < s.re} := (convex_halfSpace_re_gt 12).isPreconnected
  have hC : IsPreconnected ({s : ℂ | 7 < s.re} ∩ {s : ℂ | s.im < 0}) :=
    ((convex_halfSpace_re_gt 7).inter (convex_halfSpace_im_lt 0)).isPreconnected
  have hD : IsPreconnected ({s : ℂ | 7 < s.re} ∩ {s : ℂ | s.re < 12}) :=
    ((convex_halfSpace_re_gt 7).inter (convex_halfSpace_re_lt 12)).isPreconnected
  have hAB : IsPreconnected
      (({s : ℂ | 7 < s.re} ∩ {s : ℂ | 0 < s.im}) ∪ {s : ℂ | 12 < s.re}) :=
    IsPreconnected.union' ⟨13 + Complex.I, ⟨by norm_num, by norm_num⟩, by norm_num⟩ hA hB
  have hABC : IsPreconnected
      ((({s : ℂ | 7 < s.re} ∩ {s : ℂ | 0 < s.im}) ∪ {s : ℂ | 12 < s.re}) ∪
        ({s : ℂ | 7 < s.re} ∩ {s : ℂ | s.im < 0})) :=
    IsPreconnected.union'
      ⟨13 - Complex.I, Or.inr (by norm_num), ⟨by norm_num, by norm_num⟩⟩ hAB hC
  have hABCD : IsPreconnected
      (((({s : ℂ | 7 < s.re} ∩ {s : ℂ | 0 < s.im}) ∪ {s : ℂ | 12 < s.re}) ∪
        ({s : ℂ | 7 < s.re} ∩ {s : ℂ | s.im < 0})) ∪
          ({s : ℂ | 7 < s.re} ∩ {s : ℂ | s.re < 12})) :=
    IsPreconnected.union'
      ⟨8 - Complex.I, Or.inr ⟨by norm_num, by norm_num⟩, ⟨by norm_num, by norm_num⟩⟩ hABC hD
  convert hABCD using 1
  ext s
  simp only [Set.mem_ofPred_eq, Set.mem_union, Set.mem_inter_iff]
  constructor
  · rintro ⟨h7, hne⟩
    by_cases h1 : 0 < s.im
    · exact Or.inl (Or.inl (Or.inl ⟨h7, h1⟩))
    by_cases h2 : s.im < 0
    · exact Or.inl (Or.inr ⟨h7, h2⟩)
    have him : s.im = 0 := le_antisymm (not_lt.mp h1) (not_lt.mp h2)
    rcases lt_trichotomy s.re 12 with h | h | h
    · exact Or.inr ⟨h7, h⟩
    · exact absurd (Complex.ext (by simpa using h) (by simpa using him)) hne
    · exact Or.inl (Or.inl (Or.inr h))
  · rintro (((⟨h7, h⟩ | h) | ⟨h7, h⟩) | ⟨h7, h⟩)
    · exact ⟨h7, fun e => by rw [e] at h; norm_num at h⟩
    · exact ⟨by linarith, fun e => by rw [e] at h; norm_num at h⟩
    · exact ⟨h7, fun e => by rw [e] at h; norm_num at h⟩
    · exact ⟨h7, fun e => by rw [e] at h; norm_num at h⟩

/-! ## Real values on the real axis -/

lemma eq_ofReal_re {z : ℂ} (h : z.im = 0) : z = (z.re : ℂ) :=
  Complex.ext (by simp) (by simp [h])

lemma riemannZeta_ofReal_im (x : ℝ) : (riemannZeta (x : ℂ)).im = 0 := by
  have h := riemannZeta_conj (x : ℂ)
  rw [Complex.conj_ofReal] at h
  have h2 := congrArg Complex.im h
  rw [Complex.conj_im] at h2
  linarith

lemma term_tau_ofReal (x : ℝ) (n : ℕ) :
    term τℂ (x : ℂ) n = ((if n = 0 then 0 else (tau n : ℝ) / (n : ℝ) ^ x : ℝ) : ℂ) := by
  rcases eq_or_ne n 0 with rfl | hn
  · simp
  · rw [term_of_ne_zero hn, frustrated_tau]
    simp only [hn, ↓reduceIte]
    rw [Complex.ofReal_div, Complex.ofReal_cpow (Nat.cast_nonneg n)]
    simp

lemma LSeries_tau_ofReal_im (x : ℝ) : (LSeries τℂ (x : ℂ)).im = 0 := by
  have h : LSeries τℂ (x : ℂ) =
      ((∑' n : ℕ, (if n = 0 then 0 else (tau n : ℝ) / (n : ℝ) ^ x) : ℝ) : ℂ) := by
    rw [Complex.ofReal_tsum]
    exact tsum_congr fun n => term_tau_ofReal x n
  rw [h, Complex.ofReal_im]

/-- On the real axis `zExt h` is real. -/
lemma zExt_ofReal (h : ℕ) (x : ℝ) :
    zExt h (x : ℂ) =
      ((65520 / 691 * ((riemannZeta (x : ℂ)).re * (riemannZeta ((x : ℂ) - 11)).re) +
        (24 * (h : ℝ) - 65520 / 691) * (LSeries τℂ (x : ℂ)).re : ℝ) : ℂ) := by
  have e : ((x : ℂ) - 11) = ((x - 11 : ℝ) : ℂ) := by simp
  have h1 := eq_ofReal_re (riemannZeta_ofReal_im x)
  have h2 := eq_ofReal_re (riemannZeta_ofReal_im (x - 11))
  rw [← e] at h2
  have h3 := eq_ofReal_re (LSeries_tau_ofReal_im x)
  rw [zExt]
  conv_lhs => rw [h1, h2, h3]
  push_cast
  ring

lemma zExt_ofReal_im (h : ℕ) (x : ℝ) : (zExt h (x : ℂ)).im = 0 := by
  rw [zExt_ofReal, Complex.ofReal_im]

/-! ## `L(Δ, s)` for `Re s ≥ 9` -/

theorem tail_step_cube {m : ℝ} (hm : 0 < m) :
    1 / (m + 1) ^ 3 ≤ 1 / (2 * m ^ 2) - 1 / (2 * (m + 1) ^ 2) := by
  have h1 : (0 : ℝ) < m + 1 := by linarith
  have e : 1 / (2 * m ^ 2) - 1 / (2 * (m + 1) ^ 2) =
      (2 * m + 1) / (2 * m ^ 2 * (m + 1) ^ 2) := by
    field_simp
    ring
  rw [e, div_le_div_iff₀ (by positivity) (by positivity)]
  nlinarith [mul_nonneg (sq_nonneg (m + 1)) (by linarith : (0 : ℝ) ≤ 3 * m + 1)]

/-- `‖L(Δ, s) - 1‖ ≤ 3/5` for `Re s ≥ 9`. -/
theorem norm_LSeries_tau_sub_one_le_of_nine {s : ℂ} (hs : 9 ≤ s.re) :
    ‖LSeries τℂ s - 1‖ ≤ 3 / 5 := by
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
  set g : ℕ → ℝ := fun i => 6 / 5 * (1 / (2 * ((i : ℝ) + 1) ^ 2)) with hg
  have h : ∀ i ∈ Finset.range M, ‖term τℂ s (i + 2)‖ ≤ g i - g (i + 1) := by
    intro i _
    have hn : i + 2 ≠ 0 := by omega
    have hx : (1 : ℝ) ≤ ((i + 2 : ℕ) : ℝ) := by exact_mod_cast (by omega : 1 ≤ i + 2)
    have hx0 : (0 : ℝ) < ((i + 2 : ℕ) : ℝ) := lt_of_lt_of_le one_pos hx
    have h1 : ‖term τℂ s (i + 2)‖ ≤ 6 / 5 * (1 / ((i + 2 : ℕ) : ℝ) ^ 3) := by
      rw [term_of_ne_zero hn, norm_div, Complex.norm_natCast_cpow_of_pos (by omega)]
      have hp : ((i + 2 : ℕ) : ℝ) ^ (9 : ℕ) ≤ ((i + 2 : ℕ) : ℝ) ^ s.re := by
        rw [← Real.rpow_natCast]
        exact Real.rpow_le_rpow_of_exponent_le hx (by exact_mod_cast hs)
      refine (div_le_div₀ (by positivity)
        (FrustratedOptimality.Leech.norm_tau_le (n := i + 2) (by omega)) (by positivity)
        hp).trans_eq ?_
      have : ((i + 2 : ℕ) : ℝ) ≠ 0 := hx0.ne'
      field_simp
    have h2 := tail_step_cube (m := (i : ℝ) + 1) (by positivity)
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
  have h00 : g 0 = 3 / 5 := by
    simp only [hg, Nat.cast_zero, zero_add]
    norm_num
  linarith

/-- **`L(Δ, s) ≠ 0` for `Re s ≥ 9`.** -/
theorem LSeries_tau_ne_zero_of_nine {s : ℂ} (hs : 9 ≤ s.re) : LSeries τℂ s ≠ 0 := by
  intro h0
  have h := norm_LSeries_tau_sub_one_le_of_nine hs
  rw [h0, zero_sub, _root_.norm_neg, norm_one] at h
  norm_num at h

lemma LSeries_tau_nine_re : 2 / 5 ≤ (LSeries τℂ ((9 : ℝ) : ℂ)).re := by
  have h := norm_LSeries_tau_sub_one_le_of_nine (s := ((9 : ℝ) : ℂ)) (by simp)
  have h2 := (Complex.abs_re_le_norm (LSeries τℂ ((9 : ℝ) : ℂ) - 1)).trans h
  rw [Complex.sub_re, Complex.one_re] at h2
  linarith [(abs_le.mp h2).1]

/-! ## The two signs -/

/-- At `s = 9` the zeta term vanishes (`ζ(-2) = 0`). -/
theorem zExt_nine_re (h : ℕ) :
    (zExt h ((9 : ℝ) : ℂ)).re =
      (24 * (h : ℝ) - 65520 / 691) * (LSeries τℂ ((9 : ℝ) : ℂ)).re := by
  have hz : riemannZeta (((9 : ℝ) : ℂ) - 11) = 0 := by
    have h0 := riemannZeta_neg_two_mul_nat_add_one 0
    rw [show ((9 : ℝ) : ℂ) - 11 = -2 * (((0 : ℕ) : ℂ) + 1) by norm_num]
    exact h0
  rw [zExt_ofReal, Complex.ofReal_re, hz, Complex.zero_re, mul_zero, mul_zero, zero_add]

/-- For `h ≥ 4` the value at 9 is positive. -/
theorem zExt_nine_pos {h : ℕ} (hh : 4 ≤ h) : 0 < (zExt h ((9 : ℝ) : ℂ)).re := by
  rw [zExt_nine_re]
  have hc : (0 : ℝ) < 24 * (h : ℝ) - 65520 / 691 := by
    have : (4 : ℝ) ≤ h := by exact_mod_cast hh
    linarith
  exact mul_pos hc (lt_of_lt_of_le (by norm_num) LSeries_tau_nine_re)

/-- For `h ≤ 3` the value at 9 is negative. -/
theorem zExt_nine_neg {h : ℕ} (hh : h ≤ 3) : (zExt h ((9 : ℝ) : ℂ)).re < 0 := by
  rw [zExt_nine_re]
  have hc : 24 * (h : ℝ) - 65520 / 691 < 0 := by
    have : (h : ℝ) ≤ 3 := by exact_mod_cast hh
    linarith
  exact mul_neg_of_neg_of_pos hc (lt_of_lt_of_le (by norm_num) LSeries_tau_nine_re)

/-- `zExt h x < 0` for real `x < 12` close to 12: `(s - 12) zExt h s → (65520/691) ζ(12) > 0`. -/
theorem eventually_zExt_re_neg (h : ℕ) : ∀ᶠ x : ℝ in 𝓝[<] 12, (zExt h (x : ℂ)).re < 0 := by
  have hζ12 : ContinuousAt riemannZeta 12 :=
    (differentiableAt_riemannZeta (by norm_num)).continuousAt
  have hL12 : ContinuousAt (LSeries τℂ) 12 :=
    (differentiableAt_LSeries_tau (by norm_num)).continuousAt
  have hres : Tendsto (fun s : ℂ => (s - 12) * riemannZeta (s - 11)) (𝓝[≠] 12) (𝓝 1) := by
    have hmap : Tendsto (fun s : ℂ => s - 11) (𝓝[≠] 12) (𝓝[≠] 1) := by
      refine tendsto_nhdsWithin_of_tendsto_nhds_of_eventually_within _ ?_ ?_
      · have h0 : Tendsto (fun s : ℂ => s - 11) (𝓝 12) (𝓝 1) :=
          (continuous_id.sub continuous_const).tendsto' 12 1 (by norm_num)
        exact h0.mono_left nhdsWithin_le_nhds
      · filter_upwards [self_mem_nhdsWithin] with s hs
        simp only [Set.mem_compl_iff, Set.mem_singleton_iff] at hs ⊢
        exact fun e => hs (by linear_combination e)
    refine Tendsto.congr (fun s => ?_) (riemannZeta_residue_one.comp hmap)
    simp only [Function.comp_apply]
    ring
  have hF : Tendsto (fun s : ℂ => (s - 12) * zExt h s) (𝓝[≠] 12)
      (𝓝 (65520 / 691 * riemannZeta 12)) := by
    have h1 : Tendsto riemannZeta (𝓝[≠] 12) (𝓝 (riemannZeta 12)) :=
      hζ12.tendsto.mono_left nhdsWithin_le_nhds
    have h2 : Tendsto (LSeries τℂ) (𝓝[≠] 12) (𝓝 (LSeries τℂ 12)) :=
      hL12.tendsto.mono_left nhdsWithin_le_nhds
    have h3 : Tendsto (fun s : ℂ => s - 12) (𝓝[≠] 12) (𝓝 0) := by
      have h0 : Tendsto (fun s : ℂ => s - 12) (𝓝 12) (𝓝 0) :=
        (continuous_id.sub continuous_const).tendsto' 12 0 (by norm_num)
      exact h0.mono_left nhdsWithin_le_nhds
    have h4 := ((h1.mul hres).const_mul (65520 / 691 : ℂ)).add
      ((h3.mul h2).const_mul (24 * (h : ℂ) - 65520 / 691))
    have e : (65520 / 691 : ℂ) * (riemannZeta 12 * 1) +
        (24 * (h : ℂ) - 65520 / 691) * (0 * LSeries τℂ 12) = 65520 / 691 * riemannZeta 12 := by
      ring
    rw [e] at h4
    refine Tendsto.congr (fun s => ?_) h4
    rw [zExt]
    ring
  have hreal : Tendsto (fun x : ℝ => (x : ℂ)) (𝓝[<] 12) (𝓝[≠] 12) := by
    refine tendsto_nhdsWithin_of_tendsto_nhds_of_eventually_within _ ?_ ?_
    · have h0 : Tendsto (fun x : ℝ => (x : ℂ)) (𝓝 12) (𝓝 12) :=
        Complex.continuous_ofReal.tendsto' 12 12 (by norm_num)
      exact h0.mono_left nhdsWithin_le_nhds
    · filter_upwards [self_mem_nhdsWithin] with x hx
      simp only [Set.mem_compl_iff, Set.mem_singleton_iff]
      intro e
      have e' : x = 12 := by exact_mod_cast e
      exact (ne_of_lt hx) e'
  have hpos : 0 < ((65520 / 691 : ℂ) * riemannZeta 12).re := by
    have h12 := riemannZeta_re_pos_of_one_lt (x := 12) (by norm_num)
    have e : ((12 : ℝ) : ℂ) = 12 := by norm_num
    rw [e] at h12
    rw [show (65520 / 691 : ℂ) = ((65520 / 691 : ℝ) : ℂ) by norm_num, Complex.re_ofReal_mul]
    positivity
  have hG : Tendsto (fun x : ℝ => (((x : ℂ) - 12) * zExt h (x : ℂ)).re) (𝓝[<] 12)
      (𝓝 ((65520 / 691 : ℂ) * riemannZeta 12).re) :=
    (Complex.continuous_re.tendsto _).comp (hF.comp hreal)
  filter_upwards [hG.eventually (lt_mem_nhds hpos), self_mem_nhdsWithin] with x hx hx12
  have e1 : ((x : ℂ) - 12) = ((x - 12 : ℝ) : ℂ) := by simp
  rw [e1, Complex.re_ofReal_mul] at hx
  by_contra hneg
  have h0 : (x - 12) * (zExt h (x : ℂ)).re ≤ 0 :=
    mul_nonpos_of_nonpos_of_nonneg (by linarith [Set.mem_Iio.mp hx12]) (not_lt.mp hneg)
  linarith

/-! ## The real zero -/

/-- **For `h ≥ 4`, `zExt h` has a real zero in `(9, 12)`.** -/
theorem zExt_real_zero {h : ℕ} (hh : 4 ≤ h) :
    ∃ x : ℝ, 9 < x ∧ x < 12 ∧ zExt h (x : ℂ) = 0 := by
  obtain ⟨x₁, hx₁, hx9⟩ := ((eventually_zExt_re_neg h).and
    (Ioo_mem_nhdsLT (by norm_num : (9 : ℝ) < 12))).exists
  have hcont : ContinuousOn (fun x : ℝ => (zExt h (x : ℂ)).re) (Set.Icc 9 x₁) := by
    intro x hx
    have hx7 : 7 < ((x : ℂ)).re := by rw [Complex.ofReal_re]; linarith [hx.1]
    have hx12 : (x : ℂ) ≠ 12 := by
      intro e
      have e' : x = 12 := by exact_mod_cast e
      linarith [hx.2, hx9.2]
    have hc : ContinuousAt (zExt h) (x : ℂ) := (differentiableAt_zExt h hx7 hx12).continuousAt
    have hc2 : ContinuousAt (fun y : ℝ => zExt h (y : ℂ)) x :=
      ContinuousAt.comp (f := fun y : ℝ => (y : ℂ)) hc Complex.continuous_ofReal.continuousAt
    exact (Complex.continuous_re.continuousAt.comp hc2).continuousWithinAt
  have hpos := zExt_nine_pos hh
  have hmem : (0 : ℝ) ∈ Set.Icc ((fun x : ℝ => (zExt h (x : ℂ)).re) x₁)
      ((fun x : ℝ => (zExt h (x : ℂ)).re) 9) := ⟨hx₁.le, hpos.le⟩
  obtain ⟨x, hx, hgx⟩ := intermediate_value_Icc' hx9.1.le hcont hmem
  have hgx' : (zExt h (x : ℂ)).re = 0 := hgx
  have hx9' : 9 < x := by
    rcases eq_or_lt_of_le hx.1 with e | e
    · exfalso
      rw [← e] at hgx'
      linarith
    · exact e
  exact ⟨x, hx9', lt_of_le_of_lt hx.2 hx9.2,
    Complex.ext (by rw [hgx', Complex.zero_re]) (by rw [zExt_ofReal_im, Complex.zero_im])⟩

/-- **The 21 Niemeier lattices with Coxeter number at least 4**: `zExt h`, with `h` the Coxeter
number of the row, has a real zero in `(9, 12)`. This statement mentions the row only through
its Coxeter number; that `zExt h` is the continuation of the Dirichlet series of the lattice is
`analyticOnNhd_zExt` with `niemeier_LSeries_eq_zExt`. The statement that carries the lattice
itself is `niemeier_any_continuation_real_zero` below. -/
theorem niemeier_real_zero (r : RootfulNiemeierType) (hr : 4 ≤ r.coxeterNumber) :
    ∃ x : ℝ, 9 < x ∧ x < 12 ∧ zExt r.coxeterNumber (x : ℂ) = 0 :=
  zExt_real_zero hr

/-- **The same statement for any analytic continuation.** If `G` is analytic on
`{Re s > 7, s ≠ 12}` and is the Dirichlet series of the lattice for `Re s > 12`, and the Coxeter
number is at least 4, then `G` has a real zero in `(9, 12)`. -/
theorem niemeier_any_continuation_real_zero (r : RootfulNiemeierType)
    (hr : 4 ≤ r.coxeterNumber) {G : ℂ → ℂ}
    (hG : AnalyticOnNhd ℂ G {s : ℂ | 7 < s.re ∧ s ≠ 12})
    (hGL : ∀ s : ℂ, 12 < s.re →
      G s = LSeries (fun n : ℕ => (r.lattice.representationNumber (2 * n) : ℂ)) s) :
    ∃ x : ℝ, 9 < x ∧ x < 12 ∧ G (x : ℂ) = 0 := by
  have h13 : (13 : ℂ) ∈ {s : ℂ | 7 < s.re ∧ s ≠ 12} := ⟨by norm_num, by norm_num⟩
  have hev : G =ᶠ[𝓝 (13 : ℂ)] zExt r.coxeterNumber := by
    have hopen : IsOpen {s : ℂ | 12 < s.re} := isOpen_lt continuous_const Complex.continuous_re
    filter_upwards [hopen.mem_nhds (show (13 : ℂ) ∈ {s : ℂ | 12 < s.re} by norm_num)] with s hs
    rw [hGL s hs, niemeier_LSeries_eq_zExt r hs]
  have heq := hG.eqOn_of_preconnected_of_eventuallyEq (analyticOnNhd_zExt _)
    isPreconnected_domain h13 hev
  obtain ⟨x, h9, h12, hx⟩ := zExt_real_zero hr
  have hmem : (x : ℂ) ∈ {s : ℂ | 7 < s.re ∧ s ≠ 12} := by
    refine ⟨by rw [Complex.ofReal_re]; linarith, fun e => ?_⟩
    have e' : x = 12 := by exact_mod_cast e
    linarith
  exact ⟨x, h9, h12, by rw [heq hmem, hx]⟩

/-- 21 of the 23 rows of the table have Coxeter number at least 4. -/
theorem card_coxeter_ge_four :
    (Finset.univ.filter fun r : RootfulNiemeierType => 4 ≤ r.coxeterNumber).card = 21 := by
  decide

end DualScale.Niemeier

open DualScale.Niemeier in
#print axioms analyticOnNhd_zExt
open DualScale.Niemeier in
#print axioms isPreconnected_domain
open DualScale.Niemeier in
#print axioms norm_LSeries_tau_sub_one_le_of_nine
open DualScale.Niemeier in
#print axioms LSeries_tau_ne_zero_of_nine
open DualScale.Niemeier in
#print axioms zExt_nine_pos
open DualScale.Niemeier in
#print axioms zExt_nine_neg
open DualScale.Niemeier in
#print axioms eventually_zExt_re_neg
open DualScale.Niemeier in
#print axioms zExt_real_zero
open DualScale.Niemeier in
#print axioms niemeier_real_zero
open DualScale.Niemeier in
#print axioms niemeier_any_continuation_real_zero
open DualScale.Niemeier in
#print axioms card_coxeter_ge_four
