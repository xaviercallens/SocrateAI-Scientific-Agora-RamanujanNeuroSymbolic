import Mathlib

/-!
# Round 9: the elementary steps of two hand proofs

Round 9 of the autoresearch loop (`docs/elenchus/autoresearch/paper_principles/round9.tex`) contains two
propositions proved by hand and read by nobody else:

* **stackings** (H103, H104): among periodic stackings of triangular layers, `∑ ρ_k x^(k²)` is least for the
  cubic stacking and greatest for the hexagonal one;
* **the charged sum of `ℤ⁶`** (H101, H102): the supremum of the real parts of its zeros is the root of
  `M(σ) = 4`, and it is not attained.

This file proves the steps of those two proofs that are elementary. **It does not prove either proposition.**

## What is proved

Stackings. Write the hand proof as: `S(s) = ∑_j w_j Θ(u_j)` with `w` a probability vector, `u_j ∈ [-1, 1]`,
`∑ w_j u_j = 0`, mass at least `1/3` at a point where `u = 1`, and `Θ` convex.
* `sum_sq_ge_third`: three real numbers of sum 1 have sum of squares at least `1/3` (the mass at `j = 0`).
* `convex_chord`, `sum_le_of_mean_zero`: for **every** convex `f` on `[-1, 1]`, such a sum is at most
  `(f 1 + f (-1)) / 2` (the upper bound; the hexagonal value).
* `sum_ge_of_mass_at_one`: for **every** convex `f` on `[-1, 1]`, such a sum is at least
  `f 1 / 3 + 2 f (-1/2) / 3` (the lower bound; the cubic value). This is Jensen's inequality for the measure
  left after removing mass `1/3` at the point 1.
* `factor_ge`, `partialProduct_convex`: every partial product `∏_{n < N} (1 + 2 y_n u + y_n²)`, `y_n ≥ 0`,
  is convex, non-decreasing and non-negative on `[-1, 1]` (Jacobi's triple product has this shape, with
  `y_n = x^(2n+1)`, up to positive constants).

The charged sum of `ℤ⁶`.
* `f2Coeff_*`, `gCoeff_*`: the coefficients stated for the two local factors satisfy the recurrences that
  say `(1 - 8z)(1 - z) f₂(z) = (1 - 2z)(1 - 4z)` and `(1 + y)(1 - P y) g(y) = (1 - y)(1 + P y)`
  coefficient by coefficient, and they are positive (`P = p² > 1`).
* `norm_sum_le_of_nonneg_coeff`: a polynomial with non-negative coefficients is bounded on a circle by its
  value at the radius (finite sums only).
* `no_common_period`: there is no real `t` with `t log 2 ∈ 2πℤ` and `t log 3 ∈ π + 2πℤ` (the step that
  excludes a zero on the line itself); `three_pow_ne_two_pow` is its arithmetic core.
* `zero_iff_quotient_eq_four`, `ne_four_of_norm_le`: **linear arithmetic only**, recorded so that the shape
  of the argument is written down: `-16 D + 4 N = 0 ↔ N / D = 4` for `D ≠ 0`, and `‖Q‖ ≤ M < 4` gives `Q ≠ 4`.

## What is not proved here

* Stackings: the spectral measure (finite Fourier inversion on `ℤ/L`), `ρ_1 = 0`, Jacobi's triple product,
  the passage from partial products to the infinite product, strict convexity and the two equality cases,
  and the energy formula (Poisson summation). The link between the abstract sums below and the numbers
  `ρ_k` of a word is therefore **not** in Lean.
* `ℤ⁶`: Jacobi's six-square formula, the Euler products and their convergence, the identification of the
  majorant with `M`, its monotonicity, and the last step (Kronecker's theorem and Rouché's theorem).

Written 2026-12-27 by an AI agent; no human review. Every statement of the file is proved; nothing is assumed.
-/

namespace DualScale.Elenchus.Autoresearch.Round9Kernels

open Finset

/-! ## Stackings -/

/-- Three real numbers of sum 1 have sum of squares at least `1/3`. -/
theorem sum_sq_ge_third (a b c : ℝ) (h : a + b + c = 1) : 1 / 3 ≤ a ^ 2 + b ^ 2 + c ^ 2 := by
  nlinarith [sq_nonneg (a - b), sq_nonneg (b - c), sq_nonneg (a - c)]

/-- A convex function on `[-1, 1]` lies below its chord. -/
theorem convex_chord {f : ℝ → ℝ} (hf : ConvexOn ℝ (Set.Icc (-1 : ℝ) 1) f) {u : ℝ}
    (hu : u ∈ Set.Icc (-1 : ℝ) 1) : f u ≤ (1 + u) / 2 * f 1 + (1 - u) / 2 * f (-1) := by
  have h1 : (1 : ℝ) ∈ Set.Icc (-1 : ℝ) 1 := ⟨by norm_num, le_refl _⟩
  have h2 : (-1 : ℝ) ∈ Set.Icc (-1 : ℝ) 1 := ⟨le_refl _, by norm_num⟩
  have h := hf.2 h1 h2 (show (0 : ℝ) ≤ (1 + u) / 2 by linarith [hu.1])
    (show (0 : ℝ) ≤ (1 - u) / 2 by linarith [hu.2]) (show (1 + u) / 2 + (1 - u) / 2 = 1 by ring)
  have e : ((1 + u) / 2) • (1 : ℝ) + ((1 - u) / 2) • (-1 : ℝ) = u := by
    simp only [smul_eq_mul]; ring
  rw [e] at h
  simpa only [smul_eq_mul] using h

/-- **Upper bound.** A probability vector `w` on points `u_j ∈ [-1, 1]` with mean 0, and a convex `f`:
`∑ w_j f(u_j) ≤ (f 1 + f (-1)) / 2`. -/
theorem sum_le_of_mean_zero {ι : Type*} (t : Finset ι) (w u : ι → ℝ) {f : ℝ → ℝ}
    (hf : ConvexOn ℝ (Set.Icc (-1 : ℝ) 1) f) (hw : ∀ j ∈ t, 0 ≤ w j) (h1 : ∑ j ∈ t, w j = 1)
    (hu : ∀ j ∈ t, u j ∈ Set.Icc (-1 : ℝ) 1) (hm : ∑ j ∈ t, w j * u j = 0) :
    ∑ j ∈ t, w j * f (u j) ≤ (f 1 + f (-1)) / 2 := by
  calc ∑ j ∈ t, w j * f (u j)
      ≤ ∑ j ∈ t, w j * ((1 + u j) / 2 * f 1 + (1 - u j) / 2 * f (-1)) :=
        Finset.sum_le_sum fun j hj =>
          mul_le_mul_of_nonneg_left (convex_chord hf (hu j hj)) (hw j hj)
    _ = (∑ j ∈ t, w j) * ((f 1 + f (-1)) / 2) + (∑ j ∈ t, w j * u j) * ((f 1 - f (-1)) / 2) := by
        rw [Finset.sum_mul, Finset.sum_mul, ← Finset.sum_add_distrib]
        exact Finset.sum_congr rfl fun j _ => by ring
    _ = (f 1 + f (-1)) / 2 := by rw [h1, hm]; ring

/-- **Lower bound.** If moreover the mass at a point `j0` with `u j0 = 1` is at least `1/3`, then
`f 1 / 3 + 2 f (-1/2) / 3 ≤ ∑ w_j f(u_j)`. -/
theorem sum_ge_of_mass_at_one {ι : Type*} [DecidableEq ι] (t : Finset ι) (w u : ι → ℝ) {f : ℝ → ℝ}
    (hf : ConvexOn ℝ (Set.Icc (-1 : ℝ) 1) f) (hw : ∀ j ∈ t, 0 ≤ w j) (h1 : ∑ j ∈ t, w j = 1)
    (hu : ∀ j ∈ t, u j ∈ Set.Icc (-1 : ℝ) 1) (hm : ∑ j ∈ t, w j * u j = 0)
    {j0 : ι} (hj0 : j0 ∈ t) (hu0 : u j0 = 1) (hw0 : 1 / 3 ≤ w j0) :
    1 / 3 * f 1 + 2 / 3 * f (-1 / 2) ≤ ∑ j ∈ t, w j * f (u j) := by
  -- the measure left after removing mass 1/3 at j0, renormalised
  obtain ⟨ν, hν⟩ : ∃ ν : ι → ℝ, ∀ j, ν j = 3 / 2 * (w j - if j = j0 then 1 / 3 else 0) := ⟨_, fun _ => rfl⟩
  have hν0 : ∀ j ∈ t, 0 ≤ ν j := by
    intro j hj
    rw [hν]
    by_cases h : j = j0
    · subst h; simp only [↓reduceIte]; linarith
    · simp only [h, ↓reduceIte]; linarith [hw j hj]
  have key : ∀ g : ι → ℝ, ∑ j ∈ t, ν j * g j = 3 / 2 * (∑ j ∈ t, w j * g j) - 1 / 2 * g j0 := by
    intro g
    have e : ∀ j ∈ t, ν j * g j = 3 / 2 * (w j * g j) - (if j = j0 then 1 / 2 * g j else 0) := by
      intro j _
      rw [hν]
      by_cases h : j = j0
      · simp only [h, ↓reduceIte]; ring
      · simp only [h, ↓reduceIte]; ring
    rw [Finset.sum_congr rfl e, Finset.sum_sub_distrib, ← Finset.mul_sum, Finset.sum_ite_eq' t j0]
    simp only [hj0, ↓reduceIte]
  have s1 : ∑ j ∈ t, ν j = 1 := by
    have := key fun _ => 1
    simp only [mul_one] at this
    rw [this, h1]; norm_num
  have s2 : ∑ j ∈ t, ν j • u j = -1 / 2 := by
    simp only [smul_eq_mul]
    rw [key u, hm, hu0]; norm_num
  have jensen := hf.map_sum_le hν0 s1 hu
  rw [s2] at jensen
  simp only [smul_eq_mul] at jensen
  rw [key fun j => f (u j), hu0] at jensen
  linarith

/-- Each factor of the triple product is at least `(1 - y)²` on `u ≥ -1`. -/
theorem factor_ge (y u : ℝ) (hy : 0 ≤ y) (hu : -1 ≤ u) : (1 - y) ^ 2 ≤ 1 + 2 * y * u + y ^ 2 := by
  nlinarith [mul_nonneg hy (by linarith : (0 : ℝ) ≤ u + 1)]

/-- The partial products `∏_{n < N} (1 + 2 y_n u + y_n²)`. -/
noncomputable def partialProduct (y : ℕ → ℝ) (N : ℕ) (u : ℝ) : ℝ :=
  ∏ n ∈ Finset.range N, (1 + 2 * y n * u + y n ^ 2)

/-- Every partial product is convex, non-decreasing and non-negative on `[-1, 1]`. -/
theorem partialProduct_convex (y : ℕ → ℝ) (hy : ∀ n, 0 ≤ y n) (N : ℕ) :
    ConvexOn ℝ (Set.Icc (-1 : ℝ) 1) (partialProduct y N) ∧
      MonotoneOn (partialProduct y N) (Set.Icc (-1 : ℝ) 1) ∧
      ∀ u ∈ Set.Icc (-1 : ℝ) 1, 0 ≤ partialProduct y N u := by
  induction N with
  | zero =>
    refine ⟨?_, ?_, ?_⟩
    · have : partialProduct y 0 = fun _ => (1 : ℝ) := by funext u; simp [partialProduct]
      rw [this]; exact convexOn_const 1 (convex_Icc _ _)
    · intro a _ b _ _; simp [partialProduct]
    · intro u _; simp [partialProduct]
  | succ N ih =>
    obtain ⟨hc, hm, hp⟩ := ih
    set a : ℝ → ℝ := fun u => 1 + 2 * y N * u + y N ^ 2 with ha
    have ha_conv : ConvexOn ℝ (Set.Icc (-1 : ℝ) 1) a := by
      refine ⟨convex_Icc _ _, ?_⟩
      intro p _ q _ α β _ _ hαβ
      have hβ : β = 1 - α := by linarith
      subst hβ
      simp only [ha, smul_eq_mul]
      apply le_of_eq; ring
    have ha_mono : MonotoneOn a (Set.Icc (-1 : ℝ) 1) := by
      intro p _ q _ hpq
      simp only [ha]
      nlinarith [mul_le_mul_of_nonneg_left hpq (hy N)]
    have ha_pos : ∀ u ∈ Set.Icc (-1 : ℝ) 1, 0 ≤ a u := fun u hu =>
      le_trans (sq_nonneg _) (factor_ge (y N) u (hy N) hu.1)
    have hsucc : partialProduct y (N + 1) = partialProduct y N * a := by
      funext u; simp [partialProduct, Finset.prod_range_succ, ha]
    rw [hsucc]
    refine ⟨hc.mul ha_conv (fun u hu => hp u hu) (fun u hu => ha_pos u hu) (hm.monovaryOn ha_mono), ?_, ?_⟩
    · intro p hp' q hq' hpq
      exact mul_le_mul (hm hp' hq' hpq) (ha_mono hp' hq' hpq) (ha_pos p hp') (hp q hq')
    · intro u hu
      exact mul_nonneg (hp u hu) (ha_pos u hu)

/-! ## The charged sum of `ℤ⁶` -/

/-- The stated coefficients of `f₂(z) = (1 - 2z)(1 - 4z) / ((1 - 8z)(1 - z))`, for `n ≥ 1`. -/
def f2Coeff (n : ℕ) : ℚ := 3 * (8 ^ n - 1) / 7

/-- Coefficient of `z` in `(1 - 9z + 8z²) f₂ = 1 - 6z + 8z²`. -/
theorem f2Coeff_one : f2Coeff 1 - 9 * 1 = -6 := by norm_num [f2Coeff]

/-- Coefficient of `z²`. -/
theorem f2Coeff_two : f2Coeff 2 - 9 * f2Coeff 1 + 8 * 1 = 8 := by norm_num [f2Coeff]

/-- Coefficient of `z^(n+3)`. -/
theorem f2Coeff_rec (n : ℕ) : f2Coeff (n + 3) - 9 * f2Coeff (n + 2) + 8 * f2Coeff (n + 1) = 0 := by
  simp only [f2Coeff]; ring

theorem f2Coeff_pos {n : ℕ} (hn : 1 ≤ n) : 0 < f2Coeff n := by
  have h : (1 : ℚ) < 8 ^ n := one_lt_pow₀ (by norm_num) (by omega)
  simp only [f2Coeff]
  have : (0 : ℚ) < 8 ^ n - 1 := by linarith
  positivity

/-- The stated coefficients of `g(y) = (1 - y)(1 + P y) / ((1 + y)(1 - P y))`, for `n ≥ 1` (`P = p²`). -/
def gCoeff (P : ℚ) (n : ℕ) : ℚ := 2 * (P - 1) * (P ^ n - (-1) ^ n) / (P + 1)

/-- Coefficient of `y` in `(1 + (1 - P) y - P y²) g = 1 + (P - 1) y - P y²`. -/
theorem gCoeff_one (P : ℚ) (hP : P + 1 ≠ 0) : gCoeff P 1 + (1 - P) * 1 = P - 1 := by
  simp only [gCoeff]; field_simp; ring

/-- Coefficient of `y²`. -/
theorem gCoeff_two (P : ℚ) (hP : P + 1 ≠ 0) : gCoeff P 2 + (1 - P) * gCoeff P 1 - P * 1 = -P := by
  simp only [gCoeff]; field_simp; ring

/-- Coefficient of `y^(n+3)`. -/
theorem gCoeff_rec (P : ℚ) (hP : P + 1 ≠ 0) (n : ℕ) :
    gCoeff P (n + 3) + (1 - P) * gCoeff P (n + 2) - P * gCoeff P (n + 1) = 0 := by
  simp only [gCoeff]; field_simp; ring

theorem gCoeff_pos {P : ℚ} (hP : 1 < P) {n : ℕ} (hn : 1 ≤ n) : 0 < gCoeff P n := by
  have h1 : (1 : ℚ) < P ^ n := one_lt_pow₀ hP (by omega)
  have h2 : ((-1 : ℚ)) ^ n ≤ 1 := by
    rcases Nat.even_or_odd n with h | h
    · rw [h.neg_one_pow]
    · rw [h.neg_one_pow]; norm_num
  have h3 : (0 : ℚ) < P ^ n - (-1) ^ n := by linarith
  have h4 : (0 : ℚ) < P - 1 := by linarith
  have h5 : (0 : ℚ) < P + 1 := by linarith
  simp only [gCoeff]
  positivity

/-- A polynomial with non-negative coefficients is bounded on a circle by its value at the radius. -/
theorem norm_sum_le_of_nonneg_coeff (c : ℕ → ℝ) (hc : ∀ n, 0 ≤ c n) (z : ℂ) (N : ℕ) :
    ‖∑ n ∈ Finset.range N, (c n : ℂ) * z ^ n‖ ≤ ∑ n ∈ Finset.range N, c n * ‖z‖ ^ n := by
  refine (norm_sum_le _ _).trans (le_of_eq (Finset.sum_congr rfl fun n _ => ?_))
  rw [norm_mul, norm_pow, Complex.norm_real, Real.norm_of_nonneg (hc n)]

/-- An even power of 3 is not an odd power of 2. -/
theorem three_pow_ne_two_pow (a b : ℕ) : 3 ^ (2 * a) ≠ 2 ^ (2 * b + 1) := by
  intro h
  have h2 : 2 ∣ 3 ^ (2 * a) := by rw [h]; exact dvd_pow_self 2 (by omega)
  have := Nat.Prime.dvd_of_dvd_pow Nat.prime_two h2
  omega

/-- The case `b ≥ 0` of `no_common_period`, with natural numbers. -/
theorem no_common_period_nat (a b : ℕ) : (2 * (b : ℝ) + 1) * Real.log 2 ≠ 2 * (a : ℝ) * Real.log 3 := by
  intro h
  have e : Real.log ((2 : ℝ) ^ (2 * b + 1)) = Real.log ((3 : ℝ) ^ (2 * a)) := by
    rw [Real.log_pow, Real.log_pow]; push_cast; linarith
  have hpow : (2 : ℝ) ^ (2 * b + 1) = (3 : ℝ) ^ (2 * a) :=
    Real.log_injOn_pos (Set.mem_Ioi.mpr (by positivity)) (Set.mem_Ioi.mpr (by positivity)) e
  exact three_pow_ne_two_pow a b (by exact_mod_cast hpow.symm)

/-- **No point of the line can give equality.** There is no real `t` with `t log 2 = 2π a` and
`t log 3 = (2b + 1) π`, `a`, `b` integers: that is, with `2^(-it) = 1` and `3^(-it) = -1`. -/
theorem no_common_period (t : ℝ) (a b : ℤ) (h2 : t * Real.log 2 = 2 * Real.pi * a)
    (h3 : t * Real.log 3 = (2 * b + 1) * Real.pi) : False := by
  have hπ : Real.pi ≠ 0 := Real.pi_ne_zero
  have hodd : (2 * (b : ℝ) + 1) ≠ 0 := by
    have : (2 * b + 1 : ℤ) ≠ 0 := by omega
    exact_mod_cast this
  have ht : t ≠ 0 := by
    rintro rfl
    rw [zero_mul] at h3
    exact mul_ne_zero hodd hπ h3.symm
  -- cross-multiplication: (2b + 1) log 2 = 2a log 3
  have hx : (2 * (b : ℝ) + 1) * Real.log 2 = 2 * (a : ℝ) * Real.log 3 := by
    have : t * Real.pi * ((2 * (b : ℝ) + 1) * Real.log 2) = t * Real.pi * (2 * (a : ℝ) * Real.log 3) := by
      linear_combination (2 * (b : ℝ) + 1) * Real.pi * h2 - 2 * Real.pi * (a : ℝ) * h3
    exact mul_left_cancel₀ (mul_ne_zero ht hπ) this
  have hl2 : 0 < Real.log 2 := Real.log_pos (by norm_num)
  have hl3 : 0 < Real.log 3 := Real.log_pos (by norm_num)
  rcases le_or_gt 0 b with hb | hb
  · -- then a ≥ 0 as well, and both are natural numbers
    have ha : 0 ≤ a := by
      by_contra hneg
      have ha' : (a : ℝ) < 0 := by exact_mod_cast not_le.mp hneg
      have hb' : (0 : ℝ) ≤ b := by exact_mod_cast hb
      nlinarith [mul_pos hl2 hl3, mul_nonneg hb' hl2.le, mul_pos_of_neg_of_neg ha' (neg_neg_of_pos hl3)]
    obtain ⟨a', rfl⟩ := Int.eq_ofNat_of_zero_le ha
    obtain ⟨b', rfl⟩ := Int.eq_ofNat_of_zero_le hb
    exact no_common_period_nat a' b' (by exact_mod_cast hx)
  · -- b < 0: change the signs; -(2b + 1) = 2(-b - 1) + 1
    have hb1 : 0 ≤ -b - 1 := by omega
    have ha : 0 ≤ -a := by
      by_contra hneg
      have ha' : (0 : ℝ) < a := by exact_mod_cast (by omega : 0 < a)
      have hb' : (b : ℝ) ≤ -1 := by exact_mod_cast (by omega : b ≤ -1)
      nlinarith [mul_pos ha' hl3, mul_pos hl2 hl3]
    obtain ⟨a', ha'⟩ := Int.eq_ofNat_of_zero_le ha
    obtain ⟨b', hb'⟩ := Int.eq_ofNat_of_zero_le hb1
    have ea : (a : ℝ) = -(a' : ℝ) := by
      have : a = -(a' : ℤ) := by omega
      rw [this]; push_cast; ring
    have eb : (b : ℝ) = -(b' : ℝ) - 1 := by
      have : b = -(b' : ℤ) - 1 := by omega
      rw [this]; push_cast; ring
    refine no_common_period_nat a' b' ?_
    rw [ea, eb] at hx
    linarith

/-- Linear arithmetic: with `D ≠ 0`, `-16 D + 4 N = 0` exactly when `N / D = 4`. In the hand proof
`D = (1 - 2^(3-s)) L(s, χ) ζ(s-2)` and `N = (1 - 2^(1-s)) ζ(s) L(s-2, χ)`. -/
theorem zero_iff_quotient_eq_four (N D : ℂ) (hD : D ≠ 0) : -16 * D + 4 * N = 0 ↔ N / D = 4 := by
  rw [div_eq_iff hD]
  constructor
  · intro h; linear_combination (1 / 4 : ℂ) * h
  · intro h; linear_combination (4 : ℂ) * h

/-- Linear arithmetic: a number of norm at most `M < 4` is not 4. -/
theorem ne_four_of_norm_le (Q : ℂ) (M : ℝ) (hQ : ‖Q‖ ≤ M) (hM : M < 4) : Q ≠ 4 := by
  rintro rfl
  have : ‖(4 : ℂ)‖ = 4 := by simp
  linarith

end DualScale.Elenchus.Autoresearch.Round9Kernels
