/-
# Spherical designs: the sixth moment of the sphere and the criterion for strength 7 (open item O6b, E₈)

Written 2026-12-27 by an AI agent; compiled, not reviewed by a human. Nothing here is a novelty claim. For a
finite non-empty set of unit vectors equal to its opposite, the criterion for strength 7 is the case `t = 3` of
Theorem 2.2 of Nossek (2013, arXiv:1111.0772v2), which that text states with a reference to Venkov (2001,
théorème 3.2). The constants are not the ones printed in that Theorem 2.2: the product printed there has
`n - 2k` in its denominators, which gives `3/(n(n - 2))` and `15/(n(n - 2)(n - 4))` in the degrees 4 and 6. The
constants here, `1/n`, `3/(n(n + 2))` and `15/(n(n + 2)(n + 4))`, are those that Lemma 3.1 of the same text
uses, and those that the averages over the sphere give (`sphereMean_inner_sq`, `sphereMean_inner_pow_four`,
`sphereMean_inner_pow_six`). Of the two texts only that of Nossek was read.

This file continues `SphericalDesign.lean` in the same namespace: the definitions `polyFun`, `sphereMean` and
`IsSphericalDesign` are those of that file, unchanged. As there, no integral is evaluated: the constant comes
from the invariance of the surface measure and from a sum over an orthonormal basis.

What the kernel checks:
  * `sphereMean_inner_pow_six`: the average of `⟪a, x⟫⁶` over the unit sphere is `15 ‖a‖⁶ / (n (n + 2) (n + 4))`,
    with `n = dim E`. The average of `⟪a, x⟫⁴ ⟪e, x⟫²` is a combination of averages of sixth powers
    (`sphereMean_inner_pow_four_mul_inner_sq`); summed over an orthonormal basis `e`, it is the average of
    `⟪a, x⟫⁴` on the sphere, which is `sphereMean_inner_pow_four`;
  * `prodForm_six_mem_span`: a product of six linear forms is a combination of sixth powers of linear forms
    (polarisation, in two steps: `inner_sq_mul_inner_sq_mul_inner_sq_mem_span` for `⟪u, x⟫² ⟪v, x⟫² ⟪w, x⟫²`);
  * strength 7, for a finite non-empty set `X` of unit vectors with `X = -X`.
    `isSphericalDesign_seven_of_symmetric`, `isSphericalDesign_seven_iff_of_symmetric`: such a set is a
    7-design exactly when the moments of degree 2, 4 and 6 are
    `(|X| / n) ‖a‖²`, `(3 |X| / (n (n + 2))) ‖a‖⁴` and `(15 |X| / (n (n + 2) (n + 4))) ‖a‖⁶`;
    `IsSphericalDesign.seven_of_six_of_symmetric`: for such a set a 6-design is a 7-design;
  * `IsSphericalDesign.sum_inner_pow_six`: in a design of strength at least 6, the sixth moment is that of the
    sphere.

What is NOT here: the criterion for the strengths above 7, the strengths 6 and 7 for a set that is not its own
opposite, and any average of degree 8 or more over the sphere.
-/
import DualScale.Elenchus.Autoresearch.SphericalDesign

namespace DualScale.Elenchus.Autoresearch.SphericalDesign

open MeasureTheory Metric Set
open scoped RealInnerProductSpace Pointwise

noncomputable section

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-! ## Polarisation in degree 6 -/

/-- The product `⟪u, x⟫² ⟪v, x⟫² ⟪w, x⟫²` is a combination of sixth powers of linear forms (the proof writes it
with thirteen of them). -/
theorem inner_sq_mul_inner_sq_mul_inner_sq_mem_span (u v w : E) :
    (fun x : E => ⟪u, x⟫ ^ 2 * ⟪v, x⟫ ^ 2 * ⟪w, x⟫ ^ 2) ∈
      Submodule.span ℝ {f : E → ℝ | ∃ a : E, f = fun x => ⟪a, x⟫ ^ 6} := by
  have key : (fun x : E => ⟪u, x⟫ ^ 2 * ⟪v, x⟫ ^ 2 * ⟪w, x⟫ ^ 2) = (1 / 360 : ℝ) •
      ((fun x : E => ⟪u + v + w, x⟫ ^ 6) + (fun x : E => ⟪u + v - w, x⟫ ^ 6)
        + (fun x : E => ⟪u - v + w, x⟫ ^ 6) + (fun x : E => ⟪u - v - w, x⟫ ^ 6)
        - (2 : ℝ) • ((fun x : E => ⟪u + v, x⟫ ^ 6) + (fun x : E => ⟪u - v, x⟫ ^ 6)
          + (fun x : E => ⟪u + w, x⟫ ^ 6) + (fun x : E => ⟪u - w, x⟫ ^ 6)
          + (fun x : E => ⟪v + w, x⟫ ^ 6) + (fun x : E => ⟪v - w, x⟫ ^ 6))
        + (4 : ℝ) • ((fun x : E => ⟪u, x⟫ ^ 6) + (fun x : E => ⟪v, x⟫ ^ 6) + (fun x : E => ⟪w, x⟫ ^ 6))) := by
    funext x
    simp only [Pi.smul_apply, Pi.add_apply, Pi.sub_apply, smul_eq_mul, inner_add_left, inner_sub_left]
    ring
  rw [key]
  have hg : ∀ a : E, (fun x : E => ⟪a, x⟫ ^ 6) ∈
      Submodule.span ℝ {f : E → ℝ | ∃ a : E, f = fun x => ⟪a, x⟫ ^ 6} := fun a =>
    Submodule.subset_span ⟨a, rfl⟩
  repeat' first
    | exact hg _
    | apply Submodule.smul_mem
    | apply Submodule.sub_mem
    | apply Submodule.add_mem

/-- A product of six linear forms is a combination of sixth powers of linear forms (polarisation). -/
theorem prodForm_six_mem_span (a b c d e f : E) :
    prodForm [a, b, c, d, e, f] ∈ Submodule.span ℝ {g : E → ℝ | ∃ v : E, g = fun x => ⟪v, x⟫ ^ 6} := by
  have key : prodForm [a, b, c, d, e, f] = (1 / 64 : ℝ) •
      ((fun x : E => ⟪a + b, x⟫ ^ 2 * ⟪c + d, x⟫ ^ 2 * ⟪e + f, x⟫ ^ 2)
        - (fun x : E => ⟪a + b, x⟫ ^ 2 * ⟪c + d, x⟫ ^ 2 * ⟪e - f, x⟫ ^ 2)
        - (fun x : E => ⟪a + b, x⟫ ^ 2 * ⟪c - d, x⟫ ^ 2 * ⟪e + f, x⟫ ^ 2)
        + (fun x : E => ⟪a + b, x⟫ ^ 2 * ⟪c - d, x⟫ ^ 2 * ⟪e - f, x⟫ ^ 2)
        - (fun x : E => ⟪a - b, x⟫ ^ 2 * ⟪c + d, x⟫ ^ 2 * ⟪e + f, x⟫ ^ 2)
        + (fun x : E => ⟪a - b, x⟫ ^ 2 * ⟪c + d, x⟫ ^ 2 * ⟪e - f, x⟫ ^ 2)
        + (fun x : E => ⟪a - b, x⟫ ^ 2 * ⟪c - d, x⟫ ^ 2 * ⟪e + f, x⟫ ^ 2)
        - (fun x : E => ⟪a - b, x⟫ ^ 2 * ⟪c - d, x⟫ ^ 2 * ⟪e - f, x⟫ ^ 2)) := by
    funext x
    simp only [prodForm_cons, prodForm_nil, Pi.smul_apply, Pi.add_apply, Pi.sub_apply, smul_eq_mul,
      inner_add_left, inner_sub_left]
    ring
  rw [key]
  have hg := inner_sq_mul_inner_sq_mul_inner_sq_mem_span (E := E)
  repeat' first
    | exact hg _ _ _
    | apply Submodule.smul_mem
    | apply Submodule.sub_mem
    | apply Submodule.add_mem

/-! ## The sixth moment of the sphere -/

variable [FiniteDimensional ℝ E] [MeasurableSpace E] [BorelSpace E]

/-- The average over the sphere of a linear combination of continuous functions. -/
theorem sphereMean_sum_const_mul {ι : Type*} (s : Finset ι) (c : ι → ℝ) {f : ι → E → ℝ}
    (hf : ∀ i ∈ s, Continuous (f i)) :
    sphereMean (fun x => ∑ i ∈ s, c i * f i x) = ∑ i ∈ s, c i * sphereMean (f i) := by
  rw [sphereMean_sum s (f := fun i x => c i * f i x) fun i hi => continuous_const.mul (hf i hi)]
  exact Finset.sum_congr rfl fun i _ => sphereMean_const_mul (c i) (f i)

/-- The mixed moment `⟪a, x⟫⁴ ⟪e, x⟫²` in terms of sixth powers (polarisation). -/
theorem sphereMean_inner_pow_four_mul_inner_sq (a e : E) :
    sphereMean (fun x => ⟪a, x⟫ ^ 4 * ⟪e, x⟫ ^ 2) = (1 / 360) *
      (16 * sphereMean (fun x => ⟪a + e, x⟫ ^ 6) + 16 * sphereMean (fun x => ⟪a - e, x⟫ ^ 6) -
        sphereMean (fun x => ⟪a + (2 : ℝ) • e, x⟫ ^ 6) - sphereMean (fun x => ⟪a - (2 : ℝ) • e, x⟫ ^ 6) -
        30 * sphereMean (fun x => ⟪a, x⟫ ^ 6) + 96 * sphereMean (fun x => ⟪e, x⟫ ^ 6)) := by
  have c6 : ∀ v : E, Continuous fun x : E => ⟪v, x⟫ ^ 6 := fun v =>
    (continuous_const.inner continuous_id).pow 6
  have key : (fun x : E => ⟪a, x⟫ ^ 4 * ⟪e, x⟫ ^ 2) = fun x => (1 / 360) *
      ∑ i : Fin 6, (![16, 16, -1, -1, -30, 96] : Fin 6 → ℝ) i *
        ⟪(![a + e, a - e, a + (2 : ℝ) • e, a - (2 : ℝ) • e, a, e] : Fin 6 → E) i, x⟫ ^ 6 :=
    funext fun x => by
      simp [Fin.sum_univ_six, inner_add_left, inner_sub_left, real_inner_smul_left]
      ring
  rw [key, sphereMean_const_mul,
    sphereMean_sum_const_mul Finset.univ _
      (f := fun i x => ⟪(![a + e, a - e, a + (2 : ℝ) • e, a - (2 : ℝ) • e, a, e] : Fin 6 → E) i, x⟫ ^ 6)
      fun i _ => c6 _]
  simp [Fin.sum_univ_six]
  ring

/-- **The sixth moment of the sphere**: the average of `x ↦ ⟪a, x⟫⁶` is `15 ‖a‖⁶ / (n (n + 2) (n + 4))`,
`n = dim E`. -/
theorem sphereMean_inner_pow_six [Nontrivial E] (a : E) :
    sphereMean (fun x => ⟪a, x⟫ ^ 6) =
      15 * ‖a‖ ^ 6 / (Module.finrank ℝ E * (Module.finrank ℝ E + 2) * (Module.finrank ℝ E + 4)) := by
  have hn : 0 < Module.finrank ℝ E := Module.finrank_pos
  have hn' : (0 : ℝ) < Module.finrank ℝ E := by exact_mod_cast hn
  let b := stdOrthonormalBasis ℝ E
  let i₀ : Fin (Module.finrank ℝ E) := ⟨0, hn⟩
  have hb : ∀ i, ‖b i‖ = 1 := fun i => b.orthonormal.norm_eq_one i
  obtain ⟨c, hc⟩ : ∃ c : ℝ, c = sphereMean (fun x : E => ⟪b i₀, x⟫ ^ 6) := ⟨_, rfl⟩
  have hQ : ∀ v : E, sphereMean (fun x : E => ⟪v, x⟫ ^ 6) = ‖v‖ ^ 6 * c := fun v => by
    rw [hc]
    exact sphereMean_inner_pow_unit 6 (hb i₀) v
  have n6 : ∀ v : E, ‖v‖ ^ 6 = (‖v‖ ^ 2) ^ 3 := fun v => by ring
  -- the mixed moment of the fourth power of `b i₀` and of the square of `b i`
  have hM : ∀ i, sphereMean (fun x : E => ⟪b i₀, x⟫ ^ 4 * ⟪b i, x⟫ ^ 2) =
      c * (1 / 5 + 4 / 5 * ⟪b i₀, b i⟫ ^ 2) := by
    intro i
    have hs : ‖(2 : ℝ) • b i‖ = 2 := by
      rw [norm_smul, hb]
      norm_num
    have h1 : ‖b i₀ + b i‖ ^ 2 = 2 + 2 * ⟪b i₀, b i⟫ := by
      rw [norm_add_sq_real, hb, hb]
      ring
    have h2 : ‖b i₀ - b i‖ ^ 2 = 2 - 2 * ⟪b i₀, b i⟫ := by
      rw [norm_sub_sq_real, hb, hb]
      ring
    have h3 : ‖b i₀ + (2 : ℝ) • b i‖ ^ 2 = 5 + 4 * ⟪b i₀, b i⟫ := by
      rw [norm_add_sq_real, hs, hb, real_inner_smul_right]
      ring
    have h4 : ‖b i₀ - (2 : ℝ) • b i‖ ^ 2 = 5 - 4 * ⟪b i₀, b i⟫ := by
      rw [norm_sub_sq_real, hs, hb, real_inner_smul_right]
      ring
    rw [sphereMean_inner_pow_four_mul_inner_sq, hQ, hQ, hQ, hQ, hQ, hQ, n6 (b i₀ + b i), n6 (b i₀ - b i),
      n6 (b i₀ + (2 : ℝ) • b i), n6 (b i₀ - (2 : ℝ) • b i), h1, h2, h3, h4, hb, hb]
    ring
  -- on the sphere the sum over `i` of these mixed moments is the fourth moment of `b i₀`
  have cont : ∀ i, Continuous fun x : E => ⟪b i₀, x⟫ ^ 4 * ⟪b i, x⟫ ^ 2 := fun i =>
    ((continuous_const.inner continuous_id).pow 4).mul ((continuous_const.inner continuous_id).pow 2)
  have hs : sphereMean (fun x : E => ∑ i, ⟪b i₀, x⟫ ^ 4 * ⟪b i, x⟫ ^ 2) =
      ∑ i, sphereMean (fun x : E => ⟪b i₀, x⟫ ^ 4 * ⟪b i, x⟫ ^ 2) :=
    sphereMean_sum Finset.univ (f := fun i x => ⟪b i₀, x⟫ ^ 4 * ⟪b i, x⟫ ^ 2) fun i _ => cont i
  have h4 : sphereMean (fun x : E => ∑ i, ⟪b i₀, x⟫ ^ 4 * ⟪b i, x⟫ ^ 2) =
      3 / (Module.finrank ℝ E * (Module.finrank ℝ E + 2)) := by
    have h : sphereMean (fun x : E => ∑ i, ⟪b i₀, x⟫ ^ 4 * ⟪b i, x⟫ ^ 2) =
        sphereMean (fun x : E => ⟪b i₀, x⟫ ^ 4) :=
      sphereMean_congr fun x hx => by
        rw [← Finset.mul_sum, b.sum_sq_inner_right, hx]
        ring
    rw [h, sphereMean_inner_pow_four, hb]
    ring
  have hsum : ∑ i, c * (1 / 5 + 4 / 5 * ⟪b i₀, b i⟫ ^ 2) = c * ((Module.finrank ℝ E + 4) / 5) := by
    rw [← Finset.mul_sum, Finset.sum_add_distrib, ← Finset.mul_sum, b.sum_sq_inner_left, hb, Finset.sum_const,
      Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
    ring
  have hfin : c * ((Module.finrank ℝ E + 4) / 5) = 3 / (Module.finrank ℝ E * (Module.finrank ℝ E + 2)) := by
    rw [← hsum, ← h4, hs]
    exact (Finset.sum_congr rfl fun i _ => hM i).symm
  have h2 : (Module.finrank ℝ E : ℝ) * (Module.finrank ℝ E + 2) ≠ 0 := (mul_pos hn' (by linarith)).ne'
  have hpos : (0 : ℝ) < Module.finrank ℝ E * (Module.finrank ℝ E + 2) * (Module.finrank ℝ E + 4) :=
    mul_pos (mul_pos hn' (by linarith)) (by linarith)
  rw [eq_div_iff h2] at hfin
  rw [hQ a, eq_div_iff hpos.ne']
  linear_combination (5 * ‖a‖ ^ 6) * hfin

/-! ## Strength 7, for a set with `X = -X` -/

/-- In a design of strength at least 6, the sixth moment is that of the sphere. -/
theorem IsSphericalDesign.sum_inner_pow_six {t : ℕ} {X : Finset E} (h : IsSphericalDesign t X) (ht : 6 ≤ t)
    (a : E) : ∑ x ∈ X, ⟪a, x⟫ ^ 6 =
      (15 * X.card / (Module.finrank ℝ E * (Module.finrank ℝ E + 2) * (Module.finrank ℝ E + 4))) * ‖a‖ ^ 6 := by
  have : Nontrivial E := nontrivial_of_unit h.1 h.2.1
  have hcard : (X.card : ℝ) ≠ 0 := by exact_mod_cast h.2.1.card_pos.ne'
  have h6 := h.2.2 _ (polyFun_mono ht (inner_pow_mem_polyFun a 6))
  rw [sphereMean_inner_pow_six, div_eq_iff hcard] at h6
  rw [h6]
  ring

/-- **Criterion for strength 7**, for a finite non-empty set `X = -X` of unit vectors: if the moments of
degree 2, 4 and 6 are `(|X| / n) ‖a‖²`, `(3 |X| / (n (n + 2))) ‖a‖⁴` and `(15 |X| / (n (n + 2) (n + 4))) ‖a‖⁶`,
with `n = dim E`, then `X` is a spherical 7-design. This is the case `t = 3` of Theorem 2.2 of Nossek (2013),
which refers to Venkov (2001, théorème 3.2), with the constants of Lemma 3.1 of the text of Nossek and not the
product printed in its Theorem 2.2 (see the header). The three hypotheses on the moments are kept as in that theorem;
they are not independent, and no statement here says so. -/
theorem isSphericalDesign_seven_of_symmetric {X : Finset E} (hX : ∀ x ∈ X, ‖x‖ = 1) (hne : X.Nonempty)
    (hsym : ∀ x ∈ X, -x ∈ X)
    (h2 : ∀ a : E, ∑ x ∈ X, ⟪a, x⟫ ^ 2 = (X.card / Module.finrank ℝ E) * ‖a‖ ^ 2)
    (h4 : ∀ a : E, ∑ x ∈ X, ⟪a, x⟫ ^ 4 =
      (3 * X.card / (Module.finrank ℝ E * (Module.finrank ℝ E + 2))) * ‖a‖ ^ 4)
    (h6 : ∀ a : E, ∑ x ∈ X, ⟪a, x⟫ ^ 6 =
      (15 * X.card / (Module.finrank ℝ E * (Module.finrank ℝ E + 2) * (Module.finrank ℝ E + 4))) * ‖a‖ ^ 6) :
    IsSphericalDesign 7 X := by
  have : Nontrivial E := nontrivial_of_unit hX hne
  have h5 := isSphericalDesign_five_of_symmetric hX hne hsym h2 h4
  rw [isSphericalDesign_iff] at h5 ⊢
  refine ⟨hX, hne, fun l hl => ?_⟩
  have hcard : (X.card : ℝ) ≠ 0 := by exact_mod_cast hne.card_pos.ne'
  have hn : (Module.finrank ℝ E : ℝ) ≠ 0 := by
    exact_mod_cast (Module.finrank_pos (R := ℝ) (M := E)).ne'
  rcases Nat.even_or_odd l.length with he | ho
  · match l, hl, he with
    | [], _, _ => exact h5.2.2 [] (by simp)
    | [a, b], _, _ => exact h5.2.2 [a, b] (by simp)
    | [a, b, c, d], _, _ => exact h5.2.2 [a, b, c, d] (by simp)
    | [a, b, c, d, e, f], _, _ =>
      have hS : ∀ g ∈ {g : E → ℝ | ∃ v : E, g = fun x => ⟪v, x⟫ ^ 6},
          Continuous g ∧ (∑ x ∈ X, g x) / X.card = sphereMean g := by
        rintro g ⟨v, rfl⟩
        refine ⟨(continuous_const.inner continuous_id).pow 6, ?_⟩
        rw [h6 v, sphereMean_inner_pow_six]
        field_simp
      exact (mean_eq_of_mem_span hS (prodForm_six_mem_span a b c d e f)).2
    | [_], _, he => exact absurd (show Even 1 from he) (by decide)
    | [_, _, _], _, he => exact absurd (show Even 3 from he) (by decide)
    | [_, _, _, _, _], _, he => exact absurd (show Even 5 from he) (by decide)
    | [_, _, _, _, _, _, _], _, he => exact absurd (show Even 7 from he) (by decide)
    | _ :: _ :: _ :: _ :: _ :: _ :: _ :: _ :: _, hl, _ => exact absurd hl (by simp)
  · have hodd : ∀ x, prodForm l (-x) = -prodForm l x := fun x => by
      rw [prodForm_neg, ho.neg_one_pow]
      ring
    rw [sum_eq_zero_of_symmetric hsym hodd, zero_div, sphereMean_odd hodd]

/-- **The criterion for strength 7, for a set with `X = -X`, as an equivalence.** -/
theorem isSphericalDesign_seven_iff_of_symmetric {X : Finset E} (hX : ∀ x ∈ X, ‖x‖ = 1) (hne : X.Nonempty)
    (hsym : ∀ x ∈ X, -x ∈ X) :
    IsSphericalDesign 7 X ↔
      (∀ a : E, ∑ x ∈ X, ⟪a, x⟫ ^ 2 = (X.card / Module.finrank ℝ E) * ‖a‖ ^ 2) ∧
      (∀ a : E, ∑ x ∈ X, ⟪a, x⟫ ^ 4 =
        (3 * X.card / (Module.finrank ℝ E * (Module.finrank ℝ E + 2))) * ‖a‖ ^ 4) ∧
      ∀ a : E, ∑ x ∈ X, ⟪a, x⟫ ^ 6 =
        (15 * X.card / (Module.finrank ℝ E * (Module.finrank ℝ E + 2) * (Module.finrank ℝ E + 4))) * ‖a‖ ^ 6 :=
  ⟨fun h => ⟨fun a => h.sum_inner_sq (by norm_num) a, fun a => h.sum_inner_pow_four (by norm_num) a,
      fun a => h.sum_inner_pow_six (by norm_num) a⟩,
    fun h => isSphericalDesign_seven_of_symmetric hX hne hsym h.1 h.2.1 h.2.2⟩

/-- For a set with `X = -X`, a 6-design is a 7-design. -/
theorem IsSphericalDesign.seven_of_six_of_symmetric {X : Finset E} (h : IsSphericalDesign 6 X)
    (hsym : ∀ x ∈ X, -x ∈ X) : IsSphericalDesign 7 X :=
  isSphericalDesign_seven_of_symmetric h.1 h.2.1 hsym (fun a => h.sum_inner_sq (by norm_num) a)
    (fun a => h.sum_inner_pow_four (by norm_num) a) (fun a => h.sum_inner_pow_six le_rfl a)

end

end DualScale.Elenchus.Autoresearch.SphericalDesign

section AxiomCheck
open DualScale.Elenchus.Autoresearch.SphericalDesign

#print axioms inner_sq_mul_inner_sq_mul_inner_sq_mem_span
#print axioms prodForm_six_mem_span
#print axioms sphereMean_sum_const_mul
#print axioms sphereMean_inner_pow_four_mul_inner_sq
#print axioms sphereMean_inner_pow_six
#print axioms IsSphericalDesign.sum_inner_pow_six
#print axioms isSphericalDesign_seven_of_symmetric
#print axioms isSphericalDesign_seven_iff_of_symmetric
#print axioms IsSphericalDesign.seven_of_six_of_symmetric

end AxiomCheck
