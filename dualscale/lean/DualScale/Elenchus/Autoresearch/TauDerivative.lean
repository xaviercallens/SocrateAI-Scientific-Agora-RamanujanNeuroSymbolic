import DualScale.Elenchus.Autoresearch.Tau691Corollaries

/-!
# `θΔ = E₂Δ` and the full congruences `τ(n) ≡ nσ₁(n) (mod 5)`, `τ(n) ≡ nσ₃(n) (mod 7)`

Classical results (Ramanujan, "On certain arithmetical functions", 1916). Nothing here is new
mathematics; the value is the kernel check.

## Route

The usual proof goes through Ramanujan's differential system for `E₂, E₄, E₆`, which Mathlib
does not have as statements on `q`-expansions. This file avoids it. Only one derivative identity
is needed, and it is purely formal: the logarithmic derivative of the product
`Δ = X ∏ (1 - Xⁿ)^24`,

  `θΔ = E₂ Δ`, with `θ = X d/dX` and `E₂ = 1 - 24 ∑ σ₁(n) Xⁿ` (`theta_tauSeries`).

Together with `1728 Δ = E₄³ - E₆²` (`Tau691.deltaIdentity`), `E₄² = E₈` (`Tau691.e8Identity`) and
Fermat's little theorem on divisor sums:

* mod 5: `E₄ ≡ 1`, `E₆ ≡ E₂`, so `3Δ ≡ 1 - E₂²`. Applying `θ` and cancelling `E₂` gives
  `3Δ ≡ -2 θE₂`, that is `Δ ≡ θ ∑ σ₁(n) Xⁿ`.
* mod 7: `E₆ ≡ 1`, `E₄² = E₈ ≡ E₂`, so `6Δ ≡ E₄³ - 1`. Applying `θ` and cancelling `E₄²` gives
  `6Δ ≡ 3 θE₄`, that is `Δ ≡ θ ∑ σ₃(n) Xⁿ`.

## Main statements

* `theta_pentagonal`: `θ ∏(1 - Xⁿ) = -(∑ σ₁(n) Xⁿ) ∏(1 - Xⁿ)`.
* `theta_tauSeries`: `θΔ = E₂Δ`.
* `tau_recurrence`: `n τ(n) = τ(n) - 24 ∑_{i+j=n} σ₁(i) τ(j)`.
* `tau_sub_one_dvd`: `24 ∣ (n - 1) τ(n)`; hence `tau_even` (`8 ∣ τ(2n)`), `tau_mod3_two`
  (`3 ∣ τ(3n + 2)`) and `tau_mod24`.
* `tau_mod5_full`: `5 ∣ τ(n) - n σ₁(n)` for all `n`.
* `tau_mod7_full`: `7 ∣ τ(n) - n σ₃(n)` for all `n`.

## What is NOT proved

`τ(n) ≡ n² σ₁(n) (mod 3)` for `n ≡ 1 (mod 3)` is not proved in this file: modulo 3 all of
`E₂, E₄, E₆` reduce to `1` and `1728 ≡ 0`, so the identities above carry no information; the
classical proof needs the differential system with its denominators. For `n ≢ 1 (mod 3)` the left
side vanishes (`TauCongruences.tau_mod3`, `tau_mod3_two`); that `σ₁(n)` also vanishes modulo 3
when `n ≡ 2 (mod 3)` is not proved here.

Proved elsewhere: `tau_mod36` in `dualscale/lean-niemeier/Niemeier/Ramanujan.lean` gives
`36 ∣ τ(n) - n² σ₁(n)` for every `n`. It is in a separate package because it needs Ramanujan's
differential equations for `E₂, E₄, E₆`, which a newer Mathlib provides and this toolchain does
not.

No custom axiom, no unfinished proof.
-/

open PowerSeries Filter Topology
open scoped PowerSeries.WithPiTopology

namespace DualScale.Elenchus.Autoresearch.TauDerivative

open DualScale.Elenchus.Autoresearch.TauCongruences
open DualScale.Elenchus.Autoresearch.Tau691
open DualScale.Elenchus.LostNotebook.RogersRamanujan (geo one_sub_X_pow_mul_geo)

/-! ## The Euler operator `θ = X d/dX` -/

section Theta
variable {R : Type*} [CommRing R]

/-- The Euler operator `θ = X d/dX` on formal power series: `θ(∑ aₙ Xⁿ) = ∑ n aₙ Xⁿ`. -/
noncomputable def theta (f : R⟦X⟧) : R⟦X⟧ := PowerSeries.mk fun n => (n : R) * coeff n f

@[simp] lemma coeff_theta (n : ℕ) (f : R⟦X⟧) : coeff n (theta f) = (n : R) * coeff n f :=
  coeff_mk _ _

lemma theta_add (f g : R⟦X⟧) : theta (f + g) = theta f + theta g := by
  ext n; simp [mul_add]

lemma theta_sub (f g : R⟦X⟧) : theta (f - g) = theta f - theta g := by
  ext n; simp [mul_sub]

lemma theta_C (a : R) : theta (C a) = 0 := by
  ext n
  rw [coeff_theta, coeff_C]
  split_ifs with h <;> simp [h]

lemma theta_one : theta (1 : R⟦X⟧) = 0 := by
  rw [← map_one (C (R := R))]; exact theta_C 1

/-- Leibniz rule. -/
lemma theta_mul (f g : R⟦X⟧) : theta (f * g) = theta f * g + f * theta g := by
  ext n
  simp only [coeff_theta, coeff_mul, map_add, Finset.mul_sum]
  rw [← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun p hp => ?_
  have h : p.1 + p.2 = n := Finset.HasAntidiagonal.mem_antidiagonal.mp hp
  rw [← h]; push_cast; ring

lemma theta_C_mul (a : R) (f : R⟦X⟧) : theta (C a * f) = C a * theta f := by
  rw [theta_mul, theta_C]; ring

lemma theta_sq (f : R⟦X⟧) : theta (f ^ 2) = 2 * f * theta f := by
  rw [pow_two, theta_mul]; ring

lemma theta_cube (f : R⟦X⟧) : theta (f ^ 3) = 3 * f ^ 2 * theta f := by
  rw [pow_succ, theta_mul, theta_sq]; ring

lemma theta_pow_succ (f : R⟦X⟧) (n : ℕ) :
    theta (f ^ (n + 1)) = ((n : R⟦X⟧) + 1) * f ^ n * theta f := by
  induction n with
  | zero => simp
  | succ n ih => rw [pow_succ, theta_mul, ih]; push_cast; ring

lemma theta_X : theta (X : R⟦X⟧) = X := by
  ext n
  rw [coeff_theta, coeff_X]
  split_ifs with h <;> simp [h]

lemma theta_X_pow (d : ℕ) : theta ((X : R⟦X⟧) ^ d) = C (d : R) * X ^ d := by
  ext n
  rw [coeff_theta, coeff_C_mul, coeff_X_pow]
  split_ifs with h
  · rw [h]
  · simp

lemma theta_map {S : Type*} [CommRing S] (φ : R →+* S) (f : R⟦X⟧) :
    theta (PowerSeries.map φ f) = PowerSeries.map φ (theta f) := by
  ext n; simp

end Theta

/-! ## Logarithmic derivative of the Euler product -/

/-- Finite Euler product `∏_{1 ≤ d ≤ k} (1 - X^d)`. -/
noncomputable def Q (k : ℕ) : ℤ⟦X⟧ := ∏ d ∈ Finset.Ico 1 (k + 1), (1 - X ^ d)

/-- `∑_{1 ≤ d ≤ k} d (X^d + X^{2d} + ⋯)`, the truncated Lambert series of `∑ σ₁(n) Xⁿ`. -/
noncomputable def T (k : ℕ) : ℤ⟦X⟧ := ∑ d ∈ Finset.Ico 1 (k + 1), C (d : ℤ) * (geo d - 1)

lemma theta_factor (d : ℕ) (hd : 1 ≤ d) :
    theta (1 - X ^ d : ℤ⟦X⟧) = -((1 - X ^ d) * (C (d : ℤ) * (geo d - 1))) := by
  have h := one_sub_X_pow_mul_geo d hd
  rw [theta_sub, theta_one, theta_X_pow, zero_sub]
  linear_combination (C (d : ℤ)) * h

lemma theta_Q (k : ℕ) : theta (Q k) = -(Q k * T k) := by
  induction k with
  | zero => simp [Q, T, theta_one]
  | succ k ih =>
    have hQ : Q (k + 1) = Q k * (1 - X ^ (k + 1)) :=
      Finset.prod_Ico_succ_top (by omega) _
    have hT : T (k + 1) = T k + C ((k + 1 : ℕ) : ℤ) * (geo (k + 1) - 1) :=
      Finset.sum_Ico_succ_top (by omega) _
    rw [hQ, hT, theta_mul, ih, theta_factor (k + 1) (by omega)]
    ring

lemma coeff_T (k j : ℕ) (hj : j ≤ k) :
    coeff j (T k) = ((ArithmeticFunction.sigma 1 j : ℕ) : ℤ) := by
  rw [T, map_sum, ArithmeticFunction.sigma_one_apply, Nat.cast_sum]
  have hsub : Nat.divisors j ⊆ Finset.Ico 1 (k + 1) := by
    intro d hd
    rw [Nat.mem_divisors] at hd
    rw [Finset.mem_Ico]
    have h1 := Nat.le_of_dvd (Nat.pos_of_ne_zero hd.2) hd.1
    have h2 := Nat.pos_of_dvd_of_pos hd.1 (Nat.pos_of_ne_zero hd.2)
    omega
  rw [← Finset.sum_subset hsub]
  · refine Finset.sum_congr rfl fun d hd => ?_
    rw [Nat.mem_divisors] at hd
    rw [coeff_C_mul, map_sub, coeff_one]
    simp only [geo, coeff_mk]
    simp [hd.1, hd.2]
  · intro d _ hnd
    rw [Nat.mem_divisors] at hnd
    rw [coeff_C_mul, map_sub, coeff_one]
    simp only [geo, coeff_mk]
    by_cases hj0 : j = 0
    · subst hj0; simp
    · have : ¬ d ∣ j := fun h => hnd ⟨h, hj0⟩
      simp [this, hj0]

lemma tendsto_Q : Tendsto Q atTop (𝓝 (pentagonalSeries ℤ)) := by
  have h := (PowerSeries.WithPiTopology.hasProd_one_sub_X_pow ℤ).tendsto_prod_nat
  refine Tendsto.congr (fun k => ?_) h
  rw [Q, Finset.prod_Ico_eq_prod_range, Nat.add_sub_cancel]
  exact Finset.prod_congr rfl fun i _ => by rw [add_comm]

lemma tendsto_T : Tendsto T atTop (𝓝 (sigmaSeries 1)) := by
  rw [PowerSeries.WithPiTopology.tendsto_iff_coeff_tendsto]
  intro j
  refine Tendsto.congr' ?_ tendsto_const_nhds
  filter_upwards [eventually_ge_atTop j] with k hk
  rw [coeff_T k j hk, coeff_sigmaSeries]

/-- **Logarithmic derivative of the Euler product**:
`θ ∏(1 - Xⁿ) = -(∑ σ₁(n) Xⁿ) ∏(1 - Xⁿ)`. -/
theorem theta_pentagonal :
    theta (pentagonalSeries ℤ) = -(pentagonalSeries ℤ * sigmaSeries 1) := by
  have h1 : Tendsto (fun k => theta (Q k)) atTop (𝓝 (theta (pentagonalSeries ℤ))) := by
    have hQ := tendsto_Q
    rw [PowerSeries.WithPiTopology.tendsto_iff_coeff_tendsto] at hQ ⊢
    intro n
    simp only [coeff_theta]
    exact tendsto_const_nhds.mul (hQ n)
  have h2 : Tendsto (fun k => theta (Q k)) atTop
      (𝓝 (-(pentagonalSeries ℤ * sigmaSeries 1))) :=
    Tendsto.congr (fun k => (theta_Q k).symm) (tendsto_Q.mul tendsto_T).neg
  exact tendsto_nhds_unique h1 h2

/-- `E₂ = 1 - 24 ∑ σ₁(n) Xⁿ` as an integer power series. -/
noncomputable def E2 : ℤ⟦X⟧ := 1 - (24 : ℤ) • sigmaSeries 1

lemma coeff_zero_E2 : coeff 0 E2 = 1 := by
  rw [E2, map_sub, coeff_zsmul', coeff_sigmaSeries]; simp

/-- **`θΔ = E₂Δ`**, as formal power series over `ℤ`. -/
theorem theta_tauSeries : theta tauSeries = E2 * tauSeries := by
  have h := theta_pow_succ (pentagonalSeries ℤ) 23
  rw [show (23 : ℕ) + 1 = 24 from rfl] at h
  rw [tauSeries, theta_mul, theta_X, h, theta_pentagonal, E2, zsmul_eq_mul]
  push_cast
  ring

/-- The classical recurrence for `τ`: `n τ(n) = τ(n) - 24 ∑_{i+j=n} σ₁(i) τ(j)`. -/
theorem tau_recurrence (n : ℕ) :
    (n : ℤ) * tau n = tau n - 24 * ∑ p ∈ Finset.HasAntidiagonal.antidiagonal n,
      ((ArithmeticFunction.sigma 1 p.1 : ℕ) : ℤ) * tau p.2 := by
  have h := congrArg (coeff n) theta_tauSeries
  rw [coeff_theta, E2, sub_mul, one_mul, map_sub, zsmul_eq_mul, mul_assoc] at h
  have h24 : coeff n (((24 : ℤ) : ℤ⟦X⟧) * (sigmaSeries 1 * tauSeries)) =
      24 * coeff n (sigmaSeries 1 * tauSeries) := by
    rw [← zsmul_eq_mul, coeff_zsmul', smul_eq_mul]
  rw [h24, coeff_mul] at h
  simp only [coeff_sigmaSeries] at h
  exact h

/-! ## The recurrence modulo 24 -/

/-- `24 ∣ (n - 1) τ(n)` for every `n`: the recurrence read modulo 24. -/
theorem tau_sub_one_dvd (n : ℕ) : (24 : ℤ) ∣ ((n : ℤ) - 1) * tau n :=
  ⟨-∑ p ∈ Finset.HasAntidiagonal.antidiagonal n,
      ((ArithmeticFunction.sigma 1 p.1 : ℕ) : ℤ) * tau p.2, by
    linear_combination tau_recurrence n⟩

/-- `8 ∣ τ(n)` for even `n`. -/
theorem tau_even (n : ℕ) : (8 : ℤ) ∣ tau (2 * n) := by
  have h8 : (8 : ℤ) ∣ (((2 * n : ℕ) : ℤ) - 1) * tau (2 * n) :=
    Dvd.dvd.trans ⟨3, by norm_num⟩ (tau_sub_one_dvd (2 * n))
  have hc : IsCoprime ((2 : ℤ) ^ 3) (((2 * n : ℕ) : ℤ) - 1) :=
    IsCoprime.pow_left ⟨n, -1, by push_cast; ring⟩
  rw [show ((2 : ℤ) ^ 3) = 8 by norm_num] at hc
  exact hc.dvd_of_dvd_mul_left h8

/-- `3 ∣ τ(n)` for `n ≡ 2 (mod 3)`. With `TauCongruences.tau_mod3` (the case `3 ∣ n`) this is
the vanishing part of `τ(n) ≡ n² σ₁(n) (mod 3)`. -/
theorem tau_mod3_two (n : ℕ) : (3 : ℤ) ∣ tau (3 * n + 2) := by
  have h3 : (3 : ℤ) ∣ (((3 * n + 2 : ℕ) : ℤ) - 1) * tau (3 * n + 2) :=
    Dvd.dvd.trans ⟨8, by norm_num⟩ (tau_sub_one_dvd (3 * n + 2))
  have hc : IsCoprime (3 : ℤ) (((3 * n + 2 : ℕ) : ℤ) - 1) := ⟨-n, 1, by push_cast; ring⟩
  exact hc.dvd_of_dvd_mul_left h3

/-- `24 ∣ τ(n)` when `n` is even and `n ≢ 1 (mod 3)`. -/
theorem tau_mod24 (n : ℕ) (h2 : n % 2 = 0) (h3 : n % 3 ≠ 1) : (24 : ℤ) ∣ tau n := by
  have h8 : (8 : ℤ) ∣ tau n := by
    have h := tau_even (n / 2)
    rwa [show 2 * (n / 2) = n by omega] at h
  have h3' : (3 : ℤ) ∣ tau n := by
    rcases (by omega : n % 3 = 0 ∨ n % 3 = 2) with h | h
    · have h' := tau_mod3 (n / 3)
      rwa [show 3 * (n / 3) = n by omega] at h'
    · have h' := tau_mod3_two (n / 3)
      rwa [show 3 * (n / 3) + 2 = n by omega] at h'
  have hc : IsCoprime (8 : ℤ) 3 := ⟨-1, 3, by norm_num⟩
  rw [show (24 : ℤ) = 8 * 3 by norm_num]
  exact hc.mul_dvd h8 h3'

/-- Negative control: `τ(1) = 1`, so neither hypothesis of `tau_mod24` can be dropped for
`n = 1` (odd, and `≡ 1 (mod 3)`). -/
theorem neg_ctrl_mod24 : ¬ (24 : ℤ) ∣ tau 1 := by
  rw [tau_one]; decide

/-! ## Reduction modulo a prime -/

/-- Reduction of integer power series modulo `p`. -/
noncomputable abbrev red (p : ℕ) : ℤ⟦X⟧ →+* (ZMod p)⟦X⟧ :=
  PowerSeries.map (Int.castRingHom (ZMod p))

lemma red_zsmul (p : ℕ) (c : ℤ) (f : ℤ⟦X⟧) : red p (c • f) = C (c : ZMod p) * red p f := by
  ext n
  rw [coeff_C_mul, coeff_map, coeff_map, coeff_zsmul', smul_eq_mul]
  simp

/-- Fermat: `σ_p ≡ σ₁ (mod p)`. -/
lemma red_sigma_pow_card (p : ℕ) [Fact p.Prime] :
    red p (sigmaSeries p) = red p (sigmaSeries 1) := by
  ext n
  rw [coeff_map, coeff_map, coeff_sigmaSeries, coeff_sigmaSeries,
    ArithmeticFunction.sigma_apply, ArithmeticFunction.sigma_apply]
  simp only [eq_intCast]
  push_cast
  exact Finset.sum_congr rfl fun d _ => by rw [ZMod.pow_card, pow_one]

lemma theta_red_tau (p : ℕ) : theta (red p tauSeries) = red p E2 * red p tauSeries := by
  rw [theta_map, theta_tauSeries, map_mul]

lemma coeff_zero_red (p : ℕ) (f : ℤ⟦X⟧) (h : coeff 0 f = 1) : coeff 0 (red p f) = 1 := by
  rw [coeff_map, h, map_one]

lemma red_ne_zero (p : ℕ) [Fact p.Prime] (f : ℤ⟦X⟧) (h : coeff 0 f = 1) : red p f ≠ 0 := by
  intro h0
  have h1 := coeff_zero_red p f h
  rw [h0, map_zero] at h1
  exact zero_ne_one h1

instance : Fact (Nat.Prime 5) := ⟨by norm_num⟩
instance : Fact (Nat.Prime 7) := ⟨by norm_num⟩

/-! ## Modulo 5 -/

lemma red_E4_five : red 5 E4 = 1 := by
  rw [E4, map_add, map_one, red_zsmul, show ((240 : ℤ) : ZMod 5) = 0 by decide, map_zero,
    zero_mul, add_zero]

lemma red_E6_five : red 5 E6 = red 5 E2 := by
  rw [E6, E2, map_sub, map_sub, red_zsmul, red_zsmul, red_sigma_pow_card 5,
    show ((504 : ℤ) : ZMod 5) = ((24 : ℤ) : ZMod 5) by decide]

lemma red_delta_five : C (3 : ZMod 5) * red 5 tauSeries = 1 - red 5 E2 ^ 2 := by
  have h0 : (1728 : ℤ) • tauSeries = E4 ^ 3 - E6 ^ 2 := deltaIdentity
  have h := congrArg (red 5) h0
  rw [red_zsmul, map_sub, map_pow, map_pow, red_E4_five, red_E6_five, one_pow,
    show ((1728 : ℤ) : ZMod 5) = 3 by decide] at h
  exact h

/-- The algebra of the mod 5 case: `3D = 1 - e²` and `θD = eD` force `D = θe`. -/
lemma alg_five (D e : (ZMod 5)⟦X⟧) (hA : C (3 : ZMod 5) * D = 1 - e ^ 2)
    (hB : theta D = e * D) (he0 : e ≠ 0) : D = theta e := by
  have hθA : C (3 : ZMod 5) * theta D = -(2 * e * theta e) := by
    have := congrArg theta hA
    rwa [theta_C_mul, theta_sub, theta_one, theta_sq, zero_sub] at this
  have key : C (3 : ZMod 5) * D + 2 * theta e = 0 := by
    have : e * (C (3 : ZMod 5) * D + 2 * theta e) = 0 := by
      rw [hB] at hθA; linear_combination hθA
    exact (mul_eq_zero.mp this).resolve_left he0
  have hc1 : C (2 : ZMod 5) * C 3 = 1 := by
    rw [← map_mul, show (2 : ZMod 5) * 3 = 1 by decide, map_one]
  have hc2 : C (2 : ZMod 5) * 2 = -1 := by
    rw [← map_ofNat (C (R := ZMod 5)) 2, ← map_mul, show (2 : ZMod 5) * 2 = -1 by decide,
      map_neg, map_one]
  linear_combination (C (2 : ZMod 5)) * key - D * hc1 - theta e * hc2

/-- `Δ ≡ θ ∑ σ₁(n) Xⁿ (mod 5)`. -/
theorem red_tau_five : red 5 tauSeries = theta (red 5 (sigmaSeries 1)) := by
  have h := alg_five (red 5 tauSeries) (red 5 E2) red_delta_five (theta_red_tau 5)
    (red_ne_zero 5 E2 coeff_zero_E2)
  have he1 : red 5 E2 = 1 + red 5 (sigmaSeries 1) := by
    rw [E2, map_sub, map_one, red_zsmul, show ((24 : ℤ) : ZMod 5) = -1 by decide, map_neg,
      map_one]
    ring
  rw [h, he1, theta_add, theta_one, zero_add]

/-- **Ramanujan's congruence `τ(n) ≡ n σ₁(n) (mod 5)`**, for every `n`. -/
theorem tau_mod5_full (n : ℕ) :
    (5 : ℤ) ∣ tau n - n * ((ArithmeticFunction.sigma 1 n : ℕ) : ℤ) := by
  have h := congrArg (coeff n) red_tau_five
  rw [coeff_theta, coeff_map, coeff_map, coeff_sigmaSeries] at h
  have h5 : ((tau n - n * ((ArithmeticFunction.sigma 1 n : ℕ) : ℤ) : ℤ) : ZMod 5) = 0 := by
    push_cast
    rw [sub_eq_zero]
    simpa [tau] using h
  exact_mod_cast (ZMod.intCast_zmod_eq_zero_iff_dvd _ 5).mp h5

/-! ## Modulo 7 -/

lemma red_E6_seven : red 7 E6 = 1 := by
  rw [E6, map_sub, map_one, red_zsmul, show ((504 : ℤ) : ZMod 7) = 0 by decide, map_zero,
    zero_mul, sub_zero]

lemma red_E4_seven : red 7 E4 = 1 + C (2 : ZMod 7) * red 7 (sigmaSeries 3) := by
  rw [E4, map_add, map_one, red_zsmul, show ((240 : ℤ) : ZMod 7) = 2 by decide]

lemma red_E4_sq_seven : red 7 E4 ^ 2 = red 7 E2 := by
  rw [← map_pow, e8Identity, E2, map_add, map_sub, map_one, red_zsmul, red_zsmul,
    red_sigma_pow_card 7, show ((480 : ℤ) : ZMod 7) = 4 by decide,
    show ((24 : ℤ) : ZMod 7) = -4 by decide, map_neg]
  ring

lemma red_delta_seven : C (6 : ZMod 7) * red 7 tauSeries = red 7 E4 ^ 3 - 1 := by
  have h0 : (1728 : ℤ) • tauSeries = E4 ^ 3 - E6 ^ 2 := deltaIdentity
  have h := congrArg (red 7) h0
  rw [red_zsmul, map_sub, map_pow, map_pow, red_E6_seven, one_pow,
    show ((1728 : ℤ) : ZMod 7) = 6 by decide] at h
  exact h

/-- The algebra of the mod 7 case: `6D = a³ - 1` and `θD = a²D` force `6D = 3θa`. -/
lemma alg_seven (D a : (ZMod 7)⟦X⟧) (hA : C (6 : ZMod 7) * D = a ^ 3 - 1)
    (hB : theta D = a ^ 2 * D) (ha0 : a ≠ 0) : C (6 : ZMod 7) * D - 3 * theta a = 0 := by
  have hθA : C (6 : ZMod 7) * theta D = 3 * a ^ 2 * theta a := by
    have := congrArg theta hA
    rwa [theta_C_mul, theta_sub, theta_one, theta_cube, sub_zero] at this
  have : a ^ 2 * (C (6 : ZMod 7) * D - 3 * theta a) = 0 := by
    rw [hB] at hθA; linear_combination hθA
  exact (mul_eq_zero.mp this).resolve_left (pow_ne_zero 2 ha0)

/-- `Δ ≡ θ ∑ σ₃(n) Xⁿ (mod 7)`. -/
theorem red_tau_seven : red 7 tauSeries = theta (red 7 (sigmaSeries 3)) := by
  have hB : theta (red 7 tauSeries) = red 7 E4 ^ 2 * red 7 tauSeries := by
    rw [red_E4_sq_seven]; exact theta_red_tau 7
  have key := alg_seven (red 7 tauSeries) (red 7 E4) red_delta_seven hB
    (red_ne_zero 7 E4 coeff_zero_E4)
  have hθa : theta (red 7 E4) = C (2 : ZMod 7) * theta (red 7 (sigmaSeries 3)) := by
    rw [red_E4_seven, theta_add, theta_one, zero_add, theta_C_mul]
  have hc1 : C (6 : ZMod 7) * C 6 = 1 := by
    rw [← map_mul, show (6 : ZMod 7) * 6 = 1 by decide, map_one]
  have hc2 : C (6 : ZMod 7) * (3 * C 2) = 1 := by
    rw [← map_ofNat (C (R := ZMod 7)) 3, ← map_mul, ← map_mul,
      show (6 : ZMod 7) * (3 * 2) = 1 by decide, map_one]
  linear_combination (C (6 : ZMod 7)) * key + (3 * C (6 : ZMod 7)) * hθa
    - red 7 tauSeries * hc1 + theta (red 7 (sigmaSeries 3)) * hc2

/-- **Ramanujan's congruence `τ(n) ≡ n σ₃(n) (mod 7)`**, for every `n`. -/
theorem tau_mod7_full (n : ℕ) :
    (7 : ℤ) ∣ tau n - n * ((ArithmeticFunction.sigma 3 n : ℕ) : ℤ) := by
  have h := congrArg (coeff n) red_tau_seven
  rw [coeff_theta, coeff_map, coeff_map, coeff_sigmaSeries] at h
  have h7 : ((tau n - n * ((ArithmeticFunction.sigma 3 n : ℕ) : ℤ) : ℤ) : ZMod 7) = 0 := by
    push_cast
    rw [sub_eq_zero]
    simpa [tau] using h
  exact_mod_cast (ZMod.intCast_zmod_eq_zero_iff_dvd _ 7).mp h7

/-! ## Controls -/

lemma sigma_one_two : ArithmeticFunction.sigma 1 2 = 3 := by
  rw [ArithmeticFunction.sigma_apply, Nat.Prime.divisors Nat.prime_two]; decide

lemma sigma_three_two : ArithmeticFunction.sigma 3 2 = 9 := by
  rw [ArithmeticFunction.sigma_apply, Nat.Prime.divisors Nat.prime_two]; decide

/-- Negative control: the weight cannot be exchanged. `τ(2) - 2 σ₃(2) = -42` is not divisible
by 5. -/
theorem neg_ctrl_five :
    ¬ (5 : ℤ) ∣ tau 2 - (2 : ℕ) * ((ArithmeticFunction.sigma 3 2 : ℕ) : ℤ) := by
  rw [tau_two, sigma_three_two]; decide

/-- Negative control: `τ(2) - 2 σ₁(2) = -30` is not divisible by 7. -/
theorem neg_ctrl_seven :
    ¬ (7 : ℤ) ∣ tau 2 - (2 : ℕ) * ((ArithmeticFunction.sigma 1 2 : ℕ) : ℤ) := by
  rw [tau_two, sigma_one_two]; decide

end DualScale.Elenchus.Autoresearch.TauDerivative
