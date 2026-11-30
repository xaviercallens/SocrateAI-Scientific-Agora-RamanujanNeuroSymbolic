import Mathlib

/-!
# H21 (negative control): no congruence tau(n) = n^a sigma_b(n) modulo l, l in {11,...,31}

Source: docs/elenchus/autoresearch/hypotheses/H21.md, deep/H21.md, SELECTION_FINAL.md.
This is a KNOWN fact (Swinnerton-Dyer 1973, Serre; the exceptional primes of Delta are
2, 3, 5, 7, 23, 691; for 23 the shape is different). Nothing here is a discovery; the value
is that the kernel checks it, for ALL exponents a, b in the naturals.

## Definitions
* `tau n` is the coefficient of q^n in `q * prod_{m < n} (1 - q^(m+1))^24` in `PowerSeries ℤ`.
  Mathematically this is Ramanujan's tau(n), because the factors with m + 1 > n do not change
  the coefficient of q^n. That stabilisation is NOT proved in Lean; it is why `tau` is defined
  with exactly n factors. Only the values at n = 1, ..., 4 are used.
* `sigma b n = sum over divisors d of n of d^b` (natural numbers).

## What is proved (no sorry, no axiom beyond propext, Classical.choice, Quot.sound)
* `tau_two`, `tau_three`, `tau_four`: tau 2 = -24, tau 3 = 252, tau 4 = -1472, derived from the
  power-series definition by a proved bridge (`agree_mul`, `agree_pow`, `agree_prod`) between
  truncated `PowerSeries ℤ` products and list convolutions evaluated by `decide +kernel`.
* `no_congruence_l` (one theorem for each of l = 11, 13, 17, 19, 23, 29, 31 through
  `no_congruence`): for every a b : ℕ, it is NOT the case that
  `(tau n : ZMod l) = (n : ZMod l)^a * (sigma b n : ZMod l)` for all n with n = 2, 3, 4.
  Hence the full statement `∀ n, ...` fails: `no_congruence_all`.
  The reduction from all a, b : ℕ to a, b < l - 1 uses Fermat (`ZMod.pow_card_sub_one_eq_one`)
  at the units 2, 3, 4; then a finite check by `decide +kernel`.

## What is NOT proved
* The theorem for all primes l (needs mod-l modular forms; it is false for l = 2, 3, 5, 7, 691).
* tau(n) = coefficient of Delta for all n (the stabilisation remark above).
* No statement about l = 23's other congruence tau(n) = 0 for non-residues n.
-/

namespace DualScale.Elenchus.Autoresearch.H21

open PowerSeries

/-- Ramanujan tau via the truncated product (see the module docstring). -/
noncomputable def tau (n : ℕ) : ℤ :=
  coeff n (X * ∏ m ∈ Finset.range n, (1 - (X : PowerSeries ℤ) ^ (m + 1)) ^ 24)

/-- Divisor power sum. -/
def sigma (b n : ℕ) : ℕ := ∑ d ∈ Nat.divisors n, d ^ b

/-! ### List model of truncated series and the bridge -/

def pmul (x y : List ℤ) (N : ℕ) : List ℤ :=
  (List.range N).map fun k => ((List.range (k+1)).map fun i => x.getD i 0 * y.getD (k-i) 0).sum

def one (N : ℕ) : List ℤ := (List.range N).map fun k => if k = 0 then 1 else 0

def fac (n N : ℕ) : List ℤ :=
  (List.range N).map fun k => if k = 0 then 1 else if k = n then -1 else 0

def pw (x : List ℤ) (m N : ℕ) : List ℤ := (List.range m).foldl (fun acc _ => pmul acc x N) (one N)

/-- list of coefficients of prod_{m<M} (1 - q^(m+1))^24 up to degree N-1 -/
def prodList (M N : ℕ) : List ℤ :=
  (List.range M).foldl (fun acc m => pmul acc (pw (fac (m+1) N) 24 N) N) (one N)

/-- the series `f` has the coefficients of `l` below `N`. -/
def Agree (N : ℕ) (f : PowerSeries ℤ) (l : List ℤ) : Prop :=
  ∀ k < N, coeff k f = l.getD k 0

lemma listsum_range (g : ℕ → ℤ) (n : ℕ) :
    ((List.range n).map g).sum = ∑ i ∈ Finset.range n, g i := by
  simp [Finset.sum, Finset.range, Multiset.range, Multiset.map, Multiset.sum]
  rfl

lemma agree_mul {N : ℕ} {f g : PowerSeries ℤ} {x y : List ℤ}
    (hf : Agree N f x) (hg : Agree N g y) : Agree N (f * g) (pmul x y N) := by
  intro k hk
  rw [coeff_mul, Finset.Nat.sum_antidiagonal_eq_sum_range_succ_mk]
  unfold pmul
  rw [List.getD_eq_getElem?_getD, List.getElem?_map, List.getElem?_range hk]
  simp only [Option.map_some, Option.getD_some]
  rw [listsum_range]
  apply Finset.sum_congr rfl
  intro i hi
  have hi' := Finset.mem_range.mp hi
  rw [hf i (by omega), hg (k - i) (by omega)]

lemma agree_one (N : ℕ) : Agree N 1 (one N) := by
  intro k hk
  unfold one
  rw [List.getD_eq_getElem?_getD, List.getElem?_map, List.getElem?_range hk]
  simp [coeff_one]

lemma agree_fac (n N : ℕ) (hn : 0 < n) : Agree N (1 - (X : PowerSeries ℤ) ^ n) (fac n N) := by
  intro k hk
  unfold fac
  rw [List.getD_eq_getElem?_getD, List.getElem?_map, List.getElem?_range hk]
  simp only [Option.map_some, Option.getD_some, map_sub, coeff_one, coeff_X_pow]
  by_cases h0 : k = 0
  · subst h0; simp [hn.ne]
  · by_cases hk' : k = n
    · subst hk'; simp [h0]
    · simp [h0, hk']

lemma agree_pw {N : ℕ} {f : PowerSeries ℤ} {x : List ℤ} (h : Agree N f x) (m : ℕ) :
    Agree N (f ^ m) (pw x m N) := by
  induction m with
  | zero => simpa [pw] using agree_one N
  | succ m ih =>
    have : pw x (m+1) N = pmul (pw x m N) x N := by
      unfold pw; rw [List.range_succ, List.foldl_append]; rfl
    rw [this, pow_succ]
    exact agree_mul ih h

lemma agree_prod (N M : ℕ) :
    Agree N (∏ m ∈ Finset.range M, (1 - (X : PowerSeries ℤ) ^ (m + 1)) ^ 24) (prodList M N) := by
  induction M with
  | zero => simpa [prodList] using agree_one N
  | succ M ih =>
    have : prodList (M+1) N = pmul (prodList M N) (pw (fac (M+1) N) 24 N) N := by
      unfold prodList; rw [List.range_succ, List.foldl_append]; rfl
    rw [this, Finset.prod_range_succ]
    exact agree_mul ih (agree_pw (agree_fac (M+1) N (Nat.succ_pos M)) 24)

lemma tau_eq (n : ℕ) (hn : 0 < n) : tau n = (prodList n n).getD (n-1) 0 := by
  unfold tau
  obtain ⟨k, rfl⟩ : ∃ k, n = k + 1 := ⟨n-1, by omega⟩
  rw [coeff_succ_X_mul]
  exact agree_prod (k+1) (k+1) k (by omega)

lemma tau_two : tau 2 = -24 := by rw [tau_eq 2 (by norm_num)]; decide +kernel
lemma tau_three : tau 3 = 252 := by rw [tau_eq 3 (by norm_num)]; decide +kernel
lemma tau_four : tau 4 = -1472 := by rw [tau_eq 4 (by norm_num)]; decide +kernel

lemma sigma_two (b : ℕ) : sigma b 2 = 1 + 2 ^ b := by
  have : Nat.divisors 2 = {1, 2} := by decide
  simp [sigma, this]
lemma sigma_three (b : ℕ) : sigma b 3 = 1 + 3 ^ b := by
  have : Nat.divisors 3 = {1, 3} := by decide
  simp [sigma, this]
lemma sigma_four (b : ℕ) : sigma b 4 = 1 + 2 ^ b + 4 ^ b := by
  have : Nat.divisors 4 = {1, 2, 4} := by decide
  rw [sigma, this]; simp [Finset.sum_insert, add_assoc]

/-- Fermat reduction of exponents at a nonzero element. -/
lemma pow_red (l : ℕ) [Fact l.Prime] (x : ZMod l) (hx : x ≠ 0) (a : ℕ) :
    x ^ a = x ^ (a % (l - 1)) := by
  conv_lhs => rw [← Nat.div_add_mod a (l - 1), pow_add, pow_mul, ZMod.pow_card_sub_one_eq_one hx, one_pow, one_mul]

/-- The finite check, in `ZMod l`. -/
def finCheck (l : ℕ) : Bool :=
  decide (∀ a < l - 1, ∀ b < l - 1,
    ¬ ((-24 : ZMod l) = 2 ^ a * (1 + 2 ^ b) ∧ (252 : ZMod l) = 3 ^ a * (1 + 3 ^ b) ∧
       (-1472 : ZMod l) = 4 ^ a * (1 + 2 ^ b + 4 ^ b)))

/-- For a prime l, if `finCheck l` and l does not divide 2, 3 (l > 3), no (a, b) works at n = 2, 3, 4. -/
theorem no_congruence (l : ℕ) [Fact l.Prime] (hl : 3 < l) (hc : finCheck l = true) (a b : ℕ) :
    ¬ ((tau 2 : ZMod l) = (2 : ZMod l) ^ a * (sigma b 2 : ZMod l) ∧
       (tau 3 : ZMod l) = (3 : ZMod l) ^ a * (sigma b 3 : ZMod l) ∧
       (tau 4 : ZMod l) = (4 : ZMod l) ^ a * (sigma b 4 : ZMod l)) := by
  have h2 : (2 : ZMod l) ≠ 0 := by
    intro h
    have := (ZMod.natCast_eq_zero_iff 2 l).mp (by exact_mod_cast h)
    have := Nat.le_of_dvd (by norm_num) this; omega
  have h3 : (3 : ZMod l) ≠ 0 := by
    intro h
    have := (ZMod.natCast_eq_zero_iff 3 l).mp (by exact_mod_cast h)
    have := Nat.le_of_dvd (by norm_num) this; omega
  have h4 : (4 : ZMod l) ≠ 0 := by
    have : (4 : ZMod l) = 2 ^ 2 := by norm_num
    rw [this]; exact pow_ne_zero _ h2
  rw [tau_two, tau_three, tau_four, sigma_two, sigma_three, sigma_four]
  simp only [Nat.cast_add, Nat.cast_pow, Nat.cast_one, Nat.cast_ofNat, Int.cast_neg, Int.cast_ofNat]
  rw [pow_red l 2 h2 a, pow_red l 3 h3 a, pow_red l 4 h4 a, pow_red l 2 h2 b, pow_red l 3 h3 b,
    pow_red l 4 h4 b]
  have hp : 1 < l := hl.trans' (by norm_num)
  have := of_decide_eq_true hc (a % (l - 1)) (Nat.mod_lt _ (by omega)) (b % (l - 1))
    (Nat.mod_lt _ (by omega))
  exact this


/-- Main statement for the seven primes: no (a, b) satisfies the congruence at n = 2, 3, 4, hence
not for all n. `sigma`, `tau` as defined above; a, b range over ALL naturals. -/
def NoCongruence (l : ℕ) : Prop :=
  ∀ a b : ℕ, ¬ ∀ n : ℕ, 0 < n →
    (tau n : ZMod l) = (n : ZMod l) ^ a * (sigma b n : ZMod l)

theorem no_congruence_all (l : ℕ) [Fact l.Prime] (hl : 3 < l) (hc : finCheck l = true) :
    NoCongruence l := by
  intro a b h
  refine no_congruence l hl hc a b ⟨?_, ?_, ?_⟩
  · simpa using h 2 (by norm_num)
  · simpa using h 3 (by norm_num)
  · simpa using h 4 (by norm_num)

theorem noCongruence_11 : NoCongruence 11 := by
  have : Fact (Nat.Prime 11) := ⟨by norm_num⟩
  exact no_congruence_all 11 (by norm_num) (by decide +kernel)
theorem noCongruence_13 : NoCongruence 13 := by
  have : Fact (Nat.Prime 13) := ⟨by norm_num⟩
  exact no_congruence_all 13 (by norm_num) (by decide +kernel)
theorem noCongruence_17 : NoCongruence 17 := by
  have : Fact (Nat.Prime 17) := ⟨by norm_num⟩
  exact no_congruence_all 17 (by norm_num) (by decide +kernel)
theorem noCongruence_19 : NoCongruence 19 := by
  have : Fact (Nat.Prime 19) := ⟨by norm_num⟩
  exact no_congruence_all 19 (by norm_num) (by decide +kernel)
theorem noCongruence_23 : NoCongruence 23 := by
  have : Fact (Nat.Prime 23) := ⟨by norm_num⟩
  exact no_congruence_all 23 (by norm_num) (by decide +kernel)
theorem noCongruence_29 : NoCongruence 29 := by
  have : Fact (Nat.Prime 29) := ⟨by norm_num⟩
  exact no_congruence_all 29 (by norm_num) (by decide +kernel)
theorem noCongruence_31 : NoCongruence 31 := by
  have : Fact (Nat.Prime 31) := ⟨by norm_num⟩
  exact no_congruence_all 31 (by norm_num) (by decide +kernel)

end DualScale.Elenchus.Autoresearch.H21
