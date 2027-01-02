/-
Rank-one witnesses for `grandRiemannHypothesis` of openai/math (`ComparatorChallenges/GrandRiemannHypothesis.lean`).

They test that the definitions sort the simplest object as their names say, whatever the chosen `Atlas`:

* `triv_cusp`: for a `Sound` atlas of GL(1), the trivial representation is a `Cusp`;
* `satakeMatch_triv_iff`: its Satake parameter at every finite place is exactly `{1}`;
* `incompleteRH_one`: so the statement of `grandRiemannHypothesis` contains its claim for the Euler product
  `∏ (1 - q_v ^ (-s))⁻¹`, for every finite set `S` of omitted places.

Not shown: that this product is Mathlib's `riemannZeta` or `dedekindZeta`, or anything in rank 2 or higher. Nothing
here says whether `grandRiemannHypothesis` is proved: its statement is taken as a hypothesis.
-/
import ComparatorChallenges.GrandRiemannHypothesis

open MeasureTheory NumberField
open OAI.NumberTheory.Langlands OAI.NumberTheory.Langlands.Challenges

noncomputable section

namespace OaiAudit

/-- On a nonzero finite measure space, the constants embed isometrically in `L²`. -/
theorem exists_const_isometry {α : Type*} [MeasurableSpace α] (μ : Measure α) [IsFiniteMeasure μ] (h0 : μ ≠ 0) :
    ∃ (T : ℂ →ₗᵢ[ℂ] Lp ℂ 2 μ) (c : ℂ), ∀ z : ℂ, ∀ᵐ x ∂μ, T z x = z * c := by
  have : NeZero μ := ⟨h0⟩
  have hpos : 0 < μ.real Set.univ := ENNReal.toReal_pos (by simpa using h0) (measure_ne_top μ _)
  set m : ℝ := μ.real Set.univ ^ (1 / (2 : ENNReal).toReal) with hm
  have hm0 : 0 < m := Real.rpow_pos_of_pos hpos _
  have hv : ‖Lp.const 2 μ ((m⁻¹ : ℝ) : ℂ)‖ = 1 := by
    rw [Lp.norm_const _ _ _ two_ne_zero, ← hm, Complex.norm_real, Real.norm_of_nonneg (inv_nonneg.2 hm0.le)]
    exact inv_mul_cancel₀ hm0.ne'
  refine ⟨⟨LinearMap.toSpanSingleton ℂ _ (Lp.const 2 μ ((m⁻¹ : ℝ) : ℂ)), fun z => ?_⟩, ((m⁻¹ : ℝ) : ℂ), fun z => ?_⟩
  · change ‖z • Lp.const 2 μ ((m⁻¹ : ℝ) : ℂ)‖ = ‖z‖
    rw [norm_smul, hv, mul_one]
  · exact Lp.coeFn_const 2 μ (z * ((m⁻¹ : ℝ) : ℂ))

section Triv

variable (G : Type*) [Group G] [TopologicalSpace G]

/-- The trivial one-dimensional representation. -/
def triv : HilbRep G where
  V := ℂ
  ρ := 1
  continuous_ρ _ := continuous_const

theorem triv_unitary : (triv G).Unitary := fun _ _ => rfl

theorem triv_irred : (triv G).Irred :=
  ⟨inferInstanceAs (Nontrivial ℂ), fun S _ _ => Ideal.eq_bot_or_top (K := ℂ) S⟩

end Triv

/-- In rank one there is exactly one cell for each `r ≤ 1`. -/
theorem card_cell_one {K : Type} [NontriviallyNormedField K] [IsUltrametricDist K] {r : ℕ} (hr : r ≤ 1)
    [Fintype (Satake.Cell 1 K r)] : Fintype.card (Satake.Cell 1 K r) = 1 := by
  rw [Fintype.card_eq_one_iff]
  have hsub : ∀ y z : Satake.Cell 1 K r, y.sub = z.sub → y = z := by
    rintro ⟨y, _⟩ ⟨z, _⟩ h
    cases h
    rfl
  interval_cases r
  · refine ⟨⟨⊤, by simp⟩, fun y => hsub _ _ (Submodule.eq_top_of_finrank_eq ?_)⟩
    simpa using y.rk
  · refine ⟨⟨⊥, by simp⟩, fun y => hsub _ _ (Submodule.finrank_eq_zero.1 ?_)⟩
    have := y.rk
    omega

theorem coeff_singleton (q a : ℂ) : q ^ (1 * (1 - 1)) * ({a} : Multiset ℂ).esymm 1 = a := by
  simp [Multiset.esymm, Multiset.powersetCard_one]

theorem coeff_one (q : ℂ) {r : ℕ} (hr : r ≤ 1) : q ^ (r * (1 - r)) * ({1} : Multiset ℂ).esymm r = 1 := by
  interval_cases r
  · simp
  · exact coeff_singleton q 1

variable {F : Type} [Field F] [NumberField F] {C : Completions F}

/-- **The trivial representation of GL(1) is a cusp**, for every sound atlas. -/
theorem triv_cusp (A : Atlas C 1) (hA : A.Sound) : A.Cusp (triv (MGL 1 (Adeles C))) := by
  have := hA.finite
  obtain ⟨T, c, hT⟩ := exists_const_isometry A.space hA.nonzero
  refine ⟨triv_unitary _, triv_irred _, 0, T, fun g v => ?_, fun v l r h hl hr => by omega⟩
  have e : ((A.norm g : ℂ) ^ (Complex.I * ((0 : ℝ) : ℂ))) • (triv (MGL 1 (Adeles C))).ρ g v = v := by
    have h1 : (A.norm g : ℂ) ^ (Complex.I * ((0 : ℝ) : ℂ)) = 1 := by simp
    rw [h1, one_smul]
    rfl
  rw [e]
  filter_upwards [hT v, (hA.invariant g⁻¹).quasiMeasurePreserving.ae (hT v)] with x h1 h2
  exact h1.trans h2.symm

/-- **The Satake parameter of the trivial representation is exactly `{1}`**, for every atlas. -/
theorem satakeMatch_triv_iff (A : Atlas C 1) (v : FinPlace F) (roots : Multiset ℂ) :
    A.SatakeMatch (triv (MGL 1 (Adeles C))) v roots ↔ roots = {1} := by
  constructor
  · rintro ⟨σ, hc, hh⟩
    obtain ⟨T, hT⟩ := hc.embeds
    have fix : ∀ g u, σ.ρ g u = u := fun g u => T.injective (hT g u)
    obtain ⟨x, hx0, hx⟩ := hh.spherical
    obtain ⟨a, rfl⟩ := Multiset.card_eq_one.1 hh.card
    have e := hh.eigen 1 le_rfl x hx
    simp only [fix] at e
    rw [Finset.sum_const, Finset.card_univ, card_cell_one le_rfl, coeff_singleton, one_smul] at e
    have ha : a = 1 := smul_left_injective ℂ hx0 (by simpa using e.symm)
    rw [ha]
  · rintro rfl
    refine ⟨triv _, ⟨triv_unitary _, triv_irred _, LinearIsometry.id, fun _ _ => rfl⟩,
      ⟨⟨(1 : ℂ), (one_ne_zero : (1 : ℂ) ≠ 0), fun _ _ => rfl⟩, rfl, fun r hr x _ => ?_⟩⟩
    rw [coeff_one _ hr, one_smul]
    change ∑ _W : Satake.Cell 1 (C.K v.toPlace) r, (x : ℂ) = x
    rw [Finset.sum_const, Finset.card_univ, card_cell_one hr, one_smul]

/-- **The statement of `grandRiemannHypothesis` covers the Euler product with all parameters 1.** -/
theorem incompleteRH_one (h : type_of% (grandRiemannHypothesis F)) (S : Finset (FinPlace F)) :
    IncompleteRH S (fun _ => {1}) := by
  obtain ⟨C, A, hA, _, hstd, _⟩ := h
  exact hstd 1 one_ne_zero _ S _ (triv_cusp (A 1) (hA 1 one_ne_zero).1)
    fun v _ => (satakeMatch_triv_iff (A 1) v _).2 rfl

end OaiAudit
