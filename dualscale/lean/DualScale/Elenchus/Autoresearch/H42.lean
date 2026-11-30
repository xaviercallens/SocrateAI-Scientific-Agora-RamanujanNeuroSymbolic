import Mathlib

/-!
# H42: rank-crank inequality `M(m,n) <= N(m,n)` for `n >= m^2` -- what can be proved (round 2)

Source: docs/elenchus/autoresearch/hypotheses/H42.md, deep/H42.md. Written by an AI agent, no human
review. Nothing here is claimed new.

## NOT proved (stated honestly)

The inequality `M(m,n) <= N(m,n)` for `m >= 7`, `n >= m^2`, and its sharp shape, are NOT proved here.
A proof needs uniform asymptotics of `M(m,n) - N(m,n)` with explicit error terms for `n >= m^2`
(Hardy-Ramanujan-Rademacher-type bounds on `p(n)` and its differences, as in Bringmann-Dousse,
Dousse-Mertens, Mao-Shi-Zhu style estimates); that is far beyond Mathlib. This file proves only the
exact algebraic and elementary-real skeleton of the heuristic leading-order argument of deep/H42.md.

## What is proved (no `sorry`, no axiom beyond propext, Classical.choice, Quot.sound)

With `a k = (-1)^(k+1) k^3` (the coefficient sequence of `Li_{-3}(-u)`):

* `numerator_identity`: for `A = q^(k(k-1)/2 + k m)`, `B = q^(k^2)`, `C = q^k` in any commutative ring
  (exponent identity `k(3k-1) = k(k-1) + 2 k^2`, i.e. `k(3k-1)/2 = k(k-1)/2 + k^2`, proved in `exp_identity`):
  `A*B*(1-C) - A*(1-C) = -(A*(1-C)*(1-B))`, i.e. the rank numerator minus the crank numerator
  is `-q^(k(k-1)/2+km) (1-q^k)(1-q^(k^2))`. This is the exact identity
  `sum_n (M(m,n)-N(m,n)) q^n = (1/(q)_inf) sum_k (-1)^(k-1) q^(k(k-1)/2+km)(1-q^k)(1-q^(k^2))`
  at the level of one summand (the two generating-function formulas themselves are the classical
  Atkin-Swinnerton-Dyer / Andrews-Garvan formulas and are taken as given, not proved here).
* `fourth_difference`: `a(n+4) + 4 a(n+3) + 6 a(n+2) + 4 a(n+1) + a(n) = 0` for all `n`, and the
  initial convolution values `1, -4, 1, 0` (`init_conv`), i.e. `(1+X)^4 * sum a_k X^k = X(1-4X+X^2)`
  coefficientwise. Hence the leading-order function is `S(x) = u(1-4u+u^2)/(1+u)^4`, `u = e^(-x)`.
* `exp_lower`: `exp(-13/10) > 27/100`.
* `quad_neg`: for `27/100 <= u <= 1`, `u^2 - 4u + 1 < 0`.
* `S_neg_of_le`: for `0 < x <= 13/10`, `u = exp(-x)` gives `u*(u^2-4u+1) < 0` (so `S(x) < 0`).
* `leading_sign`: for naturals `m >= 1`, `n >= m^2`: `x = pi*m/sqrt(6n) <= 13/10` hence
  `S(x) < 0`. Interpretation (heuristic, NOT a theorem about M and N): the leading term of
  `(M(m,n)-N(m,n)) / (p(n) beta^2)`, `beta = pi/sqrt(6n)`, is negative on the whole region `n >= m^2`;
  its sign changes at `x0 = ln(2+sqrt 3) = 1.31696`, i.e. `n/m^2 = pi^2/(6 x0^2) = 0.94843`.
  The margin `1.2825 < 1.30 < 1.31696` is what the `n >= m^2` threshold rests on.
-/

namespace DualScale.Elenchus.Autoresearch.H42

theorem exp_identity (k : ℕ) : k * (3 * k - 1) = k * (k - 1) + 2 * k ^ 2 := by
  rcases Nat.eq_zero_or_pos k with rfl | hk
  · simp
  · obtain ⟨j, rfl⟩ : ∃ j, k = j + 1 := ⟨k - 1, by omega⟩
    have h1 : 3 * (j + 1) - 1 = 3 * j + 2 := by omega
    have h2 : j + 1 - 1 = j := by omega
    rw [h1, h2]; ring

theorem numerator_identity {R : Type*} [CommRing R] (A B C : R) :
    A * B * (1 - C) - A * (1 - C) = -(A * (1 - C) * (1 - B)) := by ring

/-- `a k = (-1)^(k+1) k^3`. -/
def a (k : ℕ) : ℤ := (-1) ^ (k + 1) * (k : ℤ) ^ 3

theorem fourth_difference (n : ℕ) :
    a (n + 4) + 4 * a (n + 3) + 6 * a (n + 2) + 4 * a (n + 1) + a n = 0 := by
  unfold a
  have e4 : (-1 : ℤ) ^ (n + 4 + 1) = (-1) ^ (n + 1) := by
    rw [show n + 4 + 1 = (n + 1) + 4 by ring, pow_add]; norm_num
  have e3 : (-1 : ℤ) ^ (n + 3 + 1) = -(-1) ^ (n + 1) := by
    rw [show n + 3 + 1 = (n + 1) + 3 by ring, pow_add]; norm_num
  have e2 : (-1 : ℤ) ^ (n + 2 + 1) = (-1) ^ (n + 1) := by
    rw [show n + 2 + 1 = (n + 1) + 2 by ring, pow_add]; norm_num
  have e1 : (-1 : ℤ) ^ (n + 1 + 1) = -(-1) ^ (n + 1) := by
    rw [pow_succ]; ring
  rw [e4, e3, e2, e1]
  push_cast
  ring

/-- Initial coefficients of `(1+X)^4 * sum a_k X^k`: `X - 4X^2 + X^3`. -/
theorem init_conv :
    a 1 = 1 ∧ a 2 + 4 * a 1 = -4 ∧ a 3 + 4 * a 2 + 6 * a 1 = 1 ∧
      a 4 + 4 * a 3 + 6 * a 2 + 4 * a 1 = 0 := by
  unfold a; norm_num

theorem exp_lower : (27 / 100 : ℝ) < Real.exp (-(13 / 10)) := by
  have he : Real.exp 1 < 2.7182818286 := Real.exp_one_lt_d9
  have hpos : 0 < Real.exp (13 / 10) := Real.exp_pos _
  have hpow : Real.exp (13 / 10) ^ 10 = Real.exp 1 ^ 13 := by
    rw [← Real.exp_nat_mul, ← Real.exp_nat_mul]; norm_num
  have h13 : Real.exp 1 ^ 13 < (2.7182818286 : ℝ) ^ 13 :=
    pow_lt_pow_left₀ he (Real.exp_pos 1).le (by norm_num)
  have hlt : Real.exp (13 / 10) < 3.7 := by
    by_contra hc
    push Not at hc
    have : (3.7 : ℝ) ^ 10 ≤ Real.exp (13 / 10) ^ 10 := pow_le_pow_left₀ (by norm_num) hc 10
    rw [hpow] at this
    have : (3.7 : ℝ) ^ 10 < (2.7182818286 : ℝ) ^ 13 := lt_of_le_of_lt this h13
    norm_num at this
  rw [Real.exp_neg]
  rw [lt_inv_comm₀ (by norm_num) hpos]
  linarith

theorem quad_neg {u : ℝ} (h0 : 27 / 100 ≤ u) (h1 : u ≤ 1) : u ^ 2 - 4 * u + 1 < 0 := by
  nlinarith [mul_nonneg (sub_nonneg.2 h0) (sub_nonneg.2 h1)]

theorem S_neg_of_le {x : ℝ} (hx0 : 0 < x) (hx : x ≤ 13 / 10) :
    Real.exp (-x) * (Real.exp (-x) ^ 2 - 4 * Real.exp (-x) + 1) < 0 := by
  have hu0 : 27 / 100 < Real.exp (-x) := by
    have : Real.exp (-(13 / 10)) ≤ Real.exp (-x) := Real.exp_le_exp.2 (by linarith)
    linarith [exp_lower]
  have hu1 : Real.exp (-x) ≤ 1 := by
    rw [Real.exp_le_one_iff]; linarith
  have := quad_neg hu0.le hu1
  exact mul_neg_of_pos_of_neg (Real.exp_pos _) this

theorem leading_sign (m n : ℕ) (hm : 1 ≤ m) (hn : m ^ 2 ≤ n) :
    Real.exp (-(Real.pi * m / Real.sqrt (6 * n))) *
      (Real.exp (-(Real.pi * m / Real.sqrt (6 * n))) ^ 2 -
        4 * Real.exp (-(Real.pi * m / Real.sqrt (6 * n))) + 1) < 0 := by
  have hm' : (1 : ℝ) ≤ m := by exact_mod_cast hm
  have hn' : (m : ℝ) ^ 2 ≤ n := by exact_mod_cast hn
  have hnpos : (0 : ℝ) < n := by nlinarith
  have hs : 0 < Real.sqrt (6 * n) := Real.sqrt_pos.2 (by positivity)
  have hpi : Real.pi < 3.15 := Real.pi_lt_d2
  have hpi0 : 0 < Real.pi := Real.pi_pos
  apply S_neg_of_le
  · positivity
  · rw [div_le_iff₀ hs]
    -- (pi*m)^2 <= (13/10)^2 * 6 n, then take square roots
    have hsq : (Real.sqrt (6 * n)) ^ 2 = 6 * n := Real.sq_sqrt (by positivity)
    have hmain : (Real.pi * m) ^ 2 ≤ (13 / 10 * Real.sqrt (6 * n)) ^ 2 := by
      rw [mul_pow, mul_pow, hsq]
      have hp2 : Real.pi ^ 2 ≤ 3.15 ^ 2 := by nlinarith
      have hm2 : 0 ≤ (m : ℝ) ^ 2 := by positivity
      nlinarith [mul_le_mul_of_nonneg_right hp2 hm2]
    exact abs_le_of_sq_le_sq' hmain (by positivity) |>.2
end DualScale.Elenchus.Autoresearch.H42

#print axioms DualScale.Elenchus.Autoresearch.H42.leading_sign
#print axioms DualScale.Elenchus.Autoresearch.H42.fourth_difference
