/-
Negative witness for `grandRiemannHypothesis` of openai/math: in rank `n ≥ 2` the trivial representation is not a `Cusp`.

`Audit/RankOne.lean` shows that it is one for `n = 1`, where the constant-term condition is empty. Here the condition
has content, and it refuses the simplest object that must be refused (one-dimensional, hence not cuspidal).

* `aeconst_of_invariant`: on a homogeneous space, a function invariant under every translation, up to null sets, is
  almost everywhere constant (Fubini; no regularity assumption on the measure);
* `locallyCompact_adeles`, `secondCountable_adeles`: the adeles of a `Sound` atlas are locally compact and second
  countable. `Sound` does not say so; it follows from its compactness and isometry clauses;
* `exists_norm_scalar`, `scalar_comm`: a real scalar `a > 0` has norm `a ^ M` with `M > 0`, and is central. This rules
  out a nonzero imaginary twist for the trivial representation;
* `not_cusp_triv`: the result.

Not shown: that other non-cuspidal representations are refused, that any given cuspidal one is accepted in rank ≥ 2, or
anything about the proof of `grandRiemannHypothesis`.
-/
import Audit.RankOne

open MeasureTheory NumberField Filter Topology IsDedekindDomain
open OAI.NumberTheory.Langlands OAI.NumberTheory.Langlands.Challenges
open scoped RestrictedProduct Matrix

noncomputable section

namespace OaiAudit

/-! ### Invariant functions on a homogeneous space -/

theorem aeconst_of_invariant {G X : Type*} [Group G] [TopologicalSpace G] [IsTopologicalGroup G]
    [SecondCountableTopology G] [MeasurableSpace G] [BorelSpace G] [TopologicalSpace X] [MulAction G X]
    [MulAction.IsPretransitive G X] [ContinuousSMul G X] [SecondCountableTopology X] [MeasurableSpace X] [BorelSpace X]
    (ν : Measure G) [SFinite ν] [ν.IsMulLeftInvariant] (hν : ν ≠ 0) (μ : Measure X) [SFinite μ] (hμ : μ ≠ 0)
    (hinv : ∀ g : G, MeasurePreserving (g • ·) μ μ) (f : X → ℂ) (hf : Measurable f)
    (h : ∀ g : G, ∀ᵐ x ∂μ, f (g⁻¹ • x) = f x) : ∃ c, ∀ᵐ x ∂μ, f x = c := by
  have hact : Measurable fun p : G × X => p.1⁻¹ • p.2 := (continuous_fst.inv.smul continuous_snd).measurable
  have hs : MeasurableSet {p : G × X | f (p.1⁻¹ • p.2) = f p.2} :=
    measurableSet_eq_fun (hf.comp hact) (hf.comp measurable_snd)
  have h2 : ∀ᵐ x ∂μ, ∀ᵐ g ∂ν, f (g⁻¹ • x) = f x := (Measure.ae_ae_comm (μ := ν) (ν := μ) (p := fun g x => f (g⁻¹ • x) = f x) hs).1 (ae_of_all _ h)
  have : (ae μ).NeBot := ae_neBot.2 hμ
  have : (ae ν).NeBot := ae_neBot.2 hν
  obtain ⟨x₀, hx₀⟩ := h2.exists
  have h3 : ∀ x : X, ∀ᵐ g ∂ν, f (g⁻¹ • x) = f x₀ := by
    intro x
    obtain ⟨k, rfl⟩ := MulAction.exists_smul_eq G x₀ x
    filter_upwards [(measurePreserving_mul_left ν k⁻¹).quasiMeasurePreserving.ae hx₀] with g hg
    rw [← hg, smul_smul]
    simp [mul_inv_rev]
  have hs' : MeasurableSet {p : G × X | f (p.1⁻¹ • p.2) = f x₀} :=
    measurableSet_eq_fun (hf.comp hact) measurable_const
  obtain ⟨g, hg⟩ := ((Measure.ae_ae_comm (μ := ν) (ν := μ) (p := fun g x => f (g⁻¹ • x) = f x₀) hs').2
    (ae_of_all _ h3)).exists
  refine ⟨f x₀, ?_⟩
  filter_upwards [(hinv g).quasiMeasurePreserving.ae hg] with x hx
  simpa using hx

/-! ### Topology of the adeles -/

variable {F : Type} [Field F] [NumberField F] {C : Completions F} {n : ℕ}

theorem mem_ring_finite (v : FinPlace F) (x : C.K v.toPlace) : x ∈ C.ring v.toPlace ↔ ‖x‖ ≤ 1 := Iff.rfl

instance isOpen_ring : Fact (∀ v : Place F, IsOpen (C.ring v : Set (C.K v))) := by
  refine ⟨fun v => ?_⟩
  cases v with
  | finite v =>
    have e : (C.ring v.toPlace : Set (C.K v.toPlace)) = Metric.closedBall 0 1 := by
      ext x
      rw [mem_closedBall_zero_iff]
      exact mem_ring_finite v x
    exact e ▸ IsUltrametricDist.isOpen_closedBall (0 : C.K v.toPlace) one_ne_zero
  | infinite v => exact isOpen_univ

/-- For `n ≥ 2`, compactness of `GL_n` of the integers gives compactness of the integers. -/
theorem isCompact_ring (hn : 2 ≤ n) (A : Atlas C n) (hA : A.Sound) (v : FinPlace F) :
    IsCompact (C.ring v.toPlace : Set (C.K v.toPlace)) := by
  let i : Fin n := ⟨0, by omega⟩
  let j : Fin n := ⟨1, by omega⟩
  have hij : i ≠ j := by simp [i, j, Fin.ext_iff]
  have hcont : Continuous fun g : MGL n (C.K v.toPlace) => g.val i j :=
    Units.continuous_val.matrix_elem i j
  convert (hA.compact v.toPlace).image hcont using 1
  ext x
  constructor
  · intro hx
    have hx' : ‖x‖ ≤ 1 := hx
    have bound : ∀ c : C.K v.toPlace, ‖c‖ ≤ 1 → ∀ a b, ‖Matrix.transvection i j c a b‖ ≤ 1 := by
      intro c hc a b
      rw [Matrix.transvection, Matrix.add_apply]
      refine (IsUltrametricDist.norm_add_le_max _ _).trans (max_le ?_ ?_)
      · rw [Matrix.one_apply]
        split_ifs <;> simp
      · rw [Matrix.single_apply]
        split_ifs <;> simp [hc]
    refine ⟨⟨Matrix.transvection i j x, Matrix.transvection i j (-x), ?_, ?_⟩, ?_, ?_⟩
    · rw [Matrix.transvection_mul_transvection_same _ _ hij]; simp
    · rw [Matrix.transvection_mul_transvection_same _ _ hij]; simp
    · exact (hA.integral v _).2 ⟨bound x hx', bound (-x) (by simpa using hx')⟩
    · simp [Matrix.transvection, hij]
  · rintro ⟨g, hg, rfl⟩
    exact ((hA.integral v g).1 hg).1 i j

theorem locallyCompact_completion (hn : 2 ≤ n) (A : Atlas C n) (hA : A.Sound) (v : Place F) :
    LocallyCompactSpace (C.K v) := by
  cases v with
  | finite v =>
    exact (isCompact_ring hn A hA v).locallyCompactSpace_of_mem_nhds_of_addGroup (x := 0)
      ((isOpen_ring.out v.toPlace).mem_nhds (zero_mem (C.ring v.toPlace)))
  | infinite v => exact (hA.axis v).isClosedEmbedding.locallyCompactSpace

theorem locallyCompact_adeles (hn : 2 ≤ n) (A : Atlas C n) (hA : A.Sound) : LocallyCompactSpace (Adeles C) := by
  have := locallyCompact_completion hn A hA
  refine RestrictedProduct.locallyCompactSpace_of_addGroup (R := C.K) (B := C.ring) ?_
  refine (Set.finite_range (Place.infinite : InfinitePlace F → Place F)).subset fun v hv => ?_
  cases v with
  | finite v => exact (hv (isCompact_ring hn A hA v)).elim
  | infinite v => exact ⟨v, rfl⟩

instance countable_field : Countable F := (Module.finBasis ℚ F).equivFun.injective.countable

instance countable_place : Countable (Place F) := by
  have h1 : Countable (𝓞 F) := (FaithfulSMul.algebraMap_injective (𝓞 F) F).countable
  have h2 : Countable (Ideal (𝓞 F)) :=
    Function.Surjective.countable (f := fun s : Finset (𝓞 F) => Ideal.span (s : Set (𝓞 F)))
      fun I => IsNoetherian.noetherian I
  have h3 : Countable (FinPlace F) :=
    Function.Injective.countable (f := fun v : FinPlace F => v.asIdeal) fun _ _ h => HeightOneSpectrum.ext h
  refine Function.Surjective.countable (f := Sum.elim (Place.finite (K := F)) Place.infinite) fun v => ?_
  cases v with
  | finite v => exact ⟨.inl v, rfl⟩
  | infinite v => exact ⟨.inr v, rfl⟩

instance secondCountable_completion (v : Place F) : SecondCountableTopology (C.K v) := by
  have : TopologicalSpace.SeparableSpace (C.K v) := ⟨⟨_, Set.countable_range (C.emb v), C.dense v⟩⟩
  exact UniformSpace.secondCountable_of_separable _

instance secondCountable_adeles : SecondCountableTopology (Adeles C) := by
  have hS (T : Finset (Place F)) : cofinite ≤ 𝓟 ((T : Set (Place F))ᶜ) := by
    rw [le_principal_iff, mem_cofinite, compl_compl]
    exact T.finite_toSet
  let U (T : Finset (Place F)) : Set (Adeles C) :=
    Set.range (RestrictedProduct.inclusion C.K (fun v => (C.ring v : Set (C.K v))) (hS T))
  have hU (T : Finset (Place F)) : SecondCountableTopology (U T) := by
    have h1 : SecondCountableTopology (Πʳ v, [C.K v, (C.ring v : Set (C.K v))]_[𝓟 ((T : Set (Place F))ᶜ)]) :=
      RestrictedProduct.isEmbedding_coe_of_principal.secondCountableTopology
    exact (RestrictedProduct.isEmbedding_inclusion_principal (hS T)).toHomeomorph.symm.secondCountableTopology
  refine TopologicalSpace.secondCountableTopology_of_countable_cover (U := U)
    (fun T => (RestrictedProduct.isOpenEmbedding_inclusion_principal isOpen_ring.out (hS T)).isOpen_range) ?_
  refine Set.eq_univ_of_forall fun x => Set.mem_iUnion.2 ?_
  have hx : {v | ¬ x v ∈ (C.ring v : Set (C.K v))}.Finite := x.2
  refine ⟨hx.toFinset, ?_⟩
  simp only [U]
  rw [RestrictedProduct.range_inclusion]
  change ∀ᶠ v in 𝓟 _, _
  rw [eventually_principal]
  intro v hv
  by_contra hne
  exact hv (by simpa using hne)

instance secondCountable_gl {R : Type} [CommRing R] [TopologicalSpace R] [SecondCountableTopology R] :
    SecondCountableTopology (MGL n R) := by
  have h1 : SecondCountableTopology (Matrix (Fin n) (Fin n) R) :=
    inferInstanceAs (SecondCountableTopology (Fin n → Fin n → R))
  have h2 : SecondCountableTopology (Matrix (Fin n) (Fin n) R)ᵐᵒᵖ :=
    MulOpposite.opHomeomorph.symm.secondCountableTopology
  exact Units.isEmbedding_embedProduct.secondCountableTopology

/-! ### Real scalars -/

theorem scalar_map (A : Atlas C n) {z : MGL n (Adeles C)} {a : ℝ} (hz : A.Scalar z a) (v : InfinitePlace F) :
    (Atlas.projectMatrix C v z).val.map (A.axis v) = (a : ℂ) • (1 : Matrix (Fin n) (Fin n) ℂ) := by
  ext i j
  rw [Matrix.map_apply, hz.2 v i j, Matrix.smul_apply, Matrix.one_apply]
  split_ifs <;> simp

theorem ext_places {g h : MGL n (Adeles C)}
    (H : ∀ v : Place F, Atlas.projectMatrix C v g = Atlas.projectMatrix C v h) : g = h := by
  refine Units.ext (Matrix.ext fun i j => RestrictedProduct.ext _ _ fun v => ?_)
  exact congrArg (fun m : MGL n (C.K v) => m.val i j) (H v)

/-- Real scalars are central. -/
theorem scalar_comm (A : Atlas C n) {z : MGL n (Adeles C)} {a : ℝ} (hz : A.Scalar z a) (g : MGL n (Adeles C)) :
    z * g = g * z := by
  refine ext_places fun v => ?_
  rw [map_mul, map_mul]
  cases v with
  | finite v => rw [show Atlas.projectMatrix C (.finite v) z = 1 from hz.1 v, one_mul, mul_one]
  | infinite v =>
    refine Units.ext (Matrix.map_injective (A.axis v).injective ?_)
    simp only [Units.val_mul, Matrix.map_mul]
    rw [show (Atlas.projectMatrix C (.infinite v) z).val.map (A.axis v) = _ from scalar_map A hz v]
    simp

/-- The norm of the real scalar `a` is `a ^ M`, with one `M > 0` for all `a`. -/
theorem exists_norm_scalar (hn : 0 < n) (A : Atlas C n) (hA : A.Sound) :
    ∃ M : ℕ, 0 < M ∧ ∀ (z : MGL n (Adeles C)) (a : ℝ), 0 < a → A.Scalar z a → A.norm z = a ^ M := by
  classical
  refine ⟨∑ v : InfinitePlace F, n * A.degree v,
    Finset.sum_pos (fun v _ => Nat.mul_pos hn (hA.degree_pos v)) Finset.univ_nonempty, fun z a ha hz => ?_⟩
  let e : InfinitePlace F ↪ Place F := ⟨Place.infinite, fun _ _ h => by injection h⟩
  rw [(hA.total z).2, finprod_eq_prod_of_mulSupport_subset (s := Finset.univ.map e), Finset.prod_map,
    ← Finset.prod_pow_eq_pow_sum]
  · refine Finset.prod_congr rfl fun v _ => ?_
    change ‖(Atlas.projectMatrix C v z).val.det‖ ^ A.degree v = _
    have hd : A.axis v (Atlas.projectMatrix C v z).val.det = (a : ℂ) ^ n := by
      rw [RingHom.map_det]
      change ((Atlas.projectMatrix C v z).val.map (A.axis v)).det = _
      rw [scalar_map A hz v, Matrix.det_smul, Matrix.det_one, mul_one, Fintype.card_fin]
    have hnorm : ‖(Atlas.projectMatrix C v z).val.det‖ = a ^ n := by
      rw [← (hA.axis v).norm_map_of_map_zero (map_zero _), hd, norm_pow, Complex.norm_real, Real.norm_of_nonneg ha.le]
    rw [hnorm, pow_mul]
  · intro v hv
    cases v with
    | finite v =>
      refine (hv ?_).elim
      change ‖(Atlas.projectMatrix C (.finite v) z).val.det‖ ^ A.degree (.finite v) = 1
      rw [show Atlas.projectMatrix C (.finite v) z = 1 from hz.1 v]
      simp
    | infinite v => exact Finset.mem_coe.2 (Finset.mem_map_of_mem e (Finset.mem_univ v))

/-! ### The trivial representation is refused -/

theorem not_spectral (hn : 2 ≤ n) (A : Atlas C n) (hA : A.Sound) (t : ℝ) (T : ℂ →ₗᵢ[ℂ] Lp ℂ 2 A.space)
    (hT : ∀ (g : MGL n (Adeles C)) (v : ℂ),
      T (((A.norm g : ℂ) ^ (Complex.I * t)) • v) =ᵐ[A.space] fun x => T v (g⁻¹ • x))
    (hc : A.Cuspidal (T 1)) : False := by
  have := hA.borel
  have := hA.haar
  have := hA.quotientBorel
  have := hA.finite
  have := locallyCompact_adeles hn A hA
  have : LocallyCompactSpace (Matrix (Fin n) (Fin n) (Adeles C)) :=
    inferInstanceAs (LocallyCompactSpace (Fin n → Fin n → Adeles C))
  -- no imaginary twist
  have ht : t = 0 := by
    by_contra ht
    obtain ⟨M, hM, hnorm⟩ := exists_norm_scalar (by omega) A hA
    have hM' : (M : ℝ) ≠ 0 := by exact_mod_cast hM.ne'
    obtain ⟨z, hz⟩ := hA.split (Real.exp (Real.pi / (M * t))) (Real.exp_pos _)
    have hzc : z ∈ A.center := (hA.center z).2 ⟨1, z, _, Real.exp_pos _, hz, by simp⟩
    have hfix : ∀ x : A.Space, z⁻¹ • x = x := by
      intro x
      induction x using QuotientGroup.induction_on with
      | H g =>
        rw [inv_smul_eq_iff]
        change ((g : MGL n (Adeles C)) : A.Space) = ((z * g : MGL n (Adeles C)) : A.Space)
        rw [scalar_comm A hz g]
        exact (QuotientGroup.mk_mul_of_mem g hzc).symm
    have h1 : T (((A.norm z : ℂ) ^ (Complex.I * t)) • (1 : ℂ)) = T 1 := by
      refine Lp.ext ((hT z 1).trans (ae_of_all _ fun x => ?_))
      simp only [hfix]
    have h2 := T.injective h1
    have h3 : ((A.norm z : ℝ) : ℂ) ^ (Complex.I * t) = -1 := by
      have hy : (M : ℝ) * (Real.pi / (M * t)) * t = Real.pi := by field_simp
      rw [hnorm z _ (Real.exp_pos _) hz, ← Real.exp_nat_mul, Complex.cpow_def_of_ne_zero
        (by exact_mod_cast (Real.exp_pos _).ne'), ← Complex.ofReal_log (Real.exp_pos _).le, Real.log_exp,
        ← Complex.exp_pi_mul_I]
      have hy' : (((M : ℝ) * (Real.pi / (M * t)) : ℝ) : ℂ) * (t : ℂ) = Real.pi := by rw [← Complex.ofReal_mul, hy]
      congr 1
      linear_combination Complex.I * hy'
    rw [h3] at h2
    norm_num at h2
  subst ht
  -- so `T 1` is invariant, hence constant
  obtain ⟨c, hcst⟩ := aeconst_of_invariant A.haar (NeZero.ne _) A.space hA.nonzero hA.invariant (T 1)
    (Lp.stronglyMeasurable (T 1)).measurable fun g => by
      have h := hT g 1
      rw [show ((A.norm g : ℂ) ^ (Complex.I * ((0 : ℝ) : ℂ))) = 1 by simp, one_smul] at h
      exact h.symm
  have hc0 : c ≠ 0 := by
    rintro rfl
    have h0 : T 1 = 0 := (Lp.eq_zero_iff_ae_eq_zero).2 hcst
    have := T.norm_map 1
    simp [h0] at this
  -- and a nonzero constant has a nonzero constant term
  have hconst := ((hA.regular (T 1) (fun _ => c) measurable_const hcst).1).2 hc
  obtain ⟨g, hg⟩ := (hconst 1 (n - 1) (by omega) one_pos (by omega)).exists
  have := hA.prob 1 (n - 1) (by omega)
  rw [integral_const, probReal_univ, one_smul] at hg
  exact hc0 hg

/-- **In rank `n ≥ 2` the trivial representation is not a cusp**, for every sound atlas. -/
theorem not_cusp_triv (hn : 2 ≤ n) (A : Atlas C n) (hA : A.Sound) : ¬ A.Cusp (triv (MGL n (Adeles C))) := by
  intro h
  obtain ⟨t, T, hT, hc⟩ := h.spectral
  exact not_spectral hn A hA t T hT (hc (1 : ℂ))

end OaiAudit
