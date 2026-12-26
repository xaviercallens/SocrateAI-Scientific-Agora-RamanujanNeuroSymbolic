import Mathlib.Tactic
import Mathlib.Data.ZMod.Basic

/-!
# H76: sums of squares of Loeschian numbers, the three exceptional families

A Loeschian number is a number `a² + ab + b²`. Hypothesis H76 of the autoresearch loop
(`docs/elenchus/autoresearch/hypotheses/H76.md`, from the letter on fourth powers of the lost
notebook, pp. 93-96) says that, for `1 ≤ n ≤ 4·10⁷`, the least number of squares of Loeschian
numbers with sum `n` is at most 8 except for `n = 137`, and is at least 8 exactly when
`n = 16^j m` with `m ≡ 8 (mod 16)`, `m = 121` or `m = 137`.

`IsSumOfLoeschSq k n` below means: `n` is a sum of `k` squares of Loeschian numbers. Since
`0 = 0²` is one of them, this is the same as "a sum of at most `k`" (`IsSumOfLoeschSq.mono`).

## What is proved (for every `j`, no bound on `n`)

* `sixteen_mul_iff`: for `k ≤ 7`, `16 n` is a sum of `k` such squares if and only if `n` is.
  Reason: an even Loeschian number is 4 times a Loeschian number (`IsLoeschian.four_of_even`),
  an odd square is 1 modulo 8, so the number of odd terms is the sum modulo 8
  (`sum_sq_mod_eight`); with at most 7 terms and a sum divisible by 8, no term is odd.
* `not_seven_of_mod_sixteen`: a number `≡ 8 (mod 16)` is not a sum of 7.
* `family_mod_sixteen`, `family_121`, `family_137`: the numbers `16^j m` with `m ≡ 8 (mod 16)`,
  `m = 121` or `m = 137` are not sums of 7. So the three families of H76 are infinite and need
  at least 8 terms: this is the "if" direction of the hypothesis, for all `n`.
* `family_121`: `16^j · 121` is a sum of 8 (so its least number of terms is exactly 8).
* `not_eight_137`, `nine_137`: 137 is not a sum of 8 and is a sum of 9.
* `family_137`: `16^(j+1) · 137` is a sum of 8 (exactly 8 for every `j`). Together with
  `not_eight_137` this is a control: the bound 7 in `sixteen_mul_iff` cannot be replaced by 8.
* `isLoeschian_iff_nat`: the definition with integers `a, b` and the one with natural numbers
  give the same set.
* `two_mul_sq_eq_fourth_powers`: `2 (a² + ab + b²)² = a⁴ + b⁴ + (a + b)⁴`.

## What is NOT proved

* That every `n ≠ 137` is a sum of 8 squares of Loeschian numbers, and that no number outside
  the three families needs 8. These are the open parts of H76; the evidence is the exact
  computation for `n ≤ 4·10⁷` (`experiments/h76.py`), which is not reproduced in Lean.
* For `m ≡ 8 (mod 16)`: that 8 terms suffice.

No custom axiom, no unfinished proof. Nothing here is claimed to be new.
-/

namespace DualScale.Elenchus.Autoresearch.H76

/-- A Loeschian number: `a² + ab + b²` with integers `a`, `b`. -/
def IsLoeschian (n : ℕ) : Prop := ∃ a b : ℤ, (n : ℤ) = a ^ 2 + a * b + b ^ 2

theorem isLoeschian_zero : IsLoeschian 0 := ⟨0, 0, by norm_num⟩
theorem isLoeschian_one : IsLoeschian 1 := ⟨1, 0, by norm_num⟩
theorem isLoeschian_three : IsLoeschian 3 := ⟨1, 1, by norm_num⟩
theorem isLoeschian_four : IsLoeschian 4 := ⟨2, 0, by norm_num⟩
theorem isLoeschian_seven : IsLoeschian 7 := ⟨2, 1, by norm_num⟩
theorem isLoeschian_nine : IsLoeschian 9 := ⟨3, 0, by norm_num⟩
theorem isLoeschian_thirteen : IsLoeschian 13 := ⟨3, 1, by norm_num⟩
theorem isLoeschian_forty_three : IsLoeschian 43 := ⟨6, 1, by norm_num⟩

/-- The same set with natural numbers `a`, `b`. -/
theorem isLoeschian_iff_nat {n : ℕ} : IsLoeschian n ↔ ∃ a b : ℕ, n = a ^ 2 + a * b + b ^ 2 := by
  constructor
  · rintro ⟨a, b, h⟩
    have key : ∃ a b : ℤ, 0 ≤ a ∧ 0 ≤ b ∧ (n : ℤ) = a ^ 2 + a * b + b ^ 2 := by
      rcases le_total 0 a with ha | ha <;> rcases le_total 0 b with hb | hb
      · exact ⟨a, b, ha, hb, h⟩
      · rcases le_total (-b) a with hab | hab
        · exact ⟨a + b, -b, by linarith, by linarith, by rw [h]; ring⟩
        · exact ⟨a, -b - a, ha, by linarith, by rw [h]; ring⟩
      · rcases le_total (-a) b with hab | hab
        · exact ⟨-a, a + b, by linarith, by linarith, by rw [h]; ring⟩
        · exact ⟨-a - b, b, by linarith, hb, by rw [h]; ring⟩
      · exact ⟨-a, -b, by linarith, by linarith, by rw [h]; ring⟩
    obtain ⟨a, b, ha, hb, h⟩ := key
    lift a to ℕ using ha
    lift b to ℕ using hb
    exact ⟨a, b, by exact_mod_cast h⟩
  · rintro ⟨a, b, h⟩
    exact ⟨a, b, by exact_mod_cast h⟩

/-- A Loeschian number is not 2 modulo 3. -/
theorem IsLoeschian.mod_three_ne_two {n : ℕ} (h : IsLoeschian n) : n % 3 ≠ 2 := by
  obtain ⟨a, b, hab⟩ := h
  intro h2
  have key : ∀ x y : ZMod 3, x ^ 2 + x * y + y ^ 2 ≠ 2 := by decide
  have h3 : ((n : ℤ) : ZMod 3) = 2 := by
    rw [Int.cast_natCast]
    exact (ZMod.natCast_eq_natCast_iff' n 2 3).mpr (by omega)
  rw [hab] at h3
  push_cast at h3
  exact key _ _ h3

/-- A Loeschian number is not 2 modulo 4. -/
theorem IsLoeschian.mod_four_ne_two {n : ℕ} (h : IsLoeschian n) : n % 4 ≠ 2 := by
  obtain ⟨a, b, hab⟩ := h
  intro h2
  have key : ∀ x y : ZMod 4, x ^ 2 + x * y + y ^ 2 ≠ 2 := by decide
  have h3 : ((n : ℤ) : ZMod 4) = 2 := by
    rw [Int.cast_natCast]
    exact (ZMod.natCast_eq_natCast_iff' n 2 4).mpr (by omega)
  rw [hab] at h3
  push_cast at h3
  exact key _ _ h3

/-- **An even Loeschian number is 4 times a Loeschian number.** -/
theorem IsLoeschian.four_of_even {n : ℕ} (h : IsLoeschian n) (he : n % 2 = 0) :
    ∃ m, IsLoeschian m ∧ n = 4 * m := by
  obtain ⟨a, b, hab⟩ := h
  have key : ∀ x y : ZMod 2, x ^ 2 + x * y + y ^ 2 = 0 → x = 0 ∧ y = 0 := by decide
  have h0 : (a : ZMod 2) ^ 2 + (a : ZMod 2) * (b : ZMod 2) + (b : ZMod 2) ^ 2 = 0 := by
    have h1 : ((n : ℤ) : ZMod 2) = 0 := by
      rw [Int.cast_natCast]
      exact (ZMod.natCast_eq_zero_iff n 2).mpr (Nat.dvd_of_mod_eq_zero he)
    rw [hab] at h1
    push_cast at h1
    exact h1
  obtain ⟨ha, hb⟩ := key _ _ h0
  rw [ZMod.intCast_zmod_eq_zero_iff_dvd] at ha hb
  obtain ⟨a', ha'⟩ := ha
  obtain ⟨b', hb'⟩ := hb
  have ha2 : a = 2 * a' := by simpa using ha'
  have hb2 : b = 2 * b' := by simpa using hb'
  have hnn : 0 ≤ a' ^ 2 + a' * b' + b' ^ 2 := by
    nlinarith [sq_nonneg (a' + b'), sq_nonneg a', sq_nonneg b']
  refine ⟨(a' ^ 2 + a' * b' + b' ^ 2).toNat, ⟨a', b', by rw [Int.toNat_of_nonneg hnn]⟩, ?_⟩
  have h4 : (n : ℤ) = 4 * ((a' ^ 2 + a' * b' + b' ^ 2).toNat : ℤ) := by
    rw [Int.toNat_of_nonneg hnn, hab, ha2, hb2]
    ring
  exact_mod_cast h4

/-- Four times a Loeschian number is a Loeschian number. -/
theorem IsLoeschian.four_mul {m : ℕ} (h : IsLoeschian m) : IsLoeschian (4 * m) := by
  obtain ⟨a, b, hab⟩ := h
  exact ⟨2 * a, 2 * b, by push_cast; rw [hab]; ring⟩

/-- The square of an odd number is 1 modulo 8. -/
theorem sq_mod_eight_of_odd {x : ℕ} (h : x % 2 = 1) : x ^ 2 % 8 = 1 := by
  have h8 : x % 8 = 1 ∨ x % 8 = 3 ∨ x % 8 = 5 ∨ x % 8 = 7 := by omega
  rcases h8 with h | h | h | h <;> simp [Nat.pow_mod, h]

/-! ## Sums of squares of Loeschian numbers -/

/-- `n` is a sum of `k` squares of Loeschian numbers. Zero is allowed as a term. -/
def IsSumOfLoeschSq (k n : ℕ) : Prop :=
  ∃ l : List ℕ, l.length = k ∧ (∀ x ∈ l, IsLoeschian x) ∧ (l.map (· ^ 2)).sum = n

/-- "A sum of `k`" is "a sum of at most `k`": pad with zeros. -/
theorem IsSumOfLoeschSq.mono {k k' n : ℕ} (h : IsSumOfLoeschSq k n) (hk : k ≤ k') :
    IsSumOfLoeschSq k' n := by
  obtain ⟨l, hlen, hl, hsum⟩ := h
  refine ⟨l ++ List.replicate (k' - k) 0, by simp [hlen]; omega, ?_, ?_⟩
  · intro x hx
    rcases List.mem_append.mp hx with hx | hx
    · exact hl x hx
    · rw [List.eq_of_mem_replicate hx]
      exact isLoeschian_zero
  · simp [hsum]

/-- **The number of odd terms is the sum modulo 8.** -/
theorem sum_sq_mod_eight (l : List ℕ) (hl : ∀ x ∈ l, IsLoeschian x) :
    (l.map (· ^ 2)).sum % 8 = l.countP (fun x => x % 2 = 1) % 8 := by
  induction l with
  | nil => simp
  | cons x l ih =>
    have hx : IsLoeschian x := hl x (List.mem_cons_self ..)
    have ih' := ih fun y hy => hl y (List.mem_cons_of_mem _ hy)
    rw [List.map_cons, List.sum_cons, List.countP_cons]
    rcases Nat.mod_two_eq_zero_or_one x with h | h
    · obtain ⟨m, -, rfl⟩ := hx.four_of_even h
      have h16 : (4 * m) ^ 2 = 8 * (2 * m ^ 2) := by ring
      have hd : decide (4 * m % 2 = 1) = false := by simp [h]
      rw [hd, h16]
      simp only [Bool.false_eq_true, ↓reduceIte, add_zero]
      omega
    · have h1 := sq_mod_eight_of_odd h
      have hd : decide (x % 2 = 1) = true := by simp [h]
      rw [hd]
      simp only [↓reduceIte]
      omega

/-- With at most 7 terms and a sum divisible by 8, every term is even. -/
theorem all_even_of_mod_eight {l : List ℕ} (hl : ∀ x ∈ l, IsLoeschian x) (hlen : l.length ≤ 7)
    (h8 : (l.map (· ^ 2)).sum % 8 = 0) : ∀ x ∈ l, x % 2 = 0 := by
  have h := sum_sq_mod_eight l hl
  have hle : l.countP (fun x => x % 2 = 1) ≤ l.length := List.countP_le_length
  have h0 : l.countP (fun x => x % 2 = 1) = 0 := by omega
  intro x hx
  have hnot := (List.countP_eq_zero.mp h0) x hx
  simp only [decide_eq_true_eq] at hnot
  omega

/-- Dividing every term of a list of even Loeschian numbers by 4. -/
theorem quarter_list (l : List ℕ) (hl : ∀ x ∈ l, IsLoeschian x) (he : ∀ x ∈ l, x % 2 = 0) :
    ∃ l' : List ℕ, l'.length = l.length ∧ (∀ x ∈ l', IsLoeschian x) ∧
      16 * (l'.map (· ^ 2)).sum = (l.map (· ^ 2)).sum := by
  induction l with
  | nil => exact ⟨[], rfl, by simp, by simp⟩
  | cons x l ih =>
    obtain ⟨l', h1, h2, h3⟩ := ih (fun y hy => hl y (List.mem_cons_of_mem _ hy))
      (fun y hy => he y (List.mem_cons_of_mem _ hy))
    obtain ⟨m, hm, rfl⟩ := (hl x (List.mem_cons_self ..)).four_of_even
      (he x (List.mem_cons_self ..))
    refine ⟨m :: l', by simp [h1], ?_, ?_⟩
    · intro y hy
      rcases List.mem_cons.mp hy with rfl | hy
      · exact hm
      · exact h2 y hy
    · simp only [List.map_cons, List.sum_cons]
      rw [mul_add, h3]
      ring

/-- If `n` is a sum of `k`, so is `16 n`. -/
theorem IsSumOfLoeschSq.mul_sixteen {k n : ℕ} (h : IsSumOfLoeschSq k n) :
    IsSumOfLoeschSq k (16 * n) := by
  obtain ⟨l, hlen, hl, hsum⟩ := h
  refine ⟨l.map (4 * ·), by simp [hlen], ?_, ?_⟩
  · intro x hx
    obtain ⟨y, hy, rfl⟩ := List.mem_map.mp hx
    exact (hl y hy).four_mul
  · rw [← hsum]
    clear hsum hlen hl
    induction l with
    | nil => simp
    | cons x l ih =>
      simp only [List.map_cons, List.sum_cons] at ih ⊢
      rw [ih]
      ring

/-- **Descent.** For `k ≤ 7`, `16 n` is a sum of `k` squares of Loeschian numbers if and only if
`n` is. -/
theorem sixteen_mul_iff {k n : ℕ} (hk : k ≤ 7) :
    IsSumOfLoeschSq k (16 * n) ↔ IsSumOfLoeschSq k n := by
  refine ⟨?_, IsSumOfLoeschSq.mul_sixteen⟩
  rintro ⟨l, hlen, hl, hsum⟩
  have hev := all_even_of_mod_eight hl (by omega) (by omega)
  obtain ⟨l', h1, h2, h3⟩ := quarter_list l hl hev
  exact ⟨l', by omega, h2, by omega⟩

/-- The same for `16^j n`. -/
theorem pow_sixteen_mul_iff {k n : ℕ} (hk : k ≤ 7) (j : ℕ) :
    IsSumOfLoeschSq k (16 ^ j * n) ↔ IsSumOfLoeschSq k n := by
  induction j with
  | zero => simp
  | succ j ih => rw [pow_succ, mul_comm (16 ^ j) 16, mul_assoc, sixteen_mul_iff hk, ih]

/-- A number `≡ 8 (mod 16)` is not a sum of 7 squares of Loeschian numbers. -/
theorem not_seven_of_mod_sixteen {n : ℕ} (hn : n % 16 = 8) : ¬ IsSumOfLoeschSq 7 n := by
  rintro ⟨l, hlen, hl, hsum⟩
  have hev := all_even_of_mod_eight hl (by omega) (by omega)
  obtain ⟨l', -, -, h3⟩ := quarter_list l hl hev
  omega

/-! ## The two sporadic numbers 121 and 137 -/

/-- A list of Loeschian numbers whose squares have sum at most 143 only has terms in
`{0, 1, 3, 4, 7, 9}`; `a, b, c, d, e` count the terms 1, 3, 4, 7, 9. -/
theorem counts_of_small (l : List ℕ) (hl : ∀ x ∈ l, IsLoeschian x)
    (hs : (l.map (· ^ 2)).sum ≤ 143) :
    ∃ a b c d e : ℕ, a + b + c + d + e ≤ l.length ∧
      (l.map (· ^ 2)).sum = a + 9 * b + 16 * c + 49 * d + 81 * e := by
  induction l with
  | nil => exact ⟨0, 0, 0, 0, 0, by simp, by simp⟩
  | cons x l ih =>
    simp only [List.map_cons, List.sum_cons] at hs ⊢
    have hx := hl x (List.mem_cons_self ..)
    obtain ⟨a, b, c, d, e, h1, h2⟩ := ih (fun y hy => hl y (List.mem_cons_of_mem _ hy))
      (by omega)
    have hx11 : x ≤ 11 := by
      by_contra hc
      have h12 : 12 ≤ x := by omega
      nlinarith
    have h3 := hx.mod_three_ne_two
    have h4 := hx.mod_four_ne_two
    rw [h2, List.length_cons]
    interval_cases x
    · exact ⟨a, b, c, d, e, by omega, by norm_num⟩
    · exact ⟨a + 1, b, c, d, e, by omega, by norm_num; omega⟩
    · omega
    · exact ⟨a, b + 1, c, d, e, by omega, by norm_num; omega⟩
    · exact ⟨a, b, c + 1, d, e, by omega, by norm_num; omega⟩
    · omega
    · omega
    · exact ⟨a, b, c, d + 1, e, by omega, by norm_num; omega⟩
    · omega
    · exact ⟨a, b, c, d, e + 1, by omega, by norm_num; omega⟩
    · omega
    · omega

/-- 137 is not a sum of 8 squares of Loeschian numbers. -/
theorem not_eight_137 : ¬ IsSumOfLoeschSq 8 137 := by
  rintro ⟨l, hlen, hl, hsum⟩
  obtain ⟨a, b, c, d, e, h1, h2⟩ := counts_of_small l hl (by omega)
  rw [hsum] at h2
  rw [hlen] at h1
  have he : e ≤ 1 := by omega
  have hd : d ≤ 2 := by omega
  have hc : c ≤ 8 := by omega
  interval_cases e <;> interval_cases d <;> interval_cases c <;> omega

/-- 137 is a sum of 9: `9² + 7² + 7 · 1²`. -/
theorem nine_137 : IsSumOfLoeschSq 9 137 := by
  refine ⟨[9, 7, 1, 1, 1, 1, 1, 1, 1], rfl, ?_, by norm_num⟩
  intro x hx
  simp only [List.mem_cons, List.not_mem_nil, or_false] at hx
  rcases hx with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
  exacts [isLoeschian_nine, isLoeschian_seven, isLoeschian_one, isLoeschian_one, isLoeschian_one,
    isLoeschian_one, isLoeschian_one, isLoeschian_one, isLoeschian_one]

/-- 121 is not a sum of 7 squares of Loeschian numbers. -/
theorem not_seven_121 : ¬ IsSumOfLoeschSq 7 121 := by
  rintro ⟨l, hlen, hl, hsum⟩
  obtain ⟨a, b, c, d, e, h1, h2⟩ := counts_of_small l hl (by omega)
  rw [hsum] at h2
  rw [hlen] at h1
  have he : e ≤ 1 := by omega
  have hd : d ≤ 2 := by omega
  have hc : c ≤ 7 := by omega
  interval_cases e <;> interval_cases d <;> interval_cases c <;> omega

/-- 121 is a sum of 8: `7 · 4² + 3²`. -/
theorem eight_121 : IsSumOfLoeschSq 8 121 := by
  refine ⟨[4, 4, 4, 4, 4, 4, 4, 3], rfl, ?_, by norm_num⟩
  intro x hx
  simp only [List.mem_cons, List.not_mem_nil, or_false] at hx
  rcases hx with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
  exacts [isLoeschian_four, isLoeschian_four, isLoeschian_four, isLoeschian_four,
    isLoeschian_four, isLoeschian_four, isLoeschian_four, isLoeschian_three]

/-- `16 · 137 = 2192` is a sum of 8: `43² + 13² + 9² + 9² + 3² + 1 + 1 + 1`. -/
theorem eight_2192 : IsSumOfLoeschSq 8 2192 := by
  refine ⟨[43, 13, 9, 9, 3, 1, 1, 1], rfl, ?_, by norm_num⟩
  intro x hx
  simp only [List.mem_cons, List.not_mem_nil, or_false] at hx
  rcases hx with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
  exacts [isLoeschian_forty_three, isLoeschian_thirteen, isLoeschian_nine, isLoeschian_nine,
    isLoeschian_three, isLoeschian_one, isLoeschian_one, isLoeschian_one]

/-! ## The three families -/

/-- **First family.** `16^j m` with `m ≡ 8 (mod 16)` is not a sum of 7. -/
theorem family_mod_sixteen (j : ℕ) {m : ℕ} (hm : m % 16 = 8) :
    ¬ IsSumOfLoeschSq 7 (16 ^ j * m) := by
  rw [pow_sixteen_mul_iff (le_refl 7)]
  exact not_seven_of_mod_sixteen hm

/-- **Second family.** `16^j · 121` is not a sum of 7 and is a sum of 8. -/
theorem family_121 (j : ℕ) :
    ¬ IsSumOfLoeschSq 7 (16 ^ j * 121) ∧ IsSumOfLoeschSq 8 (16 ^ j * 121) := by
  refine ⟨by rw [pow_sixteen_mul_iff (le_refl 7)]; exact not_seven_121, ?_⟩
  induction j with
  | zero => simpa using eight_121
  | succ j ih =>
    rw [pow_succ, mul_comm (16 ^ j) 16, mul_assoc]
    exact ih.mul_sixteen

/-- **Third family.** `16^j · 137` is not a sum of 7, and `16^(j+1) · 137` is a sum of 8. -/
theorem family_137 (j : ℕ) :
    ¬ IsSumOfLoeschSq 7 (16 ^ j * 137) ∧ IsSumOfLoeschSq 8 (16 ^ (j + 1) * 137) := by
  refine ⟨?_, ?_⟩
  · rw [pow_sixteen_mul_iff (le_refl 7)]
    exact fun h => not_eight_137 (h.mono (by norm_num))
  · induction j with
    | zero => simpa using eight_2192
    | succ j ih =>
      rw [pow_succ, mul_comm (16 ^ (j + 1)) 16, mul_assoc]
      exact ih.mul_sixteen

/-- The link with fourth powers in Ramanujan's letter. -/
theorem two_mul_sq_eq_fourth_powers (a b : ℤ) :
    2 * (a ^ 2 + a * b + b ^ 2) ^ 2 = a ^ 4 + b ^ 4 + (a + b) ^ 4 := by
  ring

end DualScale.Elenchus.Autoresearch.H76
