import Mathlib.Tactic

/-!
# H19 (known): Zagier-box search for integral Apery-like recurrences

Statement tested (`docs/elenchus/autoresearch/hypotheses/H19.md`): for the recurrence
`(n+1)^2 u_{n+1} = (A n^2 + A n + λ) u_n - B n^2 u_{n-1}`, `u_{-1} = 0`, `u_0 = 1`, in the box
`1 ≤ A ≤ 30`, `|B| ≤ 150`, `1 ≤ λ ≤ 12`, the triples with `B ≠ 0` and `u_0..u_40` integral are, up to
scaling `(A,B,λ) ↦ (cA, c²B, cλ)`, exactly Zagier's six sporadic triples
`(7,-8,2) (9,27,3) (10,9,3) (11,-1,3) (12,32,4) (17,72,6)` and the degenerate family `A² = 4B`.
Literature: Zagier 2009 (known); formalisation of a known list, not a discovery.

The sequence is defined over `ℚ` by `uQp` (a pair `(u_{n-1}, u_n)`), and `Valid` is the
divisibility test that the integer algorithm `uZ` performs (`valid_iff_integral` links the two).

## Tiers

* `valid_iff_integral` `[GENERAL]`: for every `A B l : ℤ` and every `N`, `Valid N` iff
  `u_0 .. u_N` are all integers (bridge between the integer algorithm and the `ℚ` recurrence).
* `box_hits_eq` `[FINITE]`: kernel-checked exhaustive search of the box (`1 ≤ A ≤ 30`,
  `-150 ≤ B ≤ 150`, `B ≠ 0`, `1 ≤ λ ≤ 12`; 108 000 triples): the integral-to-`u_40` triples are exactly
  the explicit list of 31 triples `hitsList`.
* `box_integral_iff` `[FINITE]`: corollary in terms of `ℚ`-integrality (membership in `hitsList`).
* `hits_valid_150` `[FINITE]`: all 31 survive to `u_150`.
* `hits_classified` `[FINITE]`: every one of the 31 triples is degenerate (`A² = 4B`) or
  `c`-times one of the six Zagier triples.
* `zagier_six_mem`, `controls_break` `[FINITE]`: the six are among the hits; shifting `λ` by `+1` or `B`
  by `+1` destroys integrality to `u_40` for each of them.
* `degenerate_m0/m1/m2_integral` `[GENERAL]`: for `(A,B) = (2,1)` and `λ = 1, 3, 7` (that is
  `λ = m²+m+1`, `m = 0,1,2`), `u_n` is the polynomial `1`, `2n+1`, `3n²+3n+1` (`= ∑_k C(m,k)C(m+k,k)C(n,k)`),
  proved for ALL `n`, hence integral for all `n`.

## Not proved (`[NOT FORMALISED]`)

* All-`n` integrality of the six sporadic solutions (Zagier / Almkvist-Zudilin: needs modular
  parametrisation or explicit binomial sums and a creative-telescoping certificate).
* Anything outside the box; completeness of Zagier's list in general (an open-ended classification).
* The general degenerate family `λ = m²+m+1` for all `m` (WZ-type identity; only `m ≤ 2` here).
* "Up to scaling exactly the six": that is a statement about the box only, and is finite evidence.
-/

namespace DualScale.Elenchus.Autoresearch.Known.H19

/-- The recurrence over `ℚ`: the pair `(u_{n-1}, u_n)`. -/
def uQp (A B l : ℤ) : ℕ → ℚ × ℚ
  | 0 => (0, 1)
  | n + 1 =>
    match uQp A B l n with
    | (p, c) =>
      (c, (((A : ℚ) * (n : ℚ) ^ 2 + A * n + l) * c - B * (n : ℚ) ^ 2 * p) / ((n : ℚ) + 1) ^ 2)

/-- The same recurrence in `ℤ` with truncating division. -/
def uZ (A B l : ℤ) : ℕ → ℤ × ℤ
  | 0 => (0, 1)
  | n + 1 =>
    match uZ A B l n with
    | (p, c) => (c, ((A * (n : ℤ) ^ 2 + A * n + l) * c - B * (n : ℤ) ^ 2 * p) / ((n : ℤ) + 1) ^ 2)

/-- Divisibility test of step `n`. -/
def okStep (A B l : ℤ) (n : ℕ) : Bool :=
  match uZ A B l n with
  | (p, c) => decide ((((n : ℤ) + 1) ^ 2) ∣ ((A * (n : ℤ) ^ 2 + A * n + l) * c - B * (n : ℤ) ^ 2 * p))

/-- `u_0 .. u_N` are integers (as seen by the integer algorithm). -/
def Valid (A B l : ℤ) (N : ℕ) : Prop := ∀ n < N, okStep A B l n = true


instance (A B l : ℤ) (N : ℕ) : Decidable (Valid A B l N) := by unfold Valid; infer_instance

private lemma rhs_cast (A B l : ℤ) (n : ℕ) (p c : ℤ) :
    (((A * (n : ℤ) ^ 2 + A * n + l) * c - B * (n : ℤ) ^ 2 * p : ℤ) : ℚ)
      = ((A : ℚ) * (n : ℚ) ^ 2 + A * n + l) * c - B * (n : ℚ) ^ 2 * p := by
  push_cast; ring

theorem valid_succ (A B l : ℤ) (N : ℕ) :
    Valid A B l (N + 1) ↔ Valid A B l N ∧ okStep A B l N = true := by
  unfold Valid
  constructor
  · intro h; exact ⟨fun n hn => h n (by omega), h N (by omega)⟩
  · rintro ⟨h1, h2⟩ n hn
    rcases Nat.lt_succ_iff_lt_or_eq.mp hn with h | h
    · exact h1 n h
    · subst h; exact h2

private lemma okStep_iff (A B l : ℤ) (n : ℕ) :
    okStep A B l n = true ↔
      (((n : ℤ) + 1) ^ 2) ∣ ((A * (n : ℤ) ^ 2 + A * n + l) * (uZ A B l n).2
        - B * (n : ℤ) ^ 2 * (uZ A B l n).1) := by
  unfold okStep
  cases h : uZ A B l n with
  | mk p c => simp [h]

/-- If `Valid N`, the `ℚ` sequence and the `ℤ` algorithm agree up to `N`. -/
theorem agree_of_valid (A B l : ℤ) :
    ∀ N, Valid A B l N → ∀ n ≤ N,
      (uQp A B l n).1 = ((uZ A B l n).1 : ℚ) ∧ (uQp A B l n).2 = ((uZ A B l n).2 : ℚ) := by
  intro N
  induction N with
  | zero => intro _ n hn; obtain rfl : n = 0 := by omega
            simp [uQp, uZ]
  | succ N ih =>
    intro hv n hn
    rw [valid_succ] at hv
    rcases Nat.lt_succ_iff_lt_or_eq.mp (Nat.lt_succ_of_le hn) with h | h
    · exact ih hv.1 n (by omega)
    · subst h
      have hag := ih hv.1 N le_rfl
      have hd := (okStep_iff A B l N).mp hv.2
      obtain ⟨k, hk⟩ := hd
      have hne : ((N : ℚ) + 1) ^ 2 ≠ 0 := by positivity
      have e1 : uQp A B l (N + 1) = ((uQp A B l N).2,
          (((A : ℚ) * (N : ℚ) ^ 2 + A * N + l) * (uQp A B l N).2
            - B * (N : ℚ) ^ 2 * (uQp A B l N).1) / ((N : ℚ) + 1) ^ 2) := by simp [uQp]
      have e2 : uZ A B l (N + 1) = ((uZ A B l N).2,
          ((A * (N : ℤ) ^ 2 + A * N + l) * (uZ A B l N).2
            - B * (N : ℤ) ^ 2 * (uZ A B l N).1) / ((N : ℤ) + 1) ^ 2) := by simp [uZ]
      rw [e1, e2]
      refine ⟨hag.2, ?_⟩
      simp only
      rw [hag.1, hag.2, hk, Int.mul_ediv_cancel_left _ (by positivity)]
      have := rhs_cast A B l N (uZ A B l N).1 (uZ A B l N).2
      rw [hk] at this
      push_cast at this ⊢
      rw [← this]
      field_simp

theorem valid_iff_integral (A B l : ℤ) (N : ℕ) :
    Valid A B l N ↔ ∀ n ≤ N, ∃ z : ℤ, (uQp A B l n).2 = z := by
  constructor
  · intro hv n hn
    exact ⟨(uZ A B l n).2, (agree_of_valid A B l N hv n hn).2⟩
  · induction N with
    | zero => intro _; intro n hn; omega
    | succ N ih =>
      intro h
      have hN : Valid A B l N := ih (fun n hn => h n (by omega))
      rw [valid_succ]
      refine ⟨hN, ?_⟩
      rw [okStep_iff]
      obtain ⟨z, hz⟩ := h (N + 1) le_rfl
      have hag := agree_of_valid A B l N hN N le_rfl
      have e1 : uQp A B l (N + 1) = ((uQp A B l N).2,
          (((A : ℚ) * (N : ℚ) ^ 2 + A * N + l) * (uQp A B l N).2
            - B * (N : ℚ) ^ 2 * (uQp A B l N).1) / ((N : ℚ) + 1) ^ 2) := by simp [uQp]
      rw [e1] at hz
      simp only at hz
      rw [hag.1, hag.2] at hz
      have hne : ((N : ℚ) + 1) ^ 2 ≠ 0 := by positivity
      have h2 : ((A : ℚ) * (N : ℚ) ^ 2 + A * N + l) * ((uZ A B l N).2 : ℚ)
            - B * (N : ℚ) ^ 2 * ((uZ A B l N).1 : ℚ) = z * ((N : ℚ) + 1) ^ 2 := by
        field_simp at hz; linarith
      have h3 : (A * (N : ℤ) ^ 2 + A * N + l) * (uZ A B l N).2
            - B * (N : ℤ) ^ 2 * (uZ A B l N).1 = z * ((N : ℤ) + 1) ^ 2 := by
        have := rhs_cast A B l N (uZ A B l N).1 (uZ A B l N).2
        exact_mod_cast (this.trans h2)
      exact ⟨z, by rw [h3]; ring⟩

/-! ## The exhaustive box search -/

/-- Box triples (with `B ≠ 0`) integral to `u_40`, listed in order of `(A, B, λ)`. -/
def hitsList : List (ℤ × ℤ × ℤ) :=
  [(2, 1, 1), (2, 1, 3), (2, 1, 7), (4, 4, 2), (4, 4, 6), (6, 9, 3), (6, 9, 9), (7, -8, 2),
   (8, 16, 4), (8, 16, 12), (9, 27, 3), (10, 9, 3), (10, 25, 5), (11, -1, 3), (12, 32, 4),
   (12, 36, 6), (14, -32, 4), (14, 49, 7), (16, 64, 8), (17, 72, 6), (18, 81, 9), (18, 108, 6),
   (20, 36, 6), (20, 100, 10), (21, -72, 6), (22, -4, 6), (22, 121, 11), (24, 128, 8),
   (24, 144, 12), (28, -128, 8), (30, 81, 9)]

/-- The search itself (108 000 triples, early exit via the decidable `Valid`). -/
def searchBox : List (ℤ × ℤ × ℤ) :=
  (List.range 30).flatMap fun a =>
    (List.range 301).flatMap fun b =>
      (List.range 12).filterMap fun l =>
        let A : ℤ := (a : ℤ) + 1
        let B : ℤ := (b : ℤ) - 150
        let L : ℤ := (l : ℤ) + 1
        if B ≠ 0 ∧ Valid A B L 40 then some (A, B, L) else none

theorem box_hits_eq : searchBox = hitsList := by decide +kernel

theorem mem_searchBox (A B l : ℤ) :
    (A, B, l) ∈ searchBox ↔ (1 ≤ A ∧ A ≤ 30 ∧ -150 ≤ B ∧ B ≤ 150 ∧ B ≠ 0 ∧ 1 ≤ l ∧ l ≤ 12 ∧
      Valid A B l 40) := by
  simp only [searchBox, List.mem_flatMap, List.mem_range, List.mem_filterMap]
  constructor
  · rintro ⟨a, ha, b, hb, l', hl, h⟩
    split_ifs at h with hc
    · simp only [Option.some.injEq, Prod.mk.injEq] at h
      obtain ⟨rfl, rfl, rfl⟩ := h
      refine ⟨by omega, by omega, by omega, by omega, hc.1, by omega, by omega, hc.2⟩
  · rintro ⟨h1, h2, h3, h4, h5, h6, h7, h8⟩
    refine ⟨(A - 1).toNat, by omega, (B + 150).toNat, by omega, (l - 1).toNat, by omega, ?_⟩
    have e1 : (((A - 1).toNat : ℕ) : ℤ) + 1 = A := by omega
    have e2 : (((B + 150).toNat : ℕ) : ℤ) - 150 = B := by omega
    have e3 : (((l - 1).toNat : ℕ) : ℤ) + 1 = l := by omega
    simp only [e1, e2, e3]
    rw [if_pos ⟨h5, h8⟩]

/-- Box search result, in terms of `ℚ`-integrality of `u_0 .. u_40`. -/
theorem box_integral_iff (A B l : ℤ) (h1 : 1 ≤ A) (h2 : A ≤ 30) (h3 : -150 ≤ B) (h4 : B ≤ 150)
    (h5 : B ≠ 0) (h6 : 1 ≤ l) (h7 : l ≤ 12) :
    (∀ n ≤ 40, ∃ z : ℤ, (uQp A B l n).2 = z) ↔ (A, B, l) ∈ hitsList := by
  rw [← valid_iff_integral, ← box_hits_eq, mem_searchBox]
  exact ⟨fun h => ⟨h1, h2, h3, h4, h5, h6, h7, h⟩, fun h => h.2.2.2.2.2.2.2⟩

theorem hits_valid_150 : ∀ t ∈ hitsList, Valid t.1 t.2.1 t.2.2 150 := by decide +kernel

/-- `t` is degenerate or a `c`-multiple of one of the six sporadic triples. -/
def Classified (t : ℤ × ℤ × ℤ) : Prop :=
  t.1 ^ 2 = 4 * t.2.1 ∨
  ∃ c ∈ Finset.Icc (1 : ℤ) 6, ∃ z ∈ ([(7, -8, 2), (9, 27, 3), (10, 9, 3), (11, -1, 3), (12, 32, 4),
      (17, 72, 6)] : List (ℤ × ℤ × ℤ)), t = (c * z.1, c ^ 2 * z.2.1, c * z.2.2)

instance : DecidablePred Classified := fun t => by unfold Classified; infer_instance

theorem hits_classified : ∀ t ∈ hitsList, Classified t := by decide +kernel

theorem zagier_six_mem : ∀ t ∈ ([(7, -8, 2), (9, 27, 3), (10, 9, 3), (11, -1, 3), (12, 32, 4),
      (17, 72, 6)] : List (ℤ × ℤ × ℤ)), t ∈ hitsList := by decide +kernel

/-- Controls: shifting `λ` or `B` by one destroys integrality to `u_40` for each sporadic triple. -/
theorem controls_break : ∀ t ∈ ([(7, -8, 2), (9, 27, 3), (10, 9, 3), (11, -1, 3), (12, 32, 4),
      (17, 72, 6)] : List (ℤ × ℤ × ℤ)),
    ¬ Valid t.1 t.2.1 (t.2.2 + 1) 40 ∧ ¬ Valid t.1 (t.2.1 + 1) t.2.2 40 := by decide +kernel

/-! ## Degenerate family `A = 2, B = 1`: polynomial solutions for all `n` -/

private lemma poly_sol (A B l : ℤ) (P : ℚ → ℚ)
    (h0 : P 0 = 1) (h1 : P 1 = l)
    (hrec : ∀ x : ℚ, (x + 2) ^ 2 * P (x + 2) =
      ((A : ℚ) * (x + 1) ^ 2 + A * (x + 1) + l) * P (x + 1) - B * (x + 1) ^ 2 * P x) :
    ∀ n : ℕ, (uQp A B l (n + 1)).1 = P n ∧ (uQp A B l (n + 1)).2 = P (n + 1) := by
  intro n
  induction n with
  | zero => simp [uQp, h0, h1]
  | succ n ih =>
    have e1 : uQp A B l (n + 1 + 1) = ((uQp A B l (n + 1)).2,
          (((A : ℚ) * ((n + 1 : ℕ) : ℚ) ^ 2 + A * ((n + 1 : ℕ) : ℚ) + l) * (uQp A B l (n + 1)).2
            - B * ((n + 1 : ℕ) : ℚ) ^ 2 * (uQp A B l (n + 1)).1) / (((n + 1 : ℕ) : ℚ) + 1) ^ 2) := by
      simp [uQp]
    rw [e1]
    simp only
    rw [ih.1, ih.2]
    refine ⟨rfl, ?_⟩
    have := hrec (n : ℚ)
    push_cast
    have hne : ((n : ℚ) + 1 + 1) ^ 2 ≠ 0 := by positivity
    field_simp
    have e : (n : ℚ) + 1 + 1 = n + 2 := by ring
    rw [e]
    linarith [this]

theorem degenerate_m0_integral : ∀ n : ℕ, ∃ z : ℤ, (uQp 2 1 1 n).2 = z := by
  intro n
  cases n with
  | zero => exact ⟨1, by simp [uQp]⟩
  | succ n =>
    have := (poly_sol 2 1 1 (fun _ => 1) (by simp) (by simp) (by intro x; push_cast; ring) n).2
    exact ⟨1, by rw [this]; simp⟩

theorem degenerate_m1_integral : ∀ n : ℕ, ∃ z : ℤ, (uQp 2 1 3 n).2 = z := by
  intro n
  cases n with
  | zero => exact ⟨1, by simp [uQp]⟩
  | succ n =>
    have := (poly_sol 2 1 3 (fun x => 2 * x + 1) (by simp) (by norm_num)
      (by intro x; push_cast; ring) n).2
    exact ⟨2 * ((n : ℤ) + 1) + 1, by rw [this]; push_cast; ring⟩

theorem degenerate_m2_integral : ∀ n : ℕ, ∃ z : ℤ, (uQp 2 1 7 n).2 = z := by
  intro n
  cases n with
  | zero => exact ⟨1, by simp [uQp]⟩
  | succ n =>
    have := (poly_sol 2 1 7 (fun x => 3 * x ^ 2 + 3 * x + 1) (by simp) (by norm_num)
      (by intro x; push_cast; ring) n).2
    exact ⟨3 * ((n : ℤ) + 1) ^ 2 + 3 * ((n : ℤ) + 1) + 1, by rw [this]; push_cast; ring⟩

end DualScale.Elenchus.Autoresearch.Known.H19
