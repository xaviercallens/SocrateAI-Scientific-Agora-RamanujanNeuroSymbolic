import Mathlib

/-!
# H33 (known): `n` is a sum of three triangular numbers iff `8n+3` is a sum of three squares

Statement tested (docs/elenchus/autoresearch/hypotheses/H33.md): for every `n ≥ 0`,
`n = T_a + T_b + T_c` iff `8n+3 = x² + y² + z²`, and in every such representation `x, y, z` are odd;
(with Legendre/Gauss both sides hold for all `n`). Classical. Formalisation, not a discovery.

## Tier tags (no `sorry`, no `axiom`, no `native_decide`)

* `sq_mod_eight` [GENERAL]: squares are `0, 1, 4` modulo 8, and `x² ≡ 1 (mod 8)` iff `x` is odd.
* `odd_of_sq_sum_eq_three_mod_eight` [GENERAL]: if `x²+y²+z² ≡ 3 (mod 8)` then `x, y, z` are odd.
* `three_tri_iff_three_sq` [GENERAL]: for every `n`,
  `(∃ a b c, n = T a + T b + T c) ↔ ∃ x y z, 8n+3 = x²+y²+z²`, `T a = a(a+1)/2`.
* `three_sq_forces_odd` [GENERAL]: any representation `8n+3 = x²+y²+z²` has `x, y, z` odd.
* `three_tri_upto_100` [FINITE]: every `n < 100` is a sum of three triangular numbers
  (explicit bounded search, kernel `decide`). This is the finite shadow of Gauss's Eureka theorem.

## Not formalised

* [NOT FORMALISED] "Both sides hold for every `n`" (Gauss's Eureka theorem = Legendre's
  three-squares theorem for `8n+3`): Mathlib has no three-squares theorem (searched by name in
  Mathlib/NumberTheory, no `ThreeSquares`/`sum_three_sq` file). Only the equivalence and the
  finite range above are proved; the all-`n` representability is NOT claimed here.
-/

namespace DualScale.Elenchus.Autoresearch.Known.H33

/-- Triangular number `T a = a (a+1) / 2`. -/
def T (a : ℕ) : ℕ := a * (a + 1) / 2

lemma two_mul_T (a : ℕ) : 2 * T a = a * (a + 1) := by
  unfold T
  have : 2 ∣ a * (a + 1) := (Nat.even_mul_succ_self a).two_dvd
  omega

/-- [GENERAL] Squares modulo 8. -/
theorem sq_mod_eight (x : ℕ) :
    (x % 2 = 1 ∧ x ^ 2 % 8 = 1) ∨ (x % 2 = 0 ∧ (x ^ 2 % 8 = 0 ∨ x ^ 2 % 8 = 4)) := by
  have h : x % 8 < 8 := Nat.mod_lt _ (by norm_num)
  have h2 : x ^ 2 % 8 = (x % 8) ^ 2 % 8 := Nat.pow_mod x 2 8
  have h3 : x % 2 = (x % 8) % 2 := by omega
  rw [h2, h3]
  interval_cases (x % 8) <;> simp

/-- [GENERAL] If `x²+y²+z² ≡ 3 (mod 8)`, then `x`, `y`, `z` are all odd. -/
theorem odd_of_sq_sum_eq_three_mod_eight (x y z : ℕ) (h : (x ^ 2 + y ^ 2 + z ^ 2) % 8 = 3) :
    x % 2 = 1 ∧ y % 2 = 1 ∧ z % 2 = 1 := by
  rcases sq_mod_eight x with ⟨hx, hx'⟩ | ⟨hx, hx'⟩ <;>
  rcases sq_mod_eight y with ⟨hy, hy'⟩ | ⟨hy, hy'⟩ <;>
  rcases sq_mod_eight z with ⟨hz, hz'⟩ | ⟨hz, hz'⟩ <;>
  first | omega | (exfalso; omega)

/-- [GENERAL] Every representation of `8n+3` as a sum of three squares uses odd numbers. -/
theorem three_sq_forces_odd (n x y z : ℕ) (h : 8 * n + 3 = x ^ 2 + y ^ 2 + z ^ 2) :
    x % 2 = 1 ∧ y % 2 = 1 ∧ z % 2 = 1 :=
  odd_of_sq_sum_eq_three_mod_eight x y z (by omega)

/-- [GENERAL] `n` is a sum of three triangular numbers iff `8n+3` is a sum of three squares. -/
theorem three_tri_iff_three_sq (n : ℕ) :
    (∃ a b c : ℕ, n = T a + T b + T c) ↔ ∃ x y z : ℕ, 8 * n + 3 = x ^ 2 + y ^ 2 + z ^ 2 := by
  constructor
  · rintro ⟨a, b, c, rfl⟩
    refine ⟨2 * a + 1, 2 * b + 1, 2 * c + 1, ?_⟩
    have ha := two_mul_T a
    have hb := two_mul_T b
    have hc := two_mul_T c
    nlinarith
  · rintro ⟨x, y, z, h⟩
    obtain ⟨hx, hy, hz⟩ := three_sq_forces_odd n x y z h
    obtain ⟨a, rfl⟩ : ∃ a, x = 2 * a + 1 := ⟨x / 2, by omega⟩
    obtain ⟨b, rfl⟩ : ∃ b, y = 2 * b + 1 := ⟨y / 2, by omega⟩
    obtain ⟨c, rfl⟩ : ∃ c, z = 2 * c + 1 := ⟨z / 2, by omega⟩
    refine ⟨a, b, c, ?_⟩
    have ha := two_mul_T a
    have hb := two_mul_T b
    have hc := two_mul_T c
    nlinarith

/-- Bounded-search checker: is `n` a sum of three triangular numbers with parts `≤ n`? -/
def isSum3 (n : ℕ) : Bool :=
  (List.range (n + 1)).any fun a => (List.range (n + 1)).any fun b =>
    (List.range (n + 1)).any fun c => n == T a + T b + T c

/-- [FINITE] Every `n < 100` is a sum of three triangular numbers (kernel-checked search). -/
theorem three_tri_upto_100 : ∀ n < 100, ∃ a b c : ℕ, n = T a + T b + T c := by
  have hall : ((List.range 100).all isSum3) = true := by decide +kernel
  intro n hn
  have h1 : isSum3 n = true := by
    have := List.all_eq_true.mp hall n (List.mem_range.mpr hn)
    exact this
  simp only [isSum3, List.any_eq_true, List.mem_range, beq_iff_eq] at h1
  obtain ⟨a, _, b, _, c, _, h⟩ := h1
  exact ⟨a, b, c, h⟩

end DualScale.Elenchus.Autoresearch.Known.H33
