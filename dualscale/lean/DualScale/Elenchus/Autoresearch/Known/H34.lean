import DualScale.Elenchus.LostNotebook.PartitionResidues
import DualScale.Elenchus.Autoresearch.RamanujanCongruences

/-!
# H34 (known in spirit): zero progressions of `p(An+B)` modulo `ℓ`

Statement tested (docs/elenchus/autoresearch/hypotheses/H34.md): for `ℓ ∈ {5,7,11}` and `A ≤ 700`,
`p(An+B) ≡ 0 (mod ℓ)` for all `n` iff `ℓ ∣ A` and `24B ≡ 1 (mod ℓ)`; for `ℓ ∈ {2,3,13,17,19,23}`
no progression with `A ≤ 700` is identically `0 (mod ℓ)`. The "only if" direction is
research-level (Ahlgren–Boylan 2003 for `A = ℓ`, Kiming–Olsson 1992, Ahlgren–Beckwith–Raum 2020,
Radu 2012 for parity); the Python scan is evidence only. Formalisation, not a discovery.
`p(n) = Fintype.card (Nat.Partition n)` throughout (via `partitionCount_eq_card`).

## Tier tags (no `sorry`, no `axiom`, no `native_decide`)

* `zero_progression_mod5` [GENERAL]: `5 ∣ A`, `24B ≡ 1 (mod 5)` ⟹ `5 ∣ p(An+B)` for ALL `n`
  (from the unconditional `ramanujan_mod5` of `RamanujanCongruences`).
* `zero_progression_mod7` [GENERAL]: same for `7`, from `ramanujan_mod7`.
* `zero_progression_mod11_upto250` [FINITE]: `11 ∣ A`, `24B ≡ 1 (mod 11)` ⟹ `11 ∣ p(An+B)`
  whenever `An+B ≤ 250`. The all-`n` statement for 11 is NOT PROVED here (Ramanujan's mod 11
  congruence has no Lean proof in this repository).
* `scan_iff_A_le_18` [FINITE]: for `ℓ ∈ {2,3,5,7,11,13,17,19,23}`, `1 ≤ A ≤ 18`, `B < A`:
  `(∀ n, An+B ≤ 250 → ℓ ∣ p(An+B)) ↔ (ℓ ∈ {5,7,11} ∧ ℓ ∣ A ∧ 24B ≡ 1 (mod ℓ))`. Kernel-checked
  (`decide +kernel`) against the literal table `partTable250`, itself proved equal to the true
  `p(n)`. This is the finite shadow of the converse direction: on this range the zero classes
  are exactly the predicted ones.
* `scan_not_zero_witness`: consequence, stated with `Fintype.card (Nat.Partition _)`: if the
  predicted condition fails there is an `n` with `An+B ≤ 250` and `ℓ ∤ p(An+B)`.

## What is not proved

* [NOT FORMALISED] The converse ("only if") for all `n`, any `A`; the claim for `A ≤ 700`
  (the Python scan used `n < 80000`; here the table stops at 250, so `A ≤ 18`).
  The range `A ≤ 18` is deliberate: with only 250 terms, the Python run on this table already shows
  coincidental finite zero classes for `A = 19` (`ℓ = 2`, `B = 8`) and `A = 29` (`ℓ = 3`, `B = 17`)
  that a longer table kills, i.e. a short finite
  scan can show a false agreement; this is why the finite statement is not extended.
-/

namespace DualScale.Elenchus.Autoresearch.Known.H34

open DualScale.Elenchus.LostNotebook (partitionCount partitionCount_eq_card partitionCount_eq_table
  partTable250)

/-- [GENERAL] Zero progressions modulo 5. -/
theorem zero_progression_mod5 (A B : ℕ) (hA : 5 ∣ A) (hB : 24 * B % 5 = 1) (n : ℕ) :
    5 ∣ Fintype.card (Nat.Partition (A * n + B)) := by
  obtain ⟨k, rfl⟩ := hA
  obtain ⟨q, hq⟩ : ∃ q, B = 5 * q + 4 := ⟨B / 5, by omega⟩
  have : 5 * k * n + B = 5 * (k * n + q) + 4 := by rw [hq]; ring
  rw [this]
  exact DualScale.Elenchus.Autoresearch.RamanujanCongruences.ramanujan_mod5 _

/-- [GENERAL] Zero progressions modulo 7. -/
theorem zero_progression_mod7 (A B : ℕ) (hA : 7 ∣ A) (hB : 24 * B % 7 = 1) (n : ℕ) :
    7 ∣ Fintype.card (Nat.Partition (A * n + B)) := by
  obtain ⟨k, rfl⟩ := hA
  obtain ⟨q, hq⟩ : ∃ q, B = 7 * q + 5 := ⟨B / 7, by omega⟩
  have : 7 * k * n + B = 7 * (k * n + q) + 5 := by rw [hq]; ring
  rw [this]
  exact DualScale.Elenchus.Autoresearch.RamanujanCongruences.ramanujan_mod7 _

/-- Does the class `m ≡ B (mod A)`, `m ≤ 250`, carry only multiples of `ℓ` in the table? -/
def zeroOnClass (l A B : ℕ) : Bool :=
  (List.range 251).all fun m => m % A != B || partTable250.getD m 0 % l == 0

/-- The predicted zero classes of H34. -/
def predicted (l A B : ℕ) : Bool :=
  (l == 5 || l == 7 || l == 11) && A % l == 0 && 24 * B % l == 1

/-- The finite scan (all nine moduli of the notebook table, `1 ≤ A ≤ 18`, `B < A`). -/
def scanOk : Bool :=
  [2, 3, 5, 7, 11, 13, 17, 19, 23].all fun l =>
    (List.range 19).all fun A =>
      A == 0 || (List.range A).all fun B => zeroOnClass l A B == predicted l A B

theorem scanOk_true : scanOk = true := by decide +kernel

lemma zeroOnClass_iff (l A B : ℕ) (hA : 0 < A) (hB : B < A) :
    zeroOnClass l A B = true ↔ ∀ n, A * n + B ≤ 250 → l ∣ Fintype.card (Nat.Partition (A * n + B)) := by
  unfold zeroOnClass
  rw [List.all_eq_true]
  constructor
  · intro h n hn
    have hm := h (A * n + B) (List.mem_range.mpr (by omega))
    have hmod : (A * n + B) % A = B := by
      rw [Nat.mul_add_mod]; exact Nat.mod_eq_of_lt hB
    simp only [hmod, bne_self_eq_false, Bool.false_or, beq_iff_eq] at hm
    rw [← partitionCount_eq_card, partitionCount_eq_table _ hn]
    exact Nat.dvd_of_mod_eq_zero hm
  · intro h m hm
    have hm' : m < 251 := List.mem_range.mp hm
    by_cases hmod : m % A = B
    · have hn : A * (m / A) + B = m := by
        have := Nat.div_add_mod m A; omega
      have := h (m / A) (by omega)
      rw [hn, ← partitionCount_eq_card, partitionCount_eq_table _ (by omega)] at this
      simp [hmod, Nat.mod_eq_zero_of_dvd this]
    · simp [hmod]

/-- [FINITE] The scan, as a statement about partitions. -/
theorem scan_iff_A_le_18 (l : ℕ) (hl : l ∈ [2, 3, 5, 7, 11, 13, 17, 19, 23])
    (A : ℕ) (hA1 : 1 ≤ A) (hA : A ≤ 18) (B : ℕ) (hB : B < A) :
    (∀ n, A * n + B ≤ 250 → l ∣ Fintype.card (Nat.Partition (A * n + B))) ↔
      (l ∈ [5, 7, 11] ∧ l ∣ A ∧ 24 * B % l = 1) := by
  rw [← zeroOnClass_iff l A B (by omega) hB]
  have h := scanOk_true
  unfold scanOk at h
  rw [List.all_eq_true] at h
  have h1 := h l hl
  rw [List.all_eq_true] at h1
  have h2 := h1 A (List.mem_range.mpr (by omega))
  have hA0 : (A == 0) = false := by simp; omega
  rw [hA0, Bool.false_or, List.all_eq_true] at h2
  have h3 := h2 B (List.mem_range.mpr hB)
  rw [beq_iff_eq] at h3
  rw [h3]
  unfold predicted
  simp only [Bool.and_eq_true, Bool.or_eq_true, beq_iff_eq, List.mem_cons, List.not_mem_nil,
    or_false]
  constructor
  · rintro ⟨⟨h1 | h1 | h1⟩, h2⟩ <;> subst h1 <;> simp_all [Nat.dvd_iff_mod_eq_zero]
  · rintro ⟨h1, h2, h3⟩
    exact ⟨h1, Nat.mod_eq_zero_of_dvd h2, h3⟩

/-- [FINITE] Consequence: failing the predicted condition forces a non-multiple of `ℓ`
at some `An+B ≤ 250`. -/
theorem scan_not_zero_witness (l : ℕ) (hl : l ∈ [2, 3, 5, 7, 11, 13, 17, 19, 23])
    (A : ℕ) (hA1 : 1 ≤ A) (hA : A ≤ 18) (B : ℕ) (hB : B < A)
    (hpred : ¬ (l ∈ [5, 7, 11] ∧ l ∣ A ∧ 24 * B % l = 1)) :
    ∃ n, A * n + B ≤ 250 ∧ ¬ l ∣ Fintype.card (Nat.Partition (A * n + B)) := by
  by_contra hcon
  push_neg at hcon
  exact hpred ((scan_iff_A_le_18 l hl A hA1 hA B hB).mp hcon)

/-- [FINITE] Mod 11 (Ramanujan's third congruence): the predicted zero classes are zero up to 250.
The all-`n` statement is not proved here. -/
theorem zero_progression_mod11_upto250 (A B : ℕ) (hA1 : 1 ≤ A) (hA : A ≤ 18) (hBA : B < A)
    (h11 : 11 ∣ A) (hB : 24 * B % 11 = 1) (n : ℕ) (hn : A * n + B ≤ 250) :
    11 ∣ Fintype.card (Nat.Partition (A * n + B)) :=
  (scan_iff_A_le_18 11 (by simp) A hA1 hA B hBA).mpr ⟨by simp, h11, hB⟩ n hn

end DualScale.Elenchus.Autoresearch.Known.H34
