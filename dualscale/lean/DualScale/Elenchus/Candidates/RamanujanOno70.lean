import Mathlib

/-!
# Elenchus candidates: Ramanujan letter (Ono), page 70 (sections II and III)

Source transcription: docs/elenchus/transcriptions/ramanujan-ono-70.md

Status: OPEN CANDIDATES. Nothing here is verified or marked Tier A.

The `def ... : Prop` entries are statements only. They assert nothing and carry
no proof obligation. They have no placeholder proofs.

The one proved result, `ono70_oddSqfree_hasSum_of_dirichlet`, is a conditional
reduction. It does not prove items (2)(b) or (2)(c). It shows that they follow
from two explicit Dirichlet-series hypotheses, using only the pointwise identity
1_{mu(n) = -1} = (mu(n)^2 - mu(n)) / 2. The hypotheses are not proved here.

Reading choices that need T2 sign-off:
* (2): "odd no of dissimilar prime divisors" is read as squarefree n with an odd
  number of prime factors. The listed members (30, 42 present, 4 absent) support
  this. For squarefree n, `cardFactors n` (Omega) equals the number of distinct
  primes (omega).
* (1), (2)(a), (3), (4): Ramanujan writes "=" for asymptotic statements. Each is
  stated in a standard asymptotic form, which is weaker than an exact equality.
Item II (primes 4n-1 vs 4n+1) and item III's opening are claims without a
formula, so they have no candidate.
-/

open Real Filter Topology ArithmeticFunction
open scoped ArithmeticFunction.Moebius ArithmeticFunction.Omega

namespace DualScale.Elenchus.Candidates

/-- The set of item (2), squarefree reading: n is squarefree and has an odd
    number of prime factors. -/
def ono70OddSqfree (n : ℕ) : Prop := Squarefree n ∧ Odd (Ω n)

open Classical in
/-- Item (1): the count of m < n of the form 2^p 3^q is asymptotic to
    (1/2) log(2n) log(3n) / (log 2 log 3), with error o(log n).
    The o(log n) reading is a T2 decision. A Layer-0 count gives
    (count - formula)/log n = -0.0056, -0.011, -0.0125 at n = 1e6, 1e12, 1e30. -/
def ono70_item1_smooth23_count : Prop :=
  Tendsto
    (fun n : ℕ =>
      ((((Finset.range n).filter (fun m => ∃ p q : ℕ, m = 2 ^ p * 3 ^ q)).card : ℝ)
        - (1 / 2) * Real.log (2 * n) * Real.log (3 * n) / (Real.log 2 * Real.log 3))
        / Real.log n)
    atTop (𝓝 0)

open Classical in
/-- Item (2)(a): the count of n in [1, N] in the set is asymptotic to 3N/pi^2.
    Squarefree reading; T2. Layer-0 density at N = 2e5: 0.303955 vs 0.303964. -/
def ono70_item2a_density : Prop :=
  Tendsto
    (fun N : ℕ => (((Finset.Icc 1 N).filter ono70OddSqfree).card : ℝ) / N)
    atTop (𝓝 (3 / Real.pi ^ 2))

open Classical in
/-- Item (2)(b): sum over the set of 1/n^2 = 9/(2 pi^2). Squarefree reading; T2.
    The n = 0 term is 0 because 0 is not squarefree. -/
def ono70_item2b_sum_sq : Prop :=
  HasSum (fun n : ℕ => if ono70OddSqfree n then 1 / (n : ℝ) ^ 2 else 0)
    (9 / (2 * Real.pi ^ 2))

open Classical in
/-- Item (2)(c): sum over the set of 1/n^4 = 15/(2 pi^4). Squarefree reading; T2. -/
def ono70_item2c_sum_fourth : Prop :=
  HasSum (fun n : ℕ => if ono70OddSqfree n then 1 / (n : ℝ) ^ 4 else 0)
    (15 / (2 * Real.pi ^ 4))

open Classical in
/-- Pointwise identity behind the reduction: the indicator of the set equals
    (mu(n)^2 - mu(n)) / 2. -/
lemma ono70_indicator_eq_moebius (n : ℕ) :
    (if ono70OddSqfree n then (1 : ℝ) else 0)
      = (((μ n : ℤ) : ℝ) ^ 2 - ((μ n : ℤ) : ℝ)) / 2 := by
  by_cases hsq : Squarefree n
  · rw [moebius_apply_of_squarefree hsq]
    rcases Nat.even_or_odd (Ω n) with he | ho
    · have hne : ¬ ono70OddSqfree n := fun h => (Nat.not_odd_iff_even.mpr he) h.2
      rw [he.neg_one_pow]
      simp [hne]
    · have hin : ono70OddSqfree n := ⟨hsq, ho⟩
      rw [ho.neg_one_pow]
      simp [hin]
  · have hne : ¬ ono70OddSqfree n := fun h => hsq h.1
    rw [moebius_eq_zero_of_not_squarefree hsq]
    simp [hne]

open Classical in
/-- Conditional reduction (fully proved, no placeholder). If sum mu(n)^2/n^s = A and
    sum mu(n)/n^s = B, then the sum over the set of 1/n^s is (A - B)/2.
    Both hypotheses are used. The conclusion is a different series from either
    hypothesis. -/
theorem ono70_oddSqfree_hasSum_of_dirichlet (s : ℕ) (A B : ℝ)
    (hsq : HasSum (fun n : ℕ => ((μ n : ℤ) : ℝ) ^ 2 / (n : ℝ) ^ s) A)
    (hmu : HasSum (fun n : ℕ => ((μ n : ℤ) : ℝ) / (n : ℝ) ^ s) B) :
    HasSum (fun n : ℕ => if ono70OddSqfree n then 1 / (n : ℝ) ^ s else 0) ((A - B) / 2) := by
  have h := (hsq.sub hmu).div_const 2
  have heq : (fun n : ℕ => if ono70OddSqfree n then 1 / (n : ℝ) ^ s else 0)
      = (fun n : ℕ => (((μ n : ℤ) : ℝ) ^ 2 / (n : ℝ) ^ s - ((μ n : ℤ) : ℝ) / (n : ℝ) ^ s) / 2) := by
    funext n
    have key := ono70_indicator_eq_moebius n
    rw [← sub_div, div_div, mul_comm, ← div_div, ← key]
    split_ifs <;> simp
  rw [heq]
  exact h

open Classical in
/-- Item (2)(b), conditional on the two Dirichlet values at s = 2:
    sum mu(n)^2/n^2 = zeta(2)/zeta(4) = 15/pi^2 and sum mu(n)/n^2 = 1/zeta(2) = 6/pi^2.
    These hypotheses are standard facts, but they are not proved here. -/
theorem ono70_item2b_of_dirichlet
    (hsq : HasSum (fun n : ℕ => ((μ n : ℤ) : ℝ) ^ 2 / (n : ℝ) ^ 2) (15 / Real.pi ^ 2))
    (hmu : HasSum (fun n : ℕ => ((μ n : ℤ) : ℝ) / (n : ℝ) ^ 2) (6 / Real.pi ^ 2)) :
    ono70_item2b_sum_sq := by
  have h := ono70_oddSqfree_hasSum_of_dirichlet 2 _ _ hsq hmu
  unfold ono70_item2b_sum_sq
  convert h using 1
  have hpi : Real.pi ^ 2 ≠ 0 := pow_ne_zero 2 Real.pi_ne_zero
  field_simp
  ring

open Classical in
/-- Item (2)(c), conditional on the two Dirichlet values at s = 4:
    sum mu(n)^2/n^4 = zeta(4)/zeta(8) = 105/pi^4 and sum mu(n)/n^4 = 1/zeta(4) = 90/pi^4.
    These hypotheses are not proved here. -/
theorem ono70_item2c_of_dirichlet
    (hsq : HasSum (fun n : ℕ => ((μ n : ℤ) : ℝ) ^ 2 / (n : ℝ) ^ 4) (105 / Real.pi ^ 4))
    (hmu : HasSum (fun n : ℕ => ((μ n : ℤ) : ℝ) / (n : ℝ) ^ 4) (90 / Real.pi ^ 4)) :
    ono70_item2c_sum_fourth := by
  have h := ono70_oddSqfree_hasSum_of_dirichlet 4 _ _ hsq hmu
  unfold ono70_item2c_sum_fourth
  convert h using 1
  have hpi : Real.pi ^ 4 ≠ 0 := pow_ne_zero 4 Real.pi_ne_zero
  field_simp
  ring

/-- Item (3): sum_{k <= n} d(k) = n(2 gamma - 1 + log n) + (1/2) d(n), read as an
    asymptotic. Stated in the Dirichlet form: the error after n(log n + 2 gamma - 1)
    is O(sqrt n). The (1/2) d(n) term is o(sqrt n), so it is absorbed. The exact
    reading fails at small n. T2 decides which reading is intended. -/
def ono70_item3_divisor_sum : Prop :=
  (fun n : ℕ =>
      (∑ k ∈ Finset.Icc 1 n, ((Nat.divisors k).card : ℝ))
        - n * (Real.log n + 2 * Real.eulerMascheroniConstant - 1))
    =O[atTop] (fun n : ℕ => Real.sqrt n)

open Classical in
/-- Item (4): the count of n in [1, N] that are sums of two squares is asymptotic
    to K N / sqrt(log N) with K = .764... (Landau-Ramanujan). Ramanujan's integral
    K * int dx/sqrt(log x) has the same leading asymptotic. The digits shown fix K
    only to the interval (0.764, 0.765). T2 decides the reading. -/
def ono70_item4_two_squares : Prop :=
  ∃ K : ℝ, 0.764 < K ∧ K < 0.765 ∧
    Tendsto
      (fun N : ℕ =>
        (((Finset.Icc 1 N).filter (fun n => ∃ a b : ℕ, a ^ 2 + b ^ 2 = n)).card : ℝ)
          / (N / Real.sqrt (Real.log N)))
      atTop (𝓝 K)

end DualScale.Elenchus.Candidates
