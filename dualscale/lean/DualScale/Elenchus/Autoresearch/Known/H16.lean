import Mathlib.Tactic
import Mathlib.NumberTheory.Bernoulli
import Mathlib.NumberTheory.ArithmeticFunction.Misc

/-!
# H16 (known): principal-prime Eisenstein congruence for weights 12, 16, 18, 20, 22, 26

Statement tested (`docs/elenchus/autoresearch/hypotheses/H16.md`): for `k ∈ {12,16,18,20,22,26}` let
`a_k(n)` be the coefficients of `Δ · E_{k-12}` (the unique normalised level-1 cusp form of weight `k`).
Then `G_k = gcd_{n ≥ 1} (a_k(n) - σ_{k-1}(n))` equals the numerator of `|B_k / (2k)|`
(`691, 3617, 43867, 174611, 77683, 657931`).  Literature: Swinnerton-Dyer 1973, Serre (known); the
divisibility half is classical, the "no larger modulus" half is the easy exact test.
Formalisation of a known result, not a discovery.

## Definitions (all exact, over `ℤ`)

* `deltaL T`: coefficient list `[0, τ(1), …, τ(T)]` of `Δ = q ∏_{m ≥ 1} (1 - q^m)^24`, computed by
  truncated list multiplication of the 24-th powers of `(1 - q^m)`, `m < T`.
* `eisL m c T`: `E_m = 1 + c ∑ σ_{m-1}(n) q^n` (`m = 0` is `E_0 = 1`, taken with `c = 0`).
  The constants `c = -2m/B_m = 240, -504, 480, -264, -24` for `m = 4, 6, 8, 10, 14` are proved
  against Mathlib's `bernoulli` (`eis_const_bernoulli`).
* `aFun m c n`: `n`-th coefficient of `Δ · E_m` (the series called `a_k` with `m = k - 12`).
  That `Δ E_{k-12}` is THE normalised cusp form of weight `k` requires `dim S_k = 1`: not formalised;
  here `a_k` is DEFINED as this product.

## Tiers

* `delta_tau` `[FINITE]`: `τ(1..8) = 1, -24, 252, -1472, 4830, -6048, -16744, 84480` (kernel computation
  from the product definition).
* `bern_num_*` / `bernoulli_numerators` `[FINITE, k = 12,16,18,20,22,26]`: numerator of
  `|B_k/(2k)|` (Mathlib `bernoulli`, values proved from `sum_bernoulli'`) is the stated literal.
* `eis_const_bernoulli` `[FINITE]`: `-2m / B_m = c` for `m = 4,6,8,10,14`.
* `gcd_two_three` `[FINITE]` (`n = 2, 3` only): `gcd(a_k(2) - σ_{k-1}(2), a_k(3) - σ_{k-1}(3))` equals the
  numerator, for all six weights (kernel-checked).
* `modulus_maximal` `[GENERAL]` (given the definition of `a_k`): if `d ∣ a_k(n) - σ_{k-1}(n)` for all
  `n ≥ 1` then `d ∣ num_k`: no modulus larger than the numerator (and no extra factor) is possible.
  Proved for each of the six weights (the general lemma `dvd_of_dvd_two_three`).
* `divisibility_upto_8` `[FINITE]`: `num_k ∣ a_k(n) - σ_{k-1}(n)` for `1 ≤ n ≤ 8`, six weights.
* `G_eq_num_of_classical` `[CONDITIONAL]`: explicit hypothesis `hcls : ∀ n ≥ 1, num ∣ a(n) - σ(n)`
  (the classical Swinnerton-Dyer / Serre congruence, NOT proved here) implies that the set of
  common divisors equals the divisors of `num`, i.e. `G_k = num_k` exactly.
* `control_sigma_km3`, `control_two_a` `[FINITE]`: replacing `σ_{k-1}` by `σ_{k-3}` or the difference by
  `2 a_k - σ_{k-1}` gives gcd `1` (at `n = 2, 3`), for all six weights.

## Not proved (`[NOT FORMALISED]`)

* The congruence `a_k ≡ σ_{k-1} (mod num_k)` for ALL `n` (needs level-1 modular forms, `dim S_k = 1`,
  q-expansion principle; Mathlib does not have it) -- only conditional (above) and finite (`n ≤ 8`).
* That `Δ E_{k-12}` is the unique normalised cusp form; the product formula as a Mathlib `ModularForm`.
-/

namespace DualScale.Elenchus.Autoresearch.Known.H16

open Finset

/-- `σ_m(n) = ∑_{d ∣ n} d^m`. -/
def sig (m n : ℕ) : ℕ := ∑ d ∈ n.divisors, d ^ m

theorem sig_eq_sigma (m n : ℕ) : sig m n = ArithmeticFunction.sigma m n := by
  simp [sig, ArithmeticFunction.sigma_apply]

/-- Product of two truncated series (length `len`). -/
def mulL (len : ℕ) (a b : List ℤ) : List ℤ :=
  (List.range len).map fun n => ∑ j ∈ range (n + 1), a.getD j 0 * b.getD (n - j) 0

def oneL (len : ℕ) : List ℤ := (List.range len).map fun n => if n = 0 then 1 else 0

def powL (len : ℕ) (a : List ℤ) : ℕ → List ℤ
  | 0 => oneL len
  | k + 1 => mulL len a (powL len a k)

/-- `1 - q^m`, truncated to length `len`. -/
def oneSubL (len m : ℕ) : List ℤ := (List.range len).map fun n => if n = 0 then 1 else if n = m then -1 else 0

/-- `∏_{m=1}^{T-1} (1 - q^m)^24` mod `q^T`. -/
def etaL (T : ℕ) : List ℤ :=
  (List.range (T - 1)).foldl (fun acc m => mulL T acc (powL T (oneSubL T (m + 1)) 24)) (oneL T)

/-- `[0, τ(1), …, τ(T)]`: coefficients of `Δ = q ∏ (1 - q^m)^24` up to `q^T`. -/
def deltaL (T : ℕ) : List ℤ := (List.range (T + 1)).map fun n => if n = 0 then 0 else (etaL T).getD (n - 1) 0

def eisL (m : ℕ) (c : ℤ) (T : ℕ) : List ℤ :=
  (List.range (T + 1)).map fun j => if j = 0 then 1 else c * (sig (m - 1) j : ℤ)

/-- `a(n)`: coefficient of `q^n` in `Δ · E_m`. -/
def aFun (m : ℕ) (c : ℤ) (n : ℕ) : ℤ := (mulL (n + 1) (deltaL n) (eisL m c n)).getD n 0

/-- `a(n) - σ_{k-1}(n)` with `k = m + 12`. -/
def diffFun (m : ℕ) (c : ℤ) (n : ℕ) : ℤ := aFun m c n - (sig (m + 11) n : ℤ)

theorem delta_tau : deltaL 8 = [0, 1, -24, 252, -1472, 4830, -6048, -16744, 84480] := by decide +kernel

/-- The six weights as `(k, m = k - 12, c, numerator)`. -/
def table : List (ℕ × ℕ × ℤ × ℕ) :=
  [(12, 0, 0, 691), (16, 4, 240, 3617), (18, 6, -504, 43867), (20, 8, 480, 174611),
   (22, 10, -264, 77683), (26, 14, -24, 657931)]

theorem gcd_two_three : ∀ t ∈ table, Int.gcd (diffFun t.2.1 t.2.2.1 2) (diffFun t.2.1 t.2.2.1 3) = t.2.2.2 := by
  decide +kernel

theorem divisibility_upto_8 : ∀ t ∈ table, ∀ n ∈ List.range 8, ((t.2.2.2 : ℕ) : ℤ) ∣ diffFun t.2.1 t.2.2.1 (n + 1) := by
  decide +kernel

/-- Controls: `σ_{k-3}` in place of `σ_{k-1}` gives gcd `1` (n = 2, 3). -/
theorem control_sigma_km3 : ∀ t ∈ table,
    Int.gcd (aFun t.2.1 t.2.2.1 2 - (sig (t.2.1 + 9) 2 : ℤ)) (aFun t.2.1 t.2.2.1 3 - (sig (t.2.1 + 9) 3 : ℤ)) = 1 := by
  decide +kernel

/-- Controls: `2 a_k - σ_{k-1}` gives gcd `1` (n = 2, 3). -/
theorem control_two_a : ∀ t ∈ table,
    Int.gcd (2 * aFun t.2.1 t.2.2.1 2 - (sig (t.2.1 + 11) 2 : ℤ))
      (2 * aFun t.2.1 t.2.2.1 3 - (sig (t.2.1 + 11) 3 : ℤ)) = 1 := by
  decide +kernel

theorem dvd_of_dvd_two_three {x y : ℤ} (d : ℤ) (h2 : d ∣ x) (h3 : d ∣ y) : d ∣ (Int.gcd x y : ℤ) :=
  Int.dvd_gcd h2 h3

/-- Maximality: any common divisor of all `a(n) - σ(n)` divides the numerator (generic form). -/
theorem modulus_maximal (m : ℕ) (c : ℤ) (num : ℕ)
    (hg : Int.gcd (diffFun m c 2) (diffFun m c 3) = num) (d : ℤ)
    (hd : ∀ n ≥ 1, d ∣ diffFun m c n) : d ∣ (num : ℤ) := by
  rw [← hg]; exact dvd_of_dvd_two_three d (hd 2 (by norm_num)) (hd 3 (by norm_num))

/-- Conditional exactness: given the classical congruence, the common divisors are exactly the divisors of `num`. -/
theorem G_eq_num_of_classical (m : ℕ) (c : ℤ) (num : ℕ)
    (hg : Int.gcd (diffFun m c 2) (diffFun m c 3) = num)
    (hcls : ∀ n ≥ 1, (num : ℤ) ∣ diffFun m c n) (d : ℤ) :
    (∀ n ≥ 1, d ∣ diffFun m c n) ↔ d ∣ (num : ℤ) :=
  ⟨modulus_maximal m c num hg d, fun hd n hn => dvd_trans hd (hcls n hn)⟩

theorem modulus_maximal_k12 (d : ℤ) (hd : ∀ n ≥ 1, d ∣ diffFun 0 0 n) : d ∣ 691 := by
  have := gcd_two_three (12, 0, 0, 691) (by decide)
  exact_mod_cast modulus_maximal 0 0 691 this d hd

theorem modulus_maximal_k16 (d : ℤ) (hd : ∀ n ≥ 1, d ∣ diffFun 4 240 n) : d ∣ 3617 := by
  have := gcd_two_three (16, 4, 240, 3617) (by decide)
  exact_mod_cast modulus_maximal 4 240 3617 this d hd

theorem modulus_maximal_k18 (d : ℤ) (hd : ∀ n ≥ 1, d ∣ diffFun 6 (-504) n) : d ∣ 43867 := by
  have := gcd_two_three (18, 6, -504, 43867) (by decide)
  exact_mod_cast modulus_maximal 6 (-504) 43867 this d hd

theorem modulus_maximal_k20 (d : ℤ) (hd : ∀ n ≥ 1, d ∣ diffFun 8 480 n) : d ∣ 174611 := by
  have := gcd_two_three (20, 8, 480, 174611) (by decide)
  exact_mod_cast modulus_maximal 8 480 174611 this d hd

theorem modulus_maximal_k22 (d : ℤ) (hd : ∀ n ≥ 1, d ∣ diffFun 10 (-264) n) : d ∣ 77683 := by
  have := gcd_two_three (22, 10, -264, 77683) (by decide)
  exact_mod_cast modulus_maximal 10 (-264) 77683 this d hd

theorem modulus_maximal_k26 (d : ℤ) (hd : ∀ n ≥ 1, d ∣ diffFun 14 (-24) n) : d ∣ 657931 := by
  have := gcd_two_three (26, 14, -24, 657931) (by decide)
  exact_mod_cast modulus_maximal 14 (-24) 657931 this d hd

/-! ### Bernoulli numerators and Eisenstein constants against Mathlib's `bernoulli` -/

theorem bern_even_vals :
    bernoulli' 4 = (-1 : ℚ) / 30 ∧ bernoulli' 6 = 1 / 42 ∧ bernoulli' 8 = (-1 : ℚ) / 30 ∧
    bernoulli' 10 = 5 / 66 ∧ bernoulli' 12 = (-691 : ℚ) / 2730 ∧ bernoulli' 14 = 7 / 6 ∧
    bernoulli' 16 = (-3617 : ℚ) / 510 ∧ bernoulli' 18 = 43867 / 798 ∧
    bernoulli' 20 = (-174611 : ℚ) / 330 ∧ bernoulli' 22 = 854513 / 138 ∧
    bernoulli' 26 = 8553103 / 6 := by
  have b0 : bernoulli' 0 = 1 := bernoulli'_zero
  have b1 : bernoulli' 1 = 1 / 2 := bernoulli'_one
  have b2 : bernoulli' 2 = (1 : ℚ) / 6 := by
    have h := sum_bernoulli' 3
    simp only [Finset.sum_range_succ, Finset.sum_range_zero, b0, b1] at h
    norm_num [Nat.choose_eq_factorial_div_factorial, Nat.factorial] at h
    linarith
  have b3 : bernoulli' 3 = 0 := bernoulli'_eq_zero_of_odd (by decide) (by norm_num)
  have b4 : bernoulli' 4 = (-1 : ℚ) / 30 := by
    have h := sum_bernoulli' 5
    simp only [Finset.sum_range_succ, Finset.sum_range_zero, b0, b1, b2, b3] at h
    norm_num [Nat.choose_eq_factorial_div_factorial, Nat.factorial] at h
    linarith
  have b5 : bernoulli' 5 = 0 := bernoulli'_eq_zero_of_odd (by decide) (by norm_num)
  have b6 : bernoulli' 6 = (1 : ℚ) / 42 := by
    have h := sum_bernoulli' 7
    simp only [Finset.sum_range_succ, Finset.sum_range_zero, b0, b1, b2, b3, b4, b5] at h
    norm_num [Nat.choose_eq_factorial_div_factorial, Nat.factorial] at h
    linarith
  have b7 : bernoulli' 7 = 0 := bernoulli'_eq_zero_of_odd (by decide) (by norm_num)
  have b8 : bernoulli' 8 = (-1 : ℚ) / 30 := by
    have h := sum_bernoulli' 9
    simp only [Finset.sum_range_succ, Finset.sum_range_zero, b0, b1, b2, b3, b4, b5, b6, b7] at h
    norm_num [Nat.choose_eq_factorial_div_factorial, Nat.factorial] at h
    linarith
  have b9 : bernoulli' 9 = 0 := bernoulli'_eq_zero_of_odd (by decide) (by norm_num)
  have b10 : bernoulli' 10 = (5 : ℚ) / 66 := by
    have h := sum_bernoulli' 11
    simp only [Finset.sum_range_succ, Finset.sum_range_zero, b0, b1, b2, b3, b4, b5, b6, b7, b8, b9] at h
    norm_num [Nat.choose_eq_factorial_div_factorial, Nat.factorial] at h
    linarith
  have b11 : bernoulli' 11 = 0 := bernoulli'_eq_zero_of_odd (by decide) (by norm_num)
  have b12 : bernoulli' 12 = (-691 : ℚ) / 2730 := by
    have h := sum_bernoulli' 13
    simp only [Finset.sum_range_succ, Finset.sum_range_zero, b0, b1, b2, b3, b4, b5, b6, b7, b8, b9, b10, b11] at h
    norm_num [Nat.choose_eq_factorial_div_factorial, Nat.factorial] at h
    linarith
  have b13 : bernoulli' 13 = 0 := bernoulli'_eq_zero_of_odd (by decide) (by norm_num)
  have b14 : bernoulli' 14 = (7 : ℚ) / 6 := by
    have h := sum_bernoulli' 15
    simp only [Finset.sum_range_succ, Finset.sum_range_zero, b0, b1, b2, b3, b4, b5, b6, b7, b8, b9, b10, b11, b12, b13] at h
    norm_num [Nat.choose_eq_factorial_div_factorial, Nat.factorial] at h
    linarith
  have b15 : bernoulli' 15 = 0 := bernoulli'_eq_zero_of_odd (by decide) (by norm_num)
  have b16 : bernoulli' 16 = (-3617 : ℚ) / 510 := by
    have h := sum_bernoulli' 17
    simp only [Finset.sum_range_succ, Finset.sum_range_zero, b0, b1, b2, b3, b4, b5, b6, b7, b8, b9, b10, b11, b12, b13, b14, b15] at h
    norm_num [Nat.choose_eq_factorial_div_factorial, Nat.factorial] at h
    linarith
  have b17 : bernoulli' 17 = 0 := bernoulli'_eq_zero_of_odd (by decide) (by norm_num)
  have b18 : bernoulli' 18 = (43867 : ℚ) / 798 := by
    have h := sum_bernoulli' 19
    simp only [Finset.sum_range_succ, Finset.sum_range_zero, b0, b1, b2, b3, b4, b5, b6, b7, b8, b9, b10, b11, b12, b13, b14, b15, b16, b17] at h
    norm_num [Nat.choose_eq_factorial_div_factorial, Nat.factorial] at h
    linarith
  have b19 : bernoulli' 19 = 0 := bernoulli'_eq_zero_of_odd (by decide) (by norm_num)
  have b20 : bernoulli' 20 = (-174611 : ℚ) / 330 := by
    have h := sum_bernoulli' 21
    simp only [Finset.sum_range_succ, Finset.sum_range_zero, b0, b1, b2, b3, b4, b5, b6, b7, b8, b9, b10, b11, b12, b13, b14, b15, b16, b17, b18, b19] at h
    norm_num [Nat.choose_eq_factorial_div_factorial, Nat.factorial] at h
    linarith
  have b21 : bernoulli' 21 = 0 := bernoulli'_eq_zero_of_odd (by decide) (by norm_num)
  have b22 : bernoulli' 22 = (854513 : ℚ) / 138 := by
    have h := sum_bernoulli' 23
    simp only [Finset.sum_range_succ, Finset.sum_range_zero, b0, b1, b2, b3, b4, b5, b6, b7, b8, b9, b10, b11, b12, b13, b14, b15, b16, b17, b18, b19, b20, b21] at h
    norm_num [Nat.choose_eq_factorial_div_factorial, Nat.factorial] at h
    linarith
  have b23 : bernoulli' 23 = 0 := bernoulli'_eq_zero_of_odd (by decide) (by norm_num)
  have b24 : bernoulli' 24 = (-236364091 : ℚ) / 2730 := by
    have h := sum_bernoulli' 25
    simp only [Finset.sum_range_succ, Finset.sum_range_zero, b0, b1, b2, b3, b4, b5, b6, b7, b8, b9, b10, b11, b12, b13, b14, b15, b16, b17, b18, b19, b20, b21, b22, b23] at h
    norm_num [Nat.choose_eq_factorial_div_factorial, Nat.factorial] at h
    linarith
  have b25 : bernoulli' 25 = 0 := bernoulli'_eq_zero_of_odd (by decide) (by norm_num)
  have b26 : bernoulli' 26 = (8553103 : ℚ) / 6 := by
    have h := sum_bernoulli' 27
    simp only [Finset.sum_range_succ, Finset.sum_range_zero, b0, b1, b2, b3, b4, b5, b6, b7, b8, b9, b10, b11, b12, b13, b14, b15, b16, b17, b18, b19, b20, b21, b22, b23, b24, b25] at h
    norm_num [Nat.choose_eq_factorial_div_factorial, Nat.factorial] at h
    linarith
  exact ⟨b4, b6, b8, b10, b12, b14, b16, b18, b20, b22, b26⟩

/-- `-2m / B_m` for `m = 4, 6, 8, 10, 14`: the Eisenstein constants `240, -504, 480, -264, -24`. -/
theorem eis_const_bernoulli :
    (-2 * 4 : ℚ) / bernoulli 4 = 240 ∧ (-2 * 6 : ℚ) / bernoulli 6 = -504 ∧
    (-2 * 8 : ℚ) / bernoulli 8 = 480 ∧ (-2 * 10 : ℚ) / bernoulli 10 = -264 ∧
    (-2 * 14 : ℚ) / bernoulli 14 = -24 := by
  obtain ⟨h4, h6, h8, h10, -, h14, -⟩ := bern_even_vals
  rw [bernoulli_eq_bernoulli'_of_ne_one (by norm_num), bernoulli_eq_bernoulli'_of_ne_one (by norm_num),
    bernoulli_eq_bernoulli'_of_ne_one (by norm_num), bernoulli_eq_bernoulli'_of_ne_one (by norm_num),
    bernoulli_eq_bernoulli'_of_ne_one (by norm_num), h4, h6, h8, h10, h14]
  norm_num

/-- Numerators of `|B_k / (2k)|` for the six weights, from Mathlib's `bernoulli`. -/
theorem bernoulli_numerators :
    (|bernoulli 12 / (2 * 12)|).num = 691 ∧ (|bernoulli 16 / (2 * 16)|).num = 3617 ∧
    (|bernoulli 18 / (2 * 18)|).num = 43867 ∧ (|bernoulli 20 / (2 * 20)|).num = 174611 ∧
    (|bernoulli 22 / (2 * 22)|).num = 77683 ∧ (|bernoulli 26 / (2 * 26)|).num = 657931 := by
  obtain ⟨-, -, -, -, h12, -, h16, h18, h20, h22, h26⟩ := bern_even_vals
  rw [bernoulli_eq_bernoulli'_of_ne_one (by norm_num), bernoulli_eq_bernoulli'_of_ne_one (by norm_num),
    bernoulli_eq_bernoulli'_of_ne_one (by norm_num), bernoulli_eq_bernoulli'_of_ne_one (by norm_num),
    bernoulli_eq_bernoulli'_of_ne_one (by norm_num), bernoulli_eq_bernoulli'_of_ne_one (by norm_num),
    h12, h16, h18, h20, h22, h26]
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩ <;> norm_num [abs_of_pos, abs_of_neg, Rat.num_div_eq_of_coprime] <;> decide +kernel

end DualScale.Elenchus.Autoresearch.Known.H16
