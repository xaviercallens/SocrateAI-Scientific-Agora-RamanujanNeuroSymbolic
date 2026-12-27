/-
# Spherical designs: the definition, the criteria for strengths 3 and 5, a necessary condition (open item O6b)

Written 2026-12-27 by an AI agent; compiled, not reviewed by a human. Nothing here is a novelty claim. The
definition goes back to Delsarte, Goethals and Seidel (1977). For a set equal to its opposite, the criteria for
the strengths 3 and 5 are the cases `t = 1` and `t = 2` of a theorem of Venkov (2001, théorème 3.2) as Nossek
(2013, Theorem 2.2) quotes it, with the constants `1/n` and `3/(n(n + 2))` of Lemma 3.1 of the same text. Of the
three texts only that of Nossek was read. The criterion for strength 3 without that symmetry was not taken from
a text. From analysis the proofs use that the surface measure is finite, is not zero and is invariant under
linear isometries, that a continuous function on the sphere is integrable, and that the integral is linear. The
two constants come from that invariance and from a sum over an orthonormal basis; no integral is evaluated.

`E` is a real inner product space of finite dimension `n`. The unit sphere of `E` carries its surface measure,
`(volume : Measure E).toSphere` of Mathlib; it is also the surface measure of the Haar measure that Mathlib
normalises on the cube built on any orthonormal basis (`sphereMeasure_eq_addHaar`); `sphereMean f` is the average
of `f` for that measure.

**Definition** (`IsSphericalDesign t X`). A finite non-empty set `X` of unit vectors such that, for every
polynomial function `f` of degree at most `t` on `E`, the average of `f` over `X` is its average over the sphere.
"Polynomial function of degree at most `t`" is written without coordinates: an element of `polyFun E t`, the
linear span of the products of at most `t` linear forms `x ↦ ⟪a, x⟫`. In the coordinates of any orthonormal basis
these are the functions given by the polynomials of total degree at most `t`
(`mem_polyFun_iff_mvPolynomial`), so the definition is the usual one (`isSphericalDesign_iff_mvPolynomial`, and
`isSphericalDesign_euclideanSpace_iff` for `ℝⁿ` with its standard coordinates).

What the kernel checks:
  * `sphereMeasure_measurePreserving`, `sphereMean_comp`: the surface measure, and the average over the sphere,
    do not change under a linear isometry of `E`;
  * the averages over the sphere: `sphereMean_odd` (an odd function has average `0`), `sphereMean_radial` (the
    average of a function of `⟪a, x⟫` depends on `‖a‖` only), `sphereMean_inner_sq` (the average of `⟪a, x⟫²` is
    `‖a‖² / n`), `sphereMean_inner_pow_four` (the average of `⟪a, x⟫⁴` is `3 ‖a‖⁴ / (n (n + 2))`);
  * strength 3. `isSphericalDesign_three_of_moments`: if `Σ_X ⟪a, x⟫ = 0`, `Σ_X ⟪a, x⟫³ = 0` and
    `Σ_X ⟪a, x⟫² = c ‖a‖²` for all `a`, with any constant `c`, then `X` is a 3-design (and then `|X| = c n`,
    `card_eq_of_second_moment`). `isSphericalDesign_three_iff`, `isSphericalDesign_three_iff_of_symmetric`: the
    criterion as an equivalence; for a set with `X = -X` it is the single condition
    `Σ_X ⟪a, x⟫² = (|X| / n) ‖a‖²`;
  * strength 5, for a set with `X = -X`. `isSphericalDesign_five_iff_of_symmetric`: a 5-design exactly when
    moreover `Σ_X ⟪a, x⟫⁴ = (3 |X| / (n (n + 2))) ‖a‖⁴`; `IsSphericalDesign.five_of_four_of_symmetric`: for such
    a set a 4-design is a 5-design;
  * `IsSphericalDesign.sum_pow_eq_of_norm_eq`: in a `t`-design, for `j ≤ t`, the sum `Σ_X ⟪a, x⟫ʲ` depends on
    `‖a‖` only;
  * controls: `isSphericalDesign_zero` (every finite non-empty set of unit vectors is a 0-design),
    `IsSphericalDesign.mono`, `not_isSphericalDesign_one_singleton` (one point is not a 1-design).

What is NOT here: the criterion for the other strengths, strengths 4 and 5 for a set that is not its own
opposite, and any average of degree 6 or more over the sphere.
-/
import Mathlib.MeasureTheory.Constructions.HaarToSphere
import Mathlib.MeasureTheory.Measure.Haar.InnerProductSpace
import Mathlib.MeasureTheory.Integral.Average
import Mathlib.Analysis.InnerProductSpace.PiL2
import Mathlib.Analysis.InnerProductSpace.Projection.Reflection
import Mathlib.Analysis.Normed.Lp.MeasurableSpace
import Mathlib.Algebra.MvPolynomial.Degrees
import Mathlib.Algebra.MvPolynomial.Eval
import Mathlib.Tactic

namespace DualScale.Elenchus.Autoresearch.SphericalDesign

open MeasureTheory Metric Set
open scoped RealInnerProductSpace Pointwise

noncomputable section

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-! ## Products of linear forms -/

/-- The product of the linear forms `x ↦ ⟪a, x⟫`, for `a` in the list `l`. -/
def prodForm (l : List E) (x : E) : ℝ := (l.map fun a => ⟪a, x⟫).prod

@[simp]
theorem prodForm_nil (x : E) : prodForm ([] : List E) x = 1 := by
  simp [prodForm]

@[simp]
theorem prodForm_cons (a : E) (l : List E) (x : E) : prodForm (a :: l) x = ⟪a, x⟫ * prodForm l x := by
  simp [prodForm]

theorem prodForm_append (l l' : List E) (x : E) : prodForm (l ++ l') x = prodForm l x * prodForm l' x := by
  simp [prodForm]

theorem prodForm_replicate (j : ℕ) (a x : E) : prodForm (List.replicate j a) x = ⟪a, x⟫ ^ j := by
  simp [prodForm]

theorem prodForm_nil_eq : prodForm ([] : List E) = fun _ => 1 :=
  funext fun x => prodForm_nil x

theorem prodForm_one_eq (a : E) : prodForm [a] = fun x => ⟪a, x⟫ :=
  funext fun x => by simp

theorem prodForm_two_eq (a b : E) : prodForm [a, b] = fun x => ⟪a, x⟫ * ⟪b, x⟫ :=
  funext fun x => by simp

theorem prodForm_three_eq (a b d : E) : prodForm [a, b, d] = fun x => ⟪a, x⟫ * (⟪b, x⟫ * ⟪d, x⟫) :=
  funext fun x => by simp

theorem continuous_prodForm (l : List E) : Continuous (prodForm l) := by
  induction l with
  | nil => exact continuous_const.congr fun x => (prodForm_nil x).symm
  | cons a l ih =>
    exact ((continuous_const.inner continuous_id).mul ih).congr fun x => (prodForm_cons a l x).symm

/-- A product of `n` linear forms is even or odd with `n`. -/
theorem prodForm_neg (l : List E) (x : E) : prodForm l (-x) = (-1) ^ l.length * prodForm l x := by
  induction l with
  | nil => simp
  | cons a l ih =>
    rw [prodForm_cons, prodForm_cons, ih, inner_neg_right, List.length_cons, pow_succ]
    ring

/-- A product of four linear forms is a combination of fourth powers of linear forms (polarisation). -/
theorem prodForm_four_mem_span (a b c d : E) :
    prodForm [a, b, c, d] ∈ Submodule.span ℝ {f : E → ℝ | ∃ v : E, f = fun x => ⟪v, x⟫ ^ 4} := by
  have key : prodForm [a, b, c, d] = (1 / 192 : ℝ) •
      ((fun x : E => ⟪a + b + c + d, x⟫ ^ 4) - (fun x : E => ⟪a + b + c - d, x⟫ ^ 4)
        - (fun x : E => ⟪a + b - c + d, x⟫ ^ 4) + (fun x : E => ⟪a + b - c - d, x⟫ ^ 4)
        - (fun x : E => ⟪a - b + c + d, x⟫ ^ 4) + (fun x : E => ⟪a - b + c - d, x⟫ ^ 4)
        + (fun x : E => ⟪a - b - c + d, x⟫ ^ 4) - (fun x : E => ⟪a - b - c - d, x⟫ ^ 4)) := by
    funext x
    simp only [prodForm_cons, prodForm_nil, Pi.smul_apply, Pi.add_apply, Pi.sub_apply, smul_eq_mul,
      inner_add_left, inner_sub_left]
    ring
  rw [key]
  have hg : ∀ v : E, (fun x : E => ⟪v, x⟫ ^ 4) ∈
      Submodule.span ℝ {f : E → ℝ | ∃ v : E, f = fun x => ⟪v, x⟫ ^ 4} := fun v =>
    Submodule.subset_span ⟨v, rfl⟩
  exact Submodule.smul_mem _ _ (Submodule.sub_mem _ (Submodule.add_mem _ (Submodule.add_mem _
    (Submodule.sub_mem _ (Submodule.add_mem _ (Submodule.sub_mem _ (Submodule.sub_mem _ (hg _) (hg _))
      (hg _)) (hg _)) (hg _)) (hg _)) (hg _)) (hg _))

variable (E) in
/-- The polynomial functions of degree at most `t` on `E`: the linear span of the products of at most `t`
linear forms. -/
def polyFun (t : ℕ) : Submodule ℝ (E → ℝ) :=
  Submodule.span ℝ {f | ∃ l : List E, l.length ≤ t ∧ f = prodForm l}

theorem prodForm_mem_polyFun {l : List E} {t : ℕ} (h : l.length ≤ t) : prodForm l ∈ polyFun E t :=
  Submodule.subset_span ⟨l, h, rfl⟩

theorem polyFun_mono {s t : ℕ} (h : s ≤ t) : polyFun E s ≤ polyFun E t :=
  Submodule.span_mono fun _ ⟨l, hl, hf⟩ => ⟨l, hl.trans h, hf⟩

theorem one_mem_polyFun (t : ℕ) : (fun _ : E => (1 : ℝ)) ∈ polyFun E t := by
  rw [← prodForm_nil_eq]
  exact prodForm_mem_polyFun (Nat.zero_le t)

theorem inner_pow_mem_polyFun (a : E) (j : ℕ) : (fun x : E => ⟪a, x⟫ ^ j) ∈ polyFun E j := by
  have h : (fun x : E => ⟪a, x⟫ ^ j) = prodForm (List.replicate j a) :=
    funext fun x => (prodForm_replicate j a x).symm
  rw [h]
  exact prodForm_mem_polyFun (by simp)

/-- The product of two polynomial functions: the degrees add. -/
theorem mul_mem_polyFun {s t : ℕ} {f g : E → ℝ} (hf : f ∈ polyFun E s) (hg : g ∈ polyFun E t) :
    f * g ∈ polyFun E (s + t) := by
  refine Submodule.span_induction₂ (p := fun f g _ _ => f * g ∈ polyFun E (s + t)) ?_ ?_ ?_ ?_ ?_ ?_ ?_ hf hg
  · rintro _ _ ⟨l, hl, rfl⟩ ⟨l', hl', rfl⟩
    have h : prodForm l * prodForm l' = prodForm (l ++ l') :=
      funext fun x => (prodForm_append l l' x).symm
    rw [h]
    exact prodForm_mem_polyFun (by rw [List.length_append]; omega)
  · intro y _
    rw [zero_mul]
    exact zero_mem _
  · intro x _
    rw [mul_zero]
    exact zero_mem _
  · intro x y z _ _ _ hx hy
    rw [add_mul]
    exact add_mem hx hy
  · intro x y z _ _ _ hy hz
    rw [mul_add]
    exact add_mem hy hz
  · intro r x y _ _ h
    rw [smul_mul_assoc]
    exact Submodule.smul_mem _ r h
  · intro r x y _ _ h
    rw [mul_smul_comm]
    exact Submodule.smul_mem _ r h

theorem prod_mem_polyFun {ι : Type*} (S : Finset ι) (d : ι → ℕ) (f : ι → E → ℝ)
    (h : ∀ i ∈ S, f i ∈ polyFun E (d i)) : (fun x => ∏ i ∈ S, f i x) ∈ polyFun E (∑ i ∈ S, d i) := by
  classical
  induction S using Finset.induction_on with
  | empty =>
    have e : (fun x : E => ∏ i ∈ (∅ : Finset ι), f i x) = fun _ => (1 : ℝ) :=
      funext fun x => Finset.prod_empty
    rw [e, Finset.sum_empty]
    exact one_mem_polyFun 0
  | insert i S hi ih =>
    have h1 := h i (Finset.mem_insert_self i S)
    have h2 := ih fun j hj => h j (Finset.mem_insert_of_mem hj)
    have e : (fun x : E => ∏ j ∈ insert i S, f j x) = f i * fun x => ∏ j ∈ S, f j x :=
      funext fun x => Finset.prod_insert hi
    rw [e, Finset.sum_insert hi]
    exact mul_mem_polyFun h1 h2

theorem continuous_of_mem_polyFun {t : ℕ} {f : E → ℝ} (hf : f ∈ polyFun E t) : Continuous f := by
  refine Submodule.span_induction (p := fun f _ => Continuous f) ?_ ?_ ?_ ?_ hf
  · rintro f ⟨l, _, rfl⟩
    exact continuous_prodForm l
  · exact continuous_zero
  · intro f g _ _ hf hg
    exact hf.add hg
  · intro c f _ hf
    exact hf.const_smul c

/-! ## In the coordinates of an orthonormal basis, `polyFun E t` is the polynomials of degree at most `t` -/

section Coordinates

variable {ι : Type*} [Fintype ι]

theorem exists_mvPolynomial_prodForm (b : OrthonormalBasis ι ℝ E) (l : List E) :
    ∃ p : MvPolynomial ι ℝ, p.totalDegree ≤ l.length ∧
      ∀ x, MvPolynomial.eval (fun i => ⟪b i, x⟫) p = prodForm l x := by
  induction l with
  | nil => exact ⟨1, by simp, fun x => by simp⟩
  | cons a l ih =>
    obtain ⟨p, hp, hpe⟩ := ih
    refine ⟨(∑ i, MvPolynomial.C ⟪a, b i⟫ * MvPolynomial.X i) * p, ?_, fun x => ?_⟩
    · have h1 : (∑ i, MvPolynomial.C ⟪a, b i⟫ * MvPolynomial.X i : MvPolynomial ι ℝ).totalDegree ≤ 1 := by
        refine (MvPolynomial.totalDegree_finsetSum _ _).trans (Finset.sup_le fun i _ => ?_)
        exact (MvPolynomial.totalDegree_mul _ _).trans
          (by simp [MvPolynomial.totalDegree_C, MvPolynomial.totalDegree_X])
      calc ((∑ i, MvPolynomial.C ⟪a, b i⟫ * MvPolynomial.X i) * p).totalDegree
          ≤ (∑ i, MvPolynomial.C ⟪a, b i⟫ * MvPolynomial.X i : MvPolynomial ι ℝ).totalDegree +
            p.totalDegree := MvPolynomial.totalDegree_mul _ _
        _ ≤ 1 + l.length := Nat.add_le_add h1 hp
        _ = (a :: l).length := by rw [List.length_cons, Nat.add_comm]
    · rw [map_mul, hpe, prodForm_cons, map_sum]
      simp only [map_mul, MvPolynomial.eval_C, MvPolynomial.eval_X]
      rw [b.sum_inner_mul_inner]

/-- **The definition of `polyFun` is the usual one.** For an orthonormal basis `b` of `E`, a function is in
`polyFun E t` exactly when it is a polynomial of total degree at most `t` in the coordinates `⟪b i, x⟫`. -/
theorem mem_polyFun_iff_mvPolynomial (b : OrthonormalBasis ι ℝ E) {t : ℕ} {f : E → ℝ} :
    f ∈ polyFun E t ↔ ∃ p : MvPolynomial ι ℝ, p.totalDegree ≤ t ∧
      ∀ x, f x = MvPolynomial.eval (fun i => ⟪b i, x⟫) p := by
  constructor
  · intro hf
    refine Submodule.span_induction (p := fun f _ => ∃ p : MvPolynomial ι ℝ, p.totalDegree ≤ t ∧
      ∀ x, f x = MvPolynomial.eval (fun i => ⟪b i, x⟫) p) ?_ ?_ ?_ ?_ hf
    · rintro _ ⟨l, hl, rfl⟩
      obtain ⟨p, hp, hpe⟩ := exists_mvPolynomial_prodForm b l
      exact ⟨p, hp.trans hl, fun x => (hpe x).symm⟩
    · exact ⟨0, by simp, fun x => by simp⟩
    · rintro f g _ _ ⟨p, hp, hpe⟩ ⟨q, hq, hqe⟩
      exact ⟨p + q, (MvPolynomial.totalDegree_add p q).trans (max_le hp hq), fun x => by
        rw [Pi.add_apply, hpe, hqe, map_add]⟩
    · rintro c f _ ⟨p, hp, hpe⟩
      refine ⟨MvPolynomial.C c * p, (MvPolynomial.totalDegree_mul _ _).trans ?_, fun x => ?_⟩
      · rw [MvPolynomial.totalDegree_C, zero_add]
        exact hp
      · rw [Pi.smul_apply, smul_eq_mul, hpe, map_mul, MvPolynomial.eval_C]
  · rintro ⟨p, hp, hpe⟩
    have hf : f = ∑ d ∈ p.support, p.coeff d • fun x : E => ∏ i, ⟪b i, x⟫ ^ d i := by
      funext x
      rw [hpe, MvPolynomial.eval_eq']
      simp only [Finset.sum_apply, Pi.smul_apply, smul_eq_mul]
    rw [hf]
    refine Submodule.sum_mem _ fun d hd => Submodule.smul_mem _ _ ?_
    have hdeg : ∑ i, d i ≤ t := by
      have h := MvPolynomial.le_totalDegree hd
      rw [Finsupp.sum_fintype _ _ fun _ => rfl] at h
      exact h.trans hp
    exact polyFun_mono hdeg (prod_mem_polyFun Finset.univ (fun i => d i) (fun i x => ⟪b i, x⟫ ^ d i)
      fun i _ => inner_pow_mem_polyFun (b i) (d i))

end Coordinates

/-! ## Finite sets of vectors: sums of powers of scalar products -/

omit [InnerProductSpace ℝ E] in
/-- A space that contains a unit vector is not reduced to zero. -/
theorem nontrivial_of_unit {X : Finset E} (hX : ∀ x ∈ X, ‖x‖ = 1) (hne : X.Nonempty) : Nontrivial E := by
  obtain ⟨x, hx⟩ := hne
  refine nontrivial_of_ne x 0 fun h0 => ?_
  have h := hX x hx
  rw [h0, norm_zero] at h
  exact zero_ne_one h

omit [InnerProductSpace ℝ E] in
/-- Over a set invariant under `x ↦ -x`, the sum of an odd function is zero. -/
theorem sum_eq_zero_of_symmetric {X : Finset E} (hsym : ∀ x ∈ X, -x ∈ X) {f : E → ℝ}
    (hf : ∀ x, f (-x) = -f x) : ∑ x ∈ X, f x = 0 := by
  have h : ∑ x ∈ X, f x = ∑ x ∈ X, f (-x) :=
    Finset.sum_nbij' (fun x => -x) (fun x => -x) hsym hsym (fun x _ => neg_neg x) (fun x _ => neg_neg x)
      (fun x _ => by rw [neg_neg])
  simp only [hf, Finset.sum_neg_distrib] at h
  linarith

/-- If the second moment of `X` is `c ‖a‖²`, then `|X| = c · dim E`: take the trace. -/
theorem card_eq_of_second_moment [FiniteDimensional ℝ E] {X : Finset E} (hX : ∀ x ∈ X, ‖x‖ = 1) {c : ℝ}
    (h2 : ∀ a : E, ∑ x ∈ X, ⟪a, x⟫ ^ 2 = c * ‖a‖ ^ 2) : (X.card : ℝ) = c * Module.finrank ℝ E := by
  let b := stdOrthonormalBasis ℝ E
  have h : ∑ i, ∑ x ∈ X, ⟪b i, x⟫ ^ 2 = c * Module.finrank ℝ E := by
    simp only [h2, b.orthonormal.norm_eq_one, one_pow, mul_one, Finset.sum_const, Finset.card_univ,
      Fintype.card_fin, nsmul_eq_mul]
    ring
  rw [← h, Finset.sum_comm]
  have h' : ∀ x ∈ X, ∑ i, ⟪b i, x⟫ ^ 2 = 1 := fun x hx => by
    rw [b.sum_sq_inner_right, hX x hx, one_pow]
  rw [Finset.sum_congr rfl h']
  simp

theorem sum_inner_mul_inner_of_second_moment {X : Finset E} {c : ℝ}
    (h2 : ∀ a : E, ∑ x ∈ X, ⟪a, x⟫ ^ 2 = c * ‖a‖ ^ 2) (a b : E) :
    ∑ x ∈ X, ⟪a, x⟫ * ⟪b, x⟫ = c * ⟪a, b⟫ := by
  have key : ∀ x : E, ⟪a, x⟫ * ⟪b, x⟫ = (1 / 2) * ((⟪a + b, x⟫ ^ 2 - ⟪a, x⟫ ^ 2) - ⟪b, x⟫ ^ 2) := fun x => by
    rw [inner_add_left]
    ring
  simp only [key]
  rw [← Finset.mul_sum, Finset.sum_sub_distrib, Finset.sum_sub_distrib, h2, h2, h2, norm_add_sq_real]
  ring

theorem sum_inner_triple_of_third_moment {X : Finset E} (h3 : ∀ a : E, ∑ x ∈ X, ⟪a, x⟫ ^ 3 = 0)
    (a b d : E) : ∑ x ∈ X, ⟪a, x⟫ * (⟪b, x⟫ * ⟪d, x⟫) = 0 := by
  have key : ∀ x : E, ⟪a, x⟫ * (⟪b, x⟫ * ⟪d, x⟫) = (1 / 6) * (⟪a + b + d, x⟫ ^ 3 - ⟪a + b, x⟫ ^ 3 -
      ⟪a + d, x⟫ ^ 3 - ⟪b + d, x⟫ ^ 3 + ⟪a, x⟫ ^ 3 + ⟪b, x⟫ ^ 3 + ⟪d, x⟫ ^ 3) := fun x => by
    simp only [inner_add_left]
    ring
  simp only [key]
  rw [← Finset.mul_sum]
  simp only [Finset.sum_add_distrib, Finset.sum_sub_distrib, h3]
  norm_num

/-! ## The surface measure of the unit sphere and its invariance -/

variable [FiniteDimensional ℝ E] [MeasurableSpace E] [BorelSpace E]

variable (E) in
/-- The surface measure of the unit sphere of `E`. For a set `s` of the sphere it is `dim E` times the volume of
the cone `{r u | 0 < r < 1, u ∈ s}` (`MeasureTheory.Measure.toSphere_apply'`). -/
def sphereMeasure : Measure (sphere (0 : E) 1) := (volume : Measure E).toSphere

/-- `sphereMeasure E` is the surface measure of the Haar measure `b.toBasis.addHaar`, for any orthonormal basis
`b` of `E`: the measure that Mathlib normalises by the volume 1 of the cube built on `b`
(`Module.Basis.addHaar_self`). So, for a subspace such as the root space of `A2SphericalDesign.lean`, it is the
surface measure of the subspace itself. -/
theorem sphereMeasure_eq_addHaar {ι : Type*} [Fintype ι] (b : OrthonormalBasis ι ℝ E) :
    sphereMeasure E = (b.toBasis.addHaar).toSphere := by
  rw [b.addHaar_eq_volume]
  rfl

instance : IsFiniteMeasure (sphereMeasure E) := by
  unfold sphereMeasure
  infer_instance

instance [Nontrivial E] : NeZero (sphereMeasure E) := ⟨Measure.toSphere_ne_zero _⟩

/-- A linear isometry of `E` onto itself, restricted to the unit sphere. -/
def sphereEquiv (g : E ≃ₗᵢ[ℝ] E) : sphere (0 : E) 1 ≃ᵐ sphere (0 : E) 1 :=
  (g.toHomeomorph.subtype (p := fun x => x ∈ sphere (0 : E) 1) (q := fun x => x ∈ sphere (0 : E) 1)
    (fun x => by simp)).toMeasurableEquiv

omit [FiniteDimensional ℝ E] in
theorem coe_sphereEquiv (g : E ≃ₗᵢ[ℝ] E) (u : sphere (0 : E) 1) : (sphereEquiv g u : E) = g u := rfl

/-- **Invariance.** The surface measure of the sphere is preserved by every linear isometry of `E`. -/
theorem sphereMeasure_measurePreserving (g : E ≃ₗᵢ[ℝ] E) :
    MeasurePreserving (sphereEquiv g) (sphereMeasure E) (sphereMeasure E) := by
  refine ⟨(sphereEquiv g).measurable, ?_⟩
  ext s hs
  rw [MeasurableEquiv.map_apply]
  unfold sphereMeasure
  rw [Measure.toSphere_apply' _ hs, Measure.toSphere_apply' _ ((sphereEquiv g).measurable hs)]
  congr 1
  have h1 : (Subtype.val '' (sphereEquiv g ⁻¹' s) : Set E) = g ⁻¹' (Subtype.val '' s) := by
    ext x
    constructor
    · rintro ⟨u, hu, rfl⟩
      exact ⟨sphereEquiv g u, hu, rfl⟩
    · rintro ⟨v, hv, hvx⟩
      have hx : x ∈ sphere (0 : E) 1 := by
        rw [mem_sphere_zero_iff_norm, ← g.norm_map, ← hvx]
        exact norm_eq_of_mem_sphere v
      refine ⟨⟨x, hx⟩, ?_, rfl⟩
      have hv' : sphereEquiv g ⟨x, hx⟩ = v := Subtype.ext hvx.symm
      rw [Set.mem_preimage, hv']
      exact hv
  have h2 : Ioo (0 : ℝ) 1 • (g ⁻¹' (Subtype.val '' s) : Set E) =
      g ⁻¹' (Ioo (0 : ℝ) 1 • (Subtype.val '' s : Set E)) := by
    ext x
    simp only [Set.mem_smul, Set.mem_preimage]
    constructor
    · rintro ⟨r, hr, a, ha, rfl⟩
      exact ⟨r, hr, g a, ha, (map_smul g r a).symm⟩
    · rintro ⟨r, hr, b, hb, hrb⟩
      refine ⟨r, hr, g.symm b, ?_, ?_⟩
      · rw [g.apply_symm_apply]
        exact hb
      · apply g.injective
        rw [map_smul, g.apply_symm_apply, hrb]
  rw [h1, h2]
  exact MeasurePreserving.measure_preimage_equiv (f := g.toHomeomorph.toMeasurableEquiv)
    g.measurePreserving _

/-- The average of `f` over the unit sphere of `E`, for the surface measure. -/
def sphereMean (f : E → ℝ) : ℝ := ⨍ u : sphere (0 : E) 1, f u ∂(sphereMeasure E)

/-- The average is the integral divided by the total mass of the sphere. -/
theorem sphereMean_eq (f : E → ℝ) :
    sphereMean f = ((sphereMeasure E).real univ)⁻¹ * ∫ u : sphere (0 : E) 1, f u ∂(sphereMeasure E) := by
  unfold sphereMean
  rw [average_eq, smul_eq_mul]

/-- **Invariance of the average.** -/
theorem sphereMean_comp (g : E ≃ₗᵢ[ℝ] E) (f : E → ℝ) : sphereMean (fun x => f (g x)) = sphereMean f := by
  rw [sphereMean_eq, sphereMean_eq]
  congr 1
  exact (sphereMeasure_measurePreserving g).integral_comp' (fun u : sphere (0 : E) 1 => f u)

/-- The average only sees the values on the sphere. -/
theorem sphereMean_congr {f g : E → ℝ} (h : ∀ x : E, ‖x‖ = 1 → f x = g x) : sphereMean f = sphereMean g := by
  have : (fun u : sphere (0 : E) 1 => f u) = fun u : sphere (0 : E) 1 => g u :=
    funext fun u => h u (norm_eq_of_mem_sphere u)
  unfold sphereMean
  rw [this]

theorem integrable_sphere {f : E → ℝ} (hf : Continuous f) :
    Integrable (fun u : sphere (0 : E) 1 => f u) (sphereMeasure E) := by
  have hc : Continuous fun u : sphere (0 : E) 1 => f u := hf.comp continuous_subtype_val
  exact integrableOn_univ.mp (hc.continuousOn.integrableOn_compact isCompact_univ)

theorem sphereMean_add {f g : E → ℝ} (hf : Continuous f) (hg : Continuous g) :
    sphereMean (fun x => f x + g x) = sphereMean f + sphereMean g := by
  rw [sphereMean_eq, sphereMean_eq, sphereMean_eq, integral_add (integrable_sphere hf) (integrable_sphere hg),
    mul_add]

theorem sphereMean_sub {f g : E → ℝ} (hf : Continuous f) (hg : Continuous g) :
    sphereMean (fun x => f x - g x) = sphereMean f - sphereMean g := by
  rw [sphereMean_eq, sphereMean_eq, sphereMean_eq, integral_sub (integrable_sphere hf) (integrable_sphere hg),
    mul_sub]

theorem sphereMean_const_mul (c : ℝ) (f : E → ℝ) : sphereMean (fun x => c * f x) = c * sphereMean f := by
  rw [sphereMean_eq, sphereMean_eq, integral_const_mul]
  ring

theorem sphereMean_neg (f : E → ℝ) : sphereMean (fun x => -f x) = -sphereMean f := by
  rw [sphereMean_eq, sphereMean_eq, integral_neg]
  ring

theorem sphereMean_zero : sphereMean (fun _ : E => (0 : ℝ)) = 0 := by
  rw [sphereMean_eq]
  simp

theorem sphereMean_one [Nontrivial E] : sphereMean (fun _ : E => (1 : ℝ)) = 1 := by
  unfold sphereMean
  exact average_const _ 1

theorem sphereMean_sum {ι : Type*} (s : Finset ι) {f : ι → E → ℝ} (hf : ∀ i ∈ s, Continuous (f i)) :
    sphereMean (fun x => ∑ i ∈ s, f i x) = ∑ i ∈ s, sphereMean (f i) := by
  simp only [sphereMean_eq]
  rw [integral_finsetSum s fun i hi => integrable_sphere (hf i hi), Finset.mul_sum]

/-- The average of an odd function is zero: the sphere is invariant under `x ↦ -x`. -/
theorem sphereMean_odd {f : E → ℝ} (hf : ∀ x, f (-x) = -f x) : sphereMean f = 0 := by
  have h := sphereMean_comp (LinearIsometryEquiv.neg ℝ) f
  have h' : (fun x => f ((LinearIsometryEquiv.neg ℝ : E ≃ₗᵢ[ℝ] E) x)) = fun x => -f x :=
    funext fun x => by simp [hf]
  rw [h', sphereMean_neg] at h
  linarith

/-- The average of a function of `⟪a, x⟫` depends on `‖a‖` only: the reflection that exchanges two vectors of
the same norm is an isometry. -/
theorem sphereMean_radial (F : ℝ → ℝ) {a b : E} (h : ‖a‖ = ‖b‖) :
    sphereMean (fun x => F ⟪a, x⟫) = sphereMean (fun x => F ⟪b, x⟫) := by
  have hρ : (ℝ ∙ (a - b))ᗮ.reflection a = b := Submodule.reflection_sub h
  have key : ∀ x, ⟪b, x⟫ = ⟪a, (ℝ ∙ (a - b))ᗮ.reflection x⟫ := by
    intro x
    calc ⟪b, x⟫ = ⟪(ℝ ∙ (a - b))ᗮ.reflection a, x⟫ := by rw [hρ]
      _ = ⟪(ℝ ∙ (a - b))ᗮ.reflection ((ℝ ∙ (a - b))ᗮ.reflection a), (ℝ ∙ (a - b))ᗮ.reflection x⟫ :=
        ((ℝ ∙ (a - b))ᗮ.reflection.inner_map_map _ _).symm
      _ = ⟪a, (ℝ ∙ (a - b))ᗮ.reflection x⟫ := by rw [Submodule.reflection_reflection]
  have h2 : (fun x => F ⟪b, x⟫) = fun x => (fun y => F ⟪a, y⟫) ((ℝ ∙ (a - b))ᗮ.reflection x) :=
    funext fun x => by rw [key]
  rw [h2]
  exact (sphereMean_comp ((ℝ ∙ (a - b))ᗮ.reflection) fun y => F ⟪a, y⟫).symm

/-- **The second moment of the sphere**: the average of `x ↦ ⟪a, x⟫²` is `‖a‖² / dim E`. -/
theorem sphereMean_inner_sq [Nontrivial E] (a : E) :
    sphereMean (fun x => ⟪a, x⟫ ^ 2) = ‖a‖ ^ 2 / Module.finrank ℝ E := by
  have hn : 0 < Module.finrank ℝ E := Module.finrank_pos
  have hn' : (Module.finrank ℝ E : ℝ) ≠ 0 := by exact_mod_cast hn.ne'
  let b := stdOrthonormalBasis ℝ E
  let i₀ : Fin (Module.finrank ℝ E) := ⟨0, hn⟩
  have hb : ∀ i, sphereMean (fun x => ⟪b i, x⟫ ^ 2) = sphereMean (fun x => ⟪b i₀, x⟫ ^ 2) := fun i =>
    sphereMean_radial (fun s => s ^ 2) (by rw [b.orthonormal.norm_eq_one i, b.orthonormal.norm_eq_one i₀])
  have hs : sphereMean (fun x : E => ∑ i, ⟪b i, x⟫ ^ 2) = ∑ i, sphereMean (fun x : E => ⟪b i, x⟫ ^ 2) :=
    sphereMean_sum Finset.univ (f := fun i x => ⟪b i, x⟫ ^ 2) fun i _ =>
      (continuous_const.inner continuous_id).pow 2
  have hsum : ∑ i, sphereMean (fun x => ⟪b i, x⟫ ^ 2) = 1 := by
    rw [← hs]
    have : sphereMean (fun x : E => ∑ i, ⟪b i, x⟫ ^ 2) = sphereMean (fun _ : E => (1 : ℝ)) :=
      sphereMean_congr fun x hx => by rw [b.sum_sq_inner_right, hx, one_pow]
    rw [this, sphereMean_one]
  have hm : (Module.finrank ℝ E : ℝ) * sphereMean (fun x => ⟪b i₀, x⟫ ^ 2) = 1 := by
    rw [← hsum, Finset.sum_congr rfl fun i _ => hb i]
    simp
  have h1 : ‖a‖ = ‖‖a‖ • b i₀‖ := by
    rw [norm_smul, norm_norm, b.orthonormal.norm_eq_one, mul_one]
  have ha : sphereMean (fun x => ⟪a, x⟫ ^ 2) = ‖a‖ ^ 2 * sphereMean (fun x => ⟪b i₀, x⟫ ^ 2) := by
    rw [sphereMean_radial (fun s => s ^ 2) h1, ← sphereMean_const_mul]
    congr 1
    funext x
    rw [real_inner_smul_left]
    ring
  rw [ha, eq_div_iff hn']
  linear_combination ‖a‖ ^ 2 * hm

theorem sphereMean_inner_mul_inner [Nontrivial E] (a b : E) :
    sphereMean (fun x => ⟪a, x⟫ * ⟪b, x⟫) = ⟪a, b⟫ / Module.finrank ℝ E := by
  have c1 : ∀ v : E, Continuous fun x : E => ⟪v, x⟫ ^ 2 := fun v =>
    (continuous_const.inner continuous_id).pow 2
  have key : (fun x : E => ⟪a, x⟫ * ⟪b, x⟫) =
      fun x => (1 / 2) * ((⟪a + b, x⟫ ^ 2 - ⟪a, x⟫ ^ 2) - ⟪b, x⟫ ^ 2) :=
    funext fun x => by
      rw [inner_add_left]
      ring
  have e1 : sphereMean (fun x : E => (⟪a + b, x⟫ ^ 2 - ⟪a, x⟫ ^ 2) - ⟪b, x⟫ ^ 2) =
      sphereMean (fun x : E => ⟪a + b, x⟫ ^ 2 - ⟪a, x⟫ ^ 2) - sphereMean (fun x : E => ⟪b, x⟫ ^ 2) :=
    sphereMean_sub ((c1 _).sub (c1 _)) (c1 _)
  have e2 : sphereMean (fun x : E => ⟪a + b, x⟫ ^ 2 - ⟪a, x⟫ ^ 2) =
      sphereMean (fun x : E => ⟪a + b, x⟫ ^ 2) - sphereMean (fun x : E => ⟪a, x⟫ ^ 2) :=
    sphereMean_sub (c1 _) (c1 _)
  rw [key, sphereMean_const_mul, e1, e2, sphereMean_inner_sq, sphereMean_inner_sq, sphereMean_inner_sq,
    norm_add_sq_real]
  ring

/-- Homogeneity: the average of `x ↦ ⟪a, x⟫ʲ` is `‖a‖ʲ` times its value for a unit vector. -/
theorem sphereMean_inner_pow_unit (j : ℕ) {e : E} (he : ‖e‖ = 1) (a : E) :
    sphereMean (fun x => ⟪a, x⟫ ^ j) = ‖a‖ ^ j * sphereMean (fun x => ⟪e, x⟫ ^ j) := by
  have h1 : ‖a‖ = ‖‖a‖ • e‖ := by
    rw [norm_smul, norm_norm, he, mul_one]
  rw [sphereMean_radial (fun s => s ^ j) h1, ← sphereMean_const_mul]
  congr 1
  funext x
  rw [real_inner_smul_left, mul_pow]

/-- The mixed moment `⟪a, x⟫² ⟪b, x⟫²` in terms of fourth powers (polarisation). -/
theorem sphereMean_inner_sq_mul_inner_sq (a b : E) :
    sphereMean (fun x => ⟪a, x⟫ ^ 2 * ⟪b, x⟫ ^ 2) = (1 / 12) *
      (sphereMean (fun x => ⟪a + b, x⟫ ^ 4) + sphereMean (fun x => ⟪a - b, x⟫ ^ 4) -
        2 * sphereMean (fun x => ⟪a, x⟫ ^ 4) - 2 * sphereMean (fun x => ⟪b, x⟫ ^ 4)) := by
  have c4 : ∀ v : E, Continuous fun x : E => ⟪v, x⟫ ^ 4 := fun v =>
    (continuous_const.inner continuous_id).pow 4
  have key : (fun x : E => ⟪a, x⟫ ^ 2 * ⟪b, x⟫ ^ 2) = fun x => (1 / 12) *
      (((⟪a + b, x⟫ ^ 4 + ⟪a - b, x⟫ ^ 4) - 2 * ⟪a, x⟫ ^ 4) - 2 * ⟪b, x⟫ ^ 4) :=
    funext fun x => by
      rw [inner_add_left, inner_sub_left]
      ring
  have e1 : sphereMean (fun x : E => ((⟪a + b, x⟫ ^ 4 + ⟪a - b, x⟫ ^ 4) - 2 * ⟪a, x⟫ ^ 4) - 2 * ⟪b, x⟫ ^ 4) =
      sphereMean (fun x : E => (⟪a + b, x⟫ ^ 4 + ⟪a - b, x⟫ ^ 4) - 2 * ⟪a, x⟫ ^ 4) -
        sphereMean (fun x : E => 2 * ⟪b, x⟫ ^ 4) :=
    sphereMean_sub (((c4 _).add (c4 _)).sub (continuous_const.mul (c4 _))) (continuous_const.mul (c4 _))
  have e2 : sphereMean (fun x : E => (⟪a + b, x⟫ ^ 4 + ⟪a - b, x⟫ ^ 4) - 2 * ⟪a, x⟫ ^ 4) =
      sphereMean (fun x : E => ⟪a + b, x⟫ ^ 4 + ⟪a - b, x⟫ ^ 4) - sphereMean (fun x : E => 2 * ⟪a, x⟫ ^ 4) :=
    sphereMean_sub ((c4 _).add (c4 _)) (continuous_const.mul (c4 _))
  have e3 : sphereMean (fun x : E => ⟪a + b, x⟫ ^ 4 + ⟪a - b, x⟫ ^ 4) =
      sphereMean (fun x : E => ⟪a + b, x⟫ ^ 4) + sphereMean (fun x : E => ⟪a - b, x⟫ ^ 4) :=
    sphereMean_add (c4 _) (c4 _)
  rw [key, sphereMean_const_mul, e1, e2, e3, sphereMean_const_mul, sphereMean_const_mul]

/-- **The fourth moment of the sphere**: the average of `x ↦ ⟪a, x⟫⁴` is `3 ‖a‖⁴ / (n (n + 2))`, `n = dim E`. -/
theorem sphereMean_inner_pow_four [Nontrivial E] (a : E) :
    sphereMean (fun x => ⟪a, x⟫ ^ 4) =
      3 * ‖a‖ ^ 4 / (Module.finrank ℝ E * (Module.finrank ℝ E + 2)) := by
  have hn : 0 < Module.finrank ℝ E := Module.finrank_pos
  have hn' : (0 : ℝ) < Module.finrank ℝ E := by exact_mod_cast hn
  let b := stdOrthonormalBasis ℝ E
  let i₀ : Fin (Module.finrank ℝ E) := ⟨0, hn⟩
  have hb : ∀ i, ‖b i‖ = 1 := fun i => b.orthonormal.norm_eq_one i
  obtain ⟨c, hc⟩ : ∃ c : ℝ, c = sphereMean (fun x : E => ⟪b i₀, x⟫ ^ 4) := ⟨_, rfl⟩
  have hQ : ∀ v : E, sphereMean (fun x : E => ⟪v, x⟫ ^ 4) = ‖v‖ ^ 4 * c := fun v => by
    rw [hc]
    exact sphereMean_inner_pow_unit 4 (hb i₀) v
  -- the mixed moments of two vectors of the basis
  have hM : ∀ i j, sphereMean (fun x : E => ⟪b i, x⟫ ^ 2 * ⟪b j, x⟫ ^ 2) =
      c / 3 + 2 * c / 3 * (if i = j then (1 : ℝ) else 0) := by
    intro i j
    have hij : ⟪b i, b j⟫ = if i = j then (1 : ℝ) else 0 := orthonormal_iff_ite.mp b.orthonormal i j
    have hp : ‖b i + b j‖ ^ 4 = (2 + 2 * ⟪b i, b j⟫) ^ 2 := by
      have h : ‖b i + b j‖ ^ 2 = 2 + 2 * ⟪b i, b j⟫ := by
        rw [norm_add_sq_real, hb i, hb j]
        ring
      calc ‖b i + b j‖ ^ 4 = (‖b i + b j‖ ^ 2) ^ 2 := by ring
        _ = (2 + 2 * ⟪b i, b j⟫) ^ 2 := by rw [h]
    have hm : ‖b i - b j‖ ^ 4 = (2 - 2 * ⟪b i, b j⟫) ^ 2 := by
      have h : ‖b i - b j‖ ^ 2 = 2 - 2 * ⟪b i, b j⟫ := by
        rw [norm_sub_sq_real, hb i, hb j]
        ring
      calc ‖b i - b j‖ ^ 4 = (‖b i - b j‖ ^ 2) ^ 2 := by ring
        _ = (2 - 2 * ⟪b i, b j⟫) ^ 2 := by rw [h]
    rw [sphereMean_inner_sq_mul_inner_sq, hQ (b i + b j), hQ (b i - b j), hQ (b i), hQ (b j), hp, hm, hb i,
      hb j, hij]
    split_ifs <;> ring
  have hrow : ∀ i : Fin (Module.finrank ℝ E),
      ∑ j : Fin (Module.finrank ℝ E), (c / 3 + 2 * c / 3 * (if i = j then (1 : ℝ) else 0)) =
        Module.finrank ℝ E * (c / 3) + 2 * c / 3 := by
    intro i
    rw [Finset.sum_add_distrib, Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul,
      ← Finset.mul_sum, Finset.sum_ite_eq]
    simp only [Finset.mem_univ, ↓reduceIte, mul_one]
  have htot : ∑ i, ∑ j, sphereMean (fun x : E => ⟪b i, x⟫ ^ 2 * ⟪b j, x⟫ ^ 2) =
      (Module.finrank ℝ E : ℝ) * (Module.finrank ℝ E * (c / 3) + 2 * c / 3) := by
    simp only [hM, hrow, Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
  -- on the sphere the sum of all the mixed moments is the average of 1
  have cont : ∀ i j, Continuous fun x : E => ⟪b i, x⟫ ^ 2 * ⟪b j, x⟫ ^ 2 := fun i j =>
    ((continuous_const.inner continuous_id).pow 2).mul ((continuous_const.inner continuous_id).pow 2)
  have hs : sphereMean (fun x : E => ∑ i, ∑ j, ⟪b i, x⟫ ^ 2 * ⟪b j, x⟫ ^ 2) =
      ∑ i, ∑ j, sphereMean (fun x : E => ⟪b i, x⟫ ^ 2 * ⟪b j, x⟫ ^ 2) := by
    rw [sphereMean_sum Finset.univ (f := fun i x => ∑ j, ⟪b i, x⟫ ^ 2 * ⟪b j, x⟫ ^ 2) fun i _ =>
      continuous_finsetSum _ fun j _ => cont i j]
    refine Finset.sum_congr rfl fun i _ => ?_
    exact sphereMean_sum Finset.univ (f := fun j x => ⟪b i, x⟫ ^ 2 * ⟪b j, x⟫ ^ 2) fun j _ => cont i j
  have h1 : sphereMean (fun x : E => ∑ i, ∑ j, ⟪b i, x⟫ ^ 2 * ⟪b j, x⟫ ^ 2) = 1 := by
    have h : sphereMean (fun x : E => ∑ i, ∑ j, ⟪b i, x⟫ ^ 2 * ⟪b j, x⟫ ^ 2) =
        sphereMean (fun _ : E => (1 : ℝ)) :=
      sphereMean_congr fun x hx => by
        rw [← Finset.sum_mul_sum, b.sum_sq_inner_right, hx]
        norm_num
    rw [h, sphereMean_one]
  have hfin : (Module.finrank ℝ E : ℝ) * (Module.finrank ℝ E * (c / 3) + 2 * c / 3) = 1 := by
    rw [← htot, ← hs, h1]
  have hpos : (0 : ℝ) < Module.finrank ℝ E * (Module.finrank ℝ E + 2) := mul_pos hn' (by linarith)
  rw [hQ a, eq_div_iff hpos.ne']
  linear_combination (3 * ‖a‖ ^ 4) * hfin

/-! ## Spherical designs -/

/-- **Spherical design** (Delsarte, Goethals and Seidel 1977). A finite non-empty set `X` of unit vectors of `E`
is a spherical `t`-design when, for every polynomial function `f` of degree at most `t`, the average of `f` over
`X` is the average of `f` over the unit sphere. -/
def IsSphericalDesign (t : ℕ) (X : Finset E) : Prop :=
  (∀ x ∈ X, ‖x‖ = 1) ∧ X.Nonempty ∧ ∀ f ∈ polyFun E t, (∑ x ∈ X, f x) / X.card = sphereMean f

/-- If the average over `X` and the average over the sphere agree on a set of continuous functions, they agree
on its linear span. -/
theorem mean_eq_of_mem_span {X : Finset E} {S : Set (E → ℝ)}
    (hS : ∀ f ∈ S, Continuous f ∧ (∑ x ∈ X, f x) / X.card = sphereMean f) {f : E → ℝ}
    (hf : f ∈ Submodule.span ℝ S) : Continuous f ∧ (∑ x ∈ X, f x) / X.card = sphereMean f := by
  refine Submodule.span_induction
    (p := fun f _ => Continuous f ∧ (∑ x ∈ X, f x) / X.card = sphereMean f) ?_ ?_ ?_ ?_ hf
  · exact fun f hf => hS f hf
  · refine ⟨continuous_zero, ?_⟩
    have : sphereMean (0 : E → ℝ) = 0 := sphereMean_zero
    rw [this]
    simp
  · rintro f g _ _ ⟨hf, hf'⟩ ⟨hg, hg'⟩
    refine ⟨hf.add hg, ?_⟩
    have : sphereMean (f + g) = sphereMean f + sphereMean g := sphereMean_add hf hg
    rw [this, ← hf', ← hg', ← add_div, ← Finset.sum_add_distrib]
    rfl
  · rintro c f _ ⟨hf, hf'⟩
    refine ⟨hf.const_smul c, ?_⟩
    have : sphereMean (c • f) = c * sphereMean f := sphereMean_const_mul c f
    rw [this, ← hf', ← mul_div_assoc, Finset.mul_sum]
    rfl

/-- It is enough to test the products of at most `t` linear forms. -/
theorem isSphericalDesign_iff {t : ℕ} {X : Finset E} :
    IsSphericalDesign t X ↔ (∀ x ∈ X, ‖x‖ = 1) ∧ X.Nonempty ∧
      ∀ l : List E, l.length ≤ t → (∑ x ∈ X, prodForm l x) / X.card = sphereMean (prodForm l) := by
  constructor
  · rintro ⟨h1, h2, h3⟩
    exact ⟨h1, h2, fun l hl => h3 _ (prodForm_mem_polyFun hl)⟩
  · rintro ⟨h1, h2, h3⟩
    refine ⟨h1, h2, fun f hf => (mean_eq_of_mem_span (fun g hg => ?_) hf).2⟩
    obtain ⟨l, hl, rfl⟩ := hg
    exact ⟨continuous_prodForm l, h3 l hl⟩

/-- **The definition is the usual one.** In the coordinates of an orthonormal basis: for every polynomial `p` of
total degree at most `t`, the average of `p` over `X` is its average over the sphere. -/
theorem isSphericalDesign_iff_mvPolynomial {ι : Type*} [Fintype ι] (b : OrthonormalBasis ι ℝ E) {t : ℕ}
    {X : Finset E} : IsSphericalDesign t X ↔ (∀ x ∈ X, ‖x‖ = 1) ∧ X.Nonempty ∧
      ∀ p : MvPolynomial ι ℝ, p.totalDegree ≤ t →
        (∑ x ∈ X, MvPolynomial.eval (fun i => ⟪b i, x⟫) p) / X.card =
          sphereMean fun x => MvPolynomial.eval (fun i => ⟪b i, x⟫) p := by
  constructor
  · rintro ⟨h1, h2, h3⟩
    exact ⟨h1, h2, fun p hp => h3 _ ((mem_polyFun_iff_mvPolynomial b).mpr ⟨p, hp, fun _ => rfl⟩)⟩
  · rintro ⟨h1, h2, h3⟩
    refine ⟨h1, h2, fun f hf => ?_⟩
    obtain ⟨p, hp, hpe⟩ := (mem_polyFun_iff_mvPolynomial b).mp hf
    have hfp : f = fun x => MvPolynomial.eval (fun i => ⟪b i, x⟫) p := funext hpe
    rw [hfp]
    exact h3 p hp

/-- The same in `ℝⁿ` with its standard coordinates: `p` is evaluated at the coordinates of the point. -/
theorem isSphericalDesign_euclideanSpace_iff {ι : Type*} [Fintype ι] {t : ℕ}
    {X : Finset (EuclideanSpace ℝ ι)} : IsSphericalDesign t X ↔ (∀ x ∈ X, ‖x‖ = 1) ∧ X.Nonempty ∧
      ∀ p : MvPolynomial ι ℝ, p.totalDegree ≤ t →
        (∑ x ∈ X, MvPolynomial.eval (fun i => x i) p) / X.card =
          sphereMean fun x : EuclideanSpace ℝ ι => MvPolynomial.eval (fun i => x i) p := by
  have h := isSphericalDesign_iff_mvPolynomial (EuclideanSpace.basisFun ι ℝ) (t := t) (X := X)
  simp only [EuclideanSpace.basisFun_inner] at h
  exact h

theorem IsSphericalDesign.mono {s t : ℕ} {X : Finset E} (h : IsSphericalDesign t X) (hst : s ≤ t) :
    IsSphericalDesign s X :=
  ⟨h.1, h.2.1, fun f hf => h.2.2 f (polyFun_mono hst hf)⟩

/-- Control: every finite non-empty set of unit vectors is a 0-design. -/
theorem isSphericalDesign_zero {X : Finset E} (hX : ∀ x ∈ X, ‖x‖ = 1) (hne : X.Nonempty) :
    IsSphericalDesign 0 X := by
  have : Nontrivial E := nontrivial_of_unit hX hne
  rw [isSphericalDesign_iff]
  refine ⟨hX, hne, fun l hl => ?_⟩
  have hcard : (X.card : ℝ) ≠ 0 := by exact_mod_cast hne.card_pos.ne'
  obtain rfl : l = [] := List.length_eq_zero_iff.mp (Nat.le_zero.mp hl)
  rw [prodForm_nil_eq, sphereMean_one]
  simp [hcard]

/-- **A necessary condition.** In a `t`-design, for `j ≤ t`, the sum of the `j`-th powers of the scalar products
with `a` depends on the norm of `a` only. -/
theorem IsSphericalDesign.sum_pow_eq_of_norm_eq {t j : ℕ} {X : Finset E} (h : IsSphericalDesign t X)
    (hj : j ≤ t) {a b : E} (hab : ‖a‖ = ‖b‖) : ∑ x ∈ X, ⟪a, x⟫ ^ j = ∑ x ∈ X, ⟪b, x⟫ ^ j := by
  have hcard : (X.card : ℝ) ≠ 0 := by exact_mod_cast h.2.1.card_pos.ne'
  have ha := h.2.2 _ (polyFun_mono hj (inner_pow_mem_polyFun a j))
  have hb := h.2.2 _ (polyFun_mono hj (inner_pow_mem_polyFun b j))
  have hrad : sphereMean (fun x : E => ⟪a, x⟫ ^ j) = sphereMean (fun x : E => ⟪b, x⟫ ^ j) :=
    sphereMean_radial (fun s => s ^ j) hab
  rw [hrad, ← hb] at ha
  field_simp at ha
  exact ha

/-- In a `t`-design, the sums of odd powers `j ≤ t` of the scalar products vanish. -/
theorem IsSphericalDesign.sum_pow_odd {t j : ℕ} {X : Finset E} (h : IsSphericalDesign t X) (hj : j ≤ t)
    (hodd : Odd j) (a : E) : ∑ x ∈ X, ⟪a, x⟫ ^ j = 0 := by
  have hcard : (X.card : ℝ) ≠ 0 := by exact_mod_cast h.2.1.card_pos.ne'
  have h1 := h.2.2 _ (polyFun_mono hj (inner_pow_mem_polyFun a j))
  rw [sphereMean_odd (f := fun x : E => ⟪a, x⟫ ^ j) fun x => by rw [inner_neg_right, hodd.neg_pow]] at h1
  exact (div_eq_zero_iff.mp h1).resolve_right hcard

/-- In a design of strength at least 2, the second moment is that of the sphere. -/
theorem IsSphericalDesign.sum_inner_sq {t : ℕ} {X : Finset E} (h : IsSphericalDesign t X) (ht : 2 ≤ t)
    (a : E) : ∑ x ∈ X, ⟪a, x⟫ ^ 2 = (X.card / Module.finrank ℝ E) * ‖a‖ ^ 2 := by
  have : Nontrivial E := nontrivial_of_unit h.1 h.2.1
  have hcard : (X.card : ℝ) ≠ 0 := by exact_mod_cast h.2.1.card_pos.ne'
  have h2 := h.2.2 _ (polyFun_mono ht (inner_pow_mem_polyFun a 2))
  rw [sphereMean_inner_sq, div_eq_iff hcard] at h2
  rw [h2]
  ring

/-- In a design of strength at least 4, the fourth moment is that of the sphere. -/
theorem IsSphericalDesign.sum_inner_pow_four {t : ℕ} {X : Finset E} (h : IsSphericalDesign t X) (ht : 4 ≤ t)
    (a : E) : ∑ x ∈ X, ⟪a, x⟫ ^ 4 =
      (3 * X.card / (Module.finrank ℝ E * (Module.finrank ℝ E + 2))) * ‖a‖ ^ 4 := by
  have : Nontrivial E := nontrivial_of_unit h.1 h.2.1
  have hcard : (X.card : ℝ) ≠ 0 := by exact_mod_cast h.2.1.card_pos.ne'
  have h4 := h.2.2 _ (polyFun_mono ht (inner_pow_mem_polyFun a 4))
  rw [sphereMean_inner_pow_four, div_eq_iff hcard] at h4
  rw [h4]
  ring

/-- Control: one point is not a 1-design. For a unit vector `e` the first moment `⟪e, e⟫ = 1` is not `0`; a
vector that is not a unit vector is excluded by the definition itself. -/
theorem not_isSphericalDesign_one_singleton (e : E) : ¬ IsSphericalDesign 1 {e} := by
  intro h
  have he : ‖e‖ = 1 := h.1 e (Finset.mem_singleton_self e)
  have h1 := h.sum_pow_odd le_rfl odd_one e
  simp only [Finset.sum_singleton, pow_one, real_inner_self_eq_norm_sq, he] at h1
  norm_num at h1

/-! ## The criterion for strength 3 -/

/-- **Criterion for strength 3**, the direction that gives a design; `X` need not be its own opposite. A finite
non-empty set `X` of unit vectors whose moments of degree 1 and 3 vanish and whose moment of degree 2 is a
multiple of `‖a‖²` is a spherical 3-design. -/
theorem isSphericalDesign_three_of_moments {X : Finset E} (hX : ∀ x ∈ X, ‖x‖ = 1) (hne : X.Nonempty) {c : ℝ}
    (h1 : ∀ a : E, ∑ x ∈ X, ⟪a, x⟫ = 0) (h2 : ∀ a : E, ∑ x ∈ X, ⟪a, x⟫ ^ 2 = c * ‖a‖ ^ 2)
    (h3 : ∀ a : E, ∑ x ∈ X, ⟪a, x⟫ ^ 3 = 0) : IsSphericalDesign 3 X := by
  have : Nontrivial E := nontrivial_of_unit hX hne
  rw [isSphericalDesign_iff]
  refine ⟨hX, hne, ?_⟩
  have hcard : (X.card : ℝ) ≠ 0 := by exact_mod_cast hne.card_pos.ne'
  have hn : (Module.finrank ℝ E : ℝ) ≠ 0 := by
    exact_mod_cast (Module.finrank_pos (R := ℝ) (M := E)).ne'
  have hc := card_eq_of_second_moment hX h2
  intro l hl
  match l, hl with
  | [], _ =>
    rw [prodForm_nil_eq, sphereMean_one]
    simp [hcard]
  | [a], _ =>
    rw [prodForm_one_eq, h1 a, zero_div]
    exact (sphereMean_odd fun x => by rw [inner_neg_right]).symm
  | [a, b], _ =>
    rw [prodForm_two_eq, sum_inner_mul_inner_of_second_moment h2, sphereMean_inner_mul_inner,
      div_eq_div_iff hcard hn, hc]
    ring
  | [a, b, d], _ =>
    rw [prodForm_three_eq, sum_inner_triple_of_third_moment h3, zero_div]
    exact (sphereMean_odd fun x => by
      simp only [inner_neg_right]
      ring).symm
  | _ :: _ :: _ :: _ :: _, hl => exact absurd hl (by simp)

/-- **The criterion for strength 3, as an equivalence.** -/
theorem isSphericalDesign_three_iff {X : Finset E} (hX : ∀ x ∈ X, ‖x‖ = 1) (hne : X.Nonempty) :
    IsSphericalDesign 3 X ↔ (∀ a : E, ∑ x ∈ X, ⟪a, x⟫ = 0) ∧
      (∀ a : E, ∑ x ∈ X, ⟪a, x⟫ ^ 2 = (X.card / Module.finrank ℝ E) * ‖a‖ ^ 2) ∧
      ∀ a : E, ∑ x ∈ X, ⟪a, x⟫ ^ 3 = 0 := by
  constructor
  · intro h
    refine ⟨fun a => ?_, fun a => h.sum_inner_sq (by norm_num) a,
      fun a => h.sum_pow_odd le_rfl ⟨1, by norm_num⟩ a⟩
    have h1 := h.sum_pow_odd (j := 1) (by norm_num) odd_one a
    simpa using h1
  · rintro ⟨h1, h2, h3⟩
    exact isSphericalDesign_three_of_moments hX hne h1 h2 h3

/-- **For a set with `X = -X`**, strength 3 is the single condition on the second moment: the case `t = 1` of
the theorem quoted for strength 5 below. -/
theorem isSphericalDesign_three_iff_of_symmetric {X : Finset E} (hX : ∀ x ∈ X, ‖x‖ = 1) (hne : X.Nonempty)
    (hsym : ∀ x ∈ X, -x ∈ X) :
    IsSphericalDesign 3 X ↔ ∀ a : E, ∑ x ∈ X, ⟪a, x⟫ ^ 2 = (X.card / Module.finrank ℝ E) * ‖a‖ ^ 2 := by
  constructor
  · intro h a
    exact h.sum_inner_sq (by norm_num) a
  · intro h2
    exact isSphericalDesign_three_of_moments hX hne
      (fun a => sum_eq_zero_of_symmetric hsym fun x => by rw [inner_neg_right]) h2
      (fun a => sum_eq_zero_of_symmetric hsym fun x => by
        rw [inner_neg_right]
        ring)

/-! ## The criterion for strength 5, for a set with `X = -X` -/

/-- **Criterion for strength 5** (Venkov 2001, théorème 3.2, as quoted by Nossek 2013, Theorem 2.2, case
`t = 2`), for a finite non-empty set `X = -X` of unit vectors: the second moment is `(|X| / n) ‖a‖²` and the
fourth moment is `(3 |X| / (n (n + 2))) ‖a‖⁴`, with `n = dim E`. -/
theorem isSphericalDesign_five_of_symmetric {X : Finset E} (hX : ∀ x ∈ X, ‖x‖ = 1) (hne : X.Nonempty)
    (hsym : ∀ x ∈ X, -x ∈ X)
    (h2 : ∀ a : E, ∑ x ∈ X, ⟪a, x⟫ ^ 2 = (X.card / Module.finrank ℝ E) * ‖a‖ ^ 2)
    (h4 : ∀ a : E, ∑ x ∈ X, ⟪a, x⟫ ^ 4 =
      (3 * X.card / (Module.finrank ℝ E * (Module.finrank ℝ E + 2))) * ‖a‖ ^ 4) :
    IsSphericalDesign 5 X := by
  have : Nontrivial E := nontrivial_of_unit hX hne
  have h3 := (isSphericalDesign_three_iff_of_symmetric hX hne hsym).mpr h2
  rw [isSphericalDesign_iff] at h3 ⊢
  refine ⟨hX, hne, fun l hl => ?_⟩
  have hcard : (X.card : ℝ) ≠ 0 := by exact_mod_cast hne.card_pos.ne'
  have hn : (Module.finrank ℝ E : ℝ) ≠ 0 := by
    exact_mod_cast (Module.finrank_pos (R := ℝ) (M := E)).ne'
  rcases Nat.even_or_odd l.length with he | ho
  · match l, hl, he with
    | [], _, _ => exact h3.2.2 [] (by simp)
    | [a, b], _, _ => exact h3.2.2 [a, b] (by simp)
    | [a, b, c, d], _, _ =>
      have hS : ∀ f ∈ {f : E → ℝ | ∃ v : E, f = fun x => ⟪v, x⟫ ^ 4},
          Continuous f ∧ (∑ x ∈ X, f x) / X.card = sphereMean f := by
        rintro f ⟨v, rfl⟩
        refine ⟨(continuous_const.inner continuous_id).pow 4, ?_⟩
        rw [h4 v, sphereMean_inner_pow_four]
        field_simp
      exact (mean_eq_of_mem_span hS (prodForm_four_mem_span a b c d)).2
    | [_], _, he => exact absurd (show Even 1 from he) (by decide)
    | [_, _, _], _, he => exact absurd (show Even 3 from he) (by decide)
    | [_, _, _, _, _], _, he => exact absurd (show Even 5 from he) (by decide)
    | _ :: _ :: _ :: _ :: _ :: _ :: _, hl, _ => exact absurd hl (by simp)
  · have hodd : ∀ x, prodForm l (-x) = -prodForm l x := fun x => by
      rw [prodForm_neg, ho.neg_one_pow]
      ring
    rw [sum_eq_zero_of_symmetric hsym hodd, zero_div, sphereMean_odd hodd]

/-- **The criterion for strength 5, for a set with `X = -X`, as an equivalence.** -/
theorem isSphericalDesign_five_iff_of_symmetric {X : Finset E} (hX : ∀ x ∈ X, ‖x‖ = 1) (hne : X.Nonempty)
    (hsym : ∀ x ∈ X, -x ∈ X) :
    IsSphericalDesign 5 X ↔
      (∀ a : E, ∑ x ∈ X, ⟪a, x⟫ ^ 2 = (X.card / Module.finrank ℝ E) * ‖a‖ ^ 2) ∧
      ∀ a : E, ∑ x ∈ X, ⟪a, x⟫ ^ 4 =
        (3 * X.card / (Module.finrank ℝ E * (Module.finrank ℝ E + 2))) * ‖a‖ ^ 4 :=
  ⟨fun h => ⟨fun a => h.sum_inner_sq (by norm_num) a, fun a => h.sum_inner_pow_four (by norm_num) a⟩,
    fun h => isSphericalDesign_five_of_symmetric hX hne hsym h.1 h.2⟩

/-- For a set with `X = -X`, a 4-design is a 5-design. -/
theorem IsSphericalDesign.five_of_four_of_symmetric {X : Finset E} (h : IsSphericalDesign 4 X)
    (hsym : ∀ x ∈ X, -x ∈ X) : IsSphericalDesign 5 X :=
  isSphericalDesign_five_of_symmetric h.1 h.2.1 hsym (fun a => h.sum_inner_sq (by norm_num) a)
    (fun a => h.sum_inner_pow_four le_rfl a)

end

end DualScale.Elenchus.Autoresearch.SphericalDesign

section AxiomCheck
open DualScale.Elenchus.Autoresearch.SphericalDesign

#print axioms mem_polyFun_iff_mvPolynomial
#print axioms sphereMeasure_eq_addHaar
#print axioms sphereMeasure_measurePreserving
#print axioms sphereMean_comp
#print axioms sphereMean_odd
#print axioms sphereMean_radial
#print axioms sphereMean_inner_sq
#print axioms sphereMean_inner_pow_four
#print axioms isSphericalDesign_iff
#print axioms isSphericalDesign_iff_mvPolynomial
#print axioms isSphericalDesign_euclideanSpace_iff
#print axioms isSphericalDesign_zero
#print axioms IsSphericalDesign.mono
#print axioms IsSphericalDesign.sum_pow_eq_of_norm_eq
#print axioms IsSphericalDesign.sum_pow_odd
#print axioms IsSphericalDesign.sum_inner_sq
#print axioms IsSphericalDesign.sum_inner_pow_four
#print axioms not_isSphericalDesign_one_singleton
#print axioms card_eq_of_second_moment
#print axioms isSphericalDesign_three_of_moments
#print axioms isSphericalDesign_three_iff
#print axioms isSphericalDesign_three_iff_of_symmetric
#print axioms isSphericalDesign_five_of_symmetric
#print axioms isSphericalDesign_five_iff_of_symmetric
#print axioms IsSphericalDesign.five_of_four_of_symmetric

end AxiomCheck
