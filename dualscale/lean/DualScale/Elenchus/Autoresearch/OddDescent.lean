/-
# The descent `16 n ↔ n` for every odd `c` (open item O5)

Written 2026-12-27 by an AI agent; compiled, not reviewed by a human. Nothing here is a novelty claim: the
argument is elementary (parity of a binary quadratic form in which 2 is inert).

`docs/elenchus/autoresearch/programme/PRINCIPLES.md` (section 4, point (b)) says: for odd `c`, a sum of at most 7
squares of values of `a² + ab + cb²` that is divisible by 16 has all its terms divisible by 16, so `16 n` is such
a sum exactly when `n` is. The package proved this for `c = 1` only (`H76.sixteen_mul_iff`, on lists of natural
numbers). This file proves it for every odd integer `c`, with the definition `Principles.IsSumOfNormSq` already
used for the statement on 79.

The proof is the one of `H76.lean`: for odd `c`, an even value `a² + ab + cb²` forces `a` and `b` even
(`even_coords`), so an even value is 4 times a value and its square is 16 times a square of a value; the square
of an odd value is 1 modulo 8; hence the sum of the squares is, modulo 8, the number of odd terms, and with at
most 7 terms a sum divisible by 8 has no odd term.

What the kernel checks:
  * `terms_divisible`: at most 7 terms, sum of squares divisible by 8: every square is divisible by 16;
  * `descent_odd_c`, `descent_odd_c_pow`: `IsSumOfNormSq c k (16 n) ↔ IsSumOfNormSq c k n` for `k ≤ 7`, and the
    same for `16ʲ n`;
  * `even_c_mutant`: for `c = 2` the statement is false (`496 = 2² + 2² + 2² + 22²` and 31 is not a sum of
    four such squares), so the hypothesis "c odd" cannot be dropped.

The failure for 8 terms is in `Principles.descent_eight_mutant` (`c = 1`, `n = 137`).
-/
import DualScale.Elenchus.Autoresearch.Principles

namespace DualScale.Elenchus.Autoresearch.OddDescent

open DualScale.Elenchus.Autoresearch.Principles (IsSumOfNormSq)

/-- `x` is a value of the form `a² + ab + cb²`. -/
def IsValue (c x : ℤ) : Prop := ∃ a b : ℤ, x = a ^ 2 + a * b + c * b ^ 2

/-- **Parity.** For odd `c`, an even value `a² + ab + cb²` has `a` and `b` even. -/
theorem even_coords {c a b : ℤ} (hc : c % 2 = 1) (h : (a ^ 2 + a * b + c * b ^ 2) % 2 = 0) :
    a % 2 = 0 ∧ b % 2 = 0 := by
  obtain ⟨c', rfl⟩ : ∃ c', c = 2 * c' + 1 := ⟨c / 2, by omega⟩
  obtain ⟨a', rfl | rfl⟩ : ∃ a', a = 2 * a' ∨ a = 2 * a' + 1 := ⟨a / 2, by omega⟩ <;>
    obtain ⟨b', rfl | rfl⟩ : ∃ b', b = 2 * b' ∨ b = 2 * b' + 1 := ⟨b / 2, by omega⟩
  · constructor <;> omega
  · exfalso
    have e : (2 * a') ^ 2 + 2 * a' * (2 * b' + 1) + (2 * c' + 1) * (2 * b' + 1) ^ 2
        = 2 * (2 * a' ^ 2 + 2 * a' * b' + a' + c' * (2 * b' + 1) ^ 2 + 2 * b' ^ 2 + 2 * b') + 1 := by ring
    rw [e] at h; omega
  · exfalso
    have e : (2 * a' + 1) ^ 2 + (2 * a' + 1) * (2 * b') + (2 * c' + 1) * (2 * b') ^ 2
        = 2 * (2 * a' ^ 2 + 2 * a' + 2 * a' * b' + b' + 2 * (2 * c' + 1) * b' ^ 2) + 1 := by ring
    rw [e] at h; omega
  · exfalso
    have e : (2 * a' + 1) ^ 2 + (2 * a' + 1) * (2 * b' + 1) + (2 * c' + 1) * (2 * b' + 1) ^ 2
        = 2 * (2 * a' ^ 2 + 2 * a' + 2 * a' * b' + a' + b' + c' * (2 * b' + 1) ^ 2
          + 2 * b' ^ 2 + 2 * b' + 1) + 1 := by ring
    rw [e] at h; omega

/-- For odd `c`, an even value is 4 times a value. -/
theorem IsValue.four_of_even {c x : ℤ} (hx : IsValue c x) (hc : c % 2 = 1) (he : x % 2 = 0) :
    ∃ y, IsValue c y ∧ x = 4 * y := by
  obtain ⟨a, b, rfl⟩ := hx
  obtain ⟨ha, hb⟩ := even_coords hc he
  obtain ⟨a', rfl⟩ : ∃ a', a = 2 * a' := ⟨a / 2, by omega⟩
  obtain ⟨b', rfl⟩ : ∃ b', b = 2 * b' := ⟨b / 2, by omega⟩
  exact ⟨a' ^ 2 + a' * b' + c * b' ^ 2, ⟨a', b', rfl⟩, by ring⟩

/-- Four times a value is a value. -/
theorem IsValue.four_mul {c y : ℤ} (hy : IsValue c y) : IsValue c (4 * y) := by
  obtain ⟨a, b, rfl⟩ := hy
  exact ⟨2 * a, 2 * b, by ring⟩

/-- The square of an odd integer is 1 modulo 8. -/
theorem sq_mod_eight_of_odd {x : ℤ} (h : x % 2 = 1) : x ^ 2 % 8 = 1 := by
  have h8 : x % 8 = 1 ∨ x % 8 = 3 ∨ x % 8 = 5 ∨ x % 8 = 7 := by omega
  obtain ⟨q, hq⟩ : ∃ q, x = 8 * q + x % 8 := ⟨x / 8, by omega⟩
  rcases h8 with r | r | r | r <;> rw [r] at hq <;> subst hq
  · have e : (8 * q + 1) ^ 2 = 8 * (8 * q ^ 2 + 2 * q) + 1 := by ring
    rw [e]; omega
  · have e : (8 * q + 3) ^ 2 = 8 * (8 * q ^ 2 + 6 * q + 1) + 1 := by ring
    rw [e]; omega
  · have e : (8 * q + 5) ^ 2 = 8 * (8 * q ^ 2 + 10 * q + 3) + 1 := by ring
    rw [e]; omega
  · have e : (8 * q + 7) ^ 2 = 8 * (8 * q ^ 2 + 14 * q + 6) + 1 := by ring
    rw [e]; omega

/-- **The sum of the squares is, modulo 8, a number of odd terms**: some `m` at most the length, which is zero
only if every term is even. -/
theorem odd_count {c : ℤ} (hc : c % 2 = 1) (l : List ℤ) (hl : ∀ x ∈ l, IsValue c x) :
    ∃ m : ℕ, m ≤ l.length ∧ (l.map (· ^ 2)).sum % 8 = (m : ℤ) % 8 ∧ (m = 0 → ∀ x ∈ l, x % 2 = 0) := by
  induction l with
  | nil => exact ⟨0, by simp, by simp, fun _ x hx => by simp at hx⟩
  | cons x l ih =>
    obtain ⟨m, hm, hs, he⟩ := ih fun y hy => hl y (List.mem_cons_of_mem _ hy)
    have hx : IsValue c x := hl x (List.mem_cons_self ..)
    rcases Int.emod_two_eq_zero_or_one x with h | h
    · obtain ⟨y, -, rfl⟩ := hx.four_of_even hc h
      refine ⟨m, by simp only [List.length_cons]; omega, ?_, ?_⟩
      · simp only [List.map_cons, List.sum_cons]
        have e : (4 * y) ^ 2 = 8 * (2 * y ^ 2) := by ring
        rw [e]; omega
      · intro h0 z hz
        rcases List.mem_cons.mp hz with rfl | hz
        · omega
        · exact he h0 z hz
    · refine ⟨m + 1, by simp only [List.length_cons]; omega, ?_, fun h0 => absurd h0 (Nat.succ_ne_zero m)⟩
      simp only [List.map_cons, List.sum_cons]
      have h1 := sq_mod_eight_of_odd h
      push_cast
      omega

/-- With at most 7 terms and a sum of squares divisible by 8, every term is even. -/
theorem all_even {c : ℤ} (hc : c % 2 = 1) (l : List ℤ) (hl : ∀ x ∈ l, IsValue c x) (hlen : l.length ≤ 7)
    (h8 : (l.map (· ^ 2)).sum % 8 = 0) : ∀ x ∈ l, x % 2 = 0 := by
  obtain ⟨m, hm, hs, he⟩ := odd_count hc l hl
  exact he (by omega)

/-- **Point (b), first half.** For odd `c`, in a sum of at most 7 squares of values that is divisible by 8
(in particular by 16), every square is divisible by 16. -/
theorem terms_divisible {c : ℤ} (hc : c % 2 = 1) (l : List ℤ) (hl : ∀ x ∈ l, IsValue c x)
    (hlen : l.length ≤ 7) (h8 : (l.map (· ^ 2)).sum % 8 = 0) : ∀ x ∈ l, x ^ 2 % 16 = 0 := by
  intro x hx
  obtain ⟨y, -, rfl⟩ := (hl x hx).four_of_even hc (all_even hc l hl hlen h8 x hx)
  have e : (4 * y) ^ 2 = 16 * y ^ 2 := by ring
  rw [e]; omega

/-- Dividing by 4 every term of a list of even values. -/
theorem quarter {c : ℤ} (hc : c % 2 = 1) (l : List ℤ) (hl : ∀ x ∈ l, IsValue c x)
    (he : ∀ x ∈ l, x % 2 = 0) :
    ∃ l' : List ℤ, l'.length = l.length ∧ (∀ x ∈ l', IsValue c x) ∧
      16 * (l'.map (· ^ 2)).sum = (l.map (· ^ 2)).sum := by
  induction l with
  | nil => exact ⟨[], rfl, by simp, by simp⟩
  | cons x l ih =>
    obtain ⟨l', h1, h2, h3⟩ := ih (fun y hy => hl y (List.mem_cons_of_mem _ hy))
      (fun y hy => he y (List.mem_cons_of_mem _ hy))
    obtain ⟨y, hy, rfl⟩ := (hl x (List.mem_cons_self ..)).four_of_even hc
      (he x (List.mem_cons_self ..))
    refine ⟨y :: l', by simp [h1], ?_, ?_⟩
    · intro z hz
      rcases List.mem_cons.mp hz with rfl | hz
      · exact hy
      · exact h2 z hz
    · simp only [List.map_cons, List.sum_cons]
      rw [mul_add, h3]
      ring

/-- Multiplying every term by 4 multiplies the sum of the squares by 16. -/
theorem sum_sq_map_four (l : List ℤ) :
    ((l.map (4 * ·)).map (· ^ 2)).sum = 16 * (l.map (· ^ 2)).sum := by
  induction l with
  | nil => simp
  | cons x l ih =>
    simp only [List.map_cons, List.sum_cons] at ih ⊢
    rw [ih]
    ring

/-- **The descent for every odd `c`.** For `k ≤ 7`, `16 n` is a sum of `k` squares of values of
`a² + ab + cb²` if and only if `n` is. -/
theorem descent_odd_c {c : ℤ} (hc : c % 2 = 1) {k : ℕ} (hk : k ≤ 7) (n : ℤ) :
    IsSumOfNormSq c k (16 * n) ↔ IsSumOfNormSq c k n := by
  constructor
  · rintro ⟨l, hlen, hl, hsum⟩
    have hev := all_even hc l hl (by omega) (by rw [hsum]; omega)
    obtain ⟨l', h1, h2, h3⟩ := quarter hc l hl hev
    exact ⟨l', by omega, h2, by rw [hsum] at h3; omega⟩
  · rintro ⟨l, hlen, hl, hsum⟩
    refine ⟨l.map (4 * ·), by simp [hlen], ?_, by rw [sum_sq_map_four, hsum]⟩
    intro x hx
    obtain ⟨y, hy, rfl⟩ := List.mem_map.mp hx
    exact IsValue.four_mul (hl y hy)

/-- The same for `16ʲ n`. -/
theorem descent_odd_c_pow {c : ℤ} (hc : c % 2 = 1) {k : ℕ} (hk : k ≤ 7) (j : ℕ) (n : ℤ) :
    IsSumOfNormSq c k (16 ^ j * n) ↔ IsSumOfNormSq c k n := by
  induction j with
  | zero => simp
  | succ j ih => rw [pow_succ, mul_comm (16 ^ j) 16, mul_assoc, descent_odd_c hc hk, ih]

/-! ## The hypothesis "c odd" cannot be dropped: `c = 2` -/

/-- A value of `a² + ab + 2b²` below 6 is 0, 1, 2 or 4 (the form is positive, and 3 and 5 are not values). -/
theorem small_values_two {a b : ℤ} (h : a ^ 2 + a * b + 2 * b ^ 2 < 6) :
    a ^ 2 + a * b + 2 * b ^ 2 = 0 ∨ a ^ 2 + a * b + 2 * b ^ 2 = 1 ∨ a ^ 2 + a * b + 2 * b ^ 2 = 2 ∨
      a ^ 2 + a * b + 2 * b ^ 2 = 4 := by
  have hb : b ^ 2 < 4 := by nlinarith [sq_nonneg (2 * a + b)]
  have hb1 : -1 ≤ b := by nlinarith
  have hb2 : b ≤ 1 := by nlinarith
  have ht : (2 * a + b) ^ 2 < 24 := by nlinarith [sq_nonneg b]
  have ht1 : -4 ≤ 2 * a + b := by nlinarith
  have ht2 : 2 * a + b ≤ 4 := by nlinarith
  have ha1 : -2 ≤ a := by omega
  have ha2 : a ≤ 2 := by omega
  clear hb ht ht1 ht2
  interval_cases b <;> interval_cases a <;> revert h <;> decide

/-- A list with entries in `{0, 1, 4, 16}` has `p` ones, `q` fours and `r` sixteens, `p + q + r` at most its
length. -/
theorem count_small (L : List ℤ) (hL : ∀ y ∈ L, y = 0 ∨ y = 1 ∨ y = 4 ∨ y = 16) :
    ∃ p q r : ℕ, p + q + r ≤ L.length ∧ (p : ℤ) + 4 * q + 16 * r = L.sum := by
  induction L with
  | nil => exact ⟨0, 0, 0, by simp, by simp⟩
  | cons y L ih =>
    obtain ⟨p, q, r, hpq, hs⟩ := ih (fun z hz => hL z (by simp [hz]))
    rcases hL y (by simp) with rfl | rfl | rfl | rfl
    · exact ⟨p, q, r, by simp only [List.length_cons]; omega, by rw [List.sum_cons, ← hs]; ring⟩
    · exact ⟨p + 1, q, r, by simp only [List.length_cons]; omega,
        by rw [List.sum_cons, ← hs]; push_cast; ring⟩
    · exact ⟨p, q + 1, r, by simp only [List.length_cons]; omega,
        by rw [List.sum_cons, ← hs]; push_cast; ring⟩
    · exact ⟨p, q, r + 1, by simp only [List.length_cons]; omega,
        by rw [List.sum_cons, ← hs]; push_cast; ring⟩

/-- For `c = 2`, 31 is not a sum of four squares of values. -/
theorem not_four_31 : ¬ IsSumOfNormSq 2 4 31 := by
  rintro ⟨l, hlen, hl, hsum⟩
  have hnn : ∀ z ∈ l.map (· ^ 2), (0 : ℤ) ≤ z := by
    intro z hz
    obtain ⟨w, -, rfl⟩ := List.mem_map.mp hz
    exact sq_nonneg w
  have hsq : ∀ y ∈ l.map (· ^ 2), y = 0 ∨ y = 1 ∨ y = 4 ∨ y = 16 := by
    intro y hy
    obtain ⟨x, hx, rfl⟩ := List.mem_map.mp hy
    have hmem : x ^ 2 ∈ l.map (· ^ 2) := List.mem_map.mpr ⟨x, hx, rfl⟩
    have hle : x ^ 2 ≤ 31 := by
      have := Principles.le_sum_of_nonneg _ hnn hmem
      rwa [hsum] at this
    have hx6 : x < 6 := by nlinarith
    obtain ⟨a, b, hab⟩ := hl x hx
    have hlt : a ^ 2 + a * b + 2 * b ^ 2 < 6 := by rw [← hab]; exact hx6
    show x ^ 2 = 0 ∨ x ^ 2 = 1 ∨ x ^ 2 = 4 ∨ x ^ 2 = 16
    rw [hab]
    rcases small_values_two hlt with h | h | h | h <;> rw [h] <;> norm_num
  obtain ⟨p, q, r, hpq, hs⟩ := count_small _ hsq
  rw [hsum] at hs
  rw [List.length_map, hlen] at hpq
  omega

/-- For `c = 2`, `496 = 16 · 31` is a sum of four squares of values: `2² + 2² + 2² + 22²`. -/
theorem four_496 : IsSumOfNormSq 2 4 (16 * 31) := by
  refine ⟨[2, 2, 2, 22], rfl, ?_, by norm_num⟩
  have h : ∀ x ∈ ([2, 2, 2, 22] : List ℤ), x = 2 ∨ x = 22 := by decide
  intro x hx
  rcases h x hx with rfl | rfl
  · exact ⟨0, 1, by ring⟩
  · exact ⟨1, 3, by ring⟩

/-- **Mutant killed.** With `c = 2` (where 2 is not inert) the descent is false for four terms. -/
theorem even_c_mutant : ¬ ∀ n : ℤ, (IsSumOfNormSq 2 4 (16 * n) ↔ IsSumOfNormSq 2 4 n) := fun h =>
  not_four_31 ((h 31).mp four_496)

end DualScale.Elenchus.Autoresearch.OddDescent

section AxiomCheck
open DualScale.Elenchus.Autoresearch.OddDescent
#print axioms even_coords
#print axioms IsValue.four_of_even
#print axioms sq_mod_eight_of_odd
#print axioms odd_count
#print axioms all_even
#print axioms terms_divisible
#print axioms quarter
#print axioms descent_odd_c
#print axioms descent_odd_c_pow
#print axioms small_values_two
#print axioms count_small
#print axioms not_four_31
#print axioms four_496
#print axioms even_c_mutant
end AxiomCheck
