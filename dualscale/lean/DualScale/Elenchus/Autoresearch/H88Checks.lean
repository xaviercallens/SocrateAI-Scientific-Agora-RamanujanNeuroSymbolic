/-
H88, the arithmetic only. Written 2026-12-27 by an AI agent; compiled, not reviewed by a human.

H88 (`docs/elenchus/autoresearch/hypotheses/H88.md`) says that the difference between Ramanujan's asymptotic
formula `M(t)` and the series `G(t) = ∑ q^(n(n+1)/2) (-q; q)_n`, `q = e^(-t)`, is, at eight points, what the
series `e^(11t/60) ∑ g_k (t/60)^k / k!` predicts, where `∑ g_k y^(2k)/(2k)! = cosh(3y) / (2 cosh(10y) - 1)`.
The certificate of H88 is an interval computation in Python. This file contains NOTHING about `G`, `M` or any
asymptotic expansion. It checks, in the kernel, the three pieces of arithmetic that the statement relies on:

  * `cosh_fifteen`, `genFun_eq`: `cosh(3y) cosh(5y) / cosh(15y) = cosh(3y) / (2 cosh(10y) - 1)` for every real `y`
    (the search that found the function returned it in the first form);
  * `g_recurrence`: the nine integers `g_0, ..., g_8` satisfy
    `g_k + 2 ∑_{j=1}^{k} C(2k, 2j) 100^j g_(k-j) = 9^k`, which is the coefficient of `y^(2k)/(2k)!` in
    `(2 cosh(10y) - 1) ∑ g_k y^(2k)/(2k)! = cosh(3y)`;
  * `c_values`: `c_k = ∑_{j ≤ k} (11/60)^(k-j)/(k-j)! · g_j/(60^j j!)` are the nine rationals of the statement,
    `1, -3, 57/2, -873/2, 74555/8, ...`;
  * `c_three_control`: the coefficient of `t^3` is `-873/2` and not `-921/2`, the value of the reading "one real
    character" that H87 contradicted.

The link between the recurrence and the function (a product of two power series) is stated in this comment and is
not formalised.
-/
import Mathlib

namespace DualScale.Elenchus.Autoresearch.H88Checks

/-- `cosh(15y) = cosh(5y) (2 cosh(10y) - 1)`. -/
theorem cosh_fifteen (y : ℝ) :
    Real.cosh (15 * y) = Real.cosh (5 * y) * (2 * Real.cosh (10 * y) - 1) := by
  have h3 := Real.cosh_three_mul (5 * y)
  have h2 := Real.cosh_two_mul (5 * y)
  have hs := Real.cosh_sq (5 * y)
  rw [show (15 : ℝ) * y = 3 * (5 * y) by ring, show (10 : ℝ) * y = 2 * (5 * y) by ring, h3, h2]
  linear_combination 2 * Real.cosh (5 * y) * hs

/-- The two forms of the generating function agree for every real `y`. -/
theorem genFun_eq (y : ℝ) :
    Real.cosh (3 * y) * Real.cosh (5 * y) / Real.cosh (15 * y)
      = Real.cosh (3 * y) / (2 * Real.cosh (10 * y) - 1) := by
  have h5 : Real.cosh (5 * y) ≠ 0 := (Real.cosh_pos _).ne'
  rw [cosh_fifteen, mul_comm (Real.cosh (5 * y)) (2 * Real.cosh (10 * y) - 1), mul_div_mul_right _ _ h5]

/-- The denominator `2 cosh(10y) - 1` is at least `1`: the function has no real pole. -/
theorem denominator_ge_one (y : ℝ) : 1 ≤ 2 * Real.cosh (10 * y) - 1 := by
  have := Real.one_le_cosh (10 * y)
  linarith

/-- `g_0, ..., g_8`. -/
def gList : List ℤ :=
  [1, -191, 209281, -572542271, 2923739324161, -23995175399189951, 288828885377921984641,
    -4793522567122965662663231, 104908042148519134864244190721]

def g (k : ℕ) : ℤ := gList.getD k 0

/-- `g_k + 2 ∑_{j=1}^{k} C(2k, 2j) 100^j g_(k-j)`. -/
def gLeft (k : ℕ) : ℤ :=
  g k + 2 * ((List.range k).map fun i => (Nat.choose (2 * k) (2 * (i + 1)) : ℤ) * 100 ^ (i + 1) * g (k - (i + 1))).sum

theorem g_recurrence : ∀ k < 9, gLeft k = 9 ^ k := by decide +kernel

/-- Non-vacuity: with `g_1 = -190` the recurrence fails at `k = 1`. -/
theorem g_recurrence_control : (-190 : ℤ) + 2 * ((Nat.choose 2 2 : ℤ) * 100 ^ 1 * 1) ≠ 9 ^ 1 := by decide

/-- `c_k = ∑_{j ≤ k} (11/60)^(k-j)/(k-j)! · g_j/(60^j j!)`. -/
def c (k : ℕ) : ℚ :=
  ((List.range (k + 1)).map fun j =>
    (11 / 60 : ℚ) ^ (k - j) / (Nat.factorial (k - j) : ℚ) * ((g j : ℚ) / ((60 : ℚ) ^ j * (Nat.factorial j : ℚ)))).sum

theorem c_values :
    (List.range 9).map c =
      [1, -3, 57 / 2, -873 / 2, 74555 / 8, -10217361 / 40, 684086113 / 80, -189382318291 / 560,
        41472649672847 / 2688] := by
  decide +kernel

/-- The coefficient of `t^3` is `-873/2`; the value `-921/2` of the refuted reading differs from it by `24`. -/
theorem c_three_control : c 3 = -873 / 2 ∧ c 3 ≠ -921 / 2 ∧ c 3 - (-921 / 2) = 24 := by decide +kernel

end DualScale.Elenchus.Autoresearch.H88Checks

section AxiomCheck
open DualScale.Elenchus.Autoresearch.H88Checks
#print axioms cosh_fifteen
#print axioms genFun_eq
#print axioms denominator_ge_one
#print axioms g_recurrence
#print axioms g_recurrence_control
#print axioms c_values
#print axioms c_three_control
end AxiomCheck
