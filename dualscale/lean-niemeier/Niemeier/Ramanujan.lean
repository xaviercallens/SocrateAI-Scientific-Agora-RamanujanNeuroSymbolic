/-
Ramanujan's differential equations for `E₂`, `E₄`, `E₆` as identities of formal power
series with integer coefficients, and the congruence `τ(n) ≡ n² σ₁(n) (mod 36)`.
-/
import DualScale.Elenchus.Autoresearch.TauDerivative
import Mathlib.NumberTheory.ModularForms.RamanujanFormula

/-!
# Ramanujan's differential equations, formally, and `τ(n) ≡ n² σ₁(n) (mod 36)`

Write `θ = X d/dX`, `P = 1 - 24 ∑ σ₁(n) Xⁿ`, `Q = 1 + 240 ∑ σ₃(n) Xⁿ`,
`R = 1 - 504 ∑ σ₅(n) Xⁿ` (the formal series `TauDerivative.E2`, `E4`, `E6` of `../lean`).

## What is proved

* `ramanujan_E2`, `ramanujan_E4`, `ramanujan_E6`: in `ℤ⟦X⟧`,
  `12 θP + Q = P²`, `3 θQ + R = P Q`, `2 θR + Q² = P R`.
  Source: Mathlib's `Derivative.normalizedDerivOfComplex_E₂/E₄/E₆` (functions on the upper
  half-plane, Mathlib of November 2026). The step proved here is the passage from functions
  to coefficients: `D F (τ) = q f'(q)` for the cusp function `f` of `F`, every `q` of the
  punctured unit disc is a `𝕢 τ`, and two functions analytic at `0` that agree on a punctured
  neighbourhood have the same Taylor series.
* `tauSeries_eq`: `Δ = θ²(∑ σ₁(n) Xⁿ) + 36 · corr` for an explicit series `corr`.
  Proof: `Q = P² + 288 θA` and `R = P³ + 432 P θA - 864 θ²A` with `A = ∑ σ₁(n) Xⁿ`, then
  `1728 Δ = Q³ - R²` (`deltaIdentity`) is expanded by `ring`.
* `tauSeries_five_terms`: `Δ = P³ θ²A + 36 P² (θA)² + 13824 (θA)³ + 432 P θA θ²A - 432 (θ²A)²`.
* `tau_mod36`: `36 ∣ τ(n) - n² σ₁(n)` for every `n`. In particular `tau_mod3_full`:
  `3 ∣ τ(n) - n² σ₁(n)` for every `n`, including `n ≡ 1 (mod 3)`, the case that the vanishing
  argument of `TauDerivative.lean` does not reach.
* `neg_ctrl_72`: the modulus `72` fails at `n = 2` (perturbed statement).
* `sigma_one_convolution` (Besge, Glaisher) and `sigma_one_three_convolution` (Ramanujan):
  `12 ∑ σ₁(i) σ₁(j) = 5 σ₃(n) + σ₁(n) - 6 n σ₁(n)` and
  `240 ∑ σ₁(i) σ₃(j) = 21 σ₅(n) + 10 σ₃(n) - σ₁(n) - 30 n σ₃(n)`, sums over `i + j = n`.

## What is NOT proved

* Nothing modulo higher powers: the classical `τ(n) ≡ n² σ₇(n) (mod 27)` and the congruences
  modulo `2¹¹`, `3⁶`, `5³`, `7²` are not addressed.
* These are classical results (Ramanujan 1916 for the differential equations and the
  convolutions). No claim of novelty.

No custom axiom, no unfinished proof.
-/

open PowerSeries Filter Topology
open UpperHalfPlane hiding I σ
open scoped Manifold

namespace DualScale.Niemeier.Ramanujan

open DualScale.Elenchus.Autoresearch
open DualScale.Elenchus.Autoresearch.TauCongruences
open DualScale.Elenchus.Autoresearch.Tau691
open ModularForm EisensteinSeries MatrixGroups

local notation "𝕢" => Function.Periodic.qParam (1 : ℝ)

/-! ## Taylor series: sums, constants, derivatives -/

lemma taylor_add {φ ψ : ℂ → ℂ} (hφ : AnalyticAt ℂ φ 0) (hψ : AnalyticAt ℂ ψ 0) :
    taylor (φ + ψ) = taylor φ + taylor ψ := by
  ext m
  rw [map_add, coeff_taylor, coeff_taylor, coeff_taylor,
    iteratedDeriv_add hφ.contDiffAt hψ.contDiffAt, mul_add]

lemma taylor_const (c : ℂ) : taylor (fun _ : ℂ => c) = C c := by
  have h := taylor_eval (Polynomial.C c)
  simpa using h

lemma taylor_id : taylor (fun q : ℂ => q) = X := by
  have h := taylor_eval Polynomial.X
  simpa using h

lemma coeff_taylor_deriv (φ : ℂ → ℂ) (m : ℕ) :
    coeff m (taylor (deriv φ)) = ((m : ℂ) + 1) * coeff (m + 1) (taylor φ) := by
  rw [coeff_taylor, coeff_taylor, iteratedDeriv_succ', Nat.factorial_succ]
  have h2 : (m.factorial : ℂ) ≠ 0 := by exact_mod_cast m.factorial_ne_zero
  have h1 : ((m : ℂ) + 1) ≠ 0 := by exact_mod_cast Nat.succ_ne_zero m
  push_cast
  field_simp

/-- The Taylor series of `q ↦ q φ'(q)` is `θ` of the Taylor series of `φ`. -/
lemma taylor_theta {φ : ℂ → ℂ} (hφ : AnalyticAt ℂ φ 0) :
    taylor ((fun q : ℂ => q) * deriv φ) = TauDerivative.theta (taylor φ) := by
  have hid : AnalyticAt ℂ (fun q : ℂ => q) 0 := analyticAt_id
  rw [taylor_mul hid hφ.deriv, taylor_id]
  ext m
  rw [TauDerivative.theta, coeff_mk]
  cases m with
  | zero => simp
  | succ m => rw [coeff_succ_X_mul, coeff_taylor_deriv]; push_cast; ring

/-! ## Cusp functions -/

/-- What is used of a function on the upper half-plane: it has period `1` and its cusp
function is holomorphic on the open unit disc. -/
structure HasCusp (F : ℍ → ℂ) : Prop where
  per : Function.Periodic (F ∘ ofComplex) 1
  diff : ∀ {q : ℂ}, ‖q‖ < 1 → DifferentiableAt ℂ (cuspFunction 1 F) q
  ana : AnalyticAt ℂ (cuspFunction 1 F) 0

lemma hasCusp_E2 : HasCusp E2 :=
  ⟨E2_periodic,
    fun hq => differentiableAt_cuspFunction one_pos E2_periodic E2_mdifferentiable
      isBoundedAtImInfty_E2 hq,
    analyticAt_cuspFunction_zero one_pos E2_periodic E2_mdifferentiable isBoundedAtImInfty_E2⟩

lemma hasCusp_modularForm {k : ℤ} (f : ModularForm 𝒮ℒ k) : HasCusp f :=
  ⟨SlashInvariantFormClass.periodic_comp_ofComplex f one_mem_strictPeriods_SL,
    fun hq => ModularFormClass.differentiableAt_cuspFunction f one_pos one_mem_strictPeriods_SL hq,
    ModularFormClass.analyticAt_cuspFunction_zero f one_pos one_mem_strictPeriods_SL⟩

lemma HasCusp.apply {F : ℍ → ℂ} (hF : HasCusp F) (τ : ℍ) :
    cuspFunction 1 F (𝕢 τ) = F τ :=
  eq_cuspFunction τ one_ne_zero hF.per

lemma qExpansion_eq_taylor (F : ℍ → ℂ) : qExpansion 1 F = taylor (cuspFunction 1 F) := by
  ext m
  rw [qExpansion_coeff, coeff_taylor]

lemma hasDerivAt_qParam (z : ℂ) :
    HasDerivAt 𝕢 (𝕢 z * (2 * Real.pi * Complex.I)) z := by
  have h : HasDerivAt (fun w : ℂ => 2 * Real.pi * Complex.I * w / ((1 : ℝ) : ℂ))
      (2 * Real.pi * Complex.I) z := by
    have := ((hasDerivAt_id z).const_mul (2 * (Real.pi : ℂ) * Complex.I)).div_const
      (((1 : ℝ) : ℂ))
    simpa using this
  exact h.cexp

/-- The normalised derivative `D = (2πi)⁻¹ d/dτ` is `q d/dq` on the cusp function. -/
lemma HasCusp.D_apply {F : ℍ → ℂ} (hF : HasCusp F) (τ : ℍ) :
    Derivative.normalizedDerivOfComplex F τ =
      𝕢 τ * deriv (cuspFunction 1 F) (𝕢 τ) := by
  have hcomp : F ∘ ofComplex = cuspFunction 1 F ∘ 𝕢 := by
    funext z
    exact (Function.Periodic.eq_cuspFunction one_ne_zero hF.per z).symm
  have hq : ‖𝕢 (τ : ℂ)‖ < 1 := Function.Periodic.norm_qParam_lt_one one_pos τ.im_pos
  have hd : deriv (cuspFunction 1 F ∘ 𝕢) (τ : ℂ) =
      deriv (cuspFunction 1 F) (𝕢 τ) * (𝕢 τ * (2 * Real.pi * Complex.I)) :=
    ((hF.diff hq).hasDerivAt.comp (τ : ℂ) (hasDerivAt_qParam τ)).deriv
  rw [Derivative.normalizedDerivOfComplex, hcomp, hd]
  have h2 : (2 * Real.pi * Complex.I : ℂ) ≠ 0 := Complex.two_pi_I_ne_zero
  field_simp

/-- Every point of the punctured unit disc is a `𝕢 τ`. -/
lemma exists_tau {q : ℂ} (hq0 : q ≠ 0) (hq : ‖q‖ < 1) : ∃ τ : ℍ, 𝕢 (τ : ℂ) = q :=
  ⟨⟨Function.Periodic.invQParam 1 q,
      Function.Periodic.im_invQParam_pos_of_norm_lt_one one_pos hq hq0⟩,
    Function.Periodic.qParam_right_inv one_ne_zero hq0⟩

/-- Two functions analytic at `0` that agree at every `𝕢 τ` have the same Taylor series. -/
lemma taylor_eq_of_forall {L R : ℂ → ℂ} (hL : AnalyticAt ℂ L 0) (hR : AnalyticAt ℂ R 0)
    (h : ∀ τ : ℍ, L (𝕢 τ) = R (𝕢 τ)) : taylor L = taylor R := by
  apply taylor_congr
  refine (hL.continuousAt.eventuallyEq_nhds_iff_eventuallyEq_nhdsNE hR.continuousAt).mp ?_
  filter_upwards [nhdsWithin_le_nhds (Metric.ball_mem_nhds (0 : ℂ) one_pos),
    self_mem_nhdsWithin] with q hq hq0
  obtain ⟨τ, rfl⟩ := exists_tau (Set.mem_compl_singleton_iff.mp hq0) (mem_ball_zero_iff.mp hq)
  exact h τ

/-! ## The `q`-expansion of `E₂` -/

/-- The analytic `q`-expansion of Mathlib's `E₂` is the formal series `1 - 24 ∑ σ₁(n) Xⁿ`. -/
theorem qExpansion_E2 :
    qExpansion 1 E2 = PowerSeries.map (Int.castRingHom ℂ) TauDerivative.E2 := by
  have hE : TauDerivative.E2 = 1 + (-24 : ℤ) • sigmaSeries 1 := by
    rw [TauDerivative.E2]; module
  ext m
  have hsum : ∀ τ : ℍ, HasSum (fun m : ℕ =>
      (if m = 0 then (1 : ℂ) else -24 * ((ArithmeticFunction.sigma 1 m : ℕ) : ℂ)) • 𝕢 τ ^ m)
      (E2 τ) := fun τ => by
    simpa only [Function.Periodic.qParam, Complex.ofReal_one, div_one] using
      hasSum_qExpansion_E2 (z := τ)
  have hA := hasCusp_E2.ana
  have h1 := (hasFPowerSeriesOnBall_cuspFunction one_pos hA hsum).hasFPowerSeriesAt
  have h2 : HasFPowerSeriesAt (cuspFunction 1 E2)
      (FormalMultilinearSeries.ofScalars ℂ fun m => coeff m (qExpansion 1 E2)) 0 := by
    simpa [qExpansion_coeff, div_eq_mul_inv, mul_comm] using hA.hasFPowerSeriesAt
  have h : (if m = 0 then (1 : ℂ) else -24 * ((ArithmeticFunction.sigma 1 m : ℕ) : ℂ)) =
      coeff m (qExpansion 1 E2) := by
    simpa [FormalMultilinearSeries.coeff_ofScalars] using
      congr(FormalMultilinearSeries.coeff $(h1.eq_formalMultilinearSeries h2) m)
  rw [← h, coeff_map, hE, coeff_one_add_zsmul_sigma]
  split_ifs with hm
  · subst hm; simp
  · simp

/-! ## Ramanujan's differential equations in `ℤ⟦X⟧` -/

/-- **Ramanujan's equation for `E₂`**, formally: `12 θP + Q = P²`. -/
theorem ramanujan_E2 :
    (12 : ℤ) • TauDerivative.theta TauDerivative.E2 + E4 =
      TauDerivative.E2 * TauDerivative.E2 := by
  apply map_int_injective
  have hP := hasCusp_E2
  have hQ := hasCusp_modularForm E₄
  have hid : AnalyticAt ℂ (fun q : ℂ => q) 0 := analyticAt_id
  have hc : AnalyticAt ℂ (fun _ : ℂ => (12 : ℂ)) 0 := analyticAt_const
  have hth : AnalyticAt ℂ ((fun q : ℂ => q) * deriv (cuspFunction 1 E2)) 0 :=
    hid.mul hP.ana.deriv
  have key : taylor ((fun _ : ℂ => (12 : ℂ)) * ((fun q : ℂ => q) * deriv (cuspFunction 1 E2)) +
      cuspFunction 1 E₄) = taylor (cuspFunction 1 E2 * cuspFunction 1 E2) := by
    refine taylor_eq_of_forall ((hc.mul hth).add hQ.ana) (hP.ana.mul hP.ana) fun τ => ?_
    have h := congrFun Derivative.normalizedDerivOfComplex_E₂ τ
    rw [hP.D_apply] at h
    simp only [Pi.add_apply, Pi.mul_apply, Pi.smul_apply, Pi.sub_apply, Pi.pow_apply,
      smul_eq_mul] at h ⊢
    rw [hP.apply, hQ.apply]
    linear_combination 12 * h
  rw [taylor_add (hc.mul hth) hQ.ana, taylor_mul hc hth, taylor_const, taylor_theta hP.ana,
    taylor_mul hP.ana hP.ana, ← qExpansion_eq_taylor, ← qExpansion_eq_taylor, qExpansion_E2,
    qExpansion_E4, TauDerivative.theta_map] at key
  rw [map_add, map_mul, smul_map_int, ← key, smul_eq_C_mul]
  norm_num

/-- **Ramanujan's equation for `E₄`**, formally: `3 θQ + R = P Q`. -/
theorem ramanujan_E4 :
    (3 : ℤ) • TauDerivative.theta E4 + E6 = TauDerivative.E2 * E4 := by
  apply map_int_injective
  have hP := hasCusp_E2
  have hQ := hasCusp_modularForm E₄
  have hR := hasCusp_modularForm E₆
  have hid : AnalyticAt ℂ (fun q : ℂ => q) 0 := analyticAt_id
  have hc : AnalyticAt ℂ (fun _ : ℂ => (3 : ℂ)) 0 := analyticAt_const
  have hth : AnalyticAt ℂ ((fun q : ℂ => q) * deriv (cuspFunction 1 E₄)) 0 :=
    hid.mul hQ.ana.deriv
  have key : taylor ((fun _ : ℂ => (3 : ℂ)) * ((fun q : ℂ => q) * deriv (cuspFunction 1 E₄)) +
      cuspFunction 1 E₆) = taylor (cuspFunction 1 E2 * cuspFunction 1 E₄) := by
    refine taylor_eq_of_forall ((hc.mul hth).add hR.ana) (hP.ana.mul hQ.ana) fun τ => ?_
    have h := congrFun Derivative.normalizedDerivOfComplex_E₄ τ
    rw [hQ.D_apply] at h
    simp only [Pi.add_apply, Pi.mul_apply, Pi.smul_apply, Pi.sub_apply, smul_eq_mul] at h ⊢
    rw [hP.apply, hQ.apply, hR.apply]
    linear_combination 3 * h
  rw [taylor_add (hc.mul hth) hR.ana, taylor_mul hc hth, taylor_const, taylor_theta hQ.ana,
    taylor_mul hP.ana hQ.ana, ← qExpansion_eq_taylor, ← qExpansion_eq_taylor,
    ← qExpansion_eq_taylor, qExpansion_E2, qExpansion_E4, qExpansion_E6,
    TauDerivative.theta_map] at key
  rw [map_add, map_mul, smul_map_int, ← key, smul_eq_C_mul]
  norm_num

/-- **Ramanujan's equation for `E₆`**, formally: `2 θR + Q² = P R`. -/
theorem ramanujan_E6 :
    (2 : ℤ) • TauDerivative.theta E6 + E4 * E4 = TauDerivative.E2 * E6 := by
  apply map_int_injective
  have hP := hasCusp_E2
  have hQ := hasCusp_modularForm E₄
  have hR := hasCusp_modularForm E₆
  have hid : AnalyticAt ℂ (fun q : ℂ => q) 0 := analyticAt_id
  have hc : AnalyticAt ℂ (fun _ : ℂ => (2 : ℂ)) 0 := analyticAt_const
  have hth : AnalyticAt ℂ ((fun q : ℂ => q) * deriv (cuspFunction 1 E₆)) 0 :=
    hid.mul hR.ana.deriv
  have key : taylor ((fun _ : ℂ => (2 : ℂ)) * ((fun q : ℂ => q) * deriv (cuspFunction 1 E₆)) +
      cuspFunction 1 E₄ * cuspFunction 1 E₄) = taylor (cuspFunction 1 E2 * cuspFunction 1 E₆) := by
    refine taylor_eq_of_forall ((hc.mul hth).add (hQ.ana.mul hQ.ana)) (hP.ana.mul hR.ana)
      fun τ => ?_
    have h := congrFun Derivative.normalizedDerivOfComplex_E₆ τ
    rw [hR.D_apply] at h
    simp only [Pi.add_apply, Pi.mul_apply, Pi.smul_apply, Pi.sub_apply, Pi.pow_apply,
      smul_eq_mul] at h ⊢
    rw [hP.apply, hQ.apply, hR.apply]
    linear_combination 2 * h
  rw [taylor_add (hc.mul hth) (hQ.ana.mul hQ.ana), taylor_mul hc hth, taylor_const,
    taylor_theta hR.ana, taylor_mul hQ.ana hQ.ana, taylor_mul hP.ana hR.ana,
    ← qExpansion_eq_taylor, ← qExpansion_eq_taylor, ← qExpansion_eq_taylor, qExpansion_E2,
    qExpansion_E4, qExpansion_E6, TauDerivative.theta_map] at key
  rw [map_add, map_mul, map_mul, smul_map_int, ← key, smul_eq_C_mul]
  norm_num

/-! ## `Δ = θ²A + 36 · corr` -/

lemma theta_ofNat_mul (c : ℕ) [c.AtLeastTwo] (f : ℤ⟦X⟧) :
    TauDerivative.theta ((OfNat.ofNat c : ℤ⟦X⟧) * f) =
      (OfNat.ofNat c : ℤ⟦X⟧) * TauDerivative.theta f := by
  rw [← map_ofNat (C : ℤ →+* ℤ⟦X⟧) c, TauDerivative.theta_C_mul]

/-- The polynomial identity behind `tauSeries_eq`, in any commutative ring. -/
lemma alg {S : Type*} [CommRing S] (P A a b Q T D : S) (hP : P = 1 - 24 * A)
    (hQ : Q = P ^ 2 + 288 * a) (hT : T = P ^ 3 + 432 * (P * a) - 864 * b)
    (hD : 1728 * D = Q ^ 3 - T ^ 2) :
    1728 * D = 1728 * (b + 36 * ((-2 * A + 48 * A ^ 2 - 384 * A ^ 3) * b + P ^ 2 * a ^ 2 +
      384 * a ^ 3 + 12 * (P * a * b) - 12 * b ^ 2)) := by
  rw [hD, hQ, hT, hP]
  ring

/-- The explicit correction series: `Δ = θ²A + 36 · corr`, with `A = ∑ σ₁(n) Xⁿ`,
`a = θA`, `b = θ²A`, `P = 1 - 24 A`. -/
noncomputable def corr : ℤ⟦X⟧ :=
  (-2 * sigmaSeries 1 + 48 * sigmaSeries 1 ^ 2 - 384 * sigmaSeries 1 ^ 3) *
      TauDerivative.theta (TauDerivative.theta (sigmaSeries 1)) +
    TauDerivative.E2 ^ 2 * TauDerivative.theta (sigmaSeries 1) ^ 2 +
    384 * TauDerivative.theta (sigmaSeries 1) ^ 3 +
    12 * (TauDerivative.E2 * TauDerivative.theta (sigmaSeries 1) *
      TauDerivative.theta (TauDerivative.theta (sigmaSeries 1))) -
    12 * TauDerivative.theta (TauDerivative.theta (sigmaSeries 1)) ^ 2

lemma E2_eq : TauDerivative.E2 = 1 - 24 * sigmaSeries 1 := by
  rw [TauDerivative.E2, zsmul_eq_mul]; norm_num

lemma theta_E2 :
    TauDerivative.theta TauDerivative.E2 = -(24 * TauDerivative.theta (sigmaSeries 1)) := by
  rw [E2_eq, TauDerivative.theta_sub, TauDerivative.theta_one, theta_ofNat_mul]; ring

/-- `Q = P² + 288 θA`. -/
lemma E4_eq : E4 = TauDerivative.E2 ^ 2 + 288 * TauDerivative.theta (sigmaSeries 1) := by
  have h1 := ramanujan_E2
  simp only [zsmul_eq_mul, Int.cast_ofNat] at h1
  linear_combination h1 - 12 * theta_E2

lemma theta_E4 : TauDerivative.theta E4 =
    -(48 * TauDerivative.E2 * TauDerivative.theta (sigmaSeries 1)) +
      288 * TauDerivative.theta (TauDerivative.theta (sigmaSeries 1)) := by
  rw [E4_eq, TauDerivative.theta_add, TauDerivative.theta_sq, theta_ofNat_mul, theta_E2]; ring

/-- `R = P³ + 432 P θA - 864 θ²A`. -/
lemma E6_eq : E6 = TauDerivative.E2 ^ 3 +
    432 * (TauDerivative.E2 * TauDerivative.theta (sigmaSeries 1)) -
      864 * TauDerivative.theta (TauDerivative.theta (sigmaSeries 1)) := by
  have h2 := ramanujan_E4
  simp only [zsmul_eq_mul, Int.cast_ofNat] at h2
  linear_combination h2 - 3 * theta_E4 + TauDerivative.E2 * E4_eq

/-- **`Δ = θ²(∑ σ₁(n) Xⁿ) + 36 · corr`** in `ℤ⟦X⟧`. -/
theorem tauSeries_eq :
    tauSeries = TauDerivative.theta (TauDerivative.theta (sigmaSeries 1)) + (36 : ℤ) • corr := by
  have hΔ : (1728 : ℤ⟦X⟧) * tauSeries = E4 ^ 3 - E6 ^ 2 := by
    have h := deltaIdentity
    rw [DeltaIdentity, zsmul_eq_mul] at h
    simpa using h
  have h1728 : (1728 : ℤ⟦X⟧) ≠ 0 := by
    rw [← map_ofNat (C : ℤ →+* ℤ⟦X⟧) 1728]
    exact (map_ne_zero_iff _ PowerSeries.C_injective).mpr (by norm_num)
  have h := alg TauDerivative.E2 (sigmaSeries 1) (TauDerivative.theta (sigmaSeries 1))
    (TauDerivative.theta (TauDerivative.theta (sigmaSeries 1))) E4 E6 tauSeries E2_eq E4_eq
    E6_eq hΔ
  rw [mul_left_cancel₀ h1728 h, corr, zsmul_eq_mul]
  norm_num

/-- **Round 4, H56, the identity.** With `P = 1 - 24 A`, `A = ∑ σ₁(n) Xⁿ`, `a = θA`, `b = θ²A`:
`Δ = P³ b + 36 P² a² + 13824 a³ + 432 P a b - 432 b²` in `ℤ⟦X⟧`. -/
theorem tauSeries_five_terms :
    tauSeries =
      TauDerivative.E2 ^ 3 * TauDerivative.theta (TauDerivative.theta (sigmaSeries 1)) +
        36 * (TauDerivative.E2 ^ 2 * TauDerivative.theta (sigmaSeries 1) ^ 2) +
        13824 * TauDerivative.theta (sigmaSeries 1) ^ 3 +
        432 * (TauDerivative.E2 * TauDerivative.theta (sigmaSeries 1) *
          TauDerivative.theta (TauDerivative.theta (sigmaSeries 1))) -
        432 * TauDerivative.theta (TauDerivative.theta (sigmaSeries 1)) ^ 2 := by
  have h := tauSeries_eq
  rw [corr, zsmul_eq_mul, Int.cast_ofNat] at h
  rw [h, E2_eq]
  ring

/-- `τ(n) = n² σ₁(n) + 36 · (coefficient of corr)`. -/
theorem tau_eq_sq_sigma (n : ℕ) :
    tau n = (n : ℤ) ^ 2 * ((ArithmeticFunction.sigma 1 n : ℕ) : ℤ) + 36 * coeff n corr := by
  have h := congrArg (coeff n) tauSeries_eq
  rw [map_add, coeff_zsmul', smul_eq_mul] at h
  rw [tau, h]
  simp only [TauDerivative.theta, coeff_mk, coeff_sigmaSeries]
  ring

/-- **`τ(n) ≡ n² σ₁(n) (mod 36)`** for every `n`. -/
theorem tau_mod36 (n : ℕ) :
    (36 : ℤ) ∣ tau n - (n : ℤ) ^ 2 * ((ArithmeticFunction.sigma 1 n : ℕ) : ℤ) :=
  ⟨coeff n corr, by rw [tau_eq_sq_sigma]; ring⟩

/-- **`τ(n) ≡ n² σ₁(n) (mod 3)`** for every `n`, in particular for `n ≡ 1 (mod 3)`. -/
theorem tau_mod3_full (n : ℕ) :
    (3 : ℤ) ∣ tau n - (n : ℤ) ^ 2 * ((ArithmeticFunction.sigma 1 n : ℕ) : ℤ) :=
  Dvd.dvd.trans (by norm_num) (tau_mod36 n)

/-- `τ(n) ≡ n² σ₁(n) (mod 9)`. -/
theorem tau_mod9_full (n : ℕ) :
    (9 : ℤ) ∣ tau n - (n : ℤ) ^ 2 * ((ArithmeticFunction.sigma 1 n : ℕ) : ℤ) :=
  Dvd.dvd.trans (by norm_num) (tau_mod36 n)

/-- `τ(n) ≡ n² σ₁(n) (mod 4)`. -/
theorem tau_mod4_full (n : ℕ) :
    (4 : ℤ) ∣ tau n - (n : ℤ) ^ 2 * ((ArithmeticFunction.sigma 1 n : ℕ) : ℤ) :=
  Dvd.dvd.trans (by norm_num) (tau_mod36 n)

/-- Perturbed statement: the modulus `72` fails at `n = 2`
(`τ(2) - 4 σ₁(2) = -24 - 12 = -36`). -/
theorem neg_ctrl_72 :
    ¬ (72 : ℤ) ∣ tau 2 - ((2 : ℕ) : ℤ) ^ 2 * ((ArithmeticFunction.sigma 1 2 : ℕ) : ℤ) := by
  rw [tau_two, TauDerivative.sigma_one_two]
  decide

/-! ## Convolution identities -/

/-- **Besge's formula**: `12 ∑_{i+j=n} σ₁(i) σ₁(j) = 5 σ₃(n) + σ₁(n) - 6 n σ₁(n)`. -/
theorem sigma_one_convolution (n : ℕ) :
    12 * ∑ p ∈ Finset.HasAntidiagonal.antidiagonal n,
        ((ArithmeticFunction.sigma 1 p.1 : ℕ) : ℤ) * ((ArithmeticFunction.sigma 1 p.2 : ℕ) : ℤ) =
      5 * ((ArithmeticFunction.sigma 3 n : ℕ) : ℤ) + ((ArithmeticFunction.sigma 1 n : ℕ) : ℤ) -
        6 * n * ((ArithmeticFunction.sigma 1 n : ℕ) : ℤ) := by
  have hE4 : E4 = 1 + 240 * sigmaSeries 3 := by rw [E4, zsmul_eq_mul]; norm_num
  have e : (576 : ℤ) • (sigmaSeries 1 * sigmaSeries 1) = (240 : ℤ) • sigmaSeries 3 +
      (48 : ℤ) • sigmaSeries 1 - (288 : ℤ) • TauDerivative.theta (sigmaSeries 1) := by
    have h := E4_eq
    rw [hE4, E2_eq] at h
    simp only [zsmul_eq_mul, Int.cast_ofNat]
    linear_combination (-1 : ℤ⟦X⟧) * h
  have c := congrArg (coeff n) e
  rw [map_sub, map_add, coeff_zsmul', coeff_zsmul', coeff_zsmul', coeff_zsmul', coeff_sigma_mul,
    coeff_sigmaSeries, coeff_sigmaSeries] at c
  simp only [TauDerivative.theta, coeff_mk, coeff_sigmaSeries, smul_eq_mul] at c
  linarith

/-- **Ramanujan's convolution**:
`240 ∑_{i+j=n} σ₁(i) σ₃(j) = 21 σ₅(n) + 10 σ₃(n) - σ₁(n) - 30 n σ₃(n)`. -/
theorem sigma_one_three_convolution (n : ℕ) :
    240 * ∑ p ∈ Finset.HasAntidiagonal.antidiagonal n,
        ((ArithmeticFunction.sigma 1 p.1 : ℕ) : ℤ) * ((ArithmeticFunction.sigma 3 p.2 : ℕ) : ℤ) =
      21 * ((ArithmeticFunction.sigma 5 n : ℕ) : ℤ) + 10 * ((ArithmeticFunction.sigma 3 n : ℕ) : ℤ) -
        ((ArithmeticFunction.sigma 1 n : ℕ) : ℤ) - 30 * n * ((ArithmeticFunction.sigma 3 n : ℕ) : ℤ) := by
  have hE4 : E4 = 1 + 240 * sigmaSeries 3 := by rw [E4, zsmul_eq_mul]; norm_num
  have hE6 : E6 = 1 - 504 * sigmaSeries 5 := by rw [E6, zsmul_eq_mul]; norm_num
  have hθ : TauDerivative.theta E4 = 240 * TauDerivative.theta (sigmaSeries 3) := by
    rw [hE4, TauDerivative.theta_add, TauDerivative.theta_one, theta_ofNat_mul]; ring
  have e : (5760 : ℤ) • (sigmaSeries 1 * sigmaSeries 3) = (240 : ℤ) • sigmaSeries 3 -
      (24 : ℤ) • sigmaSeries 1 + (504 : ℤ) • sigmaSeries 5 -
        (720 : ℤ) • TauDerivative.theta (sigmaSeries 3) := by
    have h := ramanujan_E4
    simp only [zsmul_eq_mul, Int.cast_ofNat] at h ⊢
    rw [hθ, hE6, hE4, E2_eq] at h
    linear_combination h
  have c := congrArg (coeff n) e
  rw [map_sub, map_add, map_sub, coeff_zsmul', coeff_zsmul', coeff_zsmul', coeff_zsmul',
    coeff_zsmul', coeff_mul] at c
  simp only [TauDerivative.theta, coeff_mk, coeff_sigmaSeries, smul_eq_mul] at c
  linarith

end DualScale.Niemeier.Ramanujan

open DualScale.Niemeier.Ramanujan in
#print axioms ramanujan_E2
open DualScale.Niemeier.Ramanujan in
#print axioms ramanujan_E4
open DualScale.Niemeier.Ramanujan in
#print axioms ramanujan_E6
open DualScale.Niemeier.Ramanujan in
#print axioms tauSeries_eq
open DualScale.Niemeier.Ramanujan in
#print axioms tauSeries_five_terms
open DualScale.Niemeier.Ramanujan in
#print axioms tau_mod36
open DualScale.Niemeier.Ramanujan in
#print axioms tau_mod9_full
open DualScale.Niemeier.Ramanujan in
#print axioms tau_mod4_full
open DualScale.Niemeier.Ramanujan in
#print axioms tau_mod3_full
open DualScale.Niemeier.Ramanujan in
#print axioms neg_ctrl_72
open DualScale.Niemeier.Ramanujan in
#print axioms sigma_one_convolution
open DualScale.Niemeier.Ramanujan in
#print axioms sigma_one_three_convolution
