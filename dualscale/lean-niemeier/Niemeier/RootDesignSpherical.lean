/-
  Niemeier/RootDesignSpherical.lean

  The roots of each of the 23 Niemeier lattices with roots, divided by their norm, are a spherical 3-design and
  not a spherical 4-design.

  `IsSphericalDesign t X` is the definition of `../lean/DualScale/Elenchus/Autoresearch/SphericalDesign.lean`:
  `X` is a finite non-empty set of unit vectors of a real Euclidean space, and the average over `X` of every
  polynomial function of degree at most `t` is its average over the unit sphere. That file is compiled here as it
  is, under Lean v4.36.0.

  A realisation of an integral lattice `L` is a `ℤ`-linear map `φ` from `L` to a real Euclidean space `E` with
  `⟪φ x, φ y⟫ = (x, y)`. `unitRoots L hL φ` is the finite set of the `φ v / √2`, `v` a vector of norm 2 of `L`.

  * `isSphericalDesign_three_unitRoots`: if the root sum of a positive definite lattice is a multiple of its form
    (`RootDesign.lean`), the lattice has a root and the realisation spans `E`, then `unitRoots` is a spherical
    3-design.
  * `not_isSphericalDesign_four_unitRoots`: if the dimension of `E` is at least 10, `unitRoots` is not a spherical
    4-design, for any integral lattice. The scalar product `k` of two roots is an integer, so `k² ≤ k⁴`, strictly
    for a root with itself (`k = 2`); summed over the roots, with the identities of degree 2 and 4 of a 4-design
    at a root, this gives `n + 2 < 12`. Dimension 9 is not covered by this argument.
  * `niemeier_isSphericalDesign_three`, `niemeier_not_isSphericalDesign_four`, `niemeier_strength_le_three`,
    `niemeier_isSphericalDesign_iff`: the two statements for the lattice of each of the 23 rows, and every
    realisation (that spans, for the first); together, the strengths of these roots are 0, 1, 2 and 3.
  * `niemeier_exists_realisation`, `niemeier_exists_design`: such a realisation exists.
  * `tau_to_root_design`: the congruence of `τ` modulo 691, the vectors of the Leech lattice, the vectors of the
    lattice of a row, its roots as a 3-design, and `τ(m)` in the second moment of that design, in one statement.

  What is NOT here: any statement on an even unimodular lattice of rank 24 that is not one of the 23 constructed
  by TauCeti; the vectors of norm 4, 6, ...; Venkov's argument by theta series with harmonic coefficients (see the
  header of `RootDesign.lean`).

  Written by an AI (Claude Code), 27 December 2026. No human review. Classical mathematics (bib keys `Venkov1978`,
  `Venkov2001`, `DelsarteGoethalsSeidel1977`, none opened here): no novelty claim.
-/
import Niemeier.RootDesign
import DualScale.Elenchus.Autoresearch.SphericalDesign

open TauCeti TauCeti.IntegralLattice DualScale.Elenchus.Autoresearch.SphericalDesign
open scoped RealInnerProductSpace

namespace DualScale.Niemeier.RootDesign

/-! ## 1. A lattice in a Euclidean space -/

/-- For an integer `k`, `k² ≤ k⁴`. -/
theorem int_sq_le_pow_four (k : ℤ) : k ^ 2 ≤ k ^ 4 := by
  rcases eq_or_ne k 0 with rfl | hk
  · norm_num
  · have hpos : 0 < k ^ 2 := by positivity
    have h1 : 1 ≤ k ^ 2 := by linarith
    nlinarith [mul_nonneg (sq_nonneg k) (sub_nonneg.mpr h1)]

section Realisation

variable {V : Type*} [AddCommGroup V] [Module ℚ V] (L : IntegralLattice V)
variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

open Classical in
/-- The roots of a lattice in a realisation `φ`, divided by their norm `√2`: the finite set of the `φ v / √2`,
`v` a vector of norm 2 of the lattice. -/
noncomputable def unitRoots (hL : L.IsPosDef) (φ : L →ₗ[ℤ] E) : Finset E :=
  (hL.finite_vectorsOfNorm 2).toFinset.image fun v => (Real.sqrt 2)⁻¹ • φ v

theorem mem_unitRoots (hL : L.IsPosDef) (φ : L →ₗ[ℤ] E) (x : E) :
    x ∈ unitRoots L hL φ ↔ ∃ v : L, L.norm (v : V) = 2 ∧ (Real.sqrt 2)⁻¹ • φ v = x := by
  classical
  simp only [unitRoots, Finset.mem_image, Set.Finite.mem_toFinset, mem_vectorsOfNorm]

theorem inner_realisation (φ : L →ₗ[ℤ] E) (hφ : ∀ x y : L, ⟪φ x, φ y⟫ = L.integralForm x y)
    (x y : L) : ⟪φ x, φ y⟫ = ((L.form x y : ℚ) : ℝ) := by
  rw [hφ, ← integralForm_cast]
  norm_cast

theorem norm_sq_of_root (φ : L →ₗ[ℤ] E) (hφ : ∀ x y : L, ⟪φ x, φ y⟫ = L.integralForm x y)
    (v : L) (hv : L.norm (v : V) = 2) : ‖φ v‖ ^ 2 = 2 := by
  rw [← real_inner_self_eq_norm_sq, inner_realisation L φ hφ, ← norm_apply, hv]
  norm_num

theorem sqrt_two_inv_sq : ((Real.sqrt 2)⁻¹ : ℝ) ^ 2 = 1 / 2 := by
  rw [inv_pow, Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 2)]
  norm_num

theorem norm_of_mem_unitRoots (hL : L.IsPosDef) (φ : L →ₗ[ℤ] E)
    (hφ : ∀ x y : L, ⟪φ x, φ y⟫ = L.integralForm x y) {x : E} (hx : x ∈ unitRoots L hL φ) :
    ‖x‖ = 1 := by
  obtain ⟨v, hv, rfl⟩ := (mem_unitRoots L hL φ x).mp hx
  have h2 := norm_sq_of_root L φ hφ v hv
  have hs : ‖φ v‖ = Real.sqrt 2 := by
    rw [← h2, Real.sqrt_sq (norm_nonneg _)]
  rw [_root_.norm_smul, hs, Real.norm_of_nonneg (inv_nonneg.mpr (Real.sqrt_nonneg 2))]
  exact inv_mul_cancel₀ (Real.sqrt_ne_zero'.mpr (by norm_num))

theorem neg_mem_unitRoots (hL : L.IsPosDef) (φ : L →ₗ[ℤ] E) {x : E} (hx : x ∈ unitRoots L hL φ) :
    -x ∈ unitRoots L hL φ := by
  obtain ⟨v, hv, rfl⟩ := (mem_unitRoots L hL φ x).mp hx
  refine (mem_unitRoots L hL φ _).mpr ⟨-v, ?_, ?_⟩
  · have h : ((-v : L) : V) = -(v : V) := rfl
    rw [h, L.norm_neg]
    exact hv
  · rw [map_neg, smul_neg]

theorem injective_of_isPosDef (hL : L.IsPosDef) (φ : L →ₗ[ℤ] E)
    (hφ : ∀ x y : L, ⟪φ x, φ y⟫ = L.integralForm x y) : Function.Injective φ := by
  have : L.IsNondegenerate := ⟨(L.isPosDef_iff_isPosSemidef_and_nondegenerate.mp hL).2⟩
  exact injective_of_inner_eq hφ

theorem injective_unit (hL : L.IsPosDef) (φ : L →ₗ[ℤ] E)
    (hφ : ∀ x y : L, ⟪φ x, φ y⟫ = L.integralForm x y) :
    Function.Injective fun v : L => (Real.sqrt 2)⁻¹ • φ v := fun _ _ h =>
  injective_of_isPosDef L hL φ hφ
    (smul_right_injective E (inv_ne_zero (Real.sqrt_ne_zero'.mpr (by norm_num))) h)

theorem card_unitRoots (hL : L.IsPosDef) (φ : L →ₗ[ℤ] E)
    (hφ : ∀ x y : L, ⟪φ x, φ y⟫ = L.integralForm x y) :
    (unitRoots L hL φ).card = L.representationNumber 2 := by
  classical
  rw [unitRoots, Finset.card_image_of_injective _ (injective_unit L hL φ hφ), representationNumber_def,
    Set.ncard_eq_toFinset_card _ (hL.finite_vectorsOfNorm 2)]

/-- The root sum in a realisation: `∑ ⟪a, φ v⟫ ⟪b, φ v⟫ = c ⟪a, b⟫` for all `a`, `b` of the Euclidean space. -/
theorem sum_inner_mul_inner_roots (hL : L.IsPosDef) (φ : L →ₗ[ℤ] E)
    (hφ : ∀ x y : L, ⟪φ x, φ y⟫ = L.integralForm x y)
    (hspan : Submodule.span ℝ (Set.range φ) = ⊤) {c : ℚ}
    (hc : ∀ x y : V, rootSum L x y = c * L.form x y) (a b : E) :
    ∑ v ∈ (hL.finite_vectorsOfNorm 2).toFinset, ⟪a, φ v⟫ * ⟪b, φ v⟫ = c * ⟪a, b⟫ := by
  have hbase : ∀ x y : L, ∑ v ∈ (hL.finite_vectorsOfNorm 2).toFinset, ⟪φ x, φ v⟫ * ⟪φ y, φ v⟫
      = c * ⟪φ x, φ y⟫ := by
    intro x y
    simp only [inner_realisation L φ hφ]
    have h := hc x y
    rw [rootSum, rootSet, finsum_mem_image Subtype.val_injective.injOn,
      finsum_mem_eq_finite_toFinset_sum _ (hL.finite_vectorsOfNorm 2)] at h
    have h' := congrArg (fun q : ℚ => (q : ℝ)) h
    simp only [Rat.cast_sum, Rat.cast_mul] at h'
    rw [← h']
    refine Finset.sum_congr rfl fun v _ => ?_
    rw [L.isSymm.eq (x : V) (v : V), L.isSymm.eq (y : V) (v : V)]
  have hA : ∀ y : L, ∑ v ∈ (hL.finite_vectorsOfNorm 2).toFinset, ⟪a, φ v⟫ * ⟪φ y, φ v⟫
      = c * ⟪a, φ y⟫ := by
    intro y
    have ha : a ∈ Submodule.span ℝ (Set.range φ) := by rw [hspan]; trivial
    induction ha using Submodule.span_induction with
    | mem z hz =>
      obtain ⟨x, rfl⟩ := hz
      exact hbase x y
    | zero => simp
    | add z w _ _ hz hw =>
      have e : ∀ v : L, ⟪z + w, φ v⟫ * ⟪φ y, φ v⟫ =
          ⟪z, φ v⟫ * ⟪φ y, φ v⟫ + ⟪w, φ v⟫ * ⟪φ y, φ v⟫ := fun v => by
        rw [inner_add_left]; ring
      simp only [e]
      rw [Finset.sum_add_distrib, hz, hw, inner_add_left]
      ring
    | smul t z _ hz =>
      have e : ∀ v : L, ⟪t • z, φ v⟫ * ⟪φ y, φ v⟫ = t * (⟪z, φ v⟫ * ⟪φ y, φ v⟫) := fun v => by
        rw [real_inner_smul_left]; ring
      simp only [e]
      rw [← Finset.mul_sum, hz, real_inner_smul_left]
      ring
  have hb : b ∈ Submodule.span ℝ (Set.range φ) := by rw [hspan]; trivial
  induction hb using Submodule.span_induction with
  | mem z hz =>
    obtain ⟨y, rfl⟩ := hz
    exact hA y
  | zero => simp
  | add z w _ _ hz hw =>
    have e : ∀ v : L, ⟪a, φ v⟫ * ⟪z + w, φ v⟫ =
        ⟪a, φ v⟫ * ⟪z, φ v⟫ + ⟪a, φ v⟫ * ⟪w, φ v⟫ := fun v => by
      rw [inner_add_left]; ring
    simp only [e]
    rw [Finset.sum_add_distrib, hz, hw, inner_add_right]
    ring
  | smul t z _ hz =>
    have e : ∀ v : L, ⟪a, φ v⟫ * ⟪t • z, φ v⟫ = t * (⟪a, φ v⟫ * ⟪z, φ v⟫) := fun v => by
      rw [real_inner_smul_left]; ring
    simp only [e]
    rw [← Finset.mul_sum, hz, real_inner_smul_right]
    ring

/-- The second moment of the unit roots. -/
theorem sum_unitRoots_inner_sq (hL : L.IsPosDef) (φ : L →ₗ[ℤ] E)
    (hφ : ∀ x y : L, ⟪φ x, φ y⟫ = L.integralForm x y)
    (hspan : Submodule.span ℝ (Set.range φ) = ⊤) {c : ℚ}
    (hc : ∀ x y : V, rootSum L x y = c * L.form x y) (a : E) :
    ∑ x ∈ unitRoots L hL φ, ⟪a, x⟫ ^ 2 = (c / 2) * ‖a‖ ^ 2 := by
  classical
  rw [unitRoots, Finset.sum_image fun v _ w _ h => injective_unit L hL φ hφ h]
  have h := sum_inner_mul_inner_roots L hL φ hφ hspan hc a a
  have hterm : ∀ v : L, ⟪a, (Real.sqrt 2)⁻¹ • φ v⟫ ^ 2 = (1 / 2) * (⟪a, φ v⟫ * ⟪a, φ v⟫) :=
    fun v => by
      rw [real_inner_smul_right, mul_pow, sqrt_two_inv_sq]
      ring
  simp only [hterm]
  rw [← Finset.mul_sum, h, real_inner_self_eq_norm_sq]
  ring

variable [FiniteDimensional ℝ E] [MeasurableSpace E] [BorelSpace E]

/-- **Strength 3.** If the root sum of a positive definite lattice is a multiple of its form, its roots, in a
realisation that spans the space and divided by their norm, are a spherical 3-design. -/
theorem isSphericalDesign_three_unitRoots (hL : L.IsPosDef) (φ : L →ₗ[ℤ] E)
    (hφ : ∀ x y : L, ⟪φ x, φ y⟫ = L.integralForm x y)
    (hspan : Submodule.span ℝ (Set.range φ) = ⊤) {c : ℚ}
    (hc : ∀ x y : V, rootSum L x y = c * L.form x y) (hne : (L.vectorsOfNorm 2).Nonempty) :
    IsSphericalDesign 3 (unitRoots L hL φ) := by
  have hX : ∀ x ∈ unitRoots L hL φ, ‖x‖ = 1 := fun x hx => norm_of_mem_unitRoots L hL φ hφ hx
  have hsym : ∀ x ∈ unitRoots L hL φ, -x ∈ unitRoots L hL φ := fun x hx => neg_mem_unitRoots L hL φ hx
  have hne' : (unitRoots L hL φ).Nonempty := by
    obtain ⟨v, hv⟩ := hne
    exact ⟨_, (mem_unitRoots L hL φ _).mpr ⟨v, mem_vectorsOfNorm.mp hv, rfl⟩⟩
  refine isSphericalDesign_three_of_moments hX hne' (c := (c : ℝ) / 2) (fun a => ?_) (fun a => ?_)
    (fun a => ?_)
  · exact sum_eq_zero_of_symmetric hsym (f := fun x => ⟪a, x⟫) fun x => inner_neg_right a x
  · exact sum_unitRoots_inner_sq L hL φ hφ hspan hc a
  · exact sum_eq_zero_of_symmetric hsym (f := fun x => ⟪a, x⟫ ^ 3) fun x => by
      rw [inner_neg_right]; ring

/-- **No strength 4 from dimension 10 on.** In a space of dimension at least 10, the roots of an integral
lattice, divided by their norm, are not a spherical 4-design: the scalar products of two roots are integers,
`k² ≤ k⁴` for an integer `k`, and the inequality is strict for a root with itself (`k = 2`). -/
theorem not_isSphericalDesign_four_unitRoots (hL : L.IsPosDef) (φ : L →ₗ[ℤ] E)
    (hφ : ∀ x y : L, ⟪φ x, φ y⟫ = L.integralForm x y) (hn : 9 < Module.finrank ℝ E) :
    ¬ IsSphericalDesign 4 (unitRoots L hL φ) := by
  intro h
  obtain ⟨x0, hx0⟩ := h.2.1
  obtain ⟨α, hα, -⟩ := (mem_unitRoots L hL φ x0).mp hx0
  have h4 := h.sum_inner_pow_four le_rfl (φ α)
  have h2 := h.sum_inner_sq (by norm_num) (φ α)
  have hnorm : ‖φ α‖ ^ 2 = 2 := norm_sq_of_root L φ hφ α hα
  have hnorm4 : ‖φ α‖ ^ 4 = 4 := by
    rw [show ‖φ α‖ ^ 4 = (‖φ α‖ ^ 2) ^ 2 by ring, hnorm]
    norm_num
  have hterm : ∀ x ∈ unitRoots L hL φ, ⟪φ α, x⟫ ^ 2 / 2 ≤ ⟪φ α, x⟫ ^ 4 := by
    intro x hx
    obtain ⟨v, -, rfl⟩ := (mem_unitRoots L hL φ x).mp hx
    have hk2 : ((L.integralForm α v : ℤ) : ℝ) ^ 2 ≤ ((L.integralForm α v : ℤ) : ℝ) ^ 4 := by
      exact_mod_cast int_sq_le_pow_four (L.integralForm α v)
    rw [real_inner_smul_right, hφ α v]
    have e2 : ((Real.sqrt 2)⁻¹ * ((L.integralForm α v : ℤ) : ℝ)) ^ 2 / 2 =
        ((L.integralForm α v : ℤ) : ℝ) ^ 2 / 4 := by
      rw [mul_pow, sqrt_two_inv_sq]; ring
    have e4 : ((Real.sqrt 2)⁻¹ * ((L.integralForm α v : ℤ) : ℝ)) ^ 4 =
        ((L.integralForm α v : ℤ) : ℝ) ^ 4 / 4 := by
      rw [mul_pow, show ((Real.sqrt 2)⁻¹ : ℝ) ^ 4 = ((Real.sqrt 2)⁻¹ ^ 2) ^ 2 by ring, sqrt_two_inv_sq]
      ring
    rw [e2, e4]
    linarith
  have hmem : (Real.sqrt 2)⁻¹ • φ α ∈ unitRoots L hL φ := (mem_unitRoots L hL φ _).mpr ⟨α, hα, rfl⟩
  have hstrict : ⟪φ α, (Real.sqrt 2)⁻¹ • φ α⟫ ^ 2 / 2 < ⟪φ α, (Real.sqrt 2)⁻¹ • φ α⟫ ^ 4 := by
    have e : ⟪φ α, (Real.sqrt 2)⁻¹ • φ α⟫ = (Real.sqrt 2)⁻¹ * 2 := by
      rw [real_inner_smul_right, real_inner_self_eq_norm_sq, hnorm]
    rw [e, mul_pow, mul_pow, show ((Real.sqrt 2)⁻¹ : ℝ) ^ 4 = ((Real.sqrt 2)⁻¹ ^ 2) ^ 2 by ring,
      sqrt_two_inv_sq]
    norm_num
  have hsum := Finset.sum_lt_sum hterm ⟨_, hmem, hstrict⟩
  rw [← Finset.sum_div, h2, h4, hnorm, hnorm4] at hsum
  have hN : (0 : ℝ) < (unitRoots L hL φ).card := by exact_mod_cast h.2.1.card_pos
  have hn10 : 10 ≤ Module.finrank ℝ E := by omega
  have hn' : (10 : ℝ) ≤ Module.finrank ℝ E := by exact_mod_cast hn10
  generalize ((unitRoots L hL φ).card : ℝ) = N at hsum hN
  generalize (Module.finrank ℝ E : ℝ) = n at hsum hn'
  have hn0 : 0 < n := by linarith
  have hn2 : 0 < n + 2 := by linarith
  have e1 : N / n * 2 / 2 = N / n := by ring
  have e3 : 3 * N / (n * (n + 2)) * 4 = N / n * (12 / (n + 2)) := by
    rw [div_mul_div_comm, div_mul_eq_mul_div, div_left_inj₀ (mul_pos hn0 hn2).ne']
    ring
  rw [e1, e3] at hsum
  have hq : 0 < N / n := div_pos hN hn0
  have h1 : 1 < 12 / (n + 2) := by
    by_contra hle
    rw [not_lt] at hle
    have := mul_le_mul_of_nonneg_left hle hq.le
    linarith
  rw [lt_div_iff₀ hn2] at h1
  linarith

/-- The same with the rank of the lattice: a realisation is injective on a basis, so the dimension of the space
is at least the rank. -/
theorem not_isSphericalDesign_four_unitRoots_of_finrank (hL : L.IsPosDef) (φ : L →ₗ[ℤ] E)
    (hφ : ∀ x y : L, ⟪φ x, φ y⟫ = L.integralForm x y) (hn : 9 < Module.finrank ℤ L) :
    ¬ IsSphericalDesign 4 (unitRoots L hL φ) := by
  refine not_isSphericalDesign_four_unitRoots L hL φ hφ (lt_of_lt_of_le hn ?_)
  have : L.IsNondegenerate := ⟨(L.isPosDef_iff_isPosSemidef_and_nondegenerate.mp hL).2⟩
  have hli := linearIndependent_comp_basis hφ (Module.finBasis ℤ L)
  simpa using hli.fintype_card_le_finrank

end Realisation

/-! ## 2. The 23 Niemeier lattices with roots -/

open DualScale.Elenchus.Autoresearch.TauCongruences DualScale.Elenchus.Autoresearch.Tau691

section Rows

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E] [FiniteDimensional ℝ E]
  [MeasurableSpace E] [BorelSpace E]

theorem niemeier_roots_nonempty (r : RootfulNiemeierType) : (r.lattice.vectorsOfNorm 2).Nonempty := by
  apply Set.nonempty_of_ncard_ne_zero
  rw [← representationNumber_def, r.representationNumber_lattice_two, rootCount_eq]
  have : 0 < r.coxeterNumber := by cases r <;> decide
  omega

/-- **The roots of a Niemeier lattice with roots are a spherical 3-design**, in every realisation that spans. -/
theorem niemeier_isSphericalDesign_three (r : RootfulNiemeierType) (φ : r.lattice →ₗ[ℤ] E)
    (hφ : ∀ x y : r.lattice, ⟪φ x, φ y⟫ = r.lattice.integralForm x y)
    (hspan : Submodule.span ℝ (Set.range φ) = ⊤) :
    IsSphericalDesign 3 (unitRoots r.lattice r.isPosDef_lattice φ) :=
  isSphericalDesign_three_unitRoots r.lattice r.isPosDef_lattice φ hφ hspan
    (c := 2 * r.coxeterNumber) (fun x y => rootSum_lattice r x y)
    (niemeier_roots_nonempty r)

/-- **They are not a spherical 4-design**, in any realisation. -/
theorem niemeier_not_isSphericalDesign_four (r : RootfulNiemeierType) (φ : r.lattice →ₗ[ℤ] E)
    (hφ : ∀ x y : r.lattice, ⟪φ x, φ y⟫ = r.lattice.integralForm x y) :
    ¬ IsSphericalDesign 4 (unitRoots r.lattice r.isPosDef_lattice φ) :=
  not_isSphericalDesign_four_unitRoots_of_finrank r.lattice r.isPosDef_lattice φ hφ
    (by rw [r.finrank_lattice]; norm_num)


/-- The strength is exactly 3: a strength that holds is at most 3. -/
theorem niemeier_strength_le_three (r : RootfulNiemeierType) (φ : r.lattice →ₗ[ℤ] E)
    (hφ : ∀ x y : r.lattice, ⟪φ x, φ y⟫ = r.lattice.integralForm x y) {t : ℕ}
    (h : IsSphericalDesign t (unitRoots r.lattice r.isPosDef_lattice φ)) : t ≤ 3 := by
  by_contra hlt
  exact niemeier_not_isSphericalDesign_four r φ hφ (h.mono (by omega))

/-- **The strengths of the roots of a Niemeier lattice with roots are 0, 1, 2 and 3**, in every realisation that
spans. -/
theorem niemeier_isSphericalDesign_iff (r : RootfulNiemeierType) (φ : r.lattice →ₗ[ℤ] E)
    (hφ : ∀ x y : r.lattice, ⟪φ x, φ y⟫ = r.lattice.integralForm x y)
    (hspan : Submodule.span ℝ (Set.range φ) = ⊤) (t : ℕ) :
    IsSphericalDesign t (unitRoots r.lattice r.isPosDef_lattice φ) ↔ t ≤ 3 :=
  ⟨niemeier_strength_le_three r φ hφ, fun h => (niemeier_isSphericalDesign_three r φ hφ hspan).mono h⟩

/-- **From the congruence of `τ` to the design of the roots, in one statement.** For a row `r` of the table of the
23 Niemeier lattices with roots, `h` its Coxeter number, `N` its lattice, `Λ` the Leech lattice, an integer
`m ≥ 1`, and a realisation `φ` of `N` that spans a Euclidean space:

1. `τ(m) ≡ σ₁₁(m) (mod 691)` (Ramanujan; `../lean`);
2. the number of vectors of norm `2m` of `Λ` is a multiple of `65520` (`Bridge.lean`);
3. `r_N(2m) = r_Λ(2m) + 24 h τ(m)` (`Rootful.lean`);
4. the roots of `N`, divided by `√2`, are `24 h` unit vectors,
5. a spherical 3-design,
6. not a spherical 4-design;
7. `24 τ(m) ∑ ⟪a, x⟫² = (r_N(2m) - r_Λ(2m)) ‖a‖²`, the sum over these unit vectors `x`, for every `a`.

Each part is a statement proved before; this one only puts them side by side, so that one `#print axioms` covers
the whole chain. -/
theorem tau_to_root_design (r : RootfulNiemeierType) {m : ℕ} (hm : m ≠ 0) (φ : r.lattice →ₗ[ℤ] E)
    (hφ : ∀ x y : r.lattice, ⟪φ x, φ y⟫ = r.lattice.integralForm x y)
    (hspan : Submodule.span ℝ (Set.range φ) = ⊤) :
    (691 : ℤ) ∣ tau m - ((ArithmeticFunction.sigma 11 m : ℕ) : ℤ) ∧
    (65520 : ℤ) ∣ (leechLattice.representationNumber (2 * m) : ℤ) ∧
    (r.lattice.representationNumber (2 * m) : ℤ) =
      (leechLattice.representationNumber (2 * m) : ℤ) + 24 * r.coxeterNumber * tau m ∧
    (unitRoots r.lattice r.isPosDef_lattice φ).card = 24 * r.coxeterNumber ∧
    IsSphericalDesign 3 (unitRoots r.lattice r.isPosDef_lattice φ) ∧
    ¬ IsSphericalDesign 4 (unitRoots r.lattice r.isPosDef_lattice φ) ∧
    ∀ a : E, 24 * (tau m : ℝ) * ∑ x ∈ unitRoots r.lattice r.isPosDef_lattice φ, ⟪a, x⟫ ^ 2 =
      ((r.lattice.representationNumber (2 * m) : ℝ) - leechLattice.representationNumber (2 * m)) *
        ‖a‖ ^ 2 := by
  have hrep := niemeier_representationNumber r m
  rw [rootCount_eq] at hrep
  push_cast at hrep
  have hsq : ∀ a : E, ∑ x ∈ unitRoots r.lattice r.isPosDef_lattice φ, ⟪a, x⟫ ^ 2 =
      (r.coxeterNumber : ℝ) * ‖a‖ ^ 2 := by
    intro a
    rw [sum_unitRoots_inner_sq r.lattice r.isPosDef_lattice φ hφ hspan (c := 2 * r.coxeterNumber)
      (fun x y => rootSum_lattice r x y) a]
    push_cast
    ring
  refine ⟨ramanujan_tau_691 m, leech_dvd hm, by linear_combination hrep, ?_,
    niemeier_isSphericalDesign_three r φ hφ hspan, niemeier_not_isSphericalDesign_four r φ hφ, fun a => ?_⟩
  · rw [card_unitRoots r.lattice r.isPosDef_lattice φ hφ, r.representationNumber_lattice_two, rootCount_eq]
  · have hR : (r.lattice.representationNumber (2 * m) : ℝ) =
        leechLattice.representationNumber (2 * m) + 24 * r.coxeterNumber * tau m := by
      exact_mod_cast hrep
    rw [hsq a, hR]
    ring

end Rows

/-- A row has a realisation that spans: the hypotheses of the statements above can be met. -/
theorem niemeier_exists_realisation (r : RootfulNiemeierType) :
    ∃ φ : r.lattice →ₗ[ℤ] EuclideanSpace ℝ (Fin (Module.finrank ℤ r.lattice)),
      (∀ x y : r.lattice, ⟪φ x, φ y⟫ = r.lattice.integralForm x y) ∧
        Submodule.span ℝ (Set.range φ) = ⊤ :=
  r.isPosDef_lattice.exists_realization

/-- **Both, in one realisation that exists**: the two statements above are not empty. -/
theorem niemeier_exists_design (r : RootfulNiemeierType) :
    ∃ φ : r.lattice →ₗ[ℤ] EuclideanSpace ℝ (Fin (Module.finrank ℤ r.lattice)),
      (∀ x y : r.lattice, ⟪φ x, φ y⟫ = r.lattice.integralForm x y) ∧
        IsSphericalDesign 3 (unitRoots r.lattice r.isPosDef_lattice φ) ∧
          ¬ IsSphericalDesign 4 (unitRoots r.lattice r.isPosDef_lattice φ) := by
  obtain ⟨φ, hφ, hspan⟩ := r.isPosDef_lattice.exists_realization
  exact ⟨φ, hφ, niemeier_isSphericalDesign_three r φ hφ hspan, niemeier_not_isSphericalDesign_four r φ hφ⟩

end DualScale.Niemeier.RootDesign
