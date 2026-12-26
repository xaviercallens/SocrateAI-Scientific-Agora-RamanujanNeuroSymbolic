import DualScale.Elenchus.Autoresearch.Tau691Unconditional

/-!
# Consequences of the two Eisenstein identities

Classical mathematics; nothing here is new. Standard axioms only.

* `weight12_qExpansion`: **rigidity in weight 12.** A level-one modular form `f` of weight 12
  with constant term `1` has `q`-expansion `E₁₂ + (a₁ - 65520/691) Δ`, where `a₁` is its
  coefficient of `q`.
* `isNiemeierTheta_of_modularForm`: if moreover the `q`-expansion has integer coefficients
  `Θ` and `a₁ = 24 h`, then `Θ` has the Niemeier shape `IsNiemeierTheta h Θ`; in particular
  (`coeff_two_of_modularForm`) its coefficient of `q²` is `196560 - 576 h`.
  The only input still missing for a statement about lattices is that the theta series of an
  even unimodular lattice of rank 24 is such a modular form; no lattice is defined here.
* `tau_formula`: **Ramanujan's formula**
  `756 τ(n) = 65 σ₁₁(n) + 691 σ₅(n) - 691·252 ∑_{i+j=n} σ₅(i) σ₅(j)` for `n ≥ 1`.
* `e8Identity`: `E₄² = E₈ = 1 + 480 ∑ σ₇(n) Xⁿ`, and `sigma_seven_convolution`:
  `σ₇(n) = σ₃(n) + 120 ∑_{i+j=n} σ₃(i) σ₃(j)` for `n ≥ 1`.

Not proved in this file: the full congruences `τ(n) ≡ n σ₃(n) (mod 7)`,
`τ(n) ≡ n σ₁(n) (mod 5)`. They are proved in `TauDerivative.lean`, from the formal identity
`θΔ = E₂Δ` and `e8Identity`, without Ramanujan's differential system.
-/

open PowerSeries Filter Topology UpperHalfPlane
open ModularForm EisensteinSeries MatrixGroups

namespace DualScale.Elenchus.Autoresearch.Tau691

open DualScale.Elenchus.Autoresearch.TauCongruences

/-! ## Rigidity in weight 12 -/

/-- `E₁₂` as a modular form of weight `12 : ℤ`. -/
noncomputable def E12form : ModularForm 𝒮ℒ 12 :=
  ModularForm.mcast (by decide) (E (by norm_num : 3 ≤ 12))

lemma E12form_qExpansion :
    (691 : ℂ) • qExpansion 1 E12form = PowerSeries.map (Int.castRingHom ℂ) E12num := by
  simp only [E12form, coe_mcast]
  exact qExpansion_E12

lemma cubeSubSq_qExpansion_tau :
    qExpansion 1 cubeSubSq = (1728 : ℂ) • PowerSeries.map (Int.castRingHom ℂ) tauSeries := by
  have hΔ : (1728 : ℤ) • tauSeries = E4 ^ 3 - E6 ^ 2 := deltaIdentity
  rw [cubeSubSq_qExpansion, qExpansion_E4, qExpansion_E6, ← map_pow, ← map_pow, ← map_sub,
    ← hΔ, smul_map_int]
  norm_num

/-- `691 f - (691 E₁₂ + c (E₄³ - E₆²))`. -/
noncomputable def w12Diff (f : ModularForm 𝒮ℒ 12) (c : ℂ) : ModularForm 𝒮ℒ 12 :=
  (691 : ℂ) • f - ((691 : ℂ) • E12form + c • cubeSubSq)

lemma w12Diff_qExpansion (f : ModularForm 𝒮ℒ 12) (c : ℂ) :
    qExpansion 1 (w12Diff f c) = (691 : ℂ) • qExpansion 1 f -
      (PowerSeries.map (Int.castRingHom ℂ) E12num +
        c • ((1728 : ℂ) • PowerSeries.map (Int.castRingHom ℂ) tauSeries)) := by
  rw [w12Diff, FunLike.coe_sub, ModularForm.qExpansion_sub one_pos one_mem_strictPeriods_SL,
    FunLike.coe_smul, ModularForm.qExpansion_smul one_pos one_mem_strictPeriods_SL,
    FunLike.coe_add, ModularForm.qExpansion_add one_pos one_mem_strictPeriods_SL,
    FunLike.coe_smul, ModularForm.qExpansion_smul one_pos one_mem_strictPeriods_SL,
    FunLike.coe_smul, ModularForm.qExpansion_smul one_pos one_mem_strictPeriods_SL,
    E12form_qExpansion, cubeSubSq_qExpansion_tau]

/-- **Rigidity in weight 12.** A level-one modular form of weight 12 with constant term `1`
is `E₁₂ + (a₁ - 65520/691) Δ`. -/
theorem weight12_qExpansion (f : ModularForm 𝒮ℒ 12) (h0 : coeff 0 (qExpansion 1 f) = 1) :
    (691 : ℂ) • qExpansion 1 f = PowerSeries.map (Int.castRingHom ℂ) E12num +
      (691 * coeff 1 (qExpansion 1 f) - 65520) •
        PowerSeries.map (Int.castRingHom ℂ) tauSeries := by
  set a := coeff 1 (qExpansion 1 f) with ha
  have hτ0 : coeff 0 tauSeries = 0 := tau_zero
  have hτ1 : coeff 1 tauSeries = 1 := tau_one
  have hz : w12Diff f ((691 * a - 65520) / 1728) = 0 := by
    refine sturm_bound_levelOne (lt_of_lt_of_le ?_ (nat_le_order _ 2 ?_))
    · exact_mod_cast (by decide : (12 : ℤ).toNat / 12 < 2)
    · intro i hi
      rw [w12Diff_qExpansion, map_sub, map_add, PowerSeries.coeff_smul, PowerSeries.coeff_smul,
        PowerSeries.coeff_smul, coeff_map, coeff_map, coeff_E12num]
      interval_cases i
      · rw [h0, hτ0, sigma_eleven_zero]; simp
      · rw [← ha, hτ1, sigma_eleven_one]; simp
  have h := w12Diff_qExpansion f ((691 * a - 65520) / 1728)
  rw [hz, FunLike.coe_zero, qExpansion_zero] at h
  have h' := sub_eq_zero.mp h.symm
  rw [h', smul_smul]
  congr 2
  ring

/-- If the `q`-expansion of a weight-12 level-one form is an integer series `Θ` with constant
term `1` and `q`-coefficient `24 h`, then `Θ` has the Niemeier shape. -/
theorem isNiemeierTheta_of_modularForm (f : ModularForm 𝒮ℒ 12) (Θ : ℤ⟦X⟧) (h : ℤ)
    (hΘ : qExpansion 1 f = PowerSeries.map (Int.castRingHom ℂ) Θ)
    (h0 : coeff 0 Θ = 1) (h1 : coeff 1 Θ = 24 * h) : IsNiemeierTheta h Θ := by
  have hw := weight12_qExpansion f (by rw [hΘ, coeff_map, h0]; simp)
  rw [hΘ, coeff_map, h1] at hw
  simp only [eq_intCast, Int.cast_mul, Int.cast_ofNat] at hw
  apply map_int_injective
  rw [smul_map_int, map_add, smul_map_int]
  convert hw using 2 <;> (push_cast; ring_nf)

/-- The `q²`-coefficient of such a form is `196560 - 576 h`. -/
theorem coeff_two_of_modularForm (f : ModularForm 𝒮ℒ 12) (Θ : ℤ⟦X⟧) (h : ℤ)
    (hΘ : qExpansion 1 f = PowerSeries.map (Int.castRingHom ℂ) Θ)
    (h0 : coeff 0 Θ = 1) (h1 : coeff 1 Θ = 24 * h) : coeff 2 Θ = 196560 - 576 * h :=
  theta_coeff_two (isNiemeierTheta_of_modularForm f Θ h hΘ h0 h1)

/-! ## Ramanujan's formula for `τ` -/

lemma E6_sq : E6 ^ 2 = 1 - (1008 : ℤ) • sigmaSeries 5 +
    (254016 : ℤ) • (sigmaSeries 5 * sigmaSeries 5) := by
  rw [E6]; simp only [zsmul_eq_mul]; push_cast; ring

lemma coeff_sigma_mul (k n : ℕ) :
    coeff n (sigmaSeries k * sigmaSeries k) = ∑ p ∈ Finset.HasAntidiagonal.antidiagonal n,
      ((ArithmeticFunction.sigma k p.1 : ℕ) : ℤ) * ((ArithmeticFunction.sigma k p.2 : ℕ) : ℤ) := by
  rw [coeff_mul]; simp only [coeff_sigmaSeries]

/-- **Ramanujan's formula.** For `n ≥ 1`,
`756 τ(n) = 65 σ₁₁(n) + 691 σ₅(n) - 691·252 ∑_{i+j=n} σ₅(i) σ₅(j)`. -/
theorem tau_formula (n : ℕ) (hn : n ≠ 0) :
    756 * tau n = 65 * ((ArithmeticFunction.sigma 11 n : ℕ) : ℤ) +
      691 * ((ArithmeticFunction.sigma 5 n : ℕ) : ℤ) -
      174132 * ∑ p ∈ Finset.HasAntidiagonal.antidiagonal n,
        ((ArithmeticFunction.sigma 5 p.1 : ℕ) : ℤ) * ((ArithmeticFunction.sigma 5 p.2 : ℕ) : ℤ) := by
  have e := congrArg (coeff n) (E12num_eq deltaIdentity e12Identity)
  rw [coeff_E12num, map_add, coeff_zsmul', coeff_zsmul', E6_sq, map_add, map_sub, coeff_zsmul',
    coeff_zsmul', coeff_one, coeff_sigmaSeries, coeff_sigma_mul] at e
  simp only [hn, ↓reduceIte, smul_eq_mul] at e
  have e' : coeff n tauSeries = tau n := rfl
  rw [e'] at e
  linarith

/-! ## `E₈ = E₄²` -/

theorem qExpansion_E8 :
    qExpansion 1 (E (by norm_num : 3 ≤ 8)) =
      PowerSeries.map (Int.castRingHom ℂ) (1 + (480 : ℤ) • sigmaSeries 7) := by
  ext m
  rw [E_qExpansion_coeff _ ⟨4, rfl⟩ m, coeff_map, coeff_one_add_zsmul_sigma]
  have hb : bernoulli 8 = -1 / 30 := by decide +kernel
  split_ifs with hm
  · subst hm; simp
  · rw [hb]; push_cast; norm_num

/-- `E₈ - E₄²` as a modular form of weight 8. -/
noncomputable def e8Diff : ModularForm 𝒮ℒ 8 :=
  ModularForm.mcast (by decide) (E (by norm_num : 3 ≤ 8)) -
    ModularForm.mcast (by decide) (E₄.pow 2)

lemma e8Diff_qExpansion :
    qExpansion 1 e8Diff = PowerSeries.map (Int.castRingHom ℂ)
      ((1 + (480 : ℤ) • sigmaSeries 7) - E4 ^ 2) := by
  simp only [e8Diff, FunLike.coe_sub, coe_mcast,
    ModularForm.qExpansion_sub one_pos one_mem_strictPeriods_SL,
    ModularForm.qExpansion_pow one_pos one_mem_strictPeriods_SL]
  rw [qExpansion_E8, qExpansion_E4, map_sub, map_pow]

/-- **`E₄² = E₈`** as formal power series: `E4² = 1 + 480 ∑ σ₇(n) Xⁿ`. -/
theorem e8Identity : E4 ^ 2 = 1 + (480 : ℤ) • sigmaSeries 7 := by
  have hz : e8Diff = 0 := by
    refine sturm_bound_levelOne (lt_of_lt_of_le ?_ (nat_le_order _ 1 ?_))
    · exact_mod_cast (by decide : (8 : ℤ).toNat / 12 < 1)
    · intro i hi
      rw [e8Diff_qExpansion, coeff_map, map_sub, coeff_one_add_zsmul_sigma]
      interval_cases i
      rw [coeff_zero_pow_of_one coeff_zero_E4]; simp
  have h0 : qExpansion 1 (⇑e8Diff) = 0 := by rw [hz, FunLike.coe_zero, qExpansion_zero]
  rw [e8Diff_qExpansion] at h0
  have := map_int_injective (h0.trans (map_zero _).symm)
  exact (sub_eq_zero.mp this).symm

lemma E4_sq : E4 ^ 2 = 1 + (480 : ℤ) • sigmaSeries 3 +
    (57600 : ℤ) • (sigmaSeries 3 * sigmaSeries 3) := by
  rw [E4]; simp only [zsmul_eq_mul]; push_cast; ring

/-- For `n ≥ 1`, `σ₇(n) = σ₃(n) + 120 ∑_{i+j=n} σ₃(i) σ₃(j)`. -/
theorem sigma_seven_convolution (n : ℕ) (hn : n ≠ 0) :
    ((ArithmeticFunction.sigma 7 n : ℕ) : ℤ) = ((ArithmeticFunction.sigma 3 n : ℕ) : ℤ) +
      120 * ∑ p ∈ Finset.HasAntidiagonal.antidiagonal n,
        ((ArithmeticFunction.sigma 3 p.1 : ℕ) : ℤ) * ((ArithmeticFunction.sigma 3 p.2 : ℕ) : ℤ) := by
  have e := congrArg (coeff n) (E4_sq.symm.trans e8Identity)
  rw [map_add, map_add, coeff_zsmul', coeff_zsmul', coeff_one_add_zsmul_sigma, coeff_one,
    coeff_sigmaSeries, coeff_sigma_mul] at e
  simp only [hn, ↓reduceIte, smul_eq_mul] at e
  linarith

end DualScale.Elenchus.Autoresearch.Tau691
