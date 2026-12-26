import DualScale.Elenchus.LostNotebook.RogersRamanujan

/-!
# H29: the Gaussian binomial at `q = -1`

Statement tested (`docs/elenchus/autoresearch/hypotheses/H29.md`): for all `n, k`,
`[n,k]_{q=-1} = 0` if `n` is even and `k` is odd, and `= C(⌊n/2⌋, ⌊k/2⌋)` otherwise.
Status in the literature: known (classical). This file is a formalisation, not a discovery.

## Tier tags

* `gb_neg_one` : **[GENERAL]**. For every `n k : ℕ`,
  `gb (-1 : ℤ) n k = if n % 2 = 0 ∧ k % 2 = 1 then 0 else (Nat.choose (n/2) (k/2) : ℤ)`.
  Proof: induction on `n` through the first Pascal rule `gb_succ_succ`, four parity cases.
  The Gaussian binomial `gb` is the one of `LostNotebook/RogersRamanujan.lean`
  (first Pascal rule definition, for `k > n` it is `0`).
* `gb_neg_one_even_odd`, `gb_neg_one_odd_any`, `gb_neg_one_even_even` : **[GENERAL]** corollaries.

Not proved: nothing beyond the statement; the link of `gb` to the polynomial ring definition
`∏(1-q^i)/∏(1-q^j)` is not restated here (`gb` is the Pascal-rule definition used throughout).
-/

namespace DualScale.Elenchus.Autoresearch.Known.H29

open DualScale.Elenchus.LostNotebook.RogersRamanujan

/-- The closed form. -/
def gbNegOne (n k : ℕ) : ℤ :=
  if n % 2 = 0 ∧ k % 2 = 1 then 0 else (Nat.choose (n / 2) (k / 2) : ℤ)

/-- **[GENERAL]** `[n,k]_{q=-1}` for all `n, k`. -/
theorem gb_neg_one : ∀ n k : ℕ, gb (-1 : ℤ) n k = gbNegOne n k := by
  intro n
  induction n with
  | zero =>
    intro k
    cases k with
    | zero => simp [gbNegOne]
    | succ k =>
      simp only [gb_zero_succ, gbNegOne]
      by_cases h : (k + 1) % 2 = 1
      · simp [h]
      · have : 0 < (k + 1) / 2 := by omega
        simp [Nat.choose_eq_zero_of_lt this]
  | succ n ih =>
    intro k
    cases k with
    | zero => simp [gbNegOne]
    | succ k =>
      rw [gb_succ_succ, ih k, ih (k + 1)]
      unfold gbNegOne
      obtain ⟨a, rfl | rfl⟩ := Nat.even_or_odd' n <;>
        obtain ⟨c, rfl | rfl⟩ := Nat.even_or_odd' k
      · -- n = 2a, k = 2c
        have e1 : (2 * c + 1) % 2 = 1 := by omega
        have e2 : (2 * a + 1) / 2 = a := by omega
        have e3 : (2 * c + 1) / 2 = c := by omega
        have e4 : (2 * a) / 2 = a := by omega
        have e5 : (2 * c) / 2 = c := by omega
        simp [e1, e2, e3, e4, e5, Nat.add_mod, Nat.mul_mod_right]
      · -- n = 2a, k = 2c+1
        have e1 : (2 * c + 1 + 1) / 2 = c + 1 := by omega
        have e2 : (2 * c + 1) / 2 = c := by omega
        have e4 : (2 * a) / 2 = a := by omega
        have e6 : (2 * c + 1 + 1) % 2 = 0 := by omega
        have e7 : (2 * c + 1) % 2 = 1 := by omega
        have e8 : (2 * a) % 2 = 0 := by omega
        have e9 : (2 * a + 1) / 2 = a := by omega
        have e10 : (2 * a + 1) % 2 = 1 := by omega
        have hp : (-1 : ℤ) ^ (2 * c + 1 + 1) = 1 := by
          rw [show 2 * c + 1 + 1 = 2 * (c + 1) by ring, pow_mul]; simp
        simp [hp, e1, e4, e6, e7, e8, e9]
      · -- n = 2a+1, k = 2c
        have e1 : (2 * c + 1) % 2 = 1 := by omega
        have e2 : (2 * a + 1) / 2 = a := by omega
        have e3 : (2 * c + 1) / 2 = c := by omega
        have e5 : (2 * c) / 2 = c := by omega
        have e10 : (2 * a + 1) % 2 = 1 := by omega
        have e11 : (2 * a + 1 + 1) % 2 = 0 := by omega
        have hp : (-1 : ℤ) ^ (2 * c + 1) = -1 := by
          rw [pow_succ, pow_mul]; simp
        simp [hp, e1, e2, e3, e5, e10, e11]
      · -- n = 2a+1, k = 2c+1
        have e1 : (2 * c + 1 + 1) / 2 = c + 1 := by omega
        have e2 : (2 * c + 1) / 2 = c := by omega
        have e9 : (2 * a + 1) / 2 = a := by omega
        have e10 : (2 * a + 1) % 2 = 1 := by omega
        have e11 : (2 * a + 1 + 1) % 2 = 0 := by omega
        have e12 : (2 * a + 1 + 1) / 2 = a + 1 := by omega
        have e6 : (2 * c + 1 + 1) % 2 = 0 := by omega
        have e7 : (2 * c + 1) % 2 = 1 := by omega
        have hp : (-1 : ℤ) ^ (2 * c + 1 + 1) = 1 := by
          rw [show 2 * c + 1 + 1 = 2 * (c + 1) by ring, pow_mul]; simp
        simp [hp, e1, e2, e9, e10, e11, e12, e6, e7, Nat.choose_succ_succ]

/-- **[GENERAL]** `[2a, 2c+1]_{-1} = 0`. -/
theorem gb_neg_one_even_odd (a c : ℕ) : gb (-1 : ℤ) (2 * a) (2 * c + 1) = 0 := by
  rw [gb_neg_one]; simp [gbNegOne]

/-- **[GENERAL]** `[2a, 2c]_{-1} = C(a,c)`. -/
theorem gb_neg_one_even_even (a c : ℕ) : gb (-1 : ℤ) (2 * a) (2 * c) = (Nat.choose a c : ℤ) := by
  rw [gb_neg_one]; simp [gbNegOne]

/-- **[GENERAL]** for odd `n = 2a+1`: `[2a+1, k]_{-1} = C(a, ⌊k/2⌋)`. -/
theorem gb_neg_one_odd_any (a k : ℕ) :
    gb (-1 : ℤ) (2 * a + 1) k = (Nat.choose a (k / 2) : ℤ) := by
  rw [gb_neg_one]
  have : (2 * a + 1) % 2 ≠ 0 := by omega
  have h2 : (2 * a + 1) / 2 = a := by omega
  simp [gbNegOne, h2]

end DualScale.Elenchus.Autoresearch.Known.H29
