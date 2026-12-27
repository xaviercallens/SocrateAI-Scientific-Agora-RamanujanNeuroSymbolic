/-
# The roots of A₂ᵏ: a spherical 3-design, and for k ≥ 2 not a 4-design (open item O6b)

Written 2026-12-27 by an AI agent; compiled, not reviewed by a human. The statement is classical; nothing here
is a novelty claim.

The space. `Ambient k` is `ℝ^(3k)` with its Euclidean norm, the coordinates grouped in `k` blocks of three.
`rootSpace k` is the subspace where each block sums to zero. It is the real span of the roots of the orthogonal
sum of `k` copies of `A₂` (`span_unitRoots`), a Euclidean space of dimension `2k` (`finrank_rootSpace`).

The set. `unitRoots k` is the set of the `6k` roots, each divided by its norm `√2`, as points of the unit sphere
of `rootSpace k` (`card_unitRoots`, `norm_of_mem_unitRoots`). It is its own opposite (`neg_mem_unitRoots`).

What the kernel checks:
  * `span_unitRoots`, `finrank_rootSpace`: the roots span `rootSpace k`, which has dimension `2k`;
  * `sum_unitRoots_pow`: the sum over the unit roots of `⟪a, x⟫ᵈ` is `(1/√2)ᵈ` times the moment
    `A2Design.moment d` of the coordinates of `a`; so the exact moments of `A2Design.lean` are the moments of
    this set;
  * `isSphericalDesign_three_unitRoots`: for `k ≥ 1`, `unitRoots k` is a spherical 3-design, by the criterion
    `SphericalDesign.isSphericalDesign_three_of_moments` and `A2Design.moment_one`, `moment_two`, `moment_three`;
  * `not_isSphericalDesign_four_unitRoots`: for `k ≥ 2` it is not a spherical 4-design, by the necessary condition
    `SphericalDesign.IsSphericalDesign.sum_pow_eq_of_norm_eq` and `A2Design.moment_four_not_radial_real`;
  * `isSphericalDesign_unitRoots_iff`: for `k ≥ 2`, `unitRoots k` is a spherical `t`-design exactly when `t ≤ 3`;
  * controls. `isSphericalDesign_five_hexagon`: for `k = 1` the six roots, a regular hexagon, form a 5-design, by
    `SphericalDesign.isSphericalDesign_five_of_symmetric` and `A2Design.moment_four_rank_one`.
    `isSphericalDesign_four_unitRoots_iff`: a 4-design exactly when `k = 1`, so the hypothesis `k ≥ 2` cannot be
    dropped. `isSphericalDesign_three_unitRoots_iff`: a 3-design exactly when `k ≥ 1`.
    `not_isSphericalDesign_six_hexagon`: the hexagon is not a 6-design (two vectors of square norm 98 with
    different sixth moments), so the definition separates the strengths 5 and 6;
  * `isSphericalDesign_unitRoots_classification`: for every `k` and `t`, `unitRoots k` is a spherical
    `t`-design exactly when `k = 1` and `t ≤ 5`, or `k ≥ 2` and `t ≤ 3`.

What is NOT here: anything on `E₈` or on another root system.

The definition of a spherical design, and the surface measure it uses, are in `SphericalDesign.lean`.
-/
import DualScale.Elenchus.Autoresearch.A2Design
import DualScale.Elenchus.Autoresearch.SphericalDesign

namespace DualScale.Elenchus.Autoresearch.A2SphericalDesign

open DualScale.Elenchus.Autoresearch
open DualScale.Elenchus.Autoresearch.SphericalDesign
open scoped RealInnerProductSpace

noncomputable section

/-! ## The space spanned by the roots -/

/-- `k` blocks of three real coordinates, with the Euclidean norm. -/
abbrev Ambient (k : ℕ) : Type := EuclideanSpace ℝ (Fin k × Fin 3)

/-- The coordinates of a vector, block by block. -/
def coords {k : ℕ} (v : Ambient k) : Fin k → Fin 3 → ℝ := fun j t => v (j, t)

/-- The vector with given coordinates. -/
def ofCoords {k : ℕ} (x : Fin k → Fin 3 → ℝ) : Ambient k := WithLp.toLp 2 fun p => x p.1 p.2

@[simp]
theorem coords_ofCoords {k : ℕ} (x : Fin k → Fin 3 → ℝ) : coords (ofCoords x) = x := rfl

theorem ofCoords_injective {k : ℕ} : Function.Injective (ofCoords (k := k)) := fun x y h => by
  have h' := congrArg coords h
  rwa [coords_ofCoords, coords_ofCoords] at h'

/-- The Euclidean scalar product is the scalar product `A2Design.dot` of the coordinates. -/
theorem inner_eq_dot {k : ℕ} (v w : Ambient k) : ⟪v, w⟫ = A2Design.dot (coords v) (coords w) := by
  rw [PiLp.inner_apply, Fintype.sum_prod_type]
  unfold A2Design.dot A2Design.dot3 coords
  refine Finset.sum_congr rfl fun j _ => Finset.sum_congr rfl fun t _ => ?_
  simp [mul_comm]

/-- The root space of `A₂ᵏ`: in each block the three coordinates sum to zero. It is the real span of the roots
(`span_unitRoots`). -/
def rootSpace (k : ℕ) : Submodule ℝ (Ambient k) where
  carrier := {v | A2Design.InSpan (coords v)}
  add_mem' := by
    intro v w hv hw j
    have h1 : v (j, 0) + v (j, 1) + v (j, 2) = 0 := hv j
    have h2 : w (j, 0) + w (j, 1) + w (j, 2) = 0 := hw j
    show (v + w) (j, 0) + (v + w) (j, 1) + (v + w) (j, 2) = 0
    simp only [PiLp.add_apply]
    linarith
  zero_mem' := by
    intro j
    show (0 : Ambient k) (j, 0) + (0 : Ambient k) (j, 1) + (0 : Ambient k) (j, 2) = 0
    simp
  smul_mem' := by
    intro c v hv j
    have h1 : v (j, 0) + v (j, 1) + v (j, 2) = 0 := hv j
    show (c • v) (j, 0) + (c • v) (j, 1) + (c • v) (j, 2) = 0
    simp only [PiLp.smul_apply, smul_eq_mul]
    linear_combination c * h1

theorem mem_rootSpace {k : ℕ} {v : Ambient k} : v ∈ rootSpace k ↔ A2Design.InSpan (coords v) := Iff.rfl

/-! ## The six roots of one copy -/

theorem root_sum (r : Fin 6) : A2Design.root ℝ r 0 + A2Design.root ℝ r 1 + A2Design.root ℝ r 2 = 0 := by
  fin_cases r <;> simp [A2Design.root]

theorem root_norm (r : Fin 6) : A2Design.dot3 (A2Design.root ℝ r) (A2Design.root ℝ r) = 2 := by
  fin_cases r <;> simp [A2Design.dot3, A2Design.root, Fin.sum_univ_three] <;> norm_num

/-- The six roots are distinct: two of them that agree on the first two coordinates are equal. -/
theorem root_injective : Function.Injective (A2Design.root ℝ) := by
  intro r r' h
  have h0 := congrFun h 0
  have h1 := congrFun h 1
  fin_cases r <;> fin_cases r' <;>
    first
    | rfl
    | (exfalso; norm_num [A2Design.root] at h0; done)
    | (exfalso; norm_num [A2Design.root] at h1)

/-! ## The roots of the orthogonal sum -/

theorem inSpan_rootAt {k : ℕ} (j : Fin k) (r : Fin 6) : A2Design.InSpan (A2Design.rootAt ℝ j r) := by
  intro i
  unfold A2Design.rootAt
  by_cases h : i = j
  · subst h
    rw [Pi.single_eq_same]
    exact root_sum r
  · rw [Pi.single_eq_of_ne h]
    simp

theorem rootAt_same {k : ℕ} (j : Fin k) (r : Fin 6) : A2Design.rootAt ℝ j r j = A2Design.root ℝ r := by
  unfold A2Design.rootAt
  rw [Pi.single_eq_same]

/-- Every root has squared norm 2. -/
theorem dot_rootAt_self {k : ℕ} (j : Fin k) (r : Fin 6) :
    A2Design.dot (A2Design.rootAt ℝ j r) (A2Design.rootAt ℝ j r) = 2 := by
  rw [A2Design.dot_rootAt, rootAt_same, root_norm]

/-- The `6k` roots are distinct. -/
theorem rootAt_injective {k : ℕ} {j j' : Fin k} {r r' : Fin 6}
    (h : A2Design.rootAt ℝ j r = A2Design.rootAt ℝ j' r') : j = j' ∧ r = r' := by
  have hj : j = j' := by
    by_contra hne
    have h1 := congrFun h j
    rw [rootAt_same] at h1
    unfold A2Design.rootAt at h1
    rw [Pi.single_eq_of_ne hne] at h1
    have h2 := root_norm r
    rw [h1] at h2
    norm_num [A2Design.dot3] at h2
  subst hj
  refine ⟨rfl, root_injective ?_⟩
  have h1 := congrFun h j
  rwa [rootAt_same, rootAt_same] at h1

/-- The root number `r` of the block `j`, divided by its norm `√2`: a vector of the root space. -/
def unitRoot {k : ℕ} (j : Fin k) (r : Fin 6) : rootSpace k :=
  ⟨(Real.sqrt 2)⁻¹ • ofCoords (A2Design.rootAt ℝ j r), (rootSpace k).smul_mem _ (inSpan_rootAt j r)⟩

theorem coe_unitRoot {k : ℕ} (j : Fin k) (r : Fin 6) :
    (unitRoot j r : Ambient k) = (Real.sqrt 2)⁻¹ • ofCoords (A2Design.rootAt ℝ j r) := rfl

theorem sqrt_two_pos : (0 : ℝ) < Real.sqrt 2 := Real.sqrt_pos.mpr (by norm_num)

theorem inner_unitRoot {k : ℕ} (a : rootSpace k) (j : Fin k) (r : Fin 6) :
    ⟪a, unitRoot j r⟫ =
      (Real.sqrt 2)⁻¹ * A2Design.dot (coords (a : Ambient k)) (A2Design.rootAt ℝ j r) := by
  rw [Submodule.coe_inner, coe_unitRoot, real_inner_smul_right, inner_eq_dot, coords_ofCoords]

theorem norm_unitRoot {k : ℕ} (j : Fin k) (r : Fin 6) : ‖unitRoot j r‖ = 1 := by
  have h : ‖ofCoords (A2Design.rootAt ℝ j r)‖ = Real.sqrt 2 := by
    rw [norm_eq_sqrt_real_inner, inner_eq_dot, coords_ofCoords, dot_rootAt_self]
  rw [Submodule.coe_norm, coe_unitRoot, norm_smul, norm_inv, Real.norm_of_nonneg sqrt_two_pos.le, h,
    inv_mul_cancel₀ sqrt_two_pos.ne']

theorem unitRoot_injective {k : ℕ} : Function.Injective fun p : Fin k × Fin 6 => unitRoot p.1 p.2 := by
  rintro ⟨j, r⟩ ⟨j', r'⟩ h
  have h1 : (Real.sqrt 2)⁻¹ • ofCoords (A2Design.rootAt ℝ j r) =
      (Real.sqrt 2)⁻¹ • ofCoords (A2Design.rootAt ℝ j' r') := congrArg Subtype.val h
  have h3 := ofCoords_injective (smul_right_injective _ (inv_ne_zero sqrt_two_pos.ne') h1)
  obtain ⟨rfl, rfl⟩ := rootAt_injective h3
  rfl

/-- The `6k` roots of `A₂ᵏ`, on the unit sphere of the space they span. -/
def unitRoots (k : ℕ) : Finset (rootSpace k) :=
  Finset.univ.map ⟨fun p : Fin k × Fin 6 => unitRoot p.1 p.2, unitRoot_injective⟩

theorem card_unitRoots (k : ℕ) : (unitRoots k).card = 6 * k := by
  rw [unitRoots, Finset.card_map, Finset.card_univ, Fintype.card_prod, Fintype.card_fin, Fintype.card_fin,
    Nat.mul_comm]

theorem norm_of_mem_unitRoots {k : ℕ} {x : rootSpace k} (hx : x ∈ unitRoots k) : ‖x‖ = 1 := by
  obtain ⟨p, -, rfl⟩ := Finset.mem_map.mp hx
  exact norm_unitRoot p.1 p.2

theorem unitRoots_nonempty {k : ℕ} (hk : 1 ≤ k) : (unitRoots k).Nonempty := by
  rw [← Finset.card_pos, card_unitRoots]
  omega

theorem sum_unitRoots {k : ℕ} (f : rootSpace k → ℝ) :
    ∑ x ∈ unitRoots k, f x = ∑ j, ∑ r, f (unitRoot j r) := by
  rw [unitRoots, Finset.sum_map, Fintype.sum_prod_type]
  rfl

/-- The index of the opposite root. -/
def opp : Fin 6 → Fin 6 := ![1, 0, 3, 2, 5, 4]

theorem root_opp (r : Fin 6) : A2Design.root ℝ (opp r) = -A2Design.root ℝ r := by
  funext t
  fin_cases r <;> fin_cases t <;> simp [A2Design.root, opp]

theorem ofCoords_neg {k : ℕ} (x : Fin k → Fin 3 → ℝ) : ofCoords (-x) = -ofCoords x := rfl

theorem unitRoot_opp {k : ℕ} (j : Fin k) (r : Fin 6) : unitRoot j (opp r) = -unitRoot j r := by
  apply Subtype.ext
  rw [Submodule.coe_neg, coe_unitRoot, coe_unitRoot, ← smul_neg, ← ofCoords_neg]
  unfold A2Design.rootAt
  rw [root_opp, Pi.single_neg]

/-- The set of the unit roots is its own opposite. -/
theorem neg_mem_unitRoots {k : ℕ} {x : rootSpace k} (hx : x ∈ unitRoots k) : -x ∈ unitRoots k := by
  obtain ⟨p, -, rfl⟩ := Finset.mem_map.mp hx
  exact Finset.mem_map.mpr ⟨(p.1, opp p.2), Finset.mem_univ _, unitRoot_opp p.1 p.2⟩

/-! ## The moments of the unit roots -/

/-- The sums of powers of scalar products over the unit roots are the moments of `A2Design.lean`, up to the
scale. -/
theorem sum_unitRoots_pow {k : ℕ} (d : ℕ) (a : rootSpace k) :
    ∑ x ∈ unitRoots k, ⟪a, x⟫ ^ d = (Real.sqrt 2)⁻¹ ^ d * A2Design.moment d (coords (a : Ambient k)) := by
  rw [sum_unitRoots]
  unfold A2Design.moment
  simp only [inner_unitRoot, mul_pow, Finset.mul_sum]

theorem norm_sq_eq_dot {k : ℕ} (a : rootSpace k) :
    ‖a‖ ^ 2 = A2Design.dot (coords (a : Ambient k)) (coords (a : Ambient k)) := by
  rw [Submodule.coe_norm, ← real_inner_self_eq_norm_sq, inner_eq_dot]

/-- The second moment of the unit roots: `Σ ⟪a, x⟫² = 3 ‖a‖²`, and `3 = 6k / 2k`. -/
theorem sum_unitRoots_sq {k : ℕ} (a : rootSpace k) : ∑ x ∈ unitRoots k, ⟪a, x⟫ ^ 2 = 3 * ‖a‖ ^ 2 := by
  have h2 : (Real.sqrt 2)⁻¹ ^ 2 = 1 / 2 := by
    rw [inv_pow, Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 2)]
    norm_num
  rw [sum_unitRoots_pow, A2Design.moment_two _ a.2, h2, norm_sq_eq_dot]
  ring

/-- The root space of `A₂ᵏ` has dimension `2k`: read off the second moment. -/
theorem finrank_rootSpace (k : ℕ) : Module.finrank ℝ (rootSpace k) = 2 * k := by
  have h := card_eq_of_second_moment (X := unitRoots k) (c := 3) (fun x hx => norm_of_mem_unitRoots hx)
    sum_unitRoots_sq
  rw [card_unitRoots] at h
  have h6 : 6 * k = 3 * Module.finrank ℝ (rootSpace k) := by exact_mod_cast h
  omega

/-- **The roots span the root space.** A vector orthogonal to every root has second moment zero, and the second
moment is `3 ‖a‖²`. -/
theorem span_unitRoots (k : ℕ) : Submodule.span ℝ (unitRoots k : Set (rootSpace k)) = ⊤ := by
  refine Submodule.orthogonal_eq_bot_iff.mp ?_
  rw [Submodule.eq_bot_iff]
  intro a ha
  have h0 : ∑ x ∈ unitRoots k, ⟪a, x⟫ ^ 2 = 0 :=
    Finset.sum_eq_zero fun x hx => by
      have hx0 : ⟪a, x⟫ = 0 :=
        Submodule.inner_left_of_mem_orthogonal (Submodule.subset_span (Finset.mem_coe.mpr hx)) ha
      rw [hx0]
      norm_num
  rw [sum_unitRoots_sq] at h0
  have h1 : ‖a‖ ^ 2 = 0 := by linarith
  exact norm_eq_zero.mp ((pow_eq_zero_iff two_ne_zero).mp h1)

/-! ## Open item O6b -/

/-- **The roots of `A₂ᵏ` form a spherical 3-design**, for every `k ≥ 1`. -/
theorem isSphericalDesign_three_unitRoots {k : ℕ} (hk : 1 ≤ k) : IsSphericalDesign 3 (unitRoots k) := by
  refine isSphericalDesign_three_of_moments (c := 3) (fun x hx => norm_of_mem_unitRoots hx)
    (unitRoots_nonempty hk) (fun a => ?_) sum_unitRoots_sq (fun a => ?_)
  · have h := sum_unitRoots_pow 1 a
    rw [A2Design.moment_one, mul_zero] at h
    simpa using h
  · rw [sum_unitRoots_pow, A2Design.moment_three, mul_zero]

/-- If the unit roots form a `t`-design then, for `j ≤ t`, the exact moment of degree `j` takes the same value on
two vectors of the root space with the same norm. -/
theorem moment_eq_of_isSphericalDesign {k t : ℕ} (h : IsSphericalDesign t (unitRoots k)) {j : ℕ} (hj : j ≤ t)
    {x y : Fin k → Fin 3 → ℝ} (hx : A2Design.InSpan x) (hy : A2Design.InSpan y)
    (hxy : A2Design.dot x x = A2Design.dot y y) : A2Design.moment j x = A2Design.moment j y := by
  have e : ∀ (z : Fin k → Fin 3 → ℝ) (hz : ofCoords z ∈ rootSpace k),
      ‖(⟨ofCoords z, hz⟩ : rootSpace k)‖ = Real.sqrt (A2Design.dot z z) := fun z hz => by
    rw [Submodule.coe_norm]
    show ‖ofCoords z‖ = _
    rw [norm_eq_sqrt_real_inner, inner_eq_dot, coords_ofCoords]
  have hab : ‖(⟨ofCoords x, hx⟩ : rootSpace k)‖ = ‖(⟨ofCoords y, hy⟩ : rootSpace k)‖ := by
    rw [e x hx, e y hy, hxy]
  have hj' := h.sum_pow_eq_of_norm_eq hj hab
  rw [sum_unitRoots_pow, sum_unitRoots_pow] at hj'
  have hs : (Real.sqrt 2)⁻¹ ^ j ≠ 0 := pow_ne_zero j (inv_ne_zero sqrt_two_pos.ne')
  exact mul_left_cancel₀ hs hj'

/-- **For `k ≥ 2` the roots of `A₂ᵏ` do not form a spherical 4-design**: two vectors of the root space with the
same norm have different fourth moments. -/
theorem not_isSphericalDesign_four_unitRoots {k : ℕ} (hk : 2 ≤ k) : ¬ IsSphericalDesign 4 (unitRoots k) := by
  intro h
  obtain ⟨x, y, hx, hy, hxy, hne⟩ := A2Design.moment_four_not_radial_real hk
  exact hne (moment_eq_of_isSphericalDesign h le_rfl hx hy hxy)

/-- **Open item O6b, as one statement.** For `k ≥ 2`, the roots of `A₂ᵏ` form a spherical 3-design and do not
form a spherical 4-design. -/
theorem unitRoots_three_not_four {k : ℕ} (hk : 2 ≤ k) :
    IsSphericalDesign 3 (unitRoots k) ∧ ¬ IsSphericalDesign 4 (unitRoots k) :=
  ⟨isSphericalDesign_three_unitRoots (by omega), not_isSphericalDesign_four_unitRoots hk⟩

/-- For `k ≥ 2`, the roots of `A₂ᵏ` form a spherical `t`-design exactly when `t ≤ 3`. -/
theorem isSphericalDesign_unitRoots_iff {k : ℕ} (hk : 2 ≤ k) (t : ℕ) :
    IsSphericalDesign t (unitRoots k) ↔ t ≤ 3 := by
  constructor
  · intro h
    by_contra h3
    exact not_isSphericalDesign_four_unitRoots hk (h.mono (by omega))
  · intro h
    exact (isSphericalDesign_three_unitRoots (by omega)).mono h

/-! ## Controls: the case `k = 1`, and the two hypotheses on `k` -/

/-- The fourth moment for one copy: `Σ ⟪a, x⟫⁴ = (9/4) ‖a‖⁴`, and `9/4 = 3 · 6 / (2 · 4)`. -/
theorem sum_unitRoots_pow_four_one (a : rootSpace 1) : ∑ x ∈ unitRoots 1, ⟪a, x⟫ ^ 4 = 9 / 4 * ‖a‖ ^ 4 := by
  have h2 : Real.sqrt 2 ^ 4 = 4 := by
    calc Real.sqrt 2 ^ 4 = (Real.sqrt 2 ^ 2) ^ 2 := by ring
      _ = 4 := by
        rw [Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 2)]
        norm_num
  have h4 : (Real.sqrt 2)⁻¹ ^ 4 = 1 / 4 := by
    rw [inv_pow, h2]
    norm_num
  have hn : ‖a‖ ^ 4 = A2Design.dot (coords (a : Ambient 1)) (coords (a : Ambient 1)) ^ 2 := by
    rw [← norm_sq_eq_dot]
    ring
  rw [sum_unitRoots_pow, A2Design.moment_four_rank_one _ a.2, h4, hn]
  ring

/-- **Control: the six roots of one copy of `A₂`, a regular hexagon, form a spherical 5-design.** -/
theorem isSphericalDesign_five_hexagon : IsSphericalDesign 5 (unitRoots 1) := by
  refine isSphericalDesign_five_of_symmetric (fun x hx => norm_of_mem_unitRoots hx)
    (unitRoots_nonempty le_rfl) (fun x hx => neg_mem_unitRoots hx) (fun a => ?_) (fun a => ?_)
  · rw [sum_unitRoots_sq, card_unitRoots, finrank_rootSpace]
    norm_num
  · rw [sum_unitRoots_pow_four_one, card_unitRoots, finrank_rootSpace]
    norm_num

/-- **The roots of `A₂ᵏ` form a spherical 4-design exactly when `k = 1`**: the hypothesis `k ≥ 2` of
`not_isSphericalDesign_four_unitRoots` cannot be dropped. -/
theorem isSphericalDesign_four_unitRoots_iff (k : ℕ) : IsSphericalDesign 4 (unitRoots k) ↔ k = 1 := by
  constructor
  · intro h
    by_contra hk
    rcases Nat.lt_or_ge k 2 with h2 | h2
    · have h0 : 0 < (unitRoots k).card := Finset.card_pos.mpr h.2.1
      rw [card_unitRoots] at h0
      omega
    · exact not_isSphericalDesign_four_unitRoots h2 h
  · rintro rfl
    exact isSphericalDesign_five_hexagon.mono (by norm_num)

/-- The roots of `A₂ᵏ` form a spherical 3-design exactly when `k ≥ 1` (for `k = 0` the set is empty). -/
theorem isSphericalDesign_three_unitRoots_iff (k : ℕ) : IsSphericalDesign 3 (unitRoots k) ↔ 1 ≤ k := by
  constructor
  · intro h
    have h0 : 0 < (unitRoots k).card := Finset.card_pos.mpr h.2.1
    rw [card_unitRoots] at h0
    omega
  · exact isSphericalDesign_three_unitRoots

/-- Two vectors of the plane of one copy with the same norm and different sixth moments: `7 (e₀ - e₁)` and
`8 e₀ - 5 e₁ - 3 e₂`, both of square norm `98`; the sixth moments are `15529668` and `13196868`. -/
theorem moment_six_not_radial :
    ∃ x y : Fin 1 → Fin 3 → ℝ, A2Design.InSpan x ∧ A2Design.InSpan y ∧
      A2Design.dot x x = A2Design.dot y y ∧ A2Design.moment 6 x ≠ A2Design.moment 6 y := by
  have e7 : (![7, -7, 0] : Fin 3 → ℝ) 2 = 0 := by simp
  have e8 : (![8, -5, -3] : Fin 3 → ℝ) 2 = -3 := by simp
  refine ⟨fun _ => ![7, -7, 0], fun _ => ![8, -5, -3], ?_, ?_, ?_, ?_⟩
  · intro j
    norm_num [e7]
  · intro j
    norm_num [e8]
  · norm_num [A2Design.dot, A2Design.dot3, Fin.sum_univ_three, e7, e8]
  · obtain ⟨h0, h1, h2, h3, h4, h5⟩ := A2Design.dot3_root (K := ℝ) ![7, -7, 0]
    obtain ⟨g0, g1, g2, g3, g4, g5⟩ := A2Design.dot3_root (K := ℝ) ![8, -5, -3]
    rw [A2Design.moment_eq, A2Design.moment_eq]
    simp only [Fin.sum_univ_one, Fin.sum_univ_six, h0, h1, h2, h3, h4, h5, g0, g1, g2, g3, g4, g5]
    norm_num [e7, e8]

/-- **Control: the hexagon is not a spherical 6-design.** -/
theorem not_isSphericalDesign_six_hexagon : ¬ IsSphericalDesign 6 (unitRoots 1) := by
  intro h
  obtain ⟨x, y, hx, hy, hxy, hne⟩ := moment_six_not_radial
  exact hne (moment_eq_of_isSphericalDesign h le_rfl hx hy hxy)

/-- For one copy, the six roots form a spherical `t`-design exactly when `t ≤ 5`. -/
theorem isSphericalDesign_hexagon_iff (t : ℕ) : IsSphericalDesign t (unitRoots 1) ↔ t ≤ 5 := by
  constructor
  · intro h
    by_contra h5
    exact not_isSphericalDesign_six_hexagon (h.mono (by omega))
  · intro h
    exact isSphericalDesign_five_hexagon.mono h

/-- **The strength of the roots of `A₂ᵏ`, for every `k` and every `t`**: a spherical `t`-design exactly when
`k = 1` and `t ≤ 5`, or `k ≥ 2` and `t ≤ 3`. -/
theorem isSphericalDesign_unitRoots_classification (k t : ℕ) :
    IsSphericalDesign t (unitRoots k) ↔ (k = 1 ∧ t ≤ 5) ∨ (2 ≤ k ∧ t ≤ 3) := by
  rcases Nat.lt_or_ge k 1 with h0 | h1
  · constructor
    · intro h
      have hc : 0 < (unitRoots k).card := Finset.card_pos.mpr h.2.1
      rw [card_unitRoots] at hc
      omega
    · rintro (⟨h, -⟩ | ⟨h, -⟩) <;> omega
  · rcases Nat.lt_or_ge k 2 with h2 | h2
    · obtain rfl : k = 1 := by omega
      rw [isSphericalDesign_hexagon_iff]
      constructor
      · intro h
        exact Or.inl ⟨rfl, h⟩
      · rintro (⟨-, h⟩ | ⟨h, -⟩)
        · exact h
        · omega
    · rw [isSphericalDesign_unitRoots_iff h2]
      constructor
      · intro h
        exact Or.inr ⟨h2, h⟩
      · rintro (⟨h, -⟩ | ⟨-, h⟩)
        · omega
        · exact h

end

end DualScale.Elenchus.Autoresearch.A2SphericalDesign

section AxiomCheck
open DualScale.Elenchus.Autoresearch.A2SphericalDesign

#print axioms inner_eq_dot
#print axioms card_unitRoots
#print axioms norm_of_mem_unitRoots
#print axioms sum_unitRoots_pow
#print axioms sum_unitRoots_sq
#print axioms finrank_rootSpace
#print axioms span_unitRoots
#print axioms isSphericalDesign_three_unitRoots
#print axioms moment_eq_of_isSphericalDesign
#print axioms not_isSphericalDesign_four_unitRoots
#print axioms unitRoots_three_not_four
#print axioms isSphericalDesign_unitRoots_iff
#print axioms neg_mem_unitRoots
#print axioms sum_unitRoots_pow_four_one
#print axioms isSphericalDesign_five_hexagon
#print axioms isSphericalDesign_four_unitRoots_iff
#print axioms isSphericalDesign_three_unitRoots_iff
#print axioms not_isSphericalDesign_six_hexagon
#print axioms isSphericalDesign_hexagon_iff
#print axioms isSphericalDesign_unitRoots_classification

end AxiomCheck
