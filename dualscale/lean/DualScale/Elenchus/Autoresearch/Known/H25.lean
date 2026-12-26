import DualScale.Elenchus.LostNotebook.RogersRamanujan

/-!
# H25: Schur polynomials count partitions with a gap condition and bounded largest part

Statement tested (`docs/elenchus/autoresearch/hypotheses/H25.md`): `L0(q,M)` is the generating
function of partitions into parts differing by `≥ 2` with largest part `≤ M-1`; `L1(q,M)` is the
same with all parts `≥ 2` (largest `≤ M-1`). Status: known (Schur 1917; Andrews, *The Theory of
Partitions*, Ch. 7). Formalisation, not discovery.

A partition into parts differing by at least 2 is represented by the finite set `S ⊆ ℕ` of its
parts (parts are distinct automatically; the gap condition is `a ∈ S → a+1 ∉ S`; "largest part
`≤ N`" and "smallest part `≥ lo`" is `S ⊆ Icc lo N`). The weight of `S` is `b ^ (∑ x ∈ S, x)`.
`Gap lo N` is the finset of all such `S`; `GF b lo N` is the generating function.

## Tier tags

* `GF_rec` **[GENERAL]**: `GF b lo (N+2) = GF b lo (N+1) + b^(N+2) * GF b lo N` for `lo ≤ N+2`,
  in every commutative ring (combinatorial proof: the part `N+2` is present or not).
* `L0_eq_GF` **[GENERAL]**: `L0 b (N+1) = GF b 1 N` for all `N`, all commutative rings `R`, all `b : R`
  (`L0` is Schur's polynomial of `LostNotebook/RogersRamanujan.lean`, defined from Gaussian binomials).
* `L1_eq_GF` **[GENERAL]**: `L1 b (N+1) = GF b 2 N`.
* `coeff_L0_eq_card`, `coeff_L1_eq_card` **[GENERAL]**: over `ℤ⟦X⟧` the coefficient of `q^n` in
  `L0 X (N+1)` (`L1 X (N+1)`) is the number of such partitions of `n` with largest part `≤ N`.

Not proved here: the unbounded Rogers-Ramanujan partition corollary is in `Known/H24.lean`.
-/

namespace DualScale.Elenchus.Autoresearch.Known.H25

open DualScale.Elenchus.LostNotebook.RogersRamanujan Finset

/-- Sets of parts in `[lo, N]` with gaps `≥ 2` (no two consecutive integers). -/
def Gap (lo N : ℕ) : Finset (Finset ℕ) :=
  (Finset.Icc lo N).powerset.filter (fun S => ∀ a ∈ S, a + 1 ∉ S)

lemma mem_Gap {lo N : ℕ} {S : Finset ℕ} :
    S ∈ Gap lo N ↔ (∀ x ∈ S, lo ≤ x ∧ x ≤ N) ∧ ∀ a ∈ S, a + 1 ∉ S := by
  simp only [Gap, mem_filter, mem_powerset, subset_iff, mem_Icc]

/-- Generating function `∑_S b^(sum of parts)`. -/
def GF {R : Type*} [CommRing R] (b : R) (lo N : ℕ) : R := ∑ S ∈ Gap lo N, b ^ (∑ x ∈ S, x)

lemma Gap_of_lt {lo N : ℕ} (h : N < lo) : Gap lo N = {∅} := by
  ext S
  rw [mem_Gap, mem_singleton]
  constructor
  · intro ⟨h1, _⟩
    rw [eq_empty_iff_forall_notMem]
    intro x hx; have := h1 x hx; omega
  · rintro rfl; simp

lemma GF_of_lt {R : Type*} [CommRing R] (b : R) {lo N : ℕ} (h : N < lo) : GF b lo N = 1 := by
  simp [GF, Gap_of_lt h]

lemma GF_one_one {R : Type*} [CommRing R] (b : R) : GF b 1 1 = 1 + b := by
  have : Gap 1 1 = {∅, {1}} := by
    ext S
    rw [mem_Gap]
    simp only [mem_insert, mem_singleton]
    constructor
    · rintro ⟨h1, h2⟩
      by_cases h : 1 ∈ S
      · right
        ext x; simp only [mem_singleton]
        constructor
        · intro hx; have := h1 x hx; omega
        · rintro rfl; exact h
      · left
        rw [eq_empty_iff_forall_notMem]
        intro x hx; have := h1 x hx
        have : x = 1 := by omega
        subst this; exact h hx
    · rintro (rfl | rfl)
      · simp
      · simp
  rw [GF, this, sum_pair (by simp)]
  simp

theorem GF_rec {R : Type*} [CommRing R] (b : R) (lo N : ℕ) (hlo : lo ≤ N + 2) :
    GF b lo (N + 2) = GF b lo (N + 1) + b ^ (N + 2) * GF b lo N := by
  unfold GF
  rw [← sum_filter_add_sum_filter_not (Gap lo (N + 2)) (fun S => N + 2 ∈ S)]
  rw [add_comm]
  congr 1
  · -- sets without N+2
    apply sum_congr _ (fun _ _ => rfl)
    ext S
    simp only [mem_filter, mem_Gap]
    constructor
    · rintro ⟨⟨h1, h2⟩, h3⟩
      refine ⟨fun x hx => ?_, h2⟩
      have := h1 x hx
      have : x ≠ N + 2 := fun h => h3 (h ▸ hx)
      omega
    · rintro ⟨h1, h2⟩
      refine ⟨⟨fun x hx => ?_, h2⟩, fun h => ?_⟩
      · have := h1 x hx; omega
      · have := h1 _ h; omega
  · -- sets with N+2
    rw [mul_sum]
    refine sum_nbij' (fun S => S.erase (N + 2)) (fun S => insert (N + 2) S) ?_ ?_ ?_ ?_ ?_
    · intro S hS
      simp only [mem_filter, mem_Gap] at hS
      obtain ⟨⟨h1, h2⟩, h3⟩ := hS
      rw [mem_Gap]
      refine ⟨fun x hx => ?_, fun a ha hb => ?_⟩
      · obtain ⟨hxne, hxS⟩ := mem_erase.mp hx
        have := h1 x hxS
        have : x ≠ N + 1 := fun h => h2 x hxS (by rw [h]; exact h3)
        omega
      · obtain ⟨_, haS⟩ := mem_erase.mp ha
        obtain ⟨_, hbS⟩ := mem_erase.mp hb
        exact h2 a haS hbS
    · intro S hS
      rw [mem_Gap] at hS
      obtain ⟨h1, h2⟩ := hS
      simp only [mem_filter, mem_Gap]
      refine ⟨⟨fun x hx => ?_, fun a ha hb => ?_⟩, mem_insert_self _ _⟩
      · rcases mem_insert.mp hx with rfl | hx
        · omega
        · have := h1 x hx; omega
      · rcases mem_insert.mp ha with rfl | ha
        · rcases mem_insert.mp hb with h | h
          · omega
          · have := h1 _ h; omega
        · rcases mem_insert.mp hb with h | h
          · have := h1 _ ha; omega
          · exact h2 a ha h
    · intro S hS
      simp only [mem_filter] at hS
      exact insert_erase hS.2
    · intro S hS
      rw [mem_Gap] at hS
      apply erase_insert
      intro h; have := hS.1 _ h; omega
    · intro S hS
      simp only [mem_filter] at hS
      have h := hS.2
      have hS' : N + 2 ∉ S.erase (N + 2) := notMem_erase _ _
      rw [← pow_add]
      congr 1
      have := add_sum_erase S (fun x => x) h
      omega

/-- **[GENERAL]** `L0 b (N+1)` is the generating function of gap-`≥ 2` partitions with parts in `[1,N]`. -/
theorem L0_eq_GF {R : Type*} [CommRing R] (b : R) : ∀ N : ℕ, L0 b (N + 1) = GF b 1 N
  | 0 => by rw [GF_of_lt b (by omega)]; simp [L0, sum_range_succ]
  | 1 => by
      rw [GF_one_one]
      have := L0_rec b 0
      have h0 : L0 b 0 = 1 := by simp [L0]
      have h1 : L0 b 1 = 1 := by simp [L0, sum_range_succ]
      simp only [zero_add, h0, h1] at this
      simpa [add_comm] using this
  | N + 2 => by
      rw [GF_rec b 1 N (by omega), ← L0_eq_GF b N, ← L0_eq_GF b (N + 1)]
      have := L0_rec b (N + 1)
      rw [this]

/-- **[GENERAL]** `L1 b (N+1)` is the generating function of gap-`≥ 2` partitions with parts in `[2,N]`. -/
theorem L1_eq_GF {R : Type*} [CommRing R] (b : R) : ∀ N : ℕ, L1 b (N + 1) = GF b 2 N
  | 0 => by rw [GF_of_lt b (by omega)]; simp [L1]
  | 1 => by
      rw [GF_of_lt b (by omega)]
      have := L1_rec b 0
      have h0 : L1 b 0 = 0 := by simp [L1]
      have h1 : L1 b 1 = 1 := by simp [L1]
      simp only [zero_add, h0, h1] at this
      simpa using this
  | N + 2 => by
      rw [GF_rec b 2 N (by omega), ← L1_eq_GF b N, ← L1_eq_GF b (N + 1)]
      have := L1_rec b (N + 1)
      rw [this]

open PowerSeries in
/-- **[GENERAL]** the coefficient of `q^n` in `L0 X (N+1)` counts the sets with parts in `[1,N]`, gaps `≥ 2`,
sum `n`. -/
theorem coeff_L0_eq_card (N n : ℕ) :
    coeff n (L0 (X : ℤ⟦X⟧) (N + 1)) = ((Gap 1 N).filter (fun S => ∑ x ∈ S, x = n)).card := by
  rw [L0_eq_GF, GF, map_sum]
  simp only [coeff_X_pow]
  rw [← sum_filter, sum_const, nsmul_eq_mul, mul_one]
  congr 3
  ext S; simp [eq_comm]

open PowerSeries in
theorem coeff_L1_eq_card (N n : ℕ) :
    coeff n (L1 (X : ℤ⟦X⟧) (N + 1)) = ((Gap 2 N).filter (fun S => ∑ x ∈ S, x = n)).card := by
  rw [L1_eq_GF, GF, map_sum]
  simp only [coeff_X_pow]
  rw [← sum_filter, sum_const, nsmul_eq_mul, mul_one]
  congr 3
  ext S; simp [eq_comm]

end DualScale.Elenchus.Autoresearch.Known.H25
