import Mathlib

/-!
# Elenchus candidates: Ramanujan letter (Ono), page 75 (section VII)

Source transcription: docs/elenchus/transcriptions/ramanujan-ono-75.md

Status: OPEN CANDIDATES, with one exception. Items (1) and (5) are statements only.
Item (7), literal reading, is REFUTED: `ono75_item7_nearest_integer_literal_false`
proves its negation (standard axioms only), using the failure at n = 36.

Stated: items (1), (5), (7).
Not stated:
* (2), (3), (6): the denominators, the range, or the continued fraction are illegible.
* (4): the leading coefficient is read as 3 but Euler-Maclaurin gives 2. This is
  already in the T2 queue.

WARNING on item (7). A Layer-0 exact-integer check of the literal "nearest integer"
reading against the coefficients of 1/(1 - 2x + 2x^4 - 2x^9 + ...) finds 143
mismatches for n in 1..200. The first is n = 20: the coefficient is 7336 and the
RHS is 7336.516..., which rounds to 7337. The candidate below is the literal
reading and is FALSE (proved below at n = 36, where sqrt n is rational; n = 20 is
the first failure but is not the one formalised). T2 must still decide the intended
(asymptotic) meaning.
-/

open Real Filter Topology

namespace DualScale.Elenchus.Candidates

/-- Item (1): sum_{k=1}^x k^2 log k minus
    [x(x+1)(2x+1)/6 log x - x^3/9 + zeta(3)/(4 pi^2) + x/12] tends to 0.
    Here zeta(3) is written as Ramanujan's 1/1^3 + 1/2^3 + ... . The "- 1/(360x) + &c."
    tail is o(1). Layer-0 check: with the -1/(360x) term included, the residual is
    1.3e-7, 1.3e-10, 1.3e-13 at x = 10, 100, 1000. -/
def ono75_item1_square_log_sum : Prop :=
  Tendsto
    (fun x : ℕ =>
      (∑ k ∈ Finset.Icc 1 x, (k : ℝ) ^ 2 * Real.log k)
        - ((x : ℝ) * (x + 1) * (2 * x + 1) / 6 * Real.log x - (x : ℝ) ^ 3 / 9
            + (1 / (4 * Real.pi ^ 2)) * (∑' n : ℕ, (1 : ℝ) / ((n : ℝ) + 1) ^ 3)
            + (x : ℝ) / 12))
    atTop (𝓝 0)

/-- Item (5): S = sum_{k >= 1} k^(k-2) / (1000 + k)^k (terms 1/1001, 1/1002^2,
    3/1003^3, 4^2/1004^4, ...). "1/1000 - S = 1.0125 x 10^-440 nearly" is read as:
    the deficit equals 1.0125e-440 to the 5 significant digits shown.
    Layer-0 check (mpmath, 520 digits, Euler-Maclaurin tail from k = 20000):
    deficit = 1.012494035e-440. The meaning of "nearly" is a T2 decision. -/
def ono75_item5_near_identity : Prop :=
  |((1 : ℝ) / 1000
      - ∑' k : ℕ, ((k : ℝ) + 1) ^ ((k : ℤ) - 1) / (1001 + (k : ℝ)) ^ (k + 1))
    - 10125 / 10000 * (10 : ℝ) ^ (-440 : ℤ)|
    ≤ 5 / 100000 * (10 : ℝ) ^ (-440 : ℤ)

/-- Coefficients of 1 - 2x + 2x^4 - 2x^9 + 2x^16 - ...: 1 at 0, 2(-1)^k at k^2 for
    k >= 1, and 0 elsewhere. -/
def ono75ThetaCoeff (j : ℕ) : ℤ :=
  if j = 0 then 1 else if Nat.sqrt j ^ 2 = j then 2 * (-1) ^ Nat.sqrt j else 0

/-- Item (7), LITERAL reading, expected FALSE (see the module warning).
    If c is the coefficient sequence of 1/(1 - 2x + 2x^4 - ...), then for every
    n >= 1, c n is the nearest integer to (1/(4n))(cosh(pi sqrt n) - sinh(pi sqrt n)/(pi sqrt n)).
    The hypotheses fix c uniquely: c 0 = 1, and the Cauchy product with the
    theta coefficients vanishes in every positive degree. -/
def ono75_item7_nearest_integer_literal : Prop :=
  ∀ c : ℕ → ℤ, c 0 = 1 →
    (∀ n : ℕ, 1 ≤ n → ∑ j ∈ Finset.range (n + 1), ono75ThetaCoeff j * c (n - j) = 0) →
    ∀ n : ℕ, 1 ≤ n →
      c n = round ((Real.cosh (Real.pi * Real.sqrt n)
                    - Real.sinh (Real.pi * Real.sqrt n) / (Real.pi * Real.sqrt n)) / (4 * n))

/-! ## Refutation of the literal reading of item (7)

The coefficients are computed exactly by a structural recursion, checked by the kernel
at n = 36, and compared with a rigorous upper bound on Ramanujan's expression. -/

/-- Reversed coefficient list `[c n, ..., c 0]` of 1/(1 - 2x + 2x^4 - ...). -/
def ono75CList : ℕ → List ℤ
  | 0 => [1]
  | n + 1 =>
    (-(∑ j ∈ Finset.range (n + 1), ono75ThetaCoeff (j + 1) * (ono75CList n).getD j 0))
      :: ono75CList n

/-- The coefficient of x^n in 1/(1 - 2x + 2x^4 - 2x^9 + ...). -/
def ono75C (n : ℕ) : ℤ := (ono75CList n).headI

lemma ono75CList_getD (n i : ℕ) (hi : i ≤ n) : (ono75CList n).getD i 0 = ono75C (n - i) := by
  induction n generalizing i with
  | zero =>
    obtain rfl : i = 0 := by omega
    rfl
  | succ n ih =>
    cases i with
    | zero => rfl
    | succ i =>
      have : (ono75CList (n + 1)).getD (i + 1) 0 = (ono75CList n).getD i 0 := rfl
      rw [this, ih i (by omega)]
      congr 1
      omega

lemma ono75C_zero : ono75C 0 = 1 := rfl

lemma ono75C_recurrence (n : ℕ) (hn : 1 ≤ n) :
    ∑ j ∈ Finset.range (n + 1), ono75ThetaCoeff j * ono75C (n - j) = 0 := by
  obtain ⟨m, rfl⟩ : ∃ m, n = m + 1 := ⟨n - 1, by omega⟩
  rw [Finset.sum_range_succ']
  have h0 : ono75ThetaCoeff 0 = 1 := rfl
  have hc : ono75C (m + 1)
      = -(∑ j ∈ Finset.range (m + 1), ono75ThetaCoeff (j + 1) * (ono75CList m).getD j 0) := rfl
  rw [h0, Nat.sub_zero, one_mul, hc]
  have : ∀ j ∈ Finset.range (m + 1),
      ono75ThetaCoeff (j + 1) * ono75C (m + 1 - (j + 1))
        = ono75ThetaCoeff (j + 1) * (ono75CList m).getD j 0 := by
    intro j hj
    rw [ono75CList_getD m j (by simpa [Nat.lt_succ_iff] using hj)]
    congr 2
    omega
  rw [Finset.sum_congr rfl this]
  ring

lemma ono75C_36 : ono75C 36 = 504886 := by decide +kernel

/-- Upper bound: exp(6 pi) < 153552940. -/
lemma ono75_exp_six_pi_lt : Real.exp (6 * π) < 153552940 := by
  have hpi : π < 3.141592654 := lt_trans Real.pi_lt_d20 (by norm_num)
  set x0 : ℝ := 19 - 6 * 3.141592654 with hx0
  have hx0pos : (0 : ℝ) ≤ x0 := by rw [hx0]; norm_num
  have hT : ∑ i ∈ Finset.range 7, x0 ^ i / (i.factorial : ℝ) ≤ Real.exp x0 :=
    Real.sum_le_exp_of_nonneg hx0pos 7
  have hmono : Real.exp x0 ≤ Real.exp (19 - 6 * π) := by
    apply Real.exp_le_exp.mpr
    rw [hx0]; linarith
  have h19 : Real.exp 19 < (2.7182818286 : ℝ) ^ 19 := by
    have : Real.exp 19 = Real.exp 1 ^ 19 := by
      rw [← Real.exp_nat_mul]; norm_num
    rw [this]
    exact pow_lt_pow_left₀ Real.exp_one_lt_d9 (Real.exp_pos 1).le (by norm_num)
  have hsplit : Real.exp (6 * π) * Real.exp (19 - 6 * π) = Real.exp 19 := by
    rw [← Real.exp_add]; congr 1; ring
  have hTval : (11623502996 : ℝ) / 10000000000 ≤ ∑ i ∈ Finset.range 7, x0 ^ i / (i.factorial : ℝ) := by
    rw [hx0]
    norm_num [Finset.sum_range_succ, Nat.factorial]
  have hE : (11623502996 : ℝ) / 10000000000 ≤ Real.exp (19 - 6 * π) := le_trans hTval (le_trans hT hmono)
  have hpos : 0 < Real.exp (6 * π) := Real.exp_pos _
  have : Real.exp (6 * π) * (11623502996 / 10000000000) < (2.7182818286 : ℝ) ^ 19 := by
    calc Real.exp (6 * π) * (11623502996 / 10000000000)
        ≤ Real.exp (6 * π) * Real.exp (19 - 6 * π) := by gcongr
      _ = Real.exp 19 := hsplit
      _ < _ := h19
  have hnum : (2.7182818286 : ℝ) ^ 19 < 153552940 * (11623502996 / 10000000000) := by norm_num
  nlinarith

/-- The literal "nearest integer" reading of item (7) is FALSE: it fails at n = 36,
    where the coefficient is 504886 but Ramanujan's expression is below 504885.5. -/
theorem ono75_item7_nearest_integer_literal_false : ¬ ono75_item7_nearest_integer_literal := by
  intro h
  have h36 := h ono75C ono75C_zero ono75C_recurrence 36 (by norm_num)
  rw [ono75C_36] at h36
  have hsqrt : Real.sqrt ((36 : ℕ) : ℝ) = 6 := by
    rw [show ((36 : ℕ) : ℝ) = 6 ^ 2 by norm_num]
    exact Real.sqrt_sq (by norm_num)
  rw [hsqrt, round_eq] at h36
  have hpi_lo : (3 : ℝ) < π := Real.pi_gt_three
  have hpi_hi : π < 3.141592654 := lt_trans Real.pi_lt_d20 (by norm_num)
  have hE := ono75_exp_six_pi_lt
  have hEpos : 0 < Real.exp (π * 6) := Real.exp_pos _
  have hEinv : Real.exp (-(π * 6)) < 1 := by
    have := Real.exp_lt_exp.mpr (show -(π * 6) < 0 by nlinarith)
    simpa using this
  have hEinvpos : 0 < Real.exp (-(π * 6)) := Real.exp_pos _
  rw [show (6 : ℝ) * π = π * 6 by ring] at hE
  -- F := the real expression; show F < 504885.5
  have hF : (Real.cosh (π * 6) - Real.sinh (π * 6) / (π * 6)) / (4 * ((36 : ℕ) : ℝ))
      < 504885.5 := by
    rw [Real.cosh_eq, Real.sinh_eq]
    have hs : (0 : ℝ) < π * 6 := by positivity
    have hs_hi : π * 6 < 18.849555924 := by linarith
    have key : (Real.exp (π * 6) + Real.exp (-(π * 6))) / 2
        - (Real.exp (π * 6) - Real.exp (-(π * 6))) / 2 / (π * 6)
        ≤ Real.exp (π * 6) * (1 / 2 - 1 / (2 * (π * 6))) + 1 := by
      have h1 : Real.exp (-(π * 6)) * (1 / 2 + 1 / (2 * (π * 6))) ≤ 1 := by
        have : 1 / (2 * (π * 6)) ≤ 1 / 2 := by
          rw [div_le_div_iff₀ (by positivity) (by norm_num)]; nlinarith
        nlinarith
      have : (Real.exp (π * 6) + Real.exp (-(π * 6))) / 2
          - (Real.exp (π * 6) - Real.exp (-(π * 6))) / 2 / (π * 6)
          = Real.exp (π * 6) * (1 / 2 - 1 / (2 * (π * 6)))
            + Real.exp (-(π * 6)) * (1 / 2 + 1 / (2 * (π * 6))) := by
        field_simp; ring
      linarith
    have hcoef : 1 / 2 - 1 / (2 * (π * 6)) ≤ 1 / 2 - 1 / (2 * 18.849555924) := by
      have : 1 / (2 * (18.849555924 : ℝ)) ≤ 1 / (2 * (π * 6)) := by
        apply one_div_le_one_div_of_le (by positivity); linarith
      linarith
    have hcoefpos : (0 : ℝ) ≤ 1 / 2 - 1 / (2 * 18.849555924) := by norm_num
    have hprod : Real.exp (π * 6) * (1 / 2 - 1 / (2 * (π * 6)))
        ≤ 153552940 * (1 / 2 - 1 / (2 * 18.849555924)) := by
      have hcp : 0 ≤ 1 / 2 - 1 / (2 * (π * 6)) := by
        have : 1 / (2 * (π * 6)) ≤ 1 / 2 := by
          rw [div_le_div_iff₀ (by positivity) (by norm_num)]; nlinarith
        linarith
      calc Real.exp (π * 6) * (1 / 2 - 1 / (2 * (π * 6)))
          ≤ 153552940 * (1 / 2 - 1 / (2 * (π * 6))) := by gcongr
        _ ≤ 153552940 * (1 / 2 - 1 / (2 * 18.849555924)) := by gcongr
    have hnum : (153552940 : ℝ) * (1 / 2 - 1 / (2 * 18.849555924)) + 1 < 504885.5 * 144 := by
      norm_num
    rw [div_lt_iff₀ (by norm_num)]
    norm_num at hnum ⊢
    linarith
  have hfloor := Int.floor_le
    ((Real.cosh (π * 6) - Real.sinh (π * 6) / (π * 6)) / (4 * ((36 : ℕ) : ℝ)) + 1 / 2)
  rw [← h36] at hfloor
  norm_num at hfloor hF
  linarith


end DualScale.Elenchus.Candidates
