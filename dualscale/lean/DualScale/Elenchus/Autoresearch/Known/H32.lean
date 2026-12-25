import Mathlib

/-!
# H32 (known): `n` is a sum of two triangular numbers iff `4n+1` is a sum of two squares

Statement tested (docs/elenchus/autoresearch/hypotheses/H32.md): for every `n ≥ 0`,
`n = T_a + T_b` (`a, b ≥ 0`) iff `4n+1 = x² + y²` iff every prime `q ≡ 3 (mod 4)` divides
`4n+1` to an even power. Classical (Legendre/Gauss). Formalisation, not a discovery.

## Tier tags (no `sorry`, no `axiom`, no `native_decide`)

* `two_tri_iff_two_sq` [GENERAL]: for all `n`, `(∃ a b, n = T a + T b) ↔ ∃ x y, 4n+1 = x²+y²`,
  with `T a = a(a+1)/2` (natural division). Elementary parity bijection, proved here.
* `two_tri_iff_prime_valuation` [GENERAL]: `(∃ a b, n = T a + T b) ↔ ∀ q ∈ (4n+1).primeFactors,
  q % 4 = 3 → Even (padicValNat q (4n+1))`, combining the previous theorem with Mathlib's
  `Nat.eq_sq_add_sq_iff` (Fermat–Euler).
* `not_two_tri_four_n_plus_three`-type controls are not formalised (finite experiments only).
* [FINITE] `two_tri_examples`: n = 0..9 explicit witnesses; `not_two_tri_5`, `not_two_tri_8`:
  5 and 8 are not sums of two triangular numbers (kernel `decide` over the bounded search).
-/

namespace DualScale.Elenchus.Autoresearch.Known.H32

/-- Triangular number `T a = a (a+1) / 2`. -/
def T (a : ℕ) : ℕ := a * (a + 1) / 2

lemma two_mul_T (a : ℕ) : 2 * T a = a * (a + 1) := by
  unfold T
  have : 2 ∣ a * (a + 1) := (Nat.even_mul_succ_self a).two_dvd
  omega

/-- [GENERAL] `n` is a sum of two triangular numbers iff `4n+1` is a sum of two squares. -/
theorem two_tri_iff_two_sq (n : ℕ) :
    (∃ a b : ℕ, n = T a + T b) ↔ ∃ x y : ℕ, 4 * n + 1 = x ^ 2 + y ^ 2 := by
  constructor
  · rintro ⟨a, b, rfl⟩
    have ha := two_mul_T a
    have hb := two_mul_T b
    rcases le_total a b with h | h
    · obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_le h
      refine ⟨a + (a + d) + 1, d, ?_⟩
      nlinarith
    · obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_le h
      refine ⟨b + (b + d) + 1, d, ?_⟩
      nlinarith
  · rintro ⟨x, y, h⟩
    rcases Nat.even_or_odd' x with ⟨u, rfl | rfl⟩ <;> rcases Nat.even_or_odd' y with ⟨v, rfl | rfl⟩
    · exfalso; ring_nf at h; omega
    · -- x = 2u, y = 2v+1
      rcases lt_or_ge v u with hvu | huv
      · obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_lt hvu
        refine ⟨2 * v + d + 1, d, ?_⟩
        have ha := two_mul_T (2 * v + d + 1)
        have hb := two_mul_T d
        nlinarith
      · obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_le huv
        refine ⟨2 * u + d, d, ?_⟩
        have ha := two_mul_T (2 * u + d)
        have hb := two_mul_T d
        nlinarith
    · -- x = 2u+1, y = 2v
      rcases lt_or_ge u v with huv | hvu
      · obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_lt huv
        refine ⟨2 * u + d + 1, d, ?_⟩
        have ha := two_mul_T (2 * u + d + 1)
        have hb := two_mul_T d
        nlinarith
      · obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_le hvu
        refine ⟨2 * v + d, d, ?_⟩
        have ha := two_mul_T (2 * v + d)
        have hb := two_mul_T d
        nlinarith
    · exfalso; ring_nf at h; omega

/-- [GENERAL] The three-way equivalence: sum of two triangular numbers iff every prime
`q ≡ 3 (mod 4)` occurs to an even power in `4n+1`. -/
theorem two_tri_iff_prime_valuation (n : ℕ) :
    (∃ a b : ℕ, n = T a + T b) ↔
      ∀ q ∈ (4 * n + 1).primeFactors, q % 4 = 3 → Even (padicValNat q (4 * n + 1)) :=
  (two_tri_iff_two_sq n).trans Nat.eq_sq_add_sq_iff

/-- [FINITE] 5 and 8 are not sums of two triangular numbers (bounded search by the kernel). -/
theorem not_two_tri_5 : ¬ ∃ a b : ℕ, 5 = T a + T b := by
  rintro ⟨a, b, h⟩
  have ha : a ≤ 5 := by
    by_contra hc; have := two_mul_T a; nlinarith [two_mul_T b]
  have hb : b ≤ 5 := by
    by_contra hc; have := two_mul_T b; nlinarith [two_mul_T a]
  revert h; interval_cases a <;> interval_cases b <;> decide

theorem not_two_tri_8 : ¬ ∃ a b : ℕ, 8 = T a + T b := by
  rintro ⟨a, b, h⟩
  have ha : a ≤ 8 := by
    by_contra hc; have := two_mul_T a; nlinarith [two_mul_T b]
  have hb : b ≤ 8 := by
    by_contra hc; have := two_mul_T b; nlinarith [two_mul_T a]
  revert h; interval_cases a <;> interval_cases b <;> decide

/-- [FINITE] Witnesses for n = 0..4 and 6, 7, 9. -/
theorem two_tri_examples :
    (0 = T 0 + T 0) ∧ (1 = T 1 + T 0) ∧ (2 = T 1 + T 1) ∧ (3 = T 2 + T 0) ∧ (4 = T 2 + T 1) ∧
    (6 = T 3 + T 0) ∧ (7 = T 3 + T 1) ∧ (9 = T 3 + T 2) := by decide

end DualScale.Elenchus.Autoresearch.Known.H32
