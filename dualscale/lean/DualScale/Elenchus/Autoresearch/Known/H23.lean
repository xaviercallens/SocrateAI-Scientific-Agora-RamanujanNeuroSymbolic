import DualScale.Elenchus.LostNotebook.RogersRamanujan

/-!
# H23: Schur polynomials at `q = -1` are Fibonacci numbers with halved index

Statement tested (`docs/elenchus/autoresearch/hypotheses/H23.md`):
`L0(-1,2m+1) = F_{m+1}`, `L0(-1,2m+2) = F_m` (and `L0(-1,0) = 1`), `L1(-1,2m+1) = F_{m+2}`,
`L1(-1,2m) = F_m`; in particular `Φ₂ = X+1` divides `L0(X,M)` only for `M = 2`.
Status: known / trivial consequence of the recurrence (OEIS A051792). Formalisation, not discovery.
`L0`, `L1` are Schur's polynomials of `LostNotebook/RogersRamanujan.lean`.

## Tier tags (all `ℤ`-valued, no `sorry`, no new axiom)

* `L0_neg_one_odd`  **[GENERAL]**: `L0 (-1) (2m+1) = Nat.fib (m+1)` for all `m`.
* `L0_neg_one_even` **[GENERAL]**: `L0 (-1) (2m+2) = Nat.fib m` for all `m`; `L0_neg_one_zero`: `L0 (-1) 0 = 1`.
* `L1_neg_one_even` **[GENERAL]**: `L1 (-1) (2m) = Nat.fib m`.
* `L1_neg_one_odd`  **[GENERAL]**: `L1 (-1) (2m+1) = Nat.fib (m+2)`.
* `L0_neg_one_eq_zero_iff` **[GENERAL]**: `L0 (-1) M = 0 ↔ M = 2`.
* `X_add_one_dvd_L0_iff` **[GENERAL]**: in `ℤ[X]`, `(X+1) ∣ L0 X M ↔ M = 2`
  (via the ring homomorphism `eval (-1)`, `gb`/`L0` commute with ring homs).
-/

namespace DualScale.Elenchus.Autoresearch.Known.H23

open DualScale.Elenchus.LostNotebook.RogersRamanujan Finset

theorem L0_zero' {R : Type*} [CommRing R] (b : R) : L0 b 0 = 1 := by simp [L0]
theorem L0_one' {R : Type*} [CommRing R] (b : R) : L0 b 1 = 1 := by simp [L0, sum_range_succ]
theorem L1_zero' {R : Type*} [CommRing R] (b : R) : L1 b 0 = 0 := by simp [L1]
theorem L1_one' {R : Type*} [CommRing R] (b : R) : L1 b 1 = 1 := by simp [L1]

theorem L0_neg_one_zero : L0 (-1 : ℤ) 0 = 1 := L0_zero' _

private theorem L0_aux (m : ℕ) :
    L0 (-1 : ℤ) (2 * m + 1) = Nat.fib (m + 1) ∧ L0 (-1 : ℤ) (2 * m + 2) = Nat.fib m := by
  induction m with
  | zero =>
    have h1 : L0 (-1 : ℤ) 1 = 1 := L0_one' _
    refine ⟨by simpa using h1, ?_⟩
    have := L0_rec (-1 : ℤ) 0
    simp only [zero_add, L0_zero', h1] at this
    simpa using this
  | succ m ih =>
    obtain ⟨h1, h2⟩ := ih
    have e1 := L0_rec (-1 : ℤ) (2 * m + 1)
    have e2 := L0_rec (-1 : ℤ) (2 * m + 2)
    have p1 : (-1 : ℤ) ^ (2 * m + 1 + 1) = 1 := by
      rw [show 2 * m + 1 + 1 = 2 * (m + 1) by ring, pow_mul]; simp
    have p2 : (-1 : ℤ) ^ (2 * m + 2 + 1) = -1 := by
      rw [pow_succ, show 2 * m + 2 = 2 * (m + 1) by ring, pow_mul]; simp
    rw [p1, h1, show 2 * m + 1 + 2 = 2 * (m + 1) + 1 by ring,
      show 2 * m + 1 + 1 = 2 * m + 2 by ring, h2] at e1
    rw [p2, show 2 * m + 2 + 2 = 2 * (m + 1) + 2 by ring,
      show 2 * m + 2 + 1 = 2 * (m + 1) + 1 by ring, e1, h2] at e2
    refine ⟨?_, ?_⟩
    · rw [e1]; push_cast
      rw [show m + 1 + 1 = m + 2 by rfl, Nat.fib_add_two]; push_cast; ring
    · rw [e2]; push_cast
      rw [show m + 1 + 1 = m + 2 by rfl, Nat.fib_add_two]
      rw [show m + 1 = m + 1 from rfl]; push_cast; ring

/-- **[GENERAL]** -/
theorem L0_neg_one_odd (m : ℕ) : L0 (-1 : ℤ) (2 * m + 1) = Nat.fib (m + 1) := (L0_aux m).1
/-- **[GENERAL]** -/
theorem L0_neg_one_even (m : ℕ) : L0 (-1 : ℤ) (2 * m + 2) = Nat.fib m := (L0_aux m).2

private theorem L1_aux (m : ℕ) :
    L1 (-1 : ℤ) (2 * m) = Nat.fib m ∧ L1 (-1 : ℤ) (2 * m + 1) = Nat.fib (m + 2) := by
  induction m with
  | zero => exact ⟨by simpa using L1_zero' (-1 : ℤ), by simpa using L1_one' (-1 : ℤ)⟩
  | succ m ih =>
    obtain ⟨h1, h2⟩ := ih
    have e1 := L1_rec (-1 : ℤ) (2 * m)
    have e2 := L1_rec (-1 : ℤ) (2 * m + 1)
    have p1 : (-1 : ℤ) ^ (2 * m + 1) = -1 := by
      rw [pow_succ, pow_mul]; simp
    have p2 : (-1 : ℤ) ^ (2 * m + 1 + 1) = 1 := by
      rw [show 2 * m + 1 + 1 = 2 * (m + 1) by ring, pow_mul]; simp
    have hf1 : (Nat.fib (m + 2) : ℤ) = Nat.fib (m + 1) + Nat.fib m := by
      rw [Nat.fib_add_two]; push_cast; ring
    have hf2 : (Nat.fib (m + 3) : ℤ) = Nat.fib (m + 2) + Nat.fib (m + 1) := by
      rw [Nat.fib_add_two]; push_cast; ring
    have a1 : L1 (-1 : ℤ) (2 * m + 2) = Nat.fib (m + 1) := by
      rw [e1, p1, h1, show 2 * m + 1 = 2 * m + 1 from rfl, h2, hf1]; ring
    have a2 : L1 (-1 : ℤ) (2 * m + 1 + 2) = Nat.fib (m + 3) := by
      rw [e2, p2, show 2 * m + 1 + 1 = 2 * m + 2 by ring, a1, h2, hf2]; ring
    refine ⟨?_, ?_⟩
    · rw [show 2 * (m + 1) = 2 * m + 2 by ring, a1]
    · rw [show 2 * (m + 1) + 1 = 2 * m + 1 + 2 by ring, a2]

/-- **[GENERAL]** -/
theorem L1_neg_one_even (m : ℕ) : L1 (-1 : ℤ) (2 * m) = Nat.fib m := (L1_aux m).1
/-- **[GENERAL]** -/
theorem L1_neg_one_odd (m : ℕ) : L1 (-1 : ℤ) (2 * m + 1) = Nat.fib (m + 2) := (L1_aux m).2

/-- **[GENERAL]** `Φ₂`-divisibility criterion at the level of values: `L0(-1,M) = 0 ↔ M = 2`. -/
theorem L0_neg_one_eq_zero_iff (M : ℕ) : L0 (-1 : ℤ) M = 0 ↔ M = 2 := by
  obtain ⟨m, rfl | rfl⟩ := Nat.even_or_odd' M
  · cases m with
    | zero => simp [L0_neg_one_zero]
    | succ m =>
      rw [show 2 * (m + 1) = 2 * m + 2 by ring, L0_neg_one_even]
      constructor
      · intro h
        have : Nat.fib m = 0 := by exact_mod_cast h
        have := Nat.fib_eq_zero.mp this
        omega
      · intro h
        have : m = 0 := by omega
        subst this; simp
  · rw [L0_neg_one_odd]
    have := Nat.fib_pos.mpr (show 0 < m + 1 by omega)
    constructor
    · intro h; exfalso; have : Nat.fib (m + 1) = 0 := by exact_mod_cast h
      omega
    · intro h; omega

theorem gb_map {R S : Type*} [CommRing R] [CommRing S] (f : R →+* S) (b : R) :
    ∀ n k : ℕ, f (gb b n k) = gb (f b) n k
  | 0, 0 => by simp
  | 0, k + 1 => by simp
  | n + 1, 0 => by simp
  | n + 1, k + 1 => by
      rw [gb_succ_succ, gb_succ_succ, map_add, map_mul, map_pow, gb_map f b n k, gb_map f b n (k + 1)]

theorem L0_map {R S : Type*} [CommRing R] [CommRing S] (f : R →+* S) (b : R) (M : ℕ) :
    f (L0 b M) = L0 (f b) M := by
  simp [L0, map_sum, gb_map]

/-- **[GENERAL]** `Φ₂ = X + 1` divides Schur's `L0(X, M)` in `ℤ[X]` exactly for `M = 2`. -/
theorem X_add_one_dvd_L0_iff (M : ℕ) :
    ((Polynomial.X : Polynomial ℤ) + 1) ∣ L0 (Polynomial.X : Polynomial ℤ) M ↔ M = 2 := by
  have h : ((Polynomial.X : Polynomial ℤ) + 1) = Polynomial.X - Polynomial.C (-1) := by simp
  rw [h, Polynomial.dvd_iff_isRoot, Polynomial.IsRoot.def, ← L0_neg_one_eq_zero_iff]
  have := L0_map (Polynomial.evalRingHom (-1 : ℤ)) (Polynomial.X : Polynomial ℤ) M
  simpa using this

end DualScale.Elenchus.Autoresearch.Known.H23
