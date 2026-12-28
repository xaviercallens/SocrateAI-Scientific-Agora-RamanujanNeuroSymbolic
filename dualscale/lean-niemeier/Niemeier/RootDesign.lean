/-
  Niemeier/RootDesign.lean

  The sum over the roots of the 23 Niemeier lattices with roots.

  `rootSum L x y` is the sum of `(v, x) (v, y)` over the vectors `v` of norm 2 of an integral lattice `L`
  (its roots), for `x`, `y` in the ambient rational space. Proved here, in this order:

  * `card_mul_rootForm`. Linear algebra over `ℚ`, no lattice: `S` is a finite set of vectors with `B v v = 2`,
    closed under its own reflections, that contains a basis whose elements are pairwise at `0` or `-1`, the graph
    of the pairs at `-1` being connected. Then `n ∑ B v x * B v y = 2 |S| B x y`, the sum over `S`, `n` the
    dimension. The proof: the sum is a bilinear form that the reflections preserve; the reflection in a basis
    vector gives its value on two basis vectors at `0` or `-1`; connectedness makes it one multiple of `B`; the
    trace gives the multiple.
  * `diagramConnected_A`, `diagramConnected_D`, `diagramConnected_E`: the Cartan matrices of Mathlib of types
    `A n`, `D n` (`n ≥ 4`), `E n` (`n ≥ 4`) have a connected diagram.
  * `rank_mul_rootSum_rootLattice`: for the root lattice of a valid simply laced Dynkin type of TauCeti,
    `rank * rootSum = 2 * numRoots * form`.
  * `rootSum_sumRootLattice_iff`: for a list of such components, the root sum of the orthogonal sum is a multiple
    of the form if and only if the components have one Coxeter number (one `h` with `rank * h` roots in each).
  * `rootSum_sumRootLattice_iff_row`: with total rank 24, that holds exactly for the 23 rows of TauCeti's table
    `RootfulNiemeierType` (through `RootSystems.components_iff` of this package).
  * `rootSum_lattice`: for the lattice `N` of each row (TauCeti's glued lattice: even, unimodular, rank 24),
    `rootSum N x y = 2 h (x, y)`, `h` the Coxeter number of the row; `twelve_mul_rootSum_lattice`:
    `12 rootSum N x y = r_N(2) (x, y)`.
  * `tau_mul_rootSum_lattice`: `12 τ(m) rootSum N x y = (r_N(2m) - r_Λ(2m)) (x, y)`, where `Λ` is the Leech
    lattice and `τ` the integer `tau` of `../lean`.

  What is NOT here. Venkov's argument goes the other way: for an arbitrary even unimodular lattice of rank 24,
  the theta series with a harmonic coefficient of degree 2 is a cusp form of weight 14, hence zero; that gives the
  identity for the roots without knowing the lattice, and from it the list of the 23 root systems. Nothing of that
  argument is formalised here: no theta series with a harmonic coefficient, no statement on an arbitrary even
  unimodular lattice, nothing on the vectors of norm 4, 6, ... The statements above are on the 23 lattices that
  TauCeti constructs and on lists of components. That each root system belongs to one lattice only, and that the
  list of 24 lattices is complete (Niemeier's theorem), is not formalised either.

  The statements on spherical designs (strength 3, not strength 4) are in `RootDesignSpherical.lean`.

  Written by an AI (Claude Code), 27 December 2026. No human review. Classical mathematics (the identity for a
  root system and the argument above are in Venkov's proof of Niemeier's classification, bib key `Venkov1978`,
  not opened here): no novelty claim.
-/
import Niemeier.Rootful
import Niemeier.RootSystems

namespace DualScale.Niemeier.RootDesign

/-! ## 1. A finite set closed under its reflections -/

section RootForm

open Finset

variable {V : Type*} [AddCommGroup V] [Module ℚ V]

/-- The reflection in a vector `a` with `B a a = 2`: `x ↦ x - B x a • a`. -/
def rootReflection (B : LinearMap.BilinForm ℚ V) (a x : V) : V := x - B x a • a

theorem rootReflection_rootReflection (B : LinearMap.BilinForm ℚ V) {a : V} (ha : B a a = 2) (x : V) :
    rootReflection B a (rootReflection B a x) = x := by
  unfold rootReflection
  simp only [map_sub, map_smul, LinearMap.sub_apply, LinearMap.smul_apply, smul_eq_mul, ha]
  module

theorem form_rootReflection (B : LinearMap.BilinForm ℚ V) (hB : B.IsSymm) (a v x : V) :
    B v (rootReflection B a x) = B (rootReflection B a v) x := by
  unfold rootReflection
  simp only [map_sub, map_smul, LinearMap.sub_apply, LinearMap.smul_apply, smul_eq_mul]
  rw [hB.eq a x]
  ring

/-- The sum over a finite set `S` closed under its own reflections is invariant under them. -/
theorem sum_rootReflection (B : LinearMap.BilinForm ℚ V) (hB : B.IsSymm) (S : Finset V)
    (hS2 : ∀ v ∈ S, B v v = 2) (hrefl : ∀ a ∈ S, ∀ v ∈ S, rootReflection B a v ∈ S)
    {a : V} (ha : a ∈ S) (x y : V) :
    ∑ v ∈ S, B v (rootReflection B a x) * B v (rootReflection B a y) = ∑ v ∈ S, B v x * B v y := by
  simp only [form_rootReflection B hB]
  exact Finset.sum_nbij' (fun v => rootReflection B a v) (fun v => rootReflection B a v)
    (fun v hv => hrefl a ha v hv) (fun v hv => hrefl a ha v hv)
    (fun v _ => rootReflection_rootReflection B (hS2 a ha) v)
    (fun v _ => rootReflection_rootReflection B (hS2 a ha) v)
    (fun v _ => rfl)

/-- The root form of a finite set, as a bilinear form. -/
noncomputable def rootForm (B : LinearMap.BilinForm ℚ V) (S : Finset V) : LinearMap.BilinForm ℚ V :=
  ∑ v ∈ S, LinearMap.BilinForm.linMulLin (B v) (B v)

theorem rootForm_apply (B : LinearMap.BilinForm ℚ V) (S : Finset V) (x y : V) :
    rootForm B S x y = ∑ v ∈ S, B v x * B v y := by
  simp [rootForm, LinearMap.sum_apply]

theorem rootForm_symm (B : LinearMap.BilinForm ℚ V) (S : Finset V) (x y : V) :
    rootForm B S x y = rootForm B S y x := by
  simp only [rootForm_apply]
  exact Finset.sum_congr rfl fun v _ => mul_comm _ _

theorem rootForm_rootReflection (B : LinearMap.BilinForm ℚ V) (hB : B.IsSymm) (S : Finset V)
    (hS2 : ∀ v ∈ S, B v v = 2) (hrefl : ∀ a ∈ S, ∀ v ∈ S, rootReflection B a v ∈ S)
    {a : V} (ha : a ∈ S) (x y : V) :
    rootForm B S (rootReflection B a x) (rootReflection B a y) = rootForm B S x y := by
  simp only [rootForm_apply]
  exact sum_rootReflection B hB S hS2 hrefl ha x y

/-- Two elements of the set that are orthogonal for `B` are orthogonal for the root form. -/
theorem rootForm_of_orth (B : LinearMap.BilinForm ℚ V) (hB : B.IsSymm) (S : Finset V)
    (hS2 : ∀ v ∈ S, B v v = 2) (hrefl : ∀ a ∈ S, ∀ v ∈ S, rootReflection B a v ∈ S)
    {a b : V} (ha : a ∈ S) (hab : B a b = 0) : rootForm B S a b = 0 := by
  have h := rootForm_rootReflection B hB S hS2 hrefl ha a b
  have h1 : rootReflection B a a = -a := by
    unfold rootReflection
    rw [hS2 a ha]
    module
  have h2 : rootReflection B a b = b := by
    unfold rootReflection
    rw [hB.eq b a, hab]
    module
  rw [h1, h2, map_neg, LinearMap.neg_apply] at h
  linarith

/-- Two elements of the set with `B a b = -1`: the root form is minus one half of its value at `a`. -/
theorem rootForm_of_neg_one (B : LinearMap.BilinForm ℚ V) (hB : B.IsSymm) (S : Finset V)
    (hS2 : ∀ v ∈ S, B v v = 2) (hrefl : ∀ a ∈ S, ∀ v ∈ S, rootReflection B a v ∈ S)
    {a b : V} (ha : a ∈ S) (hab : B a b = -1) :
    2 * rootForm B S a b = -rootForm B S a a := by
  have h := rootForm_rootReflection B hB S hS2 hrefl ha b b
  have h2 : rootReflection B a b = b + a := by
    unfold rootReflection
    rw [hB.eq b a, hab]
    module
  rw [h2] at h
  simp only [map_add, LinearMap.add_apply] at h
  have hs := rootForm_symm B S a b
  linarith

/-- **The root form is a multiple of the form.** `S` is a finite set of vectors with `B v v = 2`, closed under
its own reflections; it contains a basis `e` whose elements are pairwise at `0` or `-1`, and the graph of the
pairs at `-1` is connected. Then `card ι * ∑ v ∈ S, B v x * B v y = 2 * card S * B x y`. -/
theorem card_mul_rootForm (B : LinearMap.BilinForm ℚ V) (hB : B.IsSymm) (hnd : B.Nondegenerate)
    (S : Finset V) (hS2 : ∀ v ∈ S, B v v = 2) (hrefl : ∀ a ∈ S, ∀ v ∈ S, rootReflection B a v ∈ S)
    {ι : Type*} [Fintype ι] [DecidableEq ι] (e : Module.Basis ι ℚ V) (heS : ∀ i, e i ∈ S)
    (hC : ∀ i j, i ≠ j → B (e i) (e j) = 0 ∨ B (e i) (e j) = -1)
    (hconn : ∀ f : ι → ℚ, (∀ i j, B (e i) (e j) = -1 → f i = f j) → ∀ i j, f i = f j)
    (x y : V) :
    (Fintype.card ι : ℚ) * ∑ v ∈ S, B v x * B v y = 2 * S.card * B x y := by
  classical
  set Q := rootForm B S with hQ
  -- the diagonal values are equal along the edges, hence all equal
  have hdiag : ∀ i j, Q (e i) (e i) = Q (e j) (e j) := by
    apply hconn (fun i => Q (e i) (e i))
    intro i j hij
    have h1 := rootForm_of_neg_one B hB S hS2 hrefl (heS i) hij
    have hji : B (e j) (e i) = -1 := by rw [hB.eq]; exact hij
    have h2 := rootForm_of_neg_one B hB S hS2 hrefl (heS j) hji
    have hs := rootForm_symm B S (e i) (e j)
    simp only [← hQ] at h1 h2 hs
    linarith
  -- on the basis, `2 Q = b B`
  have hbasis : ∀ k i j, 2 * Q (e i) (e j) = Q (e k) (e k) * B (e i) (e j) := by
    intro k i j
    by_cases hij : i = j
    · subst hij
      rw [hS2 _ (heS i), hdiag k i]
      ring
    · rcases hC i j hij with h0 | h1
      · rw [h0, hQ, rootForm_of_orth B hB S hS2 hrefl (heS i) h0]
        ring
      · have := rootForm_of_neg_one B hB S hS2 hrefl (heS i) h1
        rw [h1, hdiag k i, hQ]
        linarith
  rcases isEmpty_or_nonempty ι with hι | ⟨⟨k⟩⟩
  · -- no basis vector: the space is zero
    have hx : x = 0 := by
      have := e.repr.injective (a₁ := x) (a₂ := 0) (by ext i; exact (hι.false i).elim)
      exact this
    simp [hx]
  have hform : (2 : ℚ) • Q = Q (e k) (e k) • B := by
    apply LinearMap.BilinForm.ext_basis e
    intro i j
    simpa using hbasis k i j
  have hxy : 2 * Q x y = Q (e k) (e k) * B x y := by
    have := congrArg (fun F : LinearMap.BilinForm ℚ V => F x y) hform
    simpa using this
  -- the trace
  let ω := B.dualBasis hnd e
  have hvv : ∀ v : V, B v v = ∑ i, B v (e i) * B v (ω i) := by
    intro v
    calc B v v = B (∑ i, ω.repr v i • ω i) v := by rw [ω.sum_repr]
      _ = ∑ i, B v (e i) * B v (ω i) := by
        simp only [map_sum, map_smul, LinearMap.sum_apply, LinearMap.smul_apply, smul_eq_mul]
        refine Finset.sum_congr rfl fun i _ => ?_
        rw [LinearMap.BilinForm.dualBasis_repr_apply, hB.eq (ω i) v]
  have htrace : (2 : ℚ) * S.card = ∑ i, Q (e i) (ω i) := by
    have h1 : ∑ v ∈ S, B v v = 2 * S.card := by
      rw [Finset.sum_congr rfl hS2]
      simp [mul_comm]
    rw [← h1, Finset.sum_congr rfl fun v _ => hvv v, Finset.sum_comm]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [hQ, rootForm_apply]
  have hone : ∀ i, 2 * Q (e i) (ω i) = Q (e k) (e k) := by
    intro i
    have := congrArg (fun F : LinearMap.BilinForm ℚ V => F (e i) (ω i)) hform
    simp only [LinearMap.smul_apply, smul_eq_mul] at this
    rw [this, LinearMap.BilinForm.apply_dualBasis_right hnd hB e i i]
    simp
  have hsum : 2 * (2 * (S.card : ℚ)) = Fintype.card ι * Q (e k) (e k) := by
    rw [htrace, Finset.mul_sum, Finset.sum_congr rfl fun i _ => hone i]
    simp
  rw [← rootForm_apply, ← hQ]
  linear_combination (Fintype.card ι : ℚ) / 2 * hxy - (B x y) / 2 * hsum

end RootForm

/-! ## 2. The diagrams of types A, D, E are connected -/

section Diagrams

/-- The diagram of an integer matrix is connected, said without graphs: a function of the indices that takes the
same value at `i` and `j` whenever the entry `(i, j)` is `-1` is constant. For a Cartan matrix of type A, D or E
the pairs at `-1` are the edges of the Dynkin diagram. -/
def DiagramConnected {n : ℕ} (C : Matrix (Fin n) (Fin n) ℤ) : Prop :=
  ∀ f : Fin n → ℚ, (∀ i j, C i j = -1 → f i = f j) → ∀ i j, f i = f j

theorem diagramConnected_A (n : ℕ) : DiagramConnected (CartanMatrix.A n) := by
  intro f h
  have key : ∀ (k : ℕ) (hk : k < n) (h0 : 0 < n), f ⟨k, hk⟩ = f ⟨0, h0⟩ := by
    intro k
    induction k with
    | zero => intro _ _; rfl
    | succ k ih =>
      intro hk h0
      rw [← ih (by omega) h0]
      symm
      apply h
      simp [CartanMatrix.A, Fin.ext_iff]
  intro i j
  have h0 : 0 < n := by have := i.2; omega
  rw [show i = ⟨i.val, i.2⟩ from rfl, show j = ⟨j.val, j.2⟩ from rfl, key i.val i.2 h0,
    key j.val j.2 h0]

theorem diagramConnected_D (n : ℕ) (hn : 4 ≤ n) : DiagramConnected (CartanMatrix.D n) := by
  intro f h
  have h0 : 0 < n := by omega
  have key : ∀ (k : ℕ) (hk : k < n), k + 3 ≤ n → f ⟨k, hk⟩ = f ⟨0, h0⟩ := by
    intro k
    induction k with
    | zero => intro _ _; rfl
    | succ k ih =>
      intro hk hk3
      rw [← ih (by omega) (by omega)]
      symm
      apply h
      simp only [CartanMatrix.D, Matrix.of_apply, Fin.mk.injEq]
      split_ifs <;> first | rfl | omega | (exfalso; simp_all; omega)
  have h2 : f ⟨n - 2, by omega⟩ = f ⟨0, h0⟩ := by
    rw [← key (n - 3) (by omega) (by omega)]
    symm
    apply h
    simp only [CartanMatrix.D, Matrix.of_apply, Fin.mk.injEq]
    split_ifs <;> first | rfl | omega
  have h1 : f ⟨n - 1, by omega⟩ = f ⟨0, h0⟩ := by
    rw [← key (n - 3) (by omega) (by omega)]
    symm
    apply h
    simp only [CartanMatrix.D, Matrix.of_apply, Fin.mk.injEq]
    split_ifs <;> first | rfl | omega
  have all : ∀ i : Fin n, f i = f ⟨0, h0⟩ := by
    intro i
    rcases Nat.lt_or_ge (i.val + 2) n with hlt | hge
    · exact key i.val i.2 (by omega)
    · rcases Nat.eq_or_lt_of_le hge with he | hlt2
      · have : i = ⟨n - 2, by omega⟩ := Fin.ext (by simp; omega)
        rw [this]; exact h2
      · have : i = ⟨n - 1, by omega⟩ := Fin.ext (by have := i.2; simp; omega)
        rw [this]; exact h1
  intro i j
  rw [all i, all j]

theorem diagramConnected_E (n : ℕ) (hn : 4 ≤ n) : DiagramConnected (CartanMatrix.E n) := by
  intro f h
  have h2 : 2 < n := by omega
  have key : ∀ (k : ℕ) (hk : k < n), 2 ≤ k → f ⟨k, hk⟩ = f ⟨2, h2⟩ := by
    intro k
    induction k with
    | zero => intro _ hk2; omega
    | succ k ih =>
      intro hk hk2
      rcases Nat.eq_or_lt_of_le hk2 with he | hlt
      · have : k + 1 = 2 := he.symm
        congr
      · rw [← ih (by omega) (by omega)]
        symm
        apply h
        simp only [CartanMatrix.E, Matrix.of_apply, Fin.mk.injEq]
        split_ifs <;> first | rfl | omega | (exfalso; simp_all)
  have e0 : f ⟨0, by omega⟩ = f ⟨2, h2⟩ := by
    apply h
    simp only [CartanMatrix.E, Matrix.of_apply, Fin.mk.injEq]
    split_ifs <;> first | rfl | omega | (exfalso; simp_all)
  have e1 : f ⟨1, by omega⟩ = f ⟨2, h2⟩ := by
    rw [← key 3 (by omega) (by omega)]
    apply h
    simp only [CartanMatrix.E, Matrix.of_apply, Fin.mk.injEq]
    split_ifs <;> first | rfl | omega | (exfalso; simp_all)
  have all : ∀ i : Fin n, f i = f ⟨2, h2⟩ := by
    intro i
    rcases Nat.lt_or_ge i.val 2 with hlt | hge
    · rcases Nat.eq_zero_or_pos i.val with h0 | hpos
      · have : i = ⟨0, by omega⟩ := Fin.ext h0
        rw [this]; exact e0
      · have : i = ⟨1, by omega⟩ := Fin.ext (by simp; omega)
        rw [this]; exact e1
    · exact key i.val i.2 hge
  intro i j
  rw [all i, all j]

end Diagrams

open TauCeti TauCeti.IntegralLattice

/-! ## 3. The roots and the root sum of an integral lattice -/

section Lattice

variable {V : Type*} [AddCommGroup V] [Module ℚ V]

/-- The roots of a lattice, as vectors of the ambient rational space: its vectors `v` with `(v, v) = 2`. -/
def rootSet (L : IntegralLattice V) : Set V := (fun x : L => (x : V)) '' L.vectorsOfNorm 2

theorem mem_rootSet (L : IntegralLattice V) (v : V) :
    v ∈ rootSet L ↔ v ∈ L.carrier ∧ L.form v v = 2 := by
  constructor
  · rintro ⟨x, hx, rfl⟩
    refine ⟨x.2, ?_⟩
    rw [← norm_apply]
    exact mem_vectorsOfNorm.mp hx
  · rintro ⟨hv, h2⟩
    refine ⟨⟨v, hv⟩, ?_, rfl⟩
    rw [mem_vectorsOfNorm, norm_apply]
    exact h2

theorem rootSet_finite (L : IntegralLattice V) (hL : L.IsPosDef) : (rootSet L).Finite :=
  (hL.finite_vectorsOfNorm 2).image _

theorem ncard_rootSet (L : IntegralLattice V) : (rootSet L).ncard = L.representationNumber 2 := by
  rw [rootSet, Set.ncard_image_of_injective _ Subtype.val_injective, representationNumber_def]

/-- The root sum of a lattice: `∑ (v, x) (v, y)` over its roots `v`, for `x`, `y` in the ambient rational space.
It is a `finsum`: for a lattice with infinitely many roots the value would be `0` by convention. Every statement
below is on a positive definite lattice, where the roots are finitely many (`rootSet_finite`) and the `finsum` is
the finite sum (`rootSum_eq_sum`). -/
noncomputable def rootSum (L : IntegralLattice V) (x y : V) : ℚ :=
  ∑ᶠ v ∈ rootSet L, L.form v x * L.form v y

theorem rootSum_eq_sum (L : IntegralLattice V) (hL : L.IsPosDef) (x y : V) :
    rootSum L x y = ∑ v ∈ (rootSet_finite L hL).toFinset, L.form v x * L.form v y :=
  finsum_mem_eq_finite_toFinset_sum _ (rootSet_finite L hL)

theorem rootReflection_mem_rootSet (L : IntegralLattice V) {a v : V} (ha : a ∈ rootSet L)
    (hv : v ∈ rootSet L) : rootReflection L.form a v ∈ rootSet L := by
  rw [mem_rootSet] at ha hv ⊢
  obtain ⟨n, hn⟩ : ∃ n : ℤ, (n : ℚ) = L.form v a := by
    have := L.form_mem_one ⟨v, hv.1⟩ ⟨a, ha.1⟩
    simpa [Submodule.mem_one] using this
  refine ⟨?_, ?_⟩
  · unfold rootReflection
    rw [← hn, Int.cast_smul_eq_zsmul]
    exact L.carrier.sub_mem hv.1 (L.carrier.smul_mem n ha.1)
  · unfold rootReflection
    simp only [map_sub, map_smul, LinearMap.sub_apply, LinearMap.smul_apply, smul_eq_mul, ha.2,
      hv.2, L.isSymm.eq a v]
    ring

/-- The root sum of a positive definite lattice that has a basis of roots, pairwise at `0` or `-1`, with a
connected graph. -/
theorem card_mul_rootSum (L : IntegralLattice V) (hL : L.IsPosDef)
    {ι : Type*} [Fintype ι] [DecidableEq ι] (e : Module.Basis ι ℚ V) (he : ∀ i, e i ∈ rootSet L)
    (hC : ∀ i j, i ≠ j → L.form (e i) (e j) = 0 ∨ L.form (e i) (e j) = -1)
    (hconn : ∀ f : ι → ℚ, (∀ i j, L.form (e i) (e j) = -1 → f i = f j) → ∀ i j, f i = f j)
    (x y : V) :
    (Fintype.card ι : ℚ) * rootSum L x y = 2 * L.representationNumber 2 * L.form x y := by
  rw [rootSum_eq_sum L hL]
  have h := card_mul_rootForm L.form L.isSymm
    (L.isPosDef_iff_isPosSemidef_and_nondegenerate.mp hL).2 (rootSet_finite L hL).toFinset
    (fun v hv => ((mem_rootSet L v).mp ((Set.Finite.mem_toFinset _).mp hv)).2)
    (fun a ha v hv => (Set.Finite.mem_toFinset _).mpr
      (rootReflection_mem_rootSet L ((Set.Finite.mem_toFinset _).mp ha) ((Set.Finite.mem_toFinset _).mp hv)))
    e (fun i => (Set.Finite.mem_toFinset _).mpr (he i)) hC hconn x y
  rw [h, ← ncard_rootSet, Set.ncard_eq_toFinset_card _ (rootSet_finite L hL)]

end Lattice

/-! ## 4. The root lattice of a valid simply laced type -/

/-- The Dynkin diagram of a valid simply laced type is connected. -/
theorem diagramConnected_cartanMatrix (t : DynkinType) (hv : t.Valid) (hs : t.IsSimplyLaced) :
    DiagramConnected t.cartanMatrix := by
  cases t with
  | A n => exact diagramConnected_A n
  | D n => exact diagramConnected_D n hv
  | E6 => exact diagramConnected_E 6 (by norm_num)
  | E7 => exact diagramConnected_E 7 (by norm_num)
  | E8 => exact diagramConnected_E 8 (by norm_num)
  | B n => exact absurd hs (by exact id)
  | C n => exact absurd hs (by exact id)
  | F4 => exact absurd hs (by decide)
  | G2 => exact absurd hs (by decide)

/-- **The root sum of the root lattice of a valid simply laced type.** -/
theorem rank_mul_rootSum_rootLattice (t : DynkinType) (hv : t.Valid) (hs : t.IsSimplyLaced)
    (x y : Fin t.rank → ℚ) :
    (t.rank : ℚ) * rootSum (t.rootLattice hs) x y =
      2 * t.numRoots * (t.rootLattice hs).form x y := by
  have hsl := (DynkinType.isSimplyLaced_cartanMatrix_iff t).mpr (.inl hs)
  have h := card_mul_rootSum (t.rootLattice hs) (t.isPosDef_rootLattice hs)
    (Pi.basisFun ℚ (Fin t.rank))
    (fun i => by
      rw [Pi.basisFun_apply, mem_rootSet]
      refine ⟨(t.mem_rootLattice_carrier_iff hs _).mpr fun j => ?_, ?_⟩
      · by_cases hji : j = i
        · exact ⟨1, by simp [hji]⟩
        · exact ⟨0, by simp [hji]⟩
      · rw [← norm_apply]
        exact t.rootLattice_norm_single hs i)
    (fun i j hij => by
      rw [Pi.basisFun_apply, Pi.basisFun_apply, t.rootLattice_form_single_single hs]
      rcases hsl hij with h0 | h1
      · left; rw [h0]; simp
      · right; rw [h1]; simp)
    (fun f hf => diagramConnected_cartanMatrix t hv hs f fun i j hij => hf i j (by
      rw [Pi.basisFun_apply, Pi.basisFun_apply, t.rootLattice_form_single_single hs, hij]
      simp))
    x y
  rw [Fintype.card_fin, t.representationNumber_rootLattice_two hs hv] at h
  exact h

/-! ## 5. Orthogonal sums and lists of components -/

section Pi

variable {ι : Type*} [Fintype ι] [DecidableEq ι] {V : ι → Type*} [∀ i, AddCommGroup (V i)]
  [∀ i, Module ℚ (V i)] (L : ∀ i, IntegralLattice (V i))

/-- The roots of an orthogonal sum of even positive definite lattices are the roots of the summands. -/
theorem rootSet_pi (hp : ∀ i, (L i).IsPosDef) (he : ∀ i, (L i).IsEven) :
    rootSet (pi L) = ⋃ i, (fun v : V i => (Pi.single i v : ∀ j, V j)) '' rootSet (L i) := by
  ext x
  simp only [Set.mem_iUnion, Set.mem_image]
  constructor
  · rintro ⟨y, hy, rfl⟩
    obtain ⟨i, z, hz, hyz⟩ := exists_eq_single_of_mem_vectorsOfNorm_two_pi (L := L) hp he hy
    exact ⟨i, z, ⟨z, hz, rfl⟩, hyz.symm⟩
  · rintro ⟨i, v, hv, rfl⟩
    rw [mem_rootSet] at hv ⊢
    refine ⟨single_mem_pi_carrier L i hv.1, ?_⟩
    rw [← norm_apply, norm_pi_single, norm_apply]
    exact hv.2

/-- The root sum of an orthogonal sum is the sum of the root sums. -/
theorem rootSum_pi (hp : ∀ i, (L i).IsPosDef) (he : ∀ i, (L i).IsEven) (x y : ∀ i, V i) :
    rootSum (pi L) x y = ∑ i, rootSum (L i) (x i) (y i) := by
  unfold rootSum
  rw [rootSet_pi L hp he, finsum_mem_iUnion ?disj ?fin, finsum_eq_sum_of_fintype]
  · refine Finset.sum_congr rfl fun i _ => ?_
    rw [finsum_mem_image (fun a _ b _ hab => Pi.single_injective i hab)]
    refine finsum_mem_congr rfl fun v _ => ?_
    rw [pi_form, piForm_single_left, piForm_single_left]
  case disj =>
    intro i j hij
    rw [Function.onFun, Set.disjoint_left]
    rintro _ ⟨a, ha, rfl⟩ ⟨b, hb, hab⟩
    have h : (0 : V i) = a := by
      have h := congrFun hab i
      simpa [Pi.single_eq_of_ne hij] using h
    rw [mem_rootSet, ← h] at ha
    simp at ha
  case fin => exact fun i => (rootSet_finite (L i) (hp i)).image _

end Pi

theorem rootSum_zero (V : Type*) [AddCommGroup V] [Module ℚ V] (L : IntegralLattice V) :
    rootSum L 0 0 = 0 := by
  simp [rootSum]

section Components

open DynkinType

/-- The orthogonal sum of the root lattices of a list of components. -/
noncomputable abbrev sumRootLattice (cs : List Component) :
    IntegralLattice (∀ i : Fin cs.length, Fin cs[i].rank → ℚ) :=
  pi fun i => cs[i].rootLattice

theorem isPosDef_component (k : Component) : k.rootLattice.IsPosDef :=
  k.1.isPosDef_rootLattice k.2.2

/-- The root sum of the root lattice of a component. -/
theorem rootSum_component (k : Component) (x y : Fin k.rank → ℚ) :
    (k.rank : ℚ) * rootSum k.rootLattice x y = 2 * k.1.numRoots * k.rootLattice.form x y :=
  rank_mul_rootSum_rootLattice k.1 k.2.1 k.2.2 x y

theorem rootSum_sumRootLattice (cs : List Component) (x y : ∀ i : Fin cs.length, Fin cs[i].rank → ℚ) :
    rootSum (sumRootLattice cs) x y = ∑ i, rootSum cs[i].rootLattice (x i) (y i) :=
  rootSum_pi _ (fun i => isPosDef_component cs[i]) (fun i => cs[i].isEven_rootLattice) x y

/-- **Components with one Coxeter number.** If every component has `rank * h` roots, the root sum of the
orthogonal sum is `2 h` times the form. -/
theorem rootSum_sumRootLattice_of_coxeter (cs : List Component) (h : ℕ)
    (hcox : ∀ k ∈ cs, k.1.numRoots = k.rank * h) (x y : ∀ i : Fin cs.length, Fin cs[i].rank → ℚ) :
    rootSum (sumRootLattice cs) x y = 2 * h * (sumRootLattice cs).form x y := by
  rw [rootSum_sumRootLattice, pi_form, piForm_apply, Finset.mul_sum]
  refine Finset.sum_congr rfl fun i _ => ?_
  have hk := rootSum_component cs[i] (x i) (y i)
  have hn := hcox cs[i] (List.getElem_mem _)
  have hpos : (0 : ℚ) < cs[i].rank := by exact_mod_cast DynkinType.rank_pos cs[i].2.1
  rw [hn] at hk
  push_cast at hk
  apply mul_left_cancel₀ hpos.ne'
  linear_combination hk

/-- **The converse.** If the root sum of the orthogonal sum is `c` times the form, every component has
`rank * c / 2` roots. -/
theorem two_mul_numRoots_of_rootSum (cs : List Component) (c : ℚ)
    (hc : ∀ x y, rootSum (sumRootLattice cs) x y = c * (sumRootLattice cs).form x y)
    (i : Fin cs.length) : (2 * cs[i].1.numRoots : ℚ) = cs[i].rank * c := by
  classical
  have hpos : 0 < cs[i].rank := DynkinType.rank_pos cs[i].2.1
  let e : Fin cs[i].rank → ℚ := Pi.single ⟨0, hpos⟩ 1
  have he : cs[i].rootLattice.form e e = 2 := by
    rw [← norm_apply]
    exact cs[i].1.rootLattice_norm_single cs[i].2.2 ⟨0, hpos⟩
  have h1 := hc (Pi.single i e) (Pi.single i e)
  rw [rootSum_sumRootLattice, pi_form, piForm_single_left, Pi.single_eq_same,
    Finset.sum_eq_single i (fun j _ hji => by
      rw [Pi.single_eq_of_ne hji]; exact rootSum_zero _ _) (by simp), Pi.single_eq_same, he] at h1
  have hk := rootSum_component cs[i] e e
  rw [h1, he] at hk
  linear_combination -hk / 2

/-- The number of roots of a component is a multiple of its rank. -/
theorem exists_numRoots_eq (k : Component) : ∃ h : ℕ, k.1.numRoots = k.rank * h := by
  obtain ⟨t, hv, hs⟩ := k
  cases t with
  | A n => exact ⟨n + 1, rfl⟩
  | D n => exact ⟨2 * (n - 1), by simp [Component.rank]; ring⟩
  | E6 => exact ⟨12, rfl⟩
  | E7 => exact ⟨18, rfl⟩
  | E8 => exact ⟨30, rfl⟩
  | B n => exact absurd hs (by exact id)
  | C n => exact absurd hs (by exact id)
  | F4 => exact absurd hs (by decide)
  | G2 => exact absurd hs (by decide)

/-- **The root sum is a multiple of the form exactly when the components have one Coxeter number.** -/
theorem rootSum_sumRootLattice_iff (cs : List Component) :
    (∃ c : ℚ, ∀ x y, rootSum (sumRootLattice cs) x y = c * (sumRootLattice cs).form x y) ↔
      ∃ h : ℕ, ∀ k ∈ cs, k.1.numRoots = k.rank * h := by
  constructor
  · rintro ⟨c, hc⟩
    rcases Nat.eq_zero_or_pos cs.length with h0 | hpos
    · exact ⟨0, fun k hk => by rw [List.length_eq_zero_iff.mp h0] at hk; simp at hk⟩
    obtain ⟨h, hh⟩ := exists_numRoots_eq cs[(⟨0, hpos⟩ : Fin cs.length)]
    have h0 := two_mul_numRoots_of_rootSum cs c hc ⟨0, hpos⟩
    have hr : (0 : ℚ) < cs[(⟨0, hpos⟩ : Fin cs.length)].rank := by
      exact_mod_cast DynkinType.rank_pos cs[(⟨0, hpos⟩ : Fin cs.length)].2.1
    have hcval : c = 2 * h := by
      rw [hh] at h0
      push_cast at h0
      apply mul_left_cancel₀ hr.ne'
      linear_combination -h0
    refine ⟨h, fun k hk => ?_⟩
    obtain ⟨i, hi, rfl⟩ := List.getElem_of_mem hk
    have hi' := two_mul_numRoots_of_rootSum cs c hc ⟨i, hi⟩
    rw [hcval] at hi'
    have : (cs[i].1.numRoots : ℚ) = (cs[i].rank * h : ℕ) := by
      push_cast
      linear_combination hi' / 2
    exact_mod_cast this
  · rintro ⟨h, hh⟩
    exact ⟨2 * h, fun x y => rootSum_sumRootLattice_of_coxeter cs h hh x y⟩

/-- **The 23 root systems.** Among the lists of components of total rank 24, those whose root sum is a multiple
of the form are exactly the rows of the table of the 23 Niemeier lattices with roots. -/
theorem rootSum_sumRootLattice_iff_row (cs : List Component) :
    ((cs.map Component.rank).sum = 24 ∧
        ∃ c : ℚ, ∀ x y, rootSum (sumRootLattice cs) x y = c * (sumRootLattice cs).form x y) ↔
      ∃ r : RootfulNiemeierType, (r.components : Multiset Component) = cs := by
  rw [rootSum_sumRootLattice_iff]
  simpa using DualScale.Niemeier.RootSystems.components_iff (cs : Multiset Component)

end Components

/-! ## 6. The 23 Niemeier lattices with roots -/

open DualScale.Elenchus.Autoresearch.TauCongruences DualScale.Elenchus.Autoresearch.Tau691

/-- The root sum of the root lattice of a row. -/
theorem rootSum_rootLattice (r : RootfulNiemeierType)
    (x y : ∀ i, Fin (r.componentType i).rank → ℚ) :
    rootSum r.rootLattice x y = 2 * r.coxeterNumber * r.rootLattice.form x y :=
  rootSum_sumRootLattice_of_coxeter r.components r.coxeterNumber
    r.numRoots_eq_rank_mul_coxeterNumber x y

/-- Gluing adds no roots. -/
theorem rootSet_lattice (r : RootfulNiemeierType) : rootSet r.lattice = rootSet r.rootLattice :=
  r.image_vectorsOfNorm_two_lattice

/-- **The roots of each of the 23 Niemeier lattices with roots**: `∑ (v, x) (v, y) = 2 h (x, y)`. -/
theorem rootSum_lattice (r : RootfulNiemeierType) (x y : ∀ i, Fin (r.componentType i).rank → ℚ) :
    rootSum r.lattice x y = 2 * r.coxeterNumber * r.lattice.form x y := by
  have h : rootSum r.lattice x y = rootSum r.rootLattice x y := by
    unfold rootSum
    rw [rootSet_lattice, r.lattice_form]
  rw [h, rootSum_rootLattice, r.lattice_form]

/-- The same with the number of roots: `12 ∑ (v, x) (v, y) = r(2) (x, y)`. -/
theorem twelve_mul_rootSum_lattice (r : RootfulNiemeierType)
    (x y : ∀ i, Fin (r.componentType i).rank → ℚ) :
    12 * rootSum r.lattice x y = r.lattice.representationNumber 2 * r.lattice.form x y := by
  rw [rootSum_lattice, r.representationNumber_lattice_two, rootCount_eq]
  push_cast
  ring

/-- **The tau function and the roots, in one identity.** `r_N(2m) = r_Λ(2m) + 24 h τ(m)` (`Rootful.lean`),
multiplied by the root sum: `12 τ(m) ∑ (v, x) (v, y) = (r_N(2m) - r_Λ(2m)) (x, y)`, where `Λ` is the Leech
lattice and `τ` the integer `tau` of `../lean`. -/
theorem tau_mul_rootSum_lattice (r : RootfulNiemeierType) (m : ℕ)
    (x y : ∀ i, Fin (r.componentType i).rank → ℚ) :
    12 * (tau m : ℚ) * rootSum r.lattice x y =
      ((r.lattice.representationNumber (2 * m) : ℚ) - leechLattice.representationNumber (2 * m)) *
        r.lattice.form x y := by
  have h := niemeier_representationNumber r m
  rw [rootCount_eq] at h
  have hq : (r.lattice.representationNumber (2 * m) : ℚ) =
      leechLattice.representationNumber (2 * m) + 24 * r.coxeterNumber * tau m := by
    exact_mod_cast h
  rw [rootSum_lattice, hq]
  ring

end DualScale.Niemeier.RootDesign
