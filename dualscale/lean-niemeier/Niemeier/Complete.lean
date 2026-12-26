/-
Completeness of the table of 24 lattices, conditional on the count in Niemeier's theorem.
-/
import Niemeier.Shells
import Niemeier.Frustrated

/-!
# Is the table of 24 complete? A conditional answer

Niemeier's theorem (1973) has two halves: there are at least 24 positive definite even
unimodular lattices of rank 24 up to isometry, and there are at most 24. TauCeti proves the
first half (24 rows, pairwise non-isometric). The second half is not formalised anywhere that
this package can use. Here it enters as an explicit hypothesis, `AtMost 24`, never as an axiom.

## What is proved

* `not_atMost_twentyThree`: there are at least 24 classes (`AtMost 23` is false). This is
  TauCeti's theorem, restated with bundled lattices. `AtMost 23` would be a stronger
  hypothesis than `AtMost 24`, and it is false: 24 is the least `N` for which `AtMost N`
  can hold.
* `complete_of_atMost`: **if** there are at most 24 classes, **then** every positive definite
  even unimodular lattice of rank 24 is isometric to a row of TauCeti's table. The proof is a
  count: a lattice outside the table would be a 25th class.
* Consequences, under the same hypothesis:
  `leech_of_no_roots` (a lattice without roots is isometric to the Leech lattice),
  `roots_le_of_atMost` (at most 1104 roots),
  `represents_of_atMost` (every even norm `2m ≥ 4` is represented; this removes the hypothesis
  "at most 2623 roots" of `int_representationNumber_pos`),
  `thetaZ_of_atMost` (the theta series is that of a row).
* `thetaZ_congr`: isometric lattices have the same theta series (no hypothesis).

## What is NOT proved

* `AtMost 24` itself, that is the upper bound in Niemeier's classification (Niemeier 1973,
  Venkov 1978). Every statement marked "under the count" is conditional on it.
* The statements for an ambient space in a higher universe. `Rank24` bundles `V : Type`.
  Every isometry class has such a model, so `AtMost 24` is still Niemeier's bound, but a
  lattice in a space `V : Type u` has to be transported before `complete_of_atMost` applies.
* The consequence for trust in the definitions is an argument, not a theorem of this file:
  if one accepts Niemeier's count, then whatever the glue codes in TauCeti's 23 definitions
  are, the 24 rows are all the lattices of this kind, because they are 24 pairwise
  non-isometric ones. What still has to be read by a human is then the generic vocabulary
  (`IsPosDef`, `IsEven`, `IsUnimodular`, `Isometry`, `representationNumber`), not the 23
  constructions.

No custom axiom, no unfinished proof.
-/

open PowerSeries

namespace DualScale.Niemeier

open TauCeti TauCeti.IntegralLattice

/-- A positive definite even unimodular lattice of rank 24, bundled with its ambient rational
vector space. -/
structure Rank24 where
  /-- The ambient rational vector space. -/
  V : Type
  [addCommGroup : AddCommGroup V]
  [module : Module ℚ V]
  /-- The lattice. -/
  lattice : IntegralLattice V
  isPosDef : lattice.IsPosDef
  isEven : lattice.IsEven
  isUnimodular : lattice.IsUnimodular
  finrank : Module.finrank ℤ lattice = 24

attribute [instance] Rank24.addCommGroup Rank24.module

/-- Two bundled lattices are isometric. -/
def Rank24.Iso (x y : Rank24) : Prop :=
  Nonempty (IntegralLattice.Isometry x.lattice y.lattice)

/-- The row `n` of TauCeti's table, bundled. -/
noncomputable def row (n : NiemeierType) : Rank24 where
  V := n.Ambient
  lattice := n.lattice
  isPosDef := n.isPosDef_lattice
  isEven := n.isEven_lattice
  isUnimodular := n.isUnimodular_lattice
  finrank := n.finrank_lattice

/-- **The count, as a hypothesis.** `AtMost N`: a finite family of pairwise non-isometric
positive definite even unimodular lattices of rank 24 has at most `N` members. For `N = 24`
this is the upper bound in Niemeier's theorem. -/
def AtMost (N : ℕ) : Prop :=
  ∀ (ι : Type) [Fintype ι] (f : ι → Rank24), (∀ a b, (f a).Iso (f b) → a = b) →
    Fintype.card ι ≤ N

/-- The rows are pairwise non-isometric (TauCeti). -/
theorem row_injective (m n : NiemeierType) (h : (row m).Iso (row n)) : m = n :=
  NiemeierType.nonempty_isometry_lattice_iff.mp h

/-- There are at least 24 classes: the count `23` is false. -/
theorem not_atMost_twentyThree : ¬ AtMost 23 := by
  intro h
  have h24 := h NiemeierType row row_injective
  rw [NiemeierType.card] at h24
  omega

/-- **Completeness, conditional on the count.** If there are at most 24 isometry classes of
positive definite even unimodular lattices of rank 24, every such lattice is isometric to a
row of the table. -/
theorem complete_of_atMost (hN : AtMost 24) (x : Rank24) :
    ∃ n : NiemeierType, (row n).Iso x := by
  by_contra hx'
  have hx : ∀ n : NiemeierType, ¬ (row n).Iso x := not_exists.mp hx'
  have hf : ∀ a b : Option NiemeierType,
      (a.elim x row).Iso (b.elim x row) → a = b := by
    intro a b hab
    cases a with
    | none =>
      cases b with
      | none => rfl
      | some n =>
        obtain ⟨e⟩ := hab
        exact absurd ⟨e.symm⟩ (hx n)
    | some m =>
      cases b with
      | none => exact absurd hab (hx m)
      | some n => exact congrArg some (row_injective m n hab)
  have h25 := hN (Option NiemeierType) (fun o => o.elim x row) hf
  rw [Fintype.card_option, NiemeierType.card] at h25
  omega

/-- Isometric lattices have the same theta series. -/
theorem thetaZ_congr {V W : Type*} [AddCommGroup V] [Module ℚ V] [AddCommGroup W] [Module ℚ W]
    {L : IntegralLattice V} {M : IntegralLattice W} (e : IntegralLattice.Isometry L M) :
    thetaZ L = thetaZ M := by
  ext m
  rw [coeff_thetaZ, coeff_thetaZ, e.representationNumber_eq]

/-- Under the count: the theta series of a positive definite even unimodular lattice of rank
24 is the theta series of a row. -/
theorem thetaZ_of_atMost (hN : AtMost 24) (x : Rank24) :
    ∃ n : NiemeierType, thetaZ x.lattice = thetaZ n.lattice := by
  obtain ⟨n, ⟨e⟩⟩ := complete_of_atMost hN x
  exact ⟨n, (thetaZ_congr e).symm⟩

/-- Under the count: a lattice without roots is isometric to the Leech lattice. -/
theorem leech_of_no_roots (hN : AtMost 24) (x : Rank24)
    (h0 : x.lattice.representationNumber 2 = 0) :
    Nonempty (IntegralLattice.Isometry leechLattice x.lattice) := by
  obtain ⟨n, ⟨e⟩⟩ := complete_of_atMost hN x
  have h2 : n.lattice.representationNumber 2 = x.lattice.representationNumber 2 :=
    e.representationNumber_eq 2
  rw [NiemeierType.representationNumber_lattice_two, h0,
    NiemeierType.rootCount_eq_zero_iff] at h2
  subst h2
  exact ⟨e⟩

/-- No row has more than 1104 roots. -/
theorem rootCount_le : ∀ n : NiemeierType, n.rootCount ≤ 1104 := by
  decide

/-- Under the count: at most 1104 roots (the value for `D₂₄`). -/
theorem roots_le_of_atMost (hN : AtMost 24) (x : Rank24) :
    x.lattice.representationNumber 2 ≤ 1104 := by
  obtain ⟨n, ⟨e⟩⟩ := complete_of_atMost hN x
  have h2 : n.lattice.representationNumber 2 = x.lattice.representationNumber 2 :=
    e.representationNumber_eq 2
  rw [← h2, NiemeierType.representationNumber_lattice_two]
  exact rootCount_le n

/-- Under the count: every positive definite even unimodular lattice of rank 24 has vectors
of every even norm `2m ≥ 4`. -/
theorem represents_of_atMost (hN : AtMost 24) (x : Rank24) {m : ℕ} (hm : 2 ≤ m) :
    0 < x.lattice.representationNumber (2 * m) :=
  int_representationNumber_pos x.isPosDef x.isEven x.isUnimodular x.finrank
    ((roots_le_of_atMost hN x).trans (by norm_num)) hm

/-- The bound `1104` is attained, by the row `D₂₄` (no hypothesis). -/
theorem roots_d24 : RootfulNiemeierType.d24.lattice.representationNumber 2 = 1104 := by
  rw [RootfulNiemeierType.representationNumber_lattice_two]
  rfl

end DualScale.Niemeier

open DualScale.Niemeier in
#print axioms not_atMost_twentyThree
open DualScale.Niemeier in
#print axioms complete_of_atMost
open DualScale.Niemeier in
#print axioms thetaZ_congr
open DualScale.Niemeier in
#print axioms thetaZ_of_atMost
open DualScale.Niemeier in
#print axioms leech_of_no_roots
open DualScale.Niemeier in
#print axioms roots_le_of_atMost
open DualScale.Niemeier in
#print axioms represents_of_atMost
open DualScale.Niemeier in
#print axioms roots_d24
