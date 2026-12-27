/-
# The roots of A₂ᵏ: the moments of degree 1 to 4 (open item O6)

Written 2026-12-27 by an AI agent; compiled, not reviewed by a human. Nothing here is a novelty claim: the
statements are classical facts on root systems and spherical designs.

`docs/elenchus/autoresearch/programme/PRINCIPLES.md` (section 4) says: when `k ≥ 2`, the roots of the orthogonal
sum `A₂ᵏ` form a spherical 3-design but not a 4-design, because `Σ (x·α)⁴` over the roots is a multiple of
`Σᵢ |xᵢ|⁴` (`xᵢ` the projections of `x` on the `k` planes) and not of `|x|⁴`. That was checked there in floating
point only. This file proves the moment identities exactly, over any commutative ring.

What the kernel checks:
  * `moment_one`, `moment_three`: the moments of degree 1 and 3 vanish;
  * `moment_two`: `Σ_α (x·α)² = 6 |x|²` on the span of the roots;
  * `moment_four`: `Σ_α (x·α)⁴ = 9 Σᵢ |xᵢ|⁴` on the span of the roots;
  * `moment_four_rank_one`: for `k = 1` this is `9 |x|⁴` (positive control);
  * `not_four_design`: for `k ≥ 2` no constant `C` gives `Σ_α (x·α)⁴ = C |x|⁴` on the span;
  * `moment_four_not_radial`: for `k ≥ 2` two vectors of the span with the same norm have different fourth
    moments (360 and 576 for `|x|² = 8`).

What is NOT in this file (both are in `SphericalDesign.lean` and `A2SphericalDesign.lean` since version 1.1 of
the research journal, 27 December 2026): the definition of a spherical design (the average over the finite set equals the average
over the sphere, for every polynomial of degree at most `t`) and its link with these moments.
  * "Not a 4-design" needs only the easy direction. If `X` is a 4-design, then for every `x` the sum
    `Σ_{α ∈ X} (x·α)⁴` is `|X|` times the average of `u ↦ (x·u)⁴` over the sphere, and that average does not
    change when `x` is rotated; so the sum depends only on `|x|` (and is then `C |x|⁴`, by homogeneity).
    `moment_four_not_radial_real` and `not_four_design_real` contradict this for `k ≥ 2`. That argument is
    written here; it is formalised in `A2SphericalDesign.not_isSphericalDesign_four_unitRoots`.
  * "A 3-design" needs the converse criterion, taken from the literature (Delsarte, Goethals and Seidel 1977;
    Venkov 2001): an antipodal finite set `X` on a sphere of `ℝᵈ` with `Σ_{α ∈ X} (x·α)² = (|X| |α|² / d) |x|²`
    is a 3-design. Here `d = 2k`, `|X| = 6k`, `|α|² = 2`, so the constant is 6, which is `moment_two`.
  * For `k = 1` the constant 9 of `moment_four_rank_one` is the value `3 |X| |α|⁴ / (d (d + 2))` of the same
    criterion for a 4-design (`d = 2`, `|X| = 6`).
-/
import Mathlib.Tactic
import Mathlib.Data.Real.Basic

namespace DualScale.Elenchus.Autoresearch.A2Design

open Finset

variable {K : Type*} [CommRing K]

/-- The six roots of `A₂`: the vectors `eᵢ - eⱼ` (`i ≠ j`) of the plane `x₀ + x₁ + x₂ = 0`. -/
def root (K : Type*) [CommRing K] : Fin 6 → Fin 3 → K :=
  ![![1, -1, 0], ![-1, 1, 0], ![1, 0, -1], ![-1, 0, 1], ![0, 1, -1], ![0, -1, 1]]

/-- The scalar product of two vectors with three coordinates. -/
def dot3 (u v : Fin 3 → K) : K := ∑ t, u t * v t

/-- The scalar product on `k` blocks of three coordinates. -/
def dot {k : ℕ} (x y : Fin k → Fin 3 → K) : K := ∑ j, dot3 (x j) (y j)

/-- Root number `r` of the copy number `j` of `A₂` in the orthogonal sum `A₂ᵏ`: zero outside block `j`.
The roots of `A₂ᵏ` are the `6k` vectors `rootAt K j r`. -/
def rootAt (K : Type*) [CommRing K] {k : ℕ} (j : Fin k) (r : Fin 6) : Fin k → Fin 3 → K :=
  Pi.single j (root K r)

/-- The moment of degree `d`: `Σ_α (x·α)ᵈ` over the `6k` roots of `A₂ᵏ`. -/
def moment {k : ℕ} (d : ℕ) (x : Fin k → Fin 3 → K) : K :=
  ∑ j, ∑ r, dot x (rootAt K j r) ^ d

/-- `x` lies in the span of the roots: in each block the three coordinates add up to zero. -/
def InSpan {k : ℕ} (x : Fin k → Fin 3 → K) : Prop := ∀ j, x j 0 + x j 1 + x j 2 = 0

/-! ## One copy of `A₂` -/

/-- The six scalar products `x·α`. -/
theorem dot3_root (x : Fin 3 → K) :
    dot3 x (root K 0) = x 0 - x 1 ∧ dot3 x (root K 1) = x 1 - x 0 ∧ dot3 x (root K 2) = x 0 - x 2 ∧
      dot3 x (root K 3) = x 2 - x 0 ∧ dot3 x (root K 4) = x 1 - x 2 ∧ dot3 x (root K 5) = x 2 - x 1 := by
  simp only [dot3, root, Fin.sum_univ_three]
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩ <;> simp <;> ring

/-- The moments of degree 1 and 3 of one copy vanish: the roots come in opposite pairs. -/
theorem plane_odd (x : Fin 3 → K) :
    ∑ r, dot3 x (root K r) ^ 1 = 0 ∧ ∑ r, dot3 x (root K r) ^ 3 = 0 := by
  obtain ⟨h0, h1, h2, h3, h4, h5⟩ := dot3_root x
  simp only [Fin.sum_univ_six, h0, h1, h2, h3, h4, h5]
  constructor <;> ring

/-- The moment of degree 2 of one copy, on the plane. -/
theorem plane_two (x : Fin 3 → K) (h : x 0 + x 1 + x 2 = 0) :
    ∑ r, dot3 x (root K r) ^ 2 = 6 * dot3 x x := by
  obtain ⟨h0, h1, h2, h3, h4, h5⟩ := dot3_root x
  simp only [Fin.sum_univ_six, h0, h1, h2, h3, h4, h5]
  simp only [dot3, Fin.sum_univ_three]
  linear_combination (-2 * (x 0 + x 1 + x 2)) * h

/-- The moment of degree 4 of one copy, on the plane: the six roots are the vertices of a regular hexagon. -/
theorem plane_four (x : Fin 3 → K) (h : x 0 + x 1 + x 2 = 0) :
    ∑ r, dot3 x (root K r) ^ 4 = 9 * dot3 x x ^ 2 := by
  obtain ⟨h0, h1, h2, h3, h4, h5⟩ := dot3_root x
  simp only [Fin.sum_univ_six, h0, h1, h2, h3, h4, h5]
  simp only [dot3, Fin.sum_univ_three]
  have h2' : x 2 = -x 0 - x 1 := by linear_combination h
  rw [h2']
  ring

/-! ## The orthogonal sum of `k` copies -/

/-- The scalar product with a root of the block `j` only sees the block `j`. -/
theorem dot_rootAt {k : ℕ} (x : Fin k → Fin 3 → K) (j : Fin k) (r : Fin 6) :
    dot x (rootAt K j r) = dot3 (x j) (root K r) := by
  unfold dot rootAt
  rw [Finset.sum_eq_single j]
  · rw [Pi.single_eq_same]
  · intro i _ hij
    rw [Pi.single_eq_of_ne hij]
    simp [dot3]
  · intro hj
    exact absurd (Finset.mem_univ j) hj

theorem moment_eq {k : ℕ} (d : ℕ) (x : Fin k → Fin 3 → K) :
    moment d x = ∑ j, ∑ r, dot3 (x j) (root K r) ^ d := by
  unfold moment
  simp only [dot_rootAt]

/-- The moment of degree 1 vanishes. -/
theorem moment_one {k : ℕ} (x : Fin k → Fin 3 → K) : moment 1 x = 0 := by
  rw [moment_eq]
  exact Finset.sum_eq_zero fun j _ => (plane_odd (x j)).1

/-- The moment of degree 3 vanishes. -/
theorem moment_three {k : ℕ} (x : Fin k → Fin 3 → K) : moment 3 x = 0 := by
  rw [moment_eq]
  exact Finset.sum_eq_zero fun j _ => (plane_odd (x j)).2

/-- **Degree 2.** `Σ_α (x·α)² = 6 |x|²` on the span of the roots, for every `k`. -/
theorem moment_two {k : ℕ} (x : Fin k → Fin 3 → K) (hx : InSpan x) : moment 2 x = 6 * dot x x := by
  rw [moment_eq, dot, Finset.mul_sum]
  exact Finset.sum_congr rfl fun j _ => plane_two (x j) (hx j)

/-- **Degree 4.** `Σ_α (x·α)⁴ = 9 Σⱼ |xⱼ|⁴` on the span of the roots: a multiple of the sum of the fourth
powers of the norms of the `k` projections. -/
theorem moment_four {k : ℕ} (x : Fin k → Fin 3 → K) (hx : InSpan x) :
    moment 4 x = 9 * ∑ j, dot3 (x j) (x j) ^ 2 := by
  rw [moment_eq, Finset.mul_sum]
  exact Finset.sum_congr rfl fun j _ => plane_four (x j) (hx j)

/-- **Positive control, `k = 1`.** For one copy the fourth moment is `9 |x|⁴`. -/
theorem moment_four_rank_one (x : Fin 1 → Fin 3 → K) (hx : InSpan x) : moment 4 x = 9 * dot x x ^ 2 := by
  rw [moment_four x hx, dot, Fin.sum_univ_one, Fin.sum_univ_one]

/-! ## Two test vectors, and the failure for `k ≥ 2` -/

/-- The vector `e₀ - e₁` of the plane. -/
def w0 (K : Type*) [CommRing K] : Fin 3 → K := ![1, -1, 0]

theorem w0_sum : w0 K 0 + w0 K 1 + w0 K 2 = 0 := by simp [w0]

theorem w0_norm : dot3 (w0 K) (w0 K) = 2 := by
  simp [dot3, w0, Fin.sum_univ_three]
  norm_num

/-- The vector equal to `w` in the blocks of `s` and to zero in the others. -/
def blockVec {k : ℕ} (s : Finset (Fin k)) (w : Fin 3 → K) : Fin k → Fin 3 → K :=
  fun j => if j ∈ s then w else 0

theorem inSpan_blockVec {k : ℕ} (s : Finset (Fin k)) {w : Fin 3 → K} (hw : w 0 + w 1 + w 2 = 0) :
    InSpan (blockVec s w) := by
  intro j
  unfold blockVec
  by_cases hj : j ∈ s
  · rw [ite_eq_left hj]
    exact hw
  · simp [hj]

/-- A sum over the blocks of a quantity that vanishes at zero counts the blocks of `s`. -/
theorem sum_blockVec {k : ℕ} (s : Finset (Fin k)) (w : Fin 3 → K) (g : (Fin 3 → K) → K) (hg : g 0 = 0) :
    ∑ j, g (blockVec s w j) = s.card * g w := by
  have h : ∀ j, g (blockVec s w j) = if j ∈ s then g w else 0 := by
    intro j
    unfold blockVec
    by_cases hj : j ∈ s
    · simp [hj]
    · simp [hj, hg]
  simp only [h, Finset.sum_ite_mem, Finset.univ_inter, Finset.sum_const, nsmul_eq_mul]

theorem dot_blockVec {k : ℕ} (s : Finset (Fin k)) (w : Fin 3 → K) :
    dot (blockVec s w) (blockVec s w) = s.card * dot3 w w := by
  unfold dot
  exact sum_blockVec s w (fun y => dot3 y y) (by simp [dot3])

theorem sum_sq_blockVec {k : ℕ} (s : Finset (Fin k)) (w : Fin 3 → K) :
    ∑ j, dot3 (blockVec s w j) (blockVec s w j) ^ 2 = s.card * dot3 w w ^ 2 :=
  sum_blockVec s w (fun y => dot3 y y ^ 2) (by simp [dot3])

/-- **For `k ≥ 2` the fourth moment is not a multiple of `|x|⁴`.** The vector `e₀ - e₁` in one block gives
`36 = 4 C`, the same vector in two blocks gives `72 = 16 C`; so `72 = 0`, which is false in `ℤ`, `ℚ`, `ℝ`. -/
theorem not_four_design {k : ℕ} (hk : 2 ≤ k) (h72 : (72 : K) ≠ 0) :
    ¬ ∃ C : K, ∀ x : Fin k → Fin 3 → K, InSpan x → moment 4 x = C * dot x x ^ 2 := by
  rintro ⟨C, hC⟩
  have hne : (⟨0, by omega⟩ : Fin k) ≠ ⟨1, by omega⟩ := by simp [Fin.ext_iff]
  have hu := hC (blockVec {⟨0, by omega⟩} (w0 K)) (inSpan_blockVec _ w0_sum)
  have hv := hC (blockVec {⟨0, by omega⟩, ⟨1, by omega⟩} (w0 K)) (inSpan_blockVec _ w0_sum)
  rw [moment_four _ (inSpan_blockVec _ w0_sum), dot_blockVec, sum_sq_blockVec, w0_norm,
    Finset.card_singleton] at hu
  rw [moment_four _ (inSpan_blockVec _ w0_sum), dot_blockVec, sum_sq_blockVec, w0_norm,
    Finset.card_pair hne] at hv
  push_cast at hu hv
  exact h72 (by linear_combination 4 * hu - hv)

/-! ## Two vectors of the same norm with different fourth moments -/

/-- The vector `e₀ + e₁ - 2e₂` of the plane. -/
def w1 (K : Type*) [CommRing K] : Fin 3 → K := ![1, 1, -2]

theorem w1_sum : w1 K 0 + w1 K 1 + w1 K 2 = 0 := by
  simp [w1]
  norm_num

theorem w1_norm : dot3 (w1 K) (w1 K) = 6 := by
  simp [dot3, w1, Fin.sum_univ_three]
  norm_num

/-- The vector `2e₀ - 2e₁` of the plane. -/
def w2 (K : Type*) [CommRing K] : Fin 3 → K := ![2, -2, 0]

theorem w2_sum : w2 K 0 + w2 K 1 + w2 K 2 = 0 := by simp [w2]

theorem w2_norm : dot3 (w2 K) (w2 K) = 8 := by
  simp [dot3, w2, Fin.sum_univ_three]
  norm_num

/-- The vector equal to `a` in the block `i`, to `b` in the block `j`, and to zero in the others. -/
def twoBlocks {k : ℕ} (i j : Fin k) (a b : Fin 3 → K) : Fin k → Fin 3 → K :=
  fun t => if t = i then a else if t = j then b else 0

theorem inSpan_twoBlocks {k : ℕ} (i j : Fin k) {a b : Fin 3 → K} (ha : a 0 + a 1 + a 2 = 0)
    (hb : b 0 + b 1 + b 2 = 0) : InSpan (twoBlocks i j a b) := by
  intro t
  unfold twoBlocks
  by_cases h1 : t = i
  · rw [ite_eq_left h1]
    exact ha
  · rw [ite_eq_right h1]
    by_cases h2 : t = j
    · rw [ite_eq_left h2]
      exact hb
    · rw [ite_eq_right h2]
      simp

theorem sum_twoBlocks {k : ℕ} {i j : Fin k} (hij : i ≠ j) (a b : Fin 3 → K) (g : (Fin 3 → K) → K)
    (hg : g 0 = 0) : ∑ t, g (twoBlocks i j a b t) = g a + g b := by
  have h : ∀ t, g (twoBlocks i j a b t) = (if t = i then g a else 0) + (if t = j then g b else 0) := by
    intro t
    unfold twoBlocks
    by_cases h1 : t = i
    · have h2 : ¬ t = j := fun h => hij (h1.symm.trans h)
      rw [ite_eq_left h1, ite_eq_left h1, ite_eq_right h2, add_zero]
    · by_cases h2 : t = j
      · rw [ite_eq_right h1, ite_eq_left h2, ite_eq_right h1, ite_eq_left h2, zero_add]
      · rw [ite_eq_right h1, ite_eq_right h2, ite_eq_right h1, ite_eq_right h2, hg, add_zero]
  simp only [h, Finset.sum_add_distrib, Finset.sum_ite_eq', Finset.mem_univ, ite_true]

theorem dot_twoBlocks {k : ℕ} {i j : Fin k} (hij : i ≠ j) (a b : Fin 3 → K) :
    dot (twoBlocks i j a b) (twoBlocks i j a b) = dot3 a a + dot3 b b := by
  unfold dot
  exact sum_twoBlocks hij a b (fun y => dot3 y y) (by simp [dot3])

theorem sum_sq_twoBlocks {k : ℕ} {i j : Fin k} (hij : i ≠ j) (a b : Fin 3 → K) :
    ∑ t, dot3 (twoBlocks i j a b t) (twoBlocks i j a b t) ^ 2 = dot3 a a ^ 2 + dot3 b b ^ 2 :=
  sum_twoBlocks hij a b (fun y => dot3 y y ^ 2) (by simp [dot3])

/-- **For `k ≥ 2` the fourth moment is not a function of the norm.** The vectors `(e₀ - e₁) ⊕ (e₀ + e₁ - 2e₂)`
and `(2e₀ - 2e₁) ⊕ 0` of the span have the same norm, `|x|² = |y|² = 8`, and fourth moments 360 and 576.
This statement does not use homogeneity: it contradicts directly the invariance of `x ↦ Σ_α (x·α)⁴` under the
rotations of the span, which a spherical 4-design would have. -/
theorem moment_four_not_radial {k : ℕ} (hk : 2 ≤ k) (h216 : (216 : K) ≠ 0) :
    ∃ x y : Fin k → Fin 3 → K, InSpan x ∧ InSpan y ∧ dot x x = dot y y ∧ moment 4 x ≠ moment 4 y := by
  obtain ⟨i, j, hij⟩ : ∃ i j : Fin k, i ≠ j := ⟨⟨0, by omega⟩, ⟨1, by omega⟩, by simp [Fin.ext_iff]⟩
  have hx : InSpan (twoBlocks i j (w0 K) (w1 K)) := inSpan_twoBlocks i j w0_sum w1_sum
  have hy : InSpan (blockVec {i} (w2 K)) := inSpan_blockVec _ w2_sum
  refine ⟨_, _, hx, hy, ?_, ?_⟩
  · rw [dot_twoBlocks hij, dot_blockVec, w0_norm, w1_norm, w2_norm, Finset.card_singleton]
    norm_num
  · rw [moment_four _ hx, moment_four _ hy, sum_sq_twoBlocks hij, sum_sq_blockVec, w0_norm, w1_norm,
      w2_norm, Finset.card_singleton]
    intro h
    apply h216
    push_cast at h
    linear_combination (-1 : K) * h

/-- Over the real numbers. -/
theorem moment_four_not_radial_real {k : ℕ} (hk : 2 ≤ k) :
    ∃ x y : Fin k → Fin 3 → ℝ, InSpan x ∧ InSpan y ∧ dot x x = dot y y ∧ moment 4 x ≠ moment 4 y :=
  moment_four_not_radial hk (by norm_num)

/-- Over the real numbers. With the criterion of the header (literature), the roots of `A₂ᵏ`, `k ≥ 2`, are
not a spherical 4-design. -/
theorem not_four_design_real {k : ℕ} (hk : 2 ≤ k) :
    ¬ ∃ C : ℝ, ∀ x : Fin k → Fin 3 → ℝ, InSpan x → moment 4 x = C * dot x x ^ 2 :=
  not_four_design hk (by norm_num)

/-- Over the integers: no integer constant either. -/
theorem not_four_design_int {k : ℕ} (hk : 2 ≤ k) :
    ¬ ∃ C : ℤ, ∀ x : Fin k → Fin 3 → ℤ, InSpan x → moment 4 x = C * dot x x ^ 2 :=
  not_four_design hk (by norm_num)

end DualScale.Elenchus.Autoresearch.A2Design

section AxiomCheck
open DualScale.Elenchus.Autoresearch.A2Design
#print axioms dot3_root
#print axioms plane_odd
#print axioms plane_two
#print axioms plane_four
#print axioms dot_rootAt
#print axioms moment_one
#print axioms moment_three
#print axioms moment_two
#print axioms moment_four
#print axioms moment_four_rank_one
#print axioms not_four_design
#print axioms moment_four_not_radial
#print axioms moment_four_not_radial_real
#print axioms not_four_design_real
#print axioms not_four_design_int
end AxiomCheck
