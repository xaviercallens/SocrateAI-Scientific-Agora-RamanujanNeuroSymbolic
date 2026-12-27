/-
The 23 root systems of the Niemeier lattices, by enumeration: an ADE root system of rank 24 all
of whose components have the same Coxeter number is one of the 23 rows of the table.
-/
import Niemeier.Complete

/-!
# The combinatorial half of the classification: 23 root systems, no more

The classification of the positive definite even unimodular lattices of rank 24 (Niemeier 1973;
Venkov 1978) has three steps.

1. *Venkov's lemma.* If such a lattice has a root, its roots span a sublattice of rank 24 and
   all the irreducible components of its root system have the same Coxeter number `h`.
2. *Enumeration.* An ADE root system of rank 24 whose components all have the same Coxeter
   number is one of 23 explicit ones.
3. *Uniqueness.* For each of the 23 root systems there is one lattice up to isometry, and there
   is one lattice without roots (Conway 1969).

This file proves step 2, and nothing else. The Coxeter number of a component is not defined
here: the condition "the same Coxeter number `h`" is written `numRoots = rank * h` for every
component, with TauCeti's `numRoots` and `rank`. For an irreducible root system the number of
roots is the rank times the Coxeter number, so the two conditions agree. TauCeti's `numRoots`
is a table of formulas on type labels (`n (n + 1)` for `A n`, `2 n (n - 1)` for `D n`, 72, 126,
240), not a count of the roots of a root system: the statements below are about multisets of
labels, and they are about root systems only through these classical formulas.

## What is proved

* `shape`: a valid simply laced Dynkin type with `numRoots = rank * h` is `A (h - 1)`, or
  `D (h/2 + 1)` with `h` even and `h ≥ 6`, or `E6` (`h = 12`), `E7` (`h = 18`), `E8` (`h = 30`).
* `arith`: the solutions of `a (h - 1) + d (h/2 + 1) + 6 e₆ + 7 e₇ + 8 e₈ = 24` under the
  conditions of `shape` are the 23 tuples of `tbl`.
* `components_classification`: **a multiset of ADE components of total rank 24 with
  `numRoots = rank * h` for every component is the multiset of components of a row of
  TauCeti's table, and `h` is the Coxeter number displayed in that row.**
* `components_iff`: the converse included. `existsUnique_row`: the row is unique.
* `ncard_root_systems`: there are exactly 23 such multisets.
* `not_row_a23_a1`: a control. `A₂₃ A₁` has rank 24 and is not a row: the hypothesis on the
  Coxeter number cannot be dropped.

## What is NOT proved

* Step 1 (Venkov's lemma). It needs theta series with a harmonic polynomial of degree 2 and the
  fact that there is no nonzero cusp form of weight 14 for the full modular group. Theta series
  with harmonic coefficients are not available in Mathlib or in TauCeti.
* Step 3 (uniqueness for a given root system, and uniqueness of the Leech lattice). It needs,
  for each of the 23 root systems, the classification of the self-dual glue codes, which
  includes the uniqueness of the two Golay codes, and Conway's characterisation of the Leech
  lattice.
* Hence the completeness of the list of 24 lattices is still conditional on `AtMost 24`
  (`Niemeier/Complete.lean`). This file removes none of that hypothesis; it proves the part of
  the argument that is pure combinatorics, so that what remains is exactly steps 1 and 3.
* Nothing here is about a lattice. The statements are about multisets of Dynkin types.

No custom axiom, no unfinished proof.
-/

namespace DualScale.Niemeier.RootSystems

open TauCeti TauCeti.DynkinType

/-! ## One component -/

/-- A valid simply laced type whose number of roots is `rank * h`. -/
lemma shape {t : DynkinType} (hv : t.Valid) (hs : t.IsSimplyLaced) {h : ℕ}
    (hn : t.numRoots = t.rank * h) :
    (t = A (h - 1) ∧ 2 ≤ h) ∨ (t = D (h / 2 + 1) ∧ h % 2 = 0 ∧ 6 ≤ h) ∨
      (t = E6 ∧ h = 12) ∨ (t = E7 ∧ h = 18) ∨ (t = E8 ∧ h = 30) := by
  cases t with
  | A n =>
    have hn1 : 1 ≤ n := valid_A.mp hv
    rw [numRoots_A, rank_A] at hn
    have hh : n + 1 = h := Nat.eq_of_mul_eq_mul_left (by omega) hn
    subst hh
    exact Or.inl ⟨by simp, by omega⟩
  | D n =>
    have hn4 : 4 ≤ n := valid_D.mp hv
    rw [numRoots_D, rank_D] at hn
    have hh : 2 * (n - 1) = h := by
      apply Nat.eq_of_mul_eq_mul_left (show 0 < n by omega)
      rw [← hn]
      ring
    subst hh
    refine Or.inr (Or.inl ⟨?_, by omega, by omega⟩)
    congr 1
    omega
  | E6 =>
    rw [numRoots_E6, rank_E6] at hn
    exact Or.inr (Or.inr (Or.inl ⟨rfl, by omega⟩))
  | E7 =>
    rw [numRoots_E7, rank_E7] at hn
    exact Or.inr (Or.inr (Or.inr (Or.inl ⟨rfl, by omega⟩)))
  | E8 =>
    rw [numRoots_E8, rank_E8] at hn
    exact Or.inr (Or.inr (Or.inr (Or.inr ⟨rfl, by omega⟩)))
  | B n => exact absurd hs (not_isSimplyLaced_B n)
  | C n => exact absurd hs (not_isSimplyLaced_C n)
  | F4 => exact absurd hs not_isSimplyLaced_F4
  | G2 => exact absurd hs not_isSimplyLaced_G2

/-! ## The table, as numbers -/

/-- The 23 solutions `(h, a, d, e₆, e₇, e₈)`: `a` copies of `A (h - 1)`, `d` copies of
`D (h/2 + 1)`, `e₆`, `e₇`, `e₈` copies of `E6`, `E7`, `E8`. -/
def tbl : List (ℕ × ℕ × ℕ × ℕ × ℕ × ℕ) :=
  [(46, 0, 1, 0, 0, 0), (30, 0, 1, 0, 0, 1), (30, 0, 0, 0, 0, 3), (25, 1, 0, 0, 0, 0),
    (22, 0, 2, 0, 0, 0), (18, 1, 0, 0, 1, 0), (18, 0, 1, 0, 2, 0), (16, 1, 1, 0, 0, 0),
    (14, 0, 3, 0, 0, 0), (13, 2, 0, 0, 0, 0), (12, 1, 1, 1, 0, 0), (12, 0, 0, 4, 0, 0),
    (10, 2, 1, 0, 0, 0), (10, 0, 4, 0, 0, 0), (9, 3, 0, 0, 0, 0), (8, 2, 2, 0, 0, 0),
    (7, 4, 0, 0, 0, 0), (6, 4, 1, 0, 0, 0), (6, 0, 6, 0, 0, 0), (5, 6, 0, 0, 0, 0),
    (4, 8, 0, 0, 0, 0), (3, 12, 0, 0, 0, 0), (2, 24, 0, 0, 0, 0)]

/-- The numbers `(a, d, e₆, e₇, e₈)` of a row. -/
def sig : RootfulNiemeierType → ℕ × ℕ × ℕ × ℕ × ℕ
  | .d24 => (0, 1, 0, 0, 0)
  | .d16e8 => (0, 1, 0, 0, 1)
  | .e8Cubed => (0, 0, 0, 0, 3)
  | .a24 => (1, 0, 0, 0, 0)
  | .d12Squared => (0, 2, 0, 0, 0)
  | .a17e7 => (1, 0, 0, 1, 0)
  | .d10e7Squared => (0, 1, 0, 2, 0)
  | .a15d9 => (1, 1, 0, 0, 0)
  | .d8Cubed => (0, 3, 0, 0, 0)
  | .a12Squared => (2, 0, 0, 0, 0)
  | .a11d7e6 => (1, 1, 1, 0, 0)
  | .e6Fourth => (0, 0, 4, 0, 0)
  | .a9SquaredD6 => (2, 1, 0, 0, 0)
  | .d6Fourth => (0, 4, 0, 0, 0)
  | .a8Cubed => (3, 0, 0, 0, 0)
  | .a7SquaredD5Squared => (2, 2, 0, 0, 0)
  | .a6Fourth => (4, 0, 0, 0, 0)
  | .a5FourthD4 => (4, 1, 0, 0, 0)
  | .d4Sixth => (0, 6, 0, 0, 0)
  | .a4Sixth => (6, 0, 0, 0, 0)
  | .a3Eighth => (8, 0, 0, 0, 0)
  | .a2Twelfth => (12, 0, 0, 0, 0)
  | .a1TwentyFourth => (24, 0, 0, 0, 0)

/-- The list of types with given numbers. -/
def canonL (h : ℕ) (x : ℕ × ℕ × ℕ × ℕ × ℕ) : List DynkinType :=
  List.replicate x.1 (A (h - 1)) ++ (List.replicate x.2.1 (D (h / 2 + 1)) ++
    (List.replicate x.2.2.1 E6 ++ (List.replicate x.2.2.2.1 E7 ++ List.replicate x.2.2.2.2 E8)))

/-- Each row of TauCeti's table is the list of its numbers, in this order. -/
theorem row_components (r : RootfulNiemeierType) :
    r.components.unattach = canonL r.coxeterNumber (sig r) := by
  cases r <;> rfl

/-- Each entry of `tbl` is a row. -/
theorem tbl_row : ∀ x ∈ tbl, ∃ r : RootfulNiemeierType, r.coxeterNumber = x.1 ∧ sig r = x.2 := by
  decide

set_option maxHeartbeats 3200000 in
/-- **The arithmetic of the enumeration.** -/
theorem arith {h a d e6 e7 e8 : ℕ}
    (hsum : a * (h - 1) + d * (h / 2 + 1) + e6 * 6 + e7 * 7 + e8 * 8 = 24)
    (ha : 0 < a → 2 ≤ h) (hd : 0 < d → h % 2 = 0 ∧ 6 ≤ h)
    (h6 : 0 < e6 → h = 12) (h7 : 0 < e7 → h = 18) (h8 : 0 < e8 → h = 30) :
    (h, a, d, e6, e7, e8) ∈ tbl := by
  have hlo : 2 ≤ h := by
    by_contra hlt
    have a0 : a = 0 := by
      by_contra h0
      exact hlt (ha (Nat.pos_of_ne_zero h0))
    have d0 : d = 0 := by
      by_contra h0
      have := hd (Nat.pos_of_ne_zero h0)
      omega
    have e60 : e6 = 0 := by
      by_contra h0
      have := h6 (Nat.pos_of_ne_zero h0)
      omega
    have e70 : e7 = 0 := by
      by_contra h0
      have := h7 (Nat.pos_of_ne_zero h0)
      omega
    have e80 : e8 = 0 := by
      by_contra h0
      have := h8 (Nat.pos_of_ne_zero h0)
      omega
    subst a0 d0 e60 e70 e80
    simp at hsum
  have hhi : h ≤ 47 := by
    by_contra hgt
    have a0 : a = 0 := by
      by_contra h0
      have : 1 * 47 ≤ a * (h - 1) := Nat.mul_le_mul (Nat.pos_of_ne_zero h0) (by omega)
      omega
    have d0 : d = 0 := by
      by_contra h0
      have : 1 * 25 ≤ d * (h / 2 + 1) := Nat.mul_le_mul (Nat.pos_of_ne_zero h0) (by omega)
      omega
    have e60 : e6 = 0 := by
      by_contra h0
      have := h6 (Nat.pos_of_ne_zero h0)
      omega
    have e70 : e7 = 0 := by
      by_contra h0
      have := h7 (Nat.pos_of_ne_zero h0)
      omega
    have e80 : e8 = 0 := by
      by_contra h0
      have := h8 (Nat.pos_of_ne_zero h0)
      omega
    subst a0 d0 e60 e70 e80
    simp at hsum
  interval_cases h <;> simp [tbl] at * <;>
    first
      | omega
      | (have ha' : a ≤ 24 := by omega
         interval_cases a <;> omega)

/-! ## Multisets -/

/-- A multiset all of whose elements lie in a finite set is the sum of its multiplicities. -/
lemma eq_sum_of_subset {α : Type*} [DecidableEq α] (s : Multiset α) (F : Finset α)
    (hs : ∀ x ∈ s, x ∈ F) : s = ∑ x ∈ F, s.count x • ({x} : Multiset α) := by
  conv_lhs => rw [← Multiset.toFinset_sum_count_nsmul_eq s]
  apply Finset.sum_subset
  · intro x hx
    exact hs x (Multiset.mem_toFinset.mp hx)
  · intro x _ hx
    have : x ∉ s := fun h => hx (Multiset.mem_toFinset.mpr h)
    rw [Multiset.count_eq_zero_of_notMem this, zero_nsmul]

/-- **Enumeration, for Dynkin types.** -/
theorem types_classification (ts : Multiset DynkinType) (h : ℕ)
    (hvalid : ∀ t ∈ ts, t.Valid ∧ t.IsSimplyLaced)
    (hrank : (ts.map DynkinType.rank).sum = 24)
    (hcox : ∀ t ∈ ts, t.numRoots = t.rank * h) :
    ∃ r : RootfulNiemeierType, r.coxeterNumber = h ∧
      ((r.components.unattach : List DynkinType) : Multiset DynkinType) = ts := by
  have hshape : ∀ t ∈ ts, (t = A (h - 1) ∧ 2 ≤ h) ∨ (t = D (h / 2 + 1) ∧ h % 2 = 0 ∧ 6 ≤ h) ∨
      (t = E6 ∧ h = 12) ∨ (t = E7 ∧ h = 18) ∨ (t = E8 ∧ h = 30) :=
    fun t ht => shape (hvalid t ht).1 (hvalid t ht).2 (hcox t ht)
  have hF : ∀ t ∈ ts, t ∈ ({A (h - 1), D (h / 2 + 1), E6, E7, E8} : Finset DynkinType) := by
    intro t ht
    rcases hshape t ht with ⟨rfl, -⟩ | ⟨rfl, -⟩ | ⟨rfl, -⟩ | ⟨rfl, -⟩ | ⟨rfl, -⟩ <;> simp
  have hdec := eq_sum_of_subset ts _ hF
  rw [Finset.sum_insert (by simp), Finset.sum_insert (by simp), Finset.sum_insert (by simp),
    Finset.sum_insert (by simp), Finset.sum_singleton] at hdec
  have ha : 0 < ts.count (A (h - 1)) → 2 ≤ h := by
    intro hpos
    rcases hshape _ (Multiset.count_pos.mp hpos) with
      ⟨-, h2⟩ | ⟨h1, -⟩ | ⟨h1, -⟩ | ⟨h1, -⟩ | ⟨h1, -⟩
    · exact h2
    all_goals simp at h1
  have hd : 0 < ts.count (D (h / 2 + 1)) → h % 2 = 0 ∧ 6 ≤ h := by
    intro hpos
    rcases hshape _ (Multiset.count_pos.mp hpos) with
      ⟨h1, -⟩ | ⟨-, h2⟩ | ⟨h1, -⟩ | ⟨h1, -⟩ | ⟨h1, -⟩
    · simp at h1
    · exact h2
    all_goals simp at h1
  have h6 : 0 < ts.count E6 → h = 12 := by
    intro hpos
    rcases hshape _ (Multiset.count_pos.mp hpos) with
      ⟨h1, -⟩ | ⟨h1, -⟩ | ⟨-, h2⟩ | ⟨h1, -⟩ | ⟨h1, -⟩
    · simp at h1
    · simp at h1
    · exact h2
    all_goals simp at h1
  have h7 : 0 < ts.count E7 → h = 18 := by
    intro hpos
    rcases hshape _ (Multiset.count_pos.mp hpos) with
      ⟨h1, -⟩ | ⟨h1, -⟩ | ⟨h1, -⟩ | ⟨-, h2⟩ | ⟨h1, -⟩
    · simp at h1
    · simp at h1
    · simp at h1
    · exact h2
    · simp at h1
  have h8 : 0 < ts.count E8 → h = 30 := by
    intro hpos
    rcases hshape _ (Multiset.count_pos.mp hpos) with
      ⟨h1, -⟩ | ⟨h1, -⟩ | ⟨h1, -⟩ | ⟨h1, -⟩ | ⟨-, h2⟩
    · simp at h1
    · simp at h1
    · simp at h1
    · simp at h1
    · exact h2
  generalize ts.count (A (h - 1)) = a at hdec ha
  generalize ts.count (D (h / 2 + 1)) = d at hdec hd
  generalize ts.count E6 = e6 at hdec h6
  generalize ts.count E7 = e7 at hdec h7
  generalize ts.count E8 = e8 at hdec h8
  have hsum : a * (h - 1) + d * (h / 2 + 1) + e6 * 6 + e7 * 7 + e8 * 8 = 24 := by
    rw [hdec] at hrank
    simpa [Multiset.map_add, Multiset.map_nsmul, Multiset.sum_nsmul, add_assoc] using hrank
  obtain ⟨r, hr1, hr2⟩ := tbl_row _ (arith hsum ha hd h6 h7 h8)
  refine ⟨r, hr1, ?_⟩
  have hr1' : r.coxeterNumber = h := hr1
  have hr2' : sig r = (a, d, e6, e7, e8) := hr2
  rw [row_components r, hr1', hr2', hdec]
  simp [canonL, Multiset.nsmul_singleton, ← Multiset.coe_add, Multiset.coe_replicate]

/-- **Enumeration.** A multiset of ADE components of total rank 24 in which every component has
`rank * h` roots is the multiset of components of a row of the table, and `h` is the Coxeter
number displayed in that row. -/
theorem components_classification (cs : Multiset DynkinType.Component) (h : ℕ)
    (hrank : (cs.map DynkinType.Component.rank).sum = 24)
    (hcox : ∀ c ∈ cs, c.1.numRoots = c.rank * h) :
    ∃ r : RootfulNiemeierType, r.coxeterNumber = h ∧
      (r.components : Multiset DynkinType.Component) = cs := by
  obtain ⟨r, hr, hrc⟩ := types_classification (cs.map Subtype.val) h
    (by
      intro t ht
      obtain ⟨c, -, rfl⟩ := Multiset.mem_map.mp ht
      exact c.2)
    (by
      rw [Multiset.map_map]
      exact hrank)
    (by
      intro t ht
      obtain ⟨c, hc, rfl⟩ := Multiset.mem_map.mp ht
      exact hcox c hc)
  refine ⟨r, hr, Multiset.map_injective Subtype.val_injective ?_⟩
  rw [Multiset.map_coe]
  exact hrc

/-- Every row has total rank 24 and a common Coxeter number (TauCeti). -/
theorem row_rank_coxeter (r : RootfulNiemeierType) :
    ((r.components : Multiset DynkinType.Component).map DynkinType.Component.rank).sum = 24 ∧
      ∀ c ∈ (r.components : Multiset DynkinType.Component),
        c.1.numRoots = c.rank * r.coxeterNumber := by
  refine ⟨?_, fun c hc => r.numRoots_eq_rank_mul_coxeterNumber c (Multiset.mem_coe.mp hc)⟩
  rw [Multiset.map_coe, Multiset.sum_coe]
  exact r.sum_rank_components

/-- **The rows of the table are exactly the ADE root systems of rank 24 whose components all have
the same Coxeter number.** -/
theorem components_iff (cs : Multiset DynkinType.Component) :
    ((cs.map DynkinType.Component.rank).sum = 24 ∧
        ∃ h : ℕ, ∀ c ∈ cs, c.1.numRoots = c.rank * h) ↔
      ∃ r : RootfulNiemeierType, (r.components : Multiset DynkinType.Component) = cs := by
  constructor
  · rintro ⟨hrank, h, hcox⟩
    obtain ⟨r, -, hr⟩ := components_classification cs h hrank hcox
    exact ⟨r, hr⟩
  · rintro ⟨r, rfl⟩
    exact ⟨(row_rank_coxeter r).1, r.coxeterNumber, (row_rank_coxeter r).2⟩

/-- The row is unique. -/
theorem existsUnique_row (cs : Multiset DynkinType.Component) (h : ℕ)
    (hrank : (cs.map DynkinType.Component.rank).sum = 24)
    (hcox : ∀ c ∈ cs, c.1.numRoots = c.rank * h) :
    ∃! r : RootfulNiemeierType, (r.components : Multiset DynkinType.Component) = cs := by
  obtain ⟨r, -, hr⟩ := components_classification cs h hrank hcox
  exact ⟨r, hr, fun s hs => RootfulNiemeierType.components_multiset_injective (hs.trans hr.symm)⟩

/-- **There are exactly 23 ADE root systems of rank 24 whose components all have the same Coxeter
number.** -/
theorem ncard_root_systems :
    {cs : Multiset DynkinType.Component | (cs.map DynkinType.Component.rank).sum = 24 ∧
      ∃ h : ℕ, ∀ c ∈ cs, c.1.numRoots = c.rank * h}.ncard = 23 := by
  have hset : {cs : Multiset DynkinType.Component | (cs.map DynkinType.Component.rank).sum = 24 ∧
      ∃ h : ℕ, ∀ c ∈ cs, c.1.numRoots = c.rank * h} =
      (fun r : RootfulNiemeierType => (r.components : Multiset DynkinType.Component)) ''
        Set.univ := by
    ext cs
    simp only [Set.mem_ofPred_eq, Set.image_univ, Set.mem_range]
    exact components_iff cs
  rw [hset, Set.ncard_image_of_injective _ RootfulNiemeierType.components_multiset_injective,
    Set.ncard_univ, Nat.card_eq_fintype_card, RootfulNiemeierType.card]

/-- Control: `A₂₃ A₁` has rank 24 and is not a row. The condition on the Coxeter number cannot be
dropped from `components_classification`. -/
theorem not_row_a23_a1 :
    ((({⟨A 23, by decide⟩, ⟨A 1, by decide⟩} : Multiset DynkinType.Component).map
        DynkinType.Component.rank).sum = 24) ∧
      ¬ ∃ r : RootfulNiemeierType, (r.components : Multiset DynkinType.Component) =
        {⟨A 23, by decide⟩, ⟨A 1, by decide⟩} := by
  refine ⟨by decide, fun hr => ?_⟩
  obtain ⟨-, h, hcox⟩ := (components_iff _).mpr hr
  have h1 := hcox ⟨A 23, by decide⟩ (by simp)
  have h2 := hcox ⟨A 1, by decide⟩ (by simp)
  simp [DynkinType.Component.rank] at h1 h2
  omega

end DualScale.Niemeier.RootSystems

open DualScale.Niemeier.RootSystems in
#print axioms shape
open DualScale.Niemeier.RootSystems in
#print axioms arith
open DualScale.Niemeier.RootSystems in
#print axioms tbl_row
open DualScale.Niemeier.RootSystems in
#print axioms row_components
open DualScale.Niemeier.RootSystems in
#print axioms types_classification
open DualScale.Niemeier.RootSystems in
#print axioms components_classification
open DualScale.Niemeier.RootSystems in
#print axioms components_iff
open DualScale.Niemeier.RootSystems in
#print axioms existsUnique_row
open DualScale.Niemeier.RootSystems in
#print axioms ncard_root_systems
open DualScale.Niemeier.RootSystems in
#print axioms not_row_a23_a1
