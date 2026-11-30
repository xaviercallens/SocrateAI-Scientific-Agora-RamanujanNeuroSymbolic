import Mathlib

/-!
# Elenchus candidates: Ramanujan letter (Ono), page 75 (section VII)

Source transcription: docs/elenchus/transcriptions/ramanujan-ono-75.md

Status: OPEN CANDIDATES, with one exception. Items (1) to (6) are statements only
(candidates), with a few proved special cases and elementary lemmas listed below.
Item (7), literal reading, is REFUTED: `ono75_item7_nearest_integer_literal_false`
proves its negation (standard axioms only), using the failure at n = 36.

Stated: items (1), (2), (3), (4), (5), (6), (7).
* (2), (3), (6) were first recorded as illegible and (4) with leading coefficient 3;
  the image re-read gives the readings used in the section "Items (2), (3), (4), (6)".
* (4) is stated in a weaker form than the letter (first three terms only).

Proved (none of these proves a candidate):
* `ono75Theta_spec`: the definition of theta in item (2) satisfies the letter's equation;
* `ono75_item2_case_one`, `_two`, `_three`, `_four`, `_five`, `_six`: item (2) at
  x = 1, ..., 6 only (finitely many special cases; the statement for all x stays OPEN);
* `ono75CF_ge`, `ono75CF_pos`, `ono75CF_zero_bounds`: the truncations of the continued
  fraction of item (6) are positive and lie in [2a, 2a + 1/a].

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

/-! ## Items (2), (3), (4), (6): candidates from the image re-read

Readings used (image re-read of page 75; they replace the earlier "illegible" verdict):
* (2) theta = 1/3 + 4/(135(x + k)) with k between 2/21 and 8/45;
* (3) denominator 5x^2 - x + theta, theta -> 0;
* (4) leading coefficient 2 (the earlier reading 3 is numerically false);
* (6) continued fraction 2a + 1/(a + 2/(2a + 3/(a + 4/(2a + ...)))).
Each candidate was checked numerically (mpmath, 40 digits) before being stated. A numerical
check is evidence, not a proof: the four `def ... : Prop` below are OPEN. -/

/-- Item (2): the theta of the letter, solved from
    1 + x/1! + ... + x^(x-1)/(x-1)! + (x^x/x!) theta = e^x/2.
    (For x = 0 the formula gives 1/2; the letter is about positive integers.) -/
noncomputable def ono75Theta (x : ℕ) : ℝ :=
  (Real.exp x / 2 - ∑ k ∈ Finset.range x, (x : ℝ) ^ k / (k.factorial : ℝ))
    * (x.factorial : ℝ) / (x : ℝ) ^ x

/-- `ono75Theta` does satisfy the defining equation of the letter (proved; this is only the
    statement that the definition above is the right one, not Ramanujan's claim). -/
theorem ono75Theta_spec (x : ℕ) :
    (∑ k ∈ Finset.range x, (x : ℝ) ^ k / (k.factorial : ℝ))
      + (x : ℝ) ^ x / (x.factorial : ℝ) * ono75Theta x = Real.exp x / 2 := by
  have hf : (x.factorial : ℝ) ≠ 0 := by exact_mod_cast x.factorial_ne_zero
  have hp : (x : ℝ) ^ x ≠ 0 := by
    rcases Nat.eq_zero_or_pos x with rfl | hx
    · simp
    · exact pow_ne_zero _ (by exact_mod_cast hx.ne')
  unfold ono75Theta
  field_simp
  ring

/-- Item (2) at one integer x: theta(x) = 1/3 + 4/(135(x + k)) with 2/21 < k < 8/45,
    written as two strict inequalities on theta(x). -/
def ono75Item2At (x : ℕ) : Prop :=
  1 / 3 + 4 / (135 * ((x : ℝ) + 8 / 45)) < ono75Theta x
    ∧ ono75Theta x < 1 / 3 + 4 / (135 * ((x : ℝ) + 2 / 21))

/-- Item (2), candidate (OPEN): for every integer x >= 1, theta(x) = 1/3 + 4/(135(x + k))
    with k strictly between 2/21 and 8/45.
    Both inequalities are stated strict: 8/45 is the value of k at x = 0 (theta(0) = 1/2) and
    2/21 is the limit of k as x -> infinity, so neither is attained for x >= 1.
    Layer-0 check (mpmath): k(1) = 0.14810, k(2) = 0.12693, k(10) = 0.10236,
    k(100) = 0.095963, k(1000) = 0.0953106, and 2/21 = 0.0952381; the bounds hold at
    x = 1..6, 10, 100, 1000. Proved below for x = 1, 2, 3, 4, 5, 6 only (exact value of
    theta(x) in terms of e, then the 9-decimal Mathlib bounds on e; an exact-rational check
    shows these bounds leave a margin of at least 9.3e-6 at x = 6). -/
def ono75_item2_theta_bounds : Prop :=
  ∀ x : ℕ, 1 ≤ x → ono75Item2At x

/-- theta(1) = e/2 - 1 (exact). -/
theorem ono75Theta_one : ono75Theta 1 = Real.exp 1 / 2 - 1 := by
  simp [ono75Theta]

/-- theta(2) = e^2/4 - 3/2 (exact). -/
theorem ono75Theta_two : ono75Theta 2 = Real.exp 1 ^ 2 / 4 - 3 / 2 := by
  have e2 : Real.exp ((2 : ℕ) : ℝ) = Real.exp 1 ^ 2 := by
    rw [← Real.exp_nat_mul]; simp
  unfold ono75Theta
  rw [e2]
  norm_num [Finset.sum_range_succ, Nat.factorial]
  ring

/-- theta(3) = e^3/9 - 17/9 (exact). -/
theorem ono75Theta_three : ono75Theta 3 = Real.exp 1 ^ 3 / 9 - 17 / 9 := by
  have e3 : Real.exp ((3 : ℕ) : ℝ) = Real.exp 1 ^ 3 := by
    rw [← Real.exp_nat_mul]; simp
  unfold ono75Theta
  rw [e3]
  norm_num [Finset.sum_range_succ, Nat.factorial]
  ring

/-- theta(4) = 3e^4/64 - 71/32 (exact). -/
theorem ono75Theta_four : ono75Theta 4 = 3 * Real.exp 1 ^ 4 / 64 - 71 / 32 := by
  have e4 : Real.exp ((4 : ℕ) : ℝ) = Real.exp 1 ^ 4 := by
    rw [← Real.exp_nat_mul]; simp
  unfold ono75Theta
  rw [e4]
  norm_num [Finset.sum_range_succ, Nat.factorial]
  ring

/-- theta(5) = 12e^5/625 - 1569/625 (exact). -/
theorem ono75Theta_five : ono75Theta 5 = 12 * Real.exp 1 ^ 5 / 625 - 1569 / 625 := by
  have e5 : Real.exp ((5 : ℕ) : ℝ) = Real.exp 1 ^ 5 := by
    rw [← Real.exp_nat_mul]; simp
  unfold ono75Theta
  rw [e5]
  norm_num [Finset.sum_range_succ, Nat.factorial]
  ring

/-- theta(6) = 5e^6/648 - 899/324 (exact). -/
theorem ono75Theta_six : ono75Theta 6 = 5 * Real.exp 1 ^ 6 / 648 - 899 / 324 := by
  have e6 : Real.exp ((6 : ℕ) : ℝ) = Real.exp 1 ^ 6 := by
    rw [← Real.exp_nat_mul]; simp
  unfold ono75Theta
  rw [e6]
  norm_num [Finset.sum_range_succ, Nat.factorial]
  ring

/-- SPECIAL CASE x = 1 of item (2) (proved). It does not prove `ono75_item2_theta_bounds`. -/
theorem ono75_item2_case_one : ono75Item2At 1 := by
  have hlo := Real.exp_one_gt_d9
  have hhi := Real.exp_one_lt_d9
  unfold ono75Item2At
  rw [ono75Theta_one]
  constructor <;> norm_num <;> linarith

/-- SPECIAL CASE x = 2 of item (2) (proved). It does not prove `ono75_item2_theta_bounds`. -/
theorem ono75_item2_case_two : ono75Item2At 2 := by
  have hlo : (2.7182818283 : ℝ) ^ 2 < Real.exp 1 ^ 2 :=
    pow_lt_pow_left₀ Real.exp_one_gt_d9 (by norm_num) (by norm_num)
  have hhi : Real.exp 1 ^ 2 < (2.7182818286 : ℝ) ^ 2 :=
    pow_lt_pow_left₀ Real.exp_one_lt_d9 (Real.exp_pos 1).le (by norm_num)
  unfold ono75Item2At
  rw [ono75Theta_two]
  constructor <;> norm_num at hlo hhi ⊢ <;> linarith

/-- SPECIAL CASE x = 3 of item (2) (proved). It does not prove `ono75_item2_theta_bounds`. -/
theorem ono75_item2_case_three : ono75Item2At 3 := by
  have hlo : (2.7182818283 : ℝ) ^ 3 < Real.exp 1 ^ 3 :=
    pow_lt_pow_left₀ Real.exp_one_gt_d9 (by norm_num) (by norm_num)
  have hhi : Real.exp 1 ^ 3 < (2.7182818286 : ℝ) ^ 3 :=
    pow_lt_pow_left₀ Real.exp_one_lt_d9 (Real.exp_pos 1).le (by norm_num)
  unfold ono75Item2At
  rw [ono75Theta_three]
  constructor <;> norm_num at hlo hhi ⊢ <;> linarith

/-- SPECIAL CASE x = 4 of item (2) (proved). It does not prove `ono75_item2_theta_bounds`. -/
theorem ono75_item2_case_four : ono75Item2At 4 := by
  have hlo : (2.7182818283 : ℝ) ^ 4 < Real.exp 1 ^ 4 :=
    pow_lt_pow_left₀ Real.exp_one_gt_d9 (by norm_num) (by norm_num)
  have hhi : Real.exp 1 ^ 4 < (2.7182818286 : ℝ) ^ 4 :=
    pow_lt_pow_left₀ Real.exp_one_lt_d9 (Real.exp_pos 1).le (by norm_num)
  unfold ono75Item2At
  rw [ono75Theta_four]
  constructor <;> norm_num at hlo hhi ⊢ <;> linarith

/-- SPECIAL CASE x = 5 of item (2) (proved). It does not prove `ono75_item2_theta_bounds`. -/
theorem ono75_item2_case_five : ono75Item2At 5 := by
  have hlo : (2.7182818283 : ℝ) ^ 5 < Real.exp 1 ^ 5 :=
    pow_lt_pow_left₀ Real.exp_one_gt_d9 (by norm_num) (by norm_num)
  have hhi : Real.exp 1 ^ 5 < (2.7182818286 : ℝ) ^ 5 :=
    pow_lt_pow_left₀ Real.exp_one_lt_d9 (Real.exp_pos 1).le (by norm_num)
  unfold ono75Item2At
  rw [ono75Theta_five]
  constructor <;> norm_num at hlo hhi ⊢ <;> linarith

/-- SPECIAL CASE x = 6 of item (2) (proved). It does not prove `ono75_item2_theta_bounds`. -/
theorem ono75_item2_case_six : ono75Item2At 6 := by
  have hlo : (2.7182818283 : ℝ) ^ 6 < Real.exp 1 ^ 6 :=
    pow_lt_pow_left₀ Real.exp_one_gt_d9 (by norm_num) (by norm_num)
  have hhi : Real.exp 1 ^ 6 < (2.7182818286 : ℝ) ^ 6 :=
    pow_lt_pow_left₀ Real.exp_one_lt_d9 (Real.exp_pos 1).le (by norm_num)
  unfold ono75Item2At
  rw [ono75Theta_six]
  constructor <;> norm_num at hlo hhi ⊢ <;> linarith

/-- Item (3), candidate (OPEN):
    sum_{n >= 0} (x^n/n!)^5 = (sqrt 5/(4 pi^2)) e^(5x) / (5x^2 - x + theta(x)) with
    theta(x) -> 0 as x -> +infinity. Here theta is eliminated: the statement is that
    (sqrt 5/(4 pi^2)) e^(5x) / (the series) - (5x^2 - x) tends to 0.
    This is exactly the letter's claim "theta vanishes when x is infinite"; no rate is claimed.
    Layer-0 check (mpmath): theta = 5.70e-3, 1.25e-3, 3.03e-4 at x = 5, 20, 80. -/
def ono75_item3_fifth_power_series : Prop :=
  Tendsto
    (fun x : ℝ =>
      Real.sqrt 5 / (4 * Real.pi ^ 2) * Real.exp (5 * x)
          / (∑' n : ℕ, (x ^ n / (n.factorial : ℝ)) ^ 5)
        - (5 * x ^ 2 - x))
    atTop (𝓝 0)

/-- Item (4), candidate (OPEN), WEAKER than the letter. The letter gives
    sum_{k >= 1} k^2/(e^(kx) - 1) = 2 zeta(3)/x^3 - 1/(12x) + x/1440 + x^3/181440
      + x^5/7257600 + x^7/159667200 + ... for small x.
    Only the first three terms are stated here, in the form
    (series - 2 zeta(3)/x^3 + 1/(12x)) / x -> 1/1440 as x -> 0+.
    The terms x^3/181440 and beyond, and the nature of the "..." (asymptotic, not claimed
    convergent), are not formalised. zeta(3) is written as 1/1^3 + 1/2^3 + ... as in item (1).
    The leading coefficient is 2; the earlier transcription read 3, which is false.
    Layer-0 check (mpmath): the quotient is 6.9583e-4, 6.94500e-4, 6.944447e-4 at
    x = 1/2, 1/10, 1/50, and 1/1440 = 6.944444e-4; the next two coefficients also match
    1/181440 and 1/7257600 to 4 digits at x = 1/50. -/
def ono75_item4_lambert_square_three_terms : Prop :=
  Tendsto
    (fun x : ℝ =>
      ((∑' k : ℕ, ((k : ℝ) + 1) ^ 2 / (Real.exp (((k : ℝ) + 1) * x) - 1))
          - (2 * (∑' n : ℕ, (1 : ℝ) / ((n : ℝ) + 1) ^ 3) / x ^ 3 - 1 / (12 * x))) / x)
    (𝓝[>] 0) (𝓝 (1 / 1440))

/-- Item (6): truncations of the continued fraction
    2a + 1/(a + 2/(2a + 3/(a + 4/(2a + ...)))).
    `ono75CF a n j` is the tail starting at level j (partial denominator 2a if j is even,
    a if j is odd; partial numerator j + 1 below it), cut after n further levels.
    `ono75CF a n 0` is the n-th truncation of the whole fraction. -/
noncomputable def ono75CF (a : ℝ) : ℕ → ℕ → ℝ
  | 0, j => if j % 2 = 0 then 2 * a else a
  | n + 1, j => (if j % 2 = 0 then 2 * a else a) + ((j : ℝ) + 1) / ono75CF a n (j + 1)

/-- Item (6), candidate (OPEN): for a > 0,
    integral_0^a e^(-x^2) dx = sqrt(pi)/2 - e^(-a^2)/(2a + 1/(a + 2/(2a + 3/(a + ...)))),
    the continued fraction being the limit of its truncations `ono75CF a n 0`.
    Layer-0 check (mpmath): the difference at truncation 300 is 8e-6, 8e-22, < 1e-40 for
    a = 1/4, 1, 3 (convergence is slow for small a). -/
def ono75_item6_erf_continued_fraction : Prop :=
  ∀ a : ℝ, 0 < a →
    Tendsto (fun n : ℕ => Real.sqrt Real.pi / 2 - Real.exp (-a ^ 2) / ono75CF a n 0)
      atTop (𝓝 (∫ x in (0 : ℝ)..a, Real.exp (-x ^ 2)))

/-- Every truncated tail is at least a, hence positive, when a > 0 (proved). So no
    division by zero occurs in `ono75_item6_erf_continued_fraction`. Elementary lemma only. -/
theorem ono75CF_ge (a : ℝ) (ha : 0 < a) (n j : ℕ) : a ≤ ono75CF a n j := by
  induction n generalizing j with
  | zero =>
    unfold ono75CF
    split_ifs <;> linarith
  | succ n ih =>
    have hpos : 0 < ono75CF a n (j + 1) := lt_of_lt_of_le ha (ih (j + 1))
    have hq : 0 ≤ ((j : ℝ) + 1) / ono75CF a n (j + 1) := by positivity
    unfold ono75CF
    split_ifs <;> linarith

/-- Positivity of every truncated tail for a > 0 (proved; elementary lemma only). -/
theorem ono75CF_pos (a : ℝ) (ha : 0 < a) (n j : ℕ) : 0 < ono75CF a n j :=
  lt_of_lt_of_le ha (ono75CF_ge a ha n j)

/-- Every truncation of item (6) lies between 2a and 2a + 1/a (proved):
    2a <= ono75CF a n 0 <= 2a + 1/a. Elementary lemma only; it says nothing about the limit. -/
theorem ono75CF_zero_bounds (a : ℝ) (ha : 0 < a) (n : ℕ) :
    2 * a ≤ ono75CF a n 0 ∧ ono75CF a n 0 ≤ 2 * a + 1 / a := by
  cases n with
  | zero =>
    simp [ono75CF]
    exact ha.le
  | succ n =>
    have hge := ono75CF_ge a ha n 1
    have hpos := ono75CF_pos a ha n 1
    have h1 : (0 : ℝ) ≤ 1 / ono75CF a n 1 := by positivity
    have h2 : 1 / ono75CF a n 1 ≤ 1 / a := one_div_le_one_div_of_le ha hge
    simp [ono75CF]
    constructor
    · simpa using h1
    · simpa using h2

end DualScale.Elenchus.Candidates
