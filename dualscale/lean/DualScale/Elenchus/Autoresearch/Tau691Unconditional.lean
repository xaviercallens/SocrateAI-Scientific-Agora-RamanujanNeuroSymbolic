import DualScale.Elenchus.Autoresearch.Tau691
import Mathlib.NumberTheory.ModularForms.LevelOne.GradedRing
import Mathlib.Analysis.Complex.LocallyUniformLimit
import Mathlib.Analysis.Calculus.Deriv.Polynomial

/-!
# Ramanujan's congruence `τ(n) ≡ σ₁₁(n) (mod 691)`, unconditional

Tier A for the statements below (kernel-checked, standard axioms only). Classical
mathematics (Ramanujan 1916); nothing here is new. The modular-forms input is Mathlib's.

`Tau691` proves the congruence from two hypotheses on formal power series. This file
proves both hypotheses, for the formal `tau` of `TauCongruences` (coefficients of
`X * ∏ (1 - Xⁿ)^24`) and the formal Eisenstein series built from divisor sums.

## Main results

* `qExpansion_discriminant`: the analytic `q`-expansion of Mathlib's modular discriminant
  is the formal series `tauSeries`. This is the bridge between the analytic infinite
  product and the formal one. Proof: partial products converge locally uniformly on the
  unit disc, so Taylor coefficients converge (`tlu_iteratedDeriv`), and the coefficients of
  the formal partial products are eventually those of the pentagonal series.
* `qExpansion_E4`, `qExpansion_E6`, `qExpansion_E12`: the `q`-expansions of Mathlib's
  `E₄`, `E₆`, `E₁₂` are the formal series `E4`, `E6`, `E12num / 691`.
* `deltaIdentity`: `1728 Δ = E₄³ - E₆²` as formal power series, from Mathlib's
  `discriminant_eq_E₄_cube_sub_E₆_sq`.
* `e12Identity`: `691 E₁₂ = 441 E₄³ + 250 E₆²` as formal power series, from Mathlib's
  Sturm bound `sturm_bound_levelOne`.
* `ramanujan_tau_691`: `691 ∣ τ(n) - σ₁₁(n)` for all `n`, with no hypothesis.
* `exists_niemeierTheta`: `E₁₂ + (24h - 65520/691) Δ` has integer coefficients for all `h`.

## What is NOT proved

Nothing about lattices: no lattice is defined and no series is shown to be a theta series.

No custom axiom, no unfinished proof. Bernoulli numbers `B₄`, `B₆`, `B₁₂` are evaluated by
`decide +kernel` (kernel evaluation, as Mathlib does for `B₄` and `B₆`).
-/

open PowerSeries Filter Topology UpperHalfPlane

namespace DualScale.Elenchus.Autoresearch.Tau691

open DualScale.Elenchus.Autoresearch.TauCongruences

/-! ## Taylor series at `0` -/

/-- Taylor series at `0` of a function `ℂ → ℂ`, as a formal power series. -/
noncomputable def taylor (φ : ℂ → ℂ) : ℂ⟦X⟧ :=
  PowerSeries.mk fun m => (↑m.factorial)⁻¹ * iteratedDeriv m φ 0

lemma coeff_taylor (φ : ℂ → ℂ) (m : ℕ) :
    coeff m (taylor φ) = (↑m.factorial)⁻¹ * iteratedDeriv m φ 0 := coeff_mk _ _

lemma taylor_congr {φ ψ : ℂ → ℂ} (h : φ =ᶠ[𝓝 0] ψ) : taylor φ = taylor ψ := by
  ext m
  rw [coeff_taylor, coeff_taylor, h.iteratedDeriv_eq m]

lemma taylor_mul {φ ψ : ℂ → ℂ} (hφ : AnalyticAt ℂ φ 0) (hψ : AnalyticAt ℂ ψ 0) :
    taylor (φ * ψ) = taylor φ * taylor ψ := by
  ext
  simp only [coeff_taylor, iteratedDeriv_mul hφ.contDiffAt hψ.contDiffAt, Finset.mul_sum,
    PowerSeries.coeff_mul, Finset.Nat.sum_antidiagonal_eq_sum_range_succ_mk, Nat.succ_eq_add_one]
  refine Finset.sum_congr rfl fun i hi ↦ ?_
  rw [Nat.cast_choose _ (by grind)]
  field_simp [Nat.factorial_ne_zero]

lemma taylor_mul_pow {φ ψ : ℂ → ℂ} (hφ : AnalyticAt ℂ φ 0) (hψ : AnalyticAt ℂ ψ 0) (n : ℕ) :
    taylor (ψ * φ ^ n) = taylor ψ * taylor φ ^ n := by
  induction n with
  | zero => simp
  | succ n ih =>
    have h1 : AnalyticAt ℂ (ψ * φ ^ n) 0 := hψ.mul (hφ.pow n)
    rw [pow_succ, ← mul_assoc, taylor_mul h1 hφ, ih, pow_succ, mul_assoc]

lemma iteratedDeriv_eval (p : Polynomial ℂ) (m : ℕ) :
    iteratedDeriv m (fun z => p.eval z) = fun z => (Polynomial.derivative^[m] p).eval z := by
  induction m with
  | zero => simp
  | succ m ih =>
    rw [iteratedDeriv_succ, ih]
    funext z
    rw [Polynomial.deriv, Function.iterate_succ_apply']

/-- The Taylor series of a polynomial function is the polynomial. -/
lemma taylor_eval (p : Polynomial ℂ) : taylor (fun z => p.eval z) = (p : ℂ⟦X⟧) := by
  ext m
  rw [coeff_taylor, iteratedDeriv_eval, Polynomial.coeff_coe]
  show (↑m.factorial)⁻¹ * (Polynomial.derivative^[m] p).eval 0 = p.coeff m
  rw [← Polynomial.coeff_zero_eq_eval_zero, Polynomial.coeff_iterate_derivative, zero_add,
    Nat.descFactorial_self, nsmul_eq_mul, inv_mul_cancel_left₀]
  exact_mod_cast m.factorial_ne_zero

/-- Iterated derivatives pass to locally uniform limits of holomorphic functions. -/
lemma tlu_iteratedDeriv {ι : Type*} {p : Filter ι} {F : ι → ℂ → ℂ} {f : ℂ → ℂ} {U : Set ℂ}
    (hU : IsOpen U) (hf : TendstoLocallyUniformlyOn F f p U)
    (hF : ∀ i, DifferentiableOn ℂ (F i) U) (m : ℕ) :
    TendstoLocallyUniformlyOn (fun i => iteratedDeriv m (F i)) (iteratedDeriv m f) p U ∧
      ∀ i, DifferentiableOn ℂ (iteratedDeriv m (F i)) U := by
  induction m with
  | zero =>
    simp only [iteratedDeriv_zero]
    exact ⟨hf, hF⟩
  | succ m ih =>
    refine ⟨?_, fun i => ?_⟩
    · simp only [iteratedDeriv_succ]
      exact ih.1.deriv (.of_forall ih.2) hU
    · rw [iteratedDeriv_succ]
      exact (ih.2 i).deriv hU

/-! ## Euler's product as an analytic function -/

/-- The finite product `∏_{i ∈ s} (1 - X^(i+1))` as a complex polynomial. -/
noncomputable def eulerPoly (s : Finset ℕ) : Polynomial ℂ :=
  ∏ i ∈ s, (1 - Polynomial.X ^ (i + 1))

lemma eulerPoly_eval (s : Finset ℕ) (z : ℂ) :
    (eulerPoly s).eval z = ∏ i ∈ s, (1 - z ^ (i + 1)) := by
  simp [eulerPoly, Polynomial.eval_prod]

lemma eulerPoly_coe (s : Finset ℕ) :
    ((eulerPoly s : Polynomial ℂ) : ℂ⟦X⟧) = ∏ i ∈ s, (1 - X ^ (i + 1)) := by
  rw [eulerPoly, ← Polynomial.coeToPowerSeries.ringHom_apply, map_prod]
  simp only [map_sub, map_one, map_pow, Polynomial.coeToPowerSeries.ringHom_apply,
    Polynomial.coe_X]

/-- Euler's function `q ↦ ∏ (1 - q^(n+1))`. -/
noncomputable def eulerFun (q : ℂ) : ℂ := ∏' n : ℕ, (1 - q ^ (n + 1))

open ModularForm in
/-- The Taylor series of Euler's function at `0` is the pentagonal series: the analytic
product and the formal product have the same coefficients. -/
lemma taylor_eulerFun : taylor eulerFun = pentagonalSeries ℂ := by
  have HP : TendstoLocallyUniformlyOn (fun (s : Finset ℕ) (z : ℂ) => (eulerPoly s).eval z)
      eulerFun atTop (Metric.ball (0 : ℂ) 1) := by
    have h : (fun (s : Finset ℕ) (z : ℂ) => (eulerPoly s).eval z) =
        fun s q => ∏ i ∈ s, (1 - q ^ (i + 1)) := by
      funext s z; exact eulerPoly_eval s z
    rw [h]
    exact multipliableLocallyUniformlyOn_one_sub_pow.hasProdLocallyUniformlyOn
  ext m
  have T := ((tlu_iteratedDeriv Metric.isOpen_ball HP
    (fun s => (eulerPoly s).differentiable.differentiableOn) m).1).tendsto_at
    (Metric.mem_ball_self one_pos)
  have E : ∀ᶠ s : Finset ℕ in atTop, iteratedDeriv m (fun z => (eulerPoly s).eval z) 0 =
      m.factorial * coeff m (pentagonalSeries ℂ) := by
    filter_upwards [PowerSeries.coeff_prod_one_sub_X_pow_eventually_eq ℂ m] with s hs
    have := congrArg (coeff m) (taylor_eval (eulerPoly s))
    rw [coeff_taylor, eulerPoly_coe, hs] at this
    rw [← this, mul_inv_cancel_left₀]
    exact_mod_cast m.factorial_ne_zero
  have := tendsto_nhds_unique T (tendsto_const_nhds.congr' (E.mono fun s hs => hs.symm))
  rw [coeff_taylor, this, inv_mul_cancel_left₀]
  exact_mod_cast m.factorial_ne_zero

lemma map_pentagonalSeries_complex :
    PowerSeries.map (Int.castRingHom ℂ) (pentagonalSeries ℤ) = pentagonalSeries ℂ := by
  ext n
  simp only [PowerSeries.coeff_map, PowerSeries.pentagonalSeries, PowerSeries.coeff_mk]
  split_ifs with h
  · simp [Int.negOnePow_def]
  · simp

/-! ## The `q`-expansion of `Δ` is the formal product -/

open ModularForm in
/-- The `q`-expansion of the modular discriminant is `X * ∏ (1 - Xⁿ)^24`, so its
coefficients are the values `tau n` of the formal definition. -/
theorem qExpansion_discriminant :
    qExpansion 1 ModularForm.discriminant = PowerSeries.map (Int.castRingHom ℂ) tauSeries := by
  have h1 : qExpansion 1 ModularForm.discriminant =
      taylor (cuspFunction 1 ModularForm.discriminant) := by
    ext m; rw [qExpansion_coeff, coeff_taylor]
  have hev : cuspFunction 1 ModularForm.discriminant =ᶠ[𝓝 0]
      ((fun q : ℂ => q) * eulerFun ^ 24) := by
    filter_upwards [Metric.ball_mem_nhds (0 : ℂ) one_pos] with q hq
    rw [discriminant_cuspFunction_eqOn hq]
    simp only [Pi.mul_apply, Pi.pow_apply, eulerFun]
    rw [(multipliable_one_sub_pow (by simpa using hq)).tprod_pow 24]
  have hX : taylor (fun q : ℂ => q) = X := by
    have := taylor_eval Polynomial.X
    simpa using this
  have hG : AnalyticAt ℂ eulerFun 0 :=
    differentiableOn_tprod_one_sub_pow.analyticAt (Metric.ball_mem_nhds _ one_pos)
  have hid : AnalyticAt ℂ (fun q : ℂ => q) 0 := analyticAt_id
  rw [h1, taylor_congr hev, taylor_mul_pow hG hid, hX, taylor_eulerFun, tauSeries, map_mul,
    map_pow, map_X, map_pentagonalSeries_complex]

/-- The coefficients of the analytic `q`-expansion of `Δ` are the formal `tau n`. -/
theorem qExpansion_discriminant_coeff (n : ℕ) :
    coeff n (qExpansion 1 ModularForm.discriminant) = (tau n : ℂ) := by
  rw [qExpansion_discriminant, coeff_map]; rfl

/-! ## Transfer between `ℤ⟦X⟧` and `ℂ⟦X⟧` -/

lemma map_int_injective : Function.Injective (PowerSeries.map (Int.castRingHom ℂ)) := by
  intro f g h
  ext m
  have := congrArg (coeff m) h
  simpa [coeff_map] using this

lemma smul_map_int (c : ℤ) (f : ℤ⟦X⟧) :
    PowerSeries.map (Int.castRingHom ℂ) (c • f) =
      (c : ℂ) • PowerSeries.map (Int.castRingHom ℂ) f := by
  ext m
  rw [PowerSeries.coeff_smul, coeff_map, coeff_map, coeff_zsmul']
  simp

/-! ## Eisenstein series: the analytic `q`-expansions are the formal series -/

open ModularForm EisensteinSeries MatrixGroups

lemma coeff_one_add_zsmul_sigma (c : ℤ) (k m : ℕ) :
    coeff m ((1 : ℤ⟦X⟧) + c • sigmaSeries k) =
      (if m = 0 then 1 else 0) + c * ((ArithmeticFunction.sigma k m : ℕ) : ℤ) := by
  rw [map_add, coeff_zsmul', coeff_sigmaSeries, coeff_one, smul_eq_mul]

theorem qExpansion_E4 : qExpansion 1 E₄ = PowerSeries.map (Int.castRingHom ℂ) E4 := by
  ext m
  rw [E_qExpansion_coeff _ ⟨2, rfl⟩ m, coeff_map, E4, coeff_one_add_zsmul_sigma]
  have hb : bernoulli 4 = -1 / 30 := by decide +kernel
  split_ifs with hm
  · subst hm; simp
  · rw [hb]; push_cast; norm_num

theorem qExpansion_E6 : qExpansion 1 E₆ = PowerSeries.map (Int.castRingHom ℂ) E6 := by
  have hE6 : E6 = 1 + (-504 : ℤ) • sigmaSeries 5 := by rw [E6]; module
  ext m
  rw [E_qExpansion_coeff _ ⟨3, rfl⟩ m, coeff_map, hE6, coeff_one_add_zsmul_sigma]
  have hb : bernoulli 6 = 1 / 42 := by decide +kernel
  split_ifs with hm
  · subst hm; simp
  · rw [hb]; push_cast; norm_num

theorem qExpansion_E12 :
    (691 : ℂ) • qExpansion 1 (E (by norm_num : 3 ≤ 12)) =
      PowerSeries.map (Int.castRingHom ℂ) E12num := by
  ext m
  rw [PowerSeries.coeff_smul, E_qExpansion_coeff _ ⟨6, rfl⟩ m, coeff_map, coeff_E12num]
  have hb : bernoulli 12 = -691 / 2730 := by decide +kernel
  split_ifs with hm
  · subst hm; simp
  · rw [hb]; push_cast; norm_num; ring

/-! ## `1728 Δ = E₄³ - E₆²` as formal power series -/

/-- `E₄³ - E₆²` as a modular form of weight 12. -/
noncomputable def cubeSubSq : ModularForm 𝒮ℒ 12 :=
  ModularForm.mcast (by decide) (E₄.pow 3) - ModularForm.mcast (by decide) (E₆.pow 2)

lemma cubeSubSq_qExpansion :
    qExpansion 1 cubeSubSq = qExpansion 1 E₄ ^ 3 - qExpansion 1 E₆ ^ 2 := by
  simp only [cubeSubSq, FunLike.coe_sub, coe_mcast,
    ModularForm.qExpansion_sub one_pos one_mem_strictPeriods_SL,
    ModularForm.qExpansion_pow one_pos one_mem_strictPeriods_SL]

/-- **`1728 Δ = E₄³ - E₆²`** for the formal series: `DeltaIdentity` holds. -/
theorem deltaIdentity : DeltaIdentity := by
  have hfun : ((1728 : ℂ) • ⇑CuspForm.discriminant : ℍ → ℂ) = ⇑cubeSubSq := by
    funext z
    have h := discriminant_eq_E₄_cube_sub_E₆_sq z
    simp only [cubeSubSq, coe_mcast, ModularForm.coe_pow, FunLike.coe_sub, Pi.sub_apply, Pi.pow_apply,
      Pi.smul_apply, smul_eq_mul, CuspForm.coe_discriminant]
    rw [h]; ring
  have hq := ModularForm.qExpansion_smul one_pos one_mem_strictPeriods_SL (1728 : ℂ)
    CuspForm.discriminant
  rw [hfun, cubeSubSq_qExpansion, CuspForm.coe_discriminant, qExpansion_discriminant,
    qExpansion_E4, qExpansion_E6] at hq
  apply map_int_injective
  rw [smul_map_int, map_sub, map_pow, map_pow, hq]
  norm_num

/-! ## `691 E₁₂ = 441 E₄³ + 250 E₆²` as formal power series -/

/-- `691 E₁₂ - (441 E₄³ + 250 E₆²)` as a modular form of weight 12. -/
noncomputable def e12Diff : ModularForm 𝒮ℒ 12 :=
  (691 : ℂ) • ModularForm.mcast (by decide) (E (by norm_num : 3 ≤ 12)) -
    ((441 : ℂ) • ModularForm.mcast (by decide) (E₄.pow 3) +
      (250 : ℂ) • ModularForm.mcast (by decide) (E₆.pow 2))

lemma e12Diff_qExpansion :
    qExpansion 1 e12Diff = PowerSeries.map (Int.castRingHom ℂ)
      (E12num - ((441 : ℤ) • E4 ^ 3 + (250 : ℤ) • E6 ^ 2)) := by
  rw [e12Diff, FunLike.coe_sub, ModularForm.qExpansion_sub one_pos one_mem_strictPeriods_SL,
    FunLike.coe_smul, ModularForm.qExpansion_smul one_pos one_mem_strictPeriods_SL,
    FunLike.coe_add, ModularForm.qExpansion_add one_pos one_mem_strictPeriods_SL,
    FunLike.coe_smul, ModularForm.qExpansion_smul one_pos one_mem_strictPeriods_SL,
    FunLike.coe_smul, ModularForm.qExpansion_smul one_pos one_mem_strictPeriods_SL]
  simp only [coe_mcast, ModularForm.qExpansion_pow one_pos one_mem_strictPeriods_SL]
  rw [qExpansion_E12, qExpansion_E4, qExpansion_E6, map_sub, map_add, smul_map_int,
    smul_map_int, map_pow, map_pow]
  norm_num

theorem e12Diff_eq_zero : e12Diff = 0 := by
  refine sturm_bound_levelOne (lt_of_lt_of_le ?_ (nat_le_order _ 2 ?_))
  · exact_mod_cast (by decide : (12 : ℤ).toNat / 12 < 2)
  · intro i hi
    rw [e12Diff_qExpansion, coeff_map, map_sub]
    interval_cases i
    · rw [e12Identity_coeff_zero, sub_self]; simp
    · rw [e12Identity_coeff_one, sub_self]; simp

/-- **`691 E₁₂ = 441 E₄³ + 250 E₆²`** for the formal series: `E12Identity` holds.
Proof: the difference is a level-one form of weight 12 whose `q`-expansion starts at `q²`,
so it vanishes by the Sturm bound. -/
theorem e12Identity : E12Identity := by
  have h0 : qExpansion 1 (⇑e12Diff) = 0 := by
    rw [e12Diff_eq_zero, FunLike.coe_zero, qExpansion_zero]
  rw [e12Diff_qExpansion] at h0
  have := map_int_injective (h0.trans (map_zero _).symm)
  exact sub_eq_zero.mp this

/-! ## Unconditional results -/

/-- **Ramanujan's congruence `τ(n) ≡ σ₁₁(n) (mod 691)`**, unconditional. -/
theorem ramanujan_tau_691 (n : ℕ) :
    (691 : ℤ) ∣ tau n - ((ArithmeticFunction.sigma 11 n : ℕ) : ℤ) :=
  tau_sigma_691 deltaIdentity e12Identity n

/-- For every `h`, the Niemeier-shaped series `E₁₂ + (24h - 65520/691) Δ` has integer
coefficients. -/
theorem exists_niemeierTheta (h : ℤ) : ∃ Θ : ℤ⟦X⟧, IsNiemeierTheta h Θ :=
  exists_theta_of_tau_sigma_691 ramanujan_tau_691 h

end DualScale.Elenchus.Autoresearch.Tau691
