import DualScale.Elenchus.Autoresearch.Known.H25

/-!
# H24: exact stability range of the finite polynomials against the Rogers-Ramanujan series

Statement tested (`docs/elenchus/autoresearch/hypotheses/H24.md`): for `M ≥ 1` the coefficients of
`q^n` of `L0(q,M)` and of `∏_{m ≡ ±1 (5)} (1-q^m)^{-1}` agree exactly for `n < M` and differ at
`n = M`; for `L1` against the `±2 (mod 5)` product the first difference is at `n = max(M,2)`.
Status: known (corollary of the combinatorial reading of H25). Formalisation, not discovery.

Here `RR1prod`, `RR2prod` are the products of `LostNotebook/RogersRamanujan.lean`, `L0`, `L1` the
Schur polynomials over `ℤ⟦X⟧`, `Gap lo N` the gap-`≥ 2` part-sets of `Known/H25.lean`.

## Tier tags

* `card_gap_stable`, `card_gap_succ` **[GENERAL]**: counting lemmas for gap-`≥ 2` sets.
* `rr1_gap_count` **[GENERAL]**: `#{S ⊆ ℕ_{≥1} : gaps ≥ 2, ∑S = n} = #(partitions of n into parts ≡ ±1 mod 5)`
  (the classical combinatorial Rogers-Ramanujan corollary, obtained here from RR1 and H25; the file
  `RogersRamanujan.lean` states it is not formalised there). `rr2_gap_count`: parts `≥ 2`, `≡ ±2 mod 5`.
* `L0_stable` **[GENERAL]**: for `M ≥ 1`, `n < M`: `coeff n (L0 X M) = coeff n RR1prod`.
* `L0_first_diff` **[GENERAL]**: for `M ≥ 1`: `coeff M (L0 X M) + 1 = coeff M RR1prod`
  (so they differ at `n = M`; the missing partition is the one-part partition `(M)`).
* `L1_stable`, `L1_first_diff` **[GENERAL]**, for `M ≥ 2` (parts in `[2,M-1]`): the same with `RR2prod`
  (first difference at `n = M`). The case `M = 1` (first difference at `n = 2`) is NOT stated.
  The statement "`max(M,2)`" of the hypothesis file is thus proved only for `M ≥ 2`.

The sharpening of `L0_cong` (`3m ≤ n`) to `m < n` is exactly `L0_stable` (given the count identities).
-/

namespace DualScale.Elenchus.Autoresearch.Known.H24

open DualScale.Elenchus.LostNotebook.RogersRamanujan DualScale.Elenchus.Autoresearch.Known.H25 Finset
open PowerSeries

/-- Number of gap-`≥2` sets with parts in `[lo, N]` and sum `n`. -/
def cnt (lo N n : ℕ) : ℕ := ((Gap lo N).filter (fun S => ∑ x ∈ S, x = n)).card

/-- **[GENERAL]** once `N ≥ n` the count no longer depends on `N`. -/
theorem card_gap_stable (lo n N : ℕ) (h : n ≤ N) : cnt lo N n = cnt lo n n := by
  unfold cnt
  congr 1
  ext S
  simp only [mem_filter, mem_Gap]
  constructor
  · rintro ⟨⟨h1, h2⟩, h3⟩
    refine ⟨⟨fun x hx => ⟨(h1 x hx).1, ?_⟩, h2⟩, h3⟩
    have := single_le_sum (f := fun x => x) (fun _ _ => Nat.zero_le _) hx
    omega
  · rintro ⟨⟨h1, h2⟩, h3⟩
    exact ⟨⟨fun x hx => ⟨(h1 x hx).1, by have := (h1 x hx).2; omega⟩, h2⟩, h3⟩

/-- **[GENERAL]** one more allowed part value `N+1 = M` adds exactly the one-part set `{M}`. -/
theorem card_gap_succ (lo N : ℕ) (hlo1 : 1 ≤ lo) (hlo : lo ≤ N + 1) :
    cnt lo (N + 1) (N + 1) = cnt lo N (N + 1) + 1 := by
  unfold cnt
  have hnot : ({N + 1} : Finset ℕ) ∉ (Gap lo N).filter (fun S => ∑ x ∈ S, x = N + 1) := by
    simp only [mem_filter, mem_Gap]
    rintro ⟨⟨h1, _⟩, _⟩
    have := (h1 (N + 1) (mem_singleton_self _)).2; omega
  have : (Gap lo (N + 1)).filter (fun S => ∑ x ∈ S, x = N + 1)
      = insert {N + 1} ((Gap lo N).filter (fun S => ∑ x ∈ S, x = N + 1)) := by
    ext S
    simp only [mem_filter, mem_Gap, mem_insert]
    constructor
    · rintro ⟨⟨h1, h2⟩, h3⟩
      by_cases hM : N + 1 ∈ S
      · left
        have hs := add_sum_erase S (fun x => x) hM
        have h0 : ∑ x ∈ S.erase (N + 1), x = 0 := by omega
        have : S.erase (N + 1) = ∅ := by
          rw [eq_empty_iff_forall_notMem]
          intro x hx
          have hz : x = 0 := (sum_eq_zero_iff.mp h0) x hx
          have := (h1 x (mem_of_mem_erase hx)).1
          omega
        rw [← insert_erase hM, this]; rfl
      · right
        refine ⟨⟨fun x hx => ⟨(h1 x hx).1, ?_⟩, h2⟩, h3⟩
        have := (h1 x hx).2
        have : x ≠ N + 1 := fun h => hM (h ▸ hx)
        omega
    · rintro (rfl | ⟨⟨h1, h2⟩, h3⟩)
      · refine ⟨⟨fun x hx => ?_, fun a ha hb => ?_⟩, by simp⟩
        · rw [mem_singleton] at hx; omega
        · rw [mem_singleton] at ha hb; omega
      · exact ⟨⟨fun x hx => ⟨(h1 x hx).1, by have := (h1 x hx).2; omega⟩, h2⟩, h3⟩
  rw [this, card_insert_of_notMem hnot]

/-- **[GENERAL]** the Schur/Rogers-Ramanujan combinatorial corollary for RR1, from RR1 and H25. -/
theorem rr1_gap_count (n : ℕ) :
    cnt 1 n n = (Nat.Partition.restricted n (fun m => m % 5 = 1 ∨ m % 5 = 4)).card := by
  have h1 := L0_cong n (3 * n + 1) (by omega)
  have h2 := coeff_eq h1 n (by omega)
  rw [Sinf0_eq_RR1prod, coeff_RR1prod, show 3 * n + 1 = 3 * n + 1 from rfl,
    coeff_L0_eq_card] at h2
  have h3 : cnt 1 (3 * n) n = cnt 1 n n := card_gap_stable 1 n (3 * n) (by omega)
  have : (cnt 1 (3 * n) n : ℤ) = _ := h2
  exact_mod_cast h3.symm.trans (by exact_mod_cast this)

/-- **[GENERAL]** the Schur/Rogers-Ramanujan combinatorial corollary for RR2 (parts `≥ 2` vs `±2 mod 5`). -/
theorem rr2_gap_count (n : ℕ) :
    cnt 2 n n = (Nat.Partition.restricted n (fun m => m % 5 = 2 ∨ m % 5 = 3)).card := by
  have h1 := L1_cong n (3 * n + 1) (by omega)
  have h2 := coeff_eq h1 n (by omega)
  rw [Sinf1_eq_RR2prod, coeff_RR2prod, coeff_L1_eq_card] at h2
  have h3 : cnt 2 (3 * n) n = cnt 2 n n := card_gap_stable 2 n (3 * n) (by omega)
  have : (cnt 2 (3 * n) n : ℤ) = _ := h2
  exact_mod_cast h3.symm.trans (by exact_mod_cast this)

/-- **[GENERAL]** coefficients of `L0 X M` and of `RR1prod` agree below `M`. -/
theorem L0_stable (M : ℕ) (hM : 1 ≤ M) (n : ℕ) (hn : n < M) :
    coeff n (L0 (X : ℤ⟦X⟧) M) = coeff n RR1prod := by
  obtain ⟨N, rfl⟩ : ∃ N, M = N + 1 := ⟨M - 1, by omega⟩
  rw [coeff_L0_eq_card, coeff_RR1prod]
  have := card_gap_stable 1 n N (by omega)
  have h := rr1_gap_count n
  unfold cnt at this h
  rw [this, h]

/-- **[GENERAL]** they differ at `n = M`: the coefficient of `RR1prod` is one larger (the partition `(M)`). -/
theorem L0_first_diff (M : ℕ) (hM : 1 ≤ M) :
    coeff M (L0 (X : ℤ⟦X⟧) M) + 1 = coeff M RR1prod := by
  obtain ⟨N, rfl⟩ : ∃ N, M = N + 1 := ⟨M - 1, by omega⟩
  rw [coeff_L0_eq_card, coeff_RR1prod, ← rr1_gap_count]
  have := card_gap_succ 1 N le_rfl (by omega)
  have h2 := card_gap_stable 1 (N + 1) (N + 1) le_rfl
  unfold cnt at this
  rw [this]; push_cast; ring

/-- **[GENERAL]** `L1`, `M ≥ 2`. -/
theorem L1_stable (M : ℕ) (hM : 2 ≤ M) (n : ℕ) (hn : n < M) :
    coeff n (L1 (X : ℤ⟦X⟧) M) = coeff n RR2prod := by
  obtain ⟨N, rfl⟩ : ∃ N, M = N + 1 := ⟨M - 1, by omega⟩
  rw [coeff_L1_eq_card, coeff_RR2prod]
  have := card_gap_stable 2 n N (by omega)
  have h := rr2_gap_count n
  unfold cnt at this h
  rw [this, h]

/-- **[GENERAL]** `L1`, `M ≥ 2`: first difference at `n = M`. -/
theorem L1_first_diff (M : ℕ) (hM : 2 ≤ M) :
    coeff M (L1 (X : ℤ⟦X⟧) M) + 1 = coeff M RR2prod := by
  obtain ⟨N, rfl⟩ : ∃ N, M = N + 1 := ⟨M - 1, by omega⟩
  rw [coeff_L1_eq_card, coeff_RR2prod, ← rr2_gap_count]
  have := card_gap_succ 2 N (by omega) (by omega)
  unfold cnt at this
  rw [this]; push_cast; ring

end DualScale.Elenchus.Autoresearch.Known.H24
