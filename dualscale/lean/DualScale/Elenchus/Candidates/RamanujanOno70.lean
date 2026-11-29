import Mathlib

/-!
# Elenchus candidates: Ramanujan letter (Ono), page 70 (sections II and III)

Source transcription: docs/elenchus/transcriptions/ramanujan-ono-70.md

Status (2026-11-29):
* Items (2)(b) and (2)(c) are PROVED unconditionally (`ono70_item2b_sum_sq_proof`,
  `ono70_item2c_sum_fourth_proof`), under the squarefree reading of the set.
  The proof is the reduction 1_{mu(n) = -1} = (mu(n)^2 - mu(n)) / 2 plus the
  Dirichlet values sum mu/n^s = 1/zeta(s) and sum mu^2/n^s = zeta(s)/zeta(2s),
  both proved below from Mathlib's Euler product. No axioms, no `sorry`.
* Items (1), (2)(a), (3), (4) are `def ... : Prop` statements only (OPEN).
* The squarefree reading of "odd no of dissimilar prime divisors" is an
  interpretive choice (T2 item 190); the proofs are about that reading.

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


/-! ## Unconditional proofs of the Dirichlet hypotheses (Euler products)

For s >= 2 (natural), Mathlib's `EulerProduct.eulerProduct_hasProd` gives
* sum mu(n)/n^s   = prod_p (1 - p^-s),
* sum mu(n)^2/n^s = prod_p (1 + p^-s),
* zeta(s)         = prod_p (1 - p^-s)^-1.
Multiplying factorwise and using uniqueness of limits:
(sum mu/n^s) zeta(s) = 1 and (sum mu^2/n^s) zeta(2s) = zeta(s).
With zeta(2) = pi^2/6, zeta(4) = pi^4/90 (Mathlib) and zeta(8) = pi^8/9450
(proved here from B_8 = -1/30) this yields the four values the conditional
theorems above assume. No axioms, no `sorry`, no hypotheses. -/

section Dirichlet
open Nat

noncomputable def ono70_gS (s n : ℕ) : ℝ := 1 / (n : ℝ) ^ s
noncomputable def ono70_mS (s n : ℕ) : ℝ := ((μ n : ℤ) : ℝ) / (n : ℝ) ^ s
noncomputable def ono70_hS (s n : ℕ) : ℝ := ((μ n : ℤ) : ℝ) ^ 2 / (n : ℝ) ^ s

lemma ono70_gS_norm_summable {s : ℕ} (hs : 2 ≤ s) : Summable (fun n => ‖ono70_gS s n‖) := by
  have : (fun n => ‖ono70_gS s n‖) = ono70_gS s := by
    funext n; simp only [ono70_gS, norm_div, norm_one, norm_pow, Real.norm_natCast]
  rw [this]
  exact Real.summable_one_div_nat_pow.mpr (by omega)

lemma ono70_mu_abs_le (n : ℕ) : |((μ n : ℤ) : ℝ)| ≤ 1 := by
  have := abs_moebius_le_one (n := n)
  exact_mod_cast this

lemma ono70_mS_norm_summable {s : ℕ} (hs : 2 ≤ s) : Summable (fun n => ‖ono70_mS s n‖) := by
  refine Summable.of_nonneg_of_le (fun n => norm_nonneg _) (fun n => ?_) (ono70_gS_norm_summable hs)
  simp only [ono70_mS, ono70_gS, norm_div, norm_one, norm_pow, Real.norm_eq_abs]
  exact div_le_div_of_nonneg_right (ono70_mu_abs_le n) (by positivity)

lemma ono70_hS_norm_summable {s : ℕ} (hs : 2 ≤ s) : Summable (fun n => ‖ono70_hS s n‖) := by
  refine Summable.of_nonneg_of_le (fun n => norm_nonneg _) (fun n => ?_) (ono70_gS_norm_summable hs)
  simp only [ono70_hS, ono70_gS, norm_div, norm_one, norm_pow, Real.norm_eq_abs]
  refine div_le_div_of_nonneg_right ?_ (by positivity)
  have h := ono70_mu_abs_le n
  exact pow_le_one₀ (abs_nonneg _) h

lemma ono70_mu_cast_mul {m n : ℕ} (h : Nat.Coprime m n) :
    ((μ (m * n) : ℤ) : ℝ) = ((μ m : ℤ) : ℝ) * ((μ n : ℤ) : ℝ) := by
  rw [isMultiplicative_moebius.map_mul_of_coprime h]; push_cast; ring

-- Euler factors at a prime.
lemma ono70_gS_factor {s : ℕ} (hs : 2 ≤ s) {p : ℕ} (hp : p.Prime) :
    ∑' e : ℕ, ono70_gS s (p ^ e) = (1 - 1 / (p : ℝ) ^ s)⁻¹ := by
  have hp1 : (1 : ℝ) < (p : ℝ) ^ s := one_lt_pow₀ (by exact_mod_cast hp.one_lt) (by omega)
  have : (fun e : ℕ => ono70_gS s (p ^ e)) = fun e => (1 / (p : ℝ) ^ s) ^ e := by
    funext e; simp only [ono70_gS]; push_cast; rw [one_div_pow, ← pow_mul, ← pow_mul, mul_comm]
  rw [this, tsum_geometric_of_lt_one (by positivity)]
  rw [div_lt_one (by linarith)]; exact hp1

lemma ono70_mu_prime_pow_eq_zero {p e : ℕ} (hp : p.Prime) (he : 2 ≤ e) : μ (p ^ e) = 0 := by
  rw [moebius_apply_prime_pow hp (by omega)]; simp; omega

lemma ono70_mS_factor {s : ℕ} {p : ℕ} (hp : p.Prime) :
    ∑' e : ℕ, ono70_mS s (p ^ e) = 1 - 1 / (p : ℝ) ^ s := by
  rw [tsum_eq_sum (s := Finset.range 2)]
  · simp [Finset.sum_range_succ, ono70_mS, moebius_apply_prime hp]; ring
  · intro e he
    simp only [Finset.mem_range, not_lt] at he
    simp [ono70_mS, ono70_mu_prime_pow_eq_zero hp he]

lemma ono70_hS_factor {s : ℕ} {p : ℕ} (hp : p.Prime) :
    ∑' e : ℕ, ono70_hS s (p ^ e) = 1 + 1 / (p : ℝ) ^ s := by
  rw [tsum_eq_sum (s := Finset.range 2)]
  · simp [Finset.sum_range_succ, ono70_hS, moebius_apply_prime hp]
  · intro e he
    simp only [Finset.mem_range, not_lt] at he
    simp [ono70_hS, ono70_mu_prime_pow_eq_zero hp he]

lemma ono70_gS_euler {s : ℕ} (hs : 2 ≤ s) :
    HasProd (fun p : Primes => (1 - 1 / (p : ℝ) ^ s)⁻¹) (∑' n, ono70_gS s n) := by
  have h := EulerProduct.eulerProduct_hasProd (f := ono70_gS s) (by simp [ono70_gS])
    (fun {m n} _ => by simp only [ono70_gS]; push_cast; rw [mul_pow, one_div_mul_one_div])
    (ono70_gS_norm_summable hs) (by simp [ono70_gS]; omega)
  have hf : (fun p : Primes => ∑' e : ℕ, ono70_gS s ((p : ℕ) ^ e)) = _ :=
    funext fun p : Primes => ono70_gS_factor hs p.prop
  rw [hf] at h
  exact h

lemma ono70_mS_euler {s : ℕ} (hs : 2 ≤ s) :
    HasProd (fun p : Primes => 1 - 1 / (p : ℝ) ^ s) (∑' n, ono70_mS s n) := by
  have h := EulerProduct.eulerProduct_hasProd (f := ono70_mS s) (by simp [ono70_mS])
    (fun {m n} hmn => by simp only [ono70_mS]; rw [ono70_mu_cast_mul hmn]; push_cast; rw [mul_pow, mul_div_mul_comm])
    (ono70_mS_norm_summable hs) (by simp [ono70_mS])
  have hf : (fun p : Primes => ∑' e : ℕ, ono70_mS s ((p : ℕ) ^ e)) = _ :=
    funext fun p : Primes => ono70_mS_factor p.prop
  rw [hf] at h
  exact h

lemma ono70_hS_euler {s : ℕ} (hs : 2 ≤ s) :
    HasProd (fun p : Primes => 1 + 1 / (p : ℝ) ^ s) (∑' n, ono70_hS s n) := by
  have h := EulerProduct.eulerProduct_hasProd (f := ono70_hS s) (by simp [ono70_hS])
    (fun {m n} hmn => by simp only [ono70_hS]; rw [ono70_mu_cast_mul hmn]; push_cast; rw [mul_pow, mul_pow, mul_div_mul_comm])
    (ono70_hS_norm_summable hs) (by simp [ono70_hS])
  have hf : (fun p : Primes => ∑' e : ℕ, ono70_hS s ((p : ℕ) ^ e)) = _ :=
    funext fun p : Primes => ono70_hS_factor p.prop
  rw [hf] at h
  exact h

/-- (sum mu(n)/n^s) * zeta(s) = 1. -/
theorem ono70_mS_mul_gS {s : ℕ} (hs : 2 ≤ s) : (∑' n, ono70_mS s n) * (∑' n, ono70_gS s n) = 1 := by
  have h := (ono70_mS_euler hs).mul (ono70_gS_euler hs)
  have hone : (fun p : Primes => (1 - 1 / (p : ℝ) ^ s) * (1 - 1 / (p : ℝ) ^ s)⁻¹) = fun _ => 1 := by
    funext p
    have hp1 : (1 : ℝ) < (p : ℝ) ^ s := one_lt_pow₀ (by exact_mod_cast p.prop.one_lt) (by omega)
    have : (1 : ℝ) - 1 / (p : ℝ) ^ s ≠ 0 := by
      rw [sub_ne_zero, ne_comm, ne_eq, div_eq_one_iff_eq (by positivity)]; exact ne_of_lt hp1
    exact mul_inv_cancel₀ this
  rw [hone] at h
  exact h.unique hasProd_one

/-- (sum mu(n)^2/n^s) * zeta(2s) = zeta(s). -/
theorem ono70_hS_mul_gS2 {s : ℕ} (hs : 2 ≤ s) :
    (∑' n, ono70_hS s n) * (∑' n, ono70_gS (2 * s) n) = ∑' n, ono70_gS s n := by
  have h := (ono70_hS_euler hs).mul (ono70_gS_euler (s := 2 * s) (by omega))
  have heq : (fun p : Primes => (1 + 1 / (p : ℝ) ^ s) * (1 - 1 / (p : ℝ) ^ (2 * s))⁻¹)
      = fun p : Primes => (1 - 1 / (p : ℝ) ^ s)⁻¹ := by
    funext p
    have hp1 : (1 : ℝ) < (p : ℝ) ^ s := one_lt_pow₀ (by exact_mod_cast p.prop.one_lt) (by omega)
    have hx : (p : ℝ) ^ s ≠ 0 := by positivity
    have h1 : (p : ℝ) ^ s - 1 ≠ 0 := by linarith
    have h2 : (p : ℝ) ^ s + 1 ≠ 0 := by linarith
    rw [show (p : ℝ) ^ (2 * s) = ((p : ℝ) ^ s) ^ 2 by ring]
    generalize (p : ℝ) ^ s = x at *
    have hx0 : x ≠ 0 := by linarith
    have hm : x - 1 ≠ 0 := by linarith
    have hpl : x + 1 ≠ 0 := by linarith
    rw [show (1 : ℝ) - 1 / x ^ 2 = (x - 1) * (x + 1) / x ^ 2 by field_simp; ring,
      show (1 : ℝ) - 1 / x = (x - 1) / x by field_simp,
      show (1 : ℝ) + 1 / x = (x + 1) / x by field_simp, inv_div, inv_div]
    field_simp
  rw [heq] at h
  exact h.unique (ono70_gS_euler hs)

lemma ono70_bernoulli'_six : bernoulli' 6 = 1 / 42 := by
  rw [bernoulli'_def]
  norm_num [Finset.sum_range_succ, Finset.sum_range_zero, Nat.choose,
    bernoulli'_one, bernoulli'_two, bernoulli'_three, bernoulli'_four,
    bernoulli'_eq_zero_of_odd (n := 5) (by decide) (by norm_num)]

lemma ono70_bernoulli'_eight : bernoulli' 8 = -1 / 30 := by
  rw [bernoulli'_def]
  norm_num [Finset.sum_range_succ, Finset.sum_range_zero, Nat.choose,
    bernoulli'_one, bernoulli'_two, bernoulli'_three, bernoulli'_four, ono70_bernoulli'_six,
    bernoulli'_eq_zero_of_odd (n := 5) (by decide) (by norm_num),
    bernoulli'_eq_zero_of_odd (n := 7) (by decide) (by norm_num)]

theorem ono70_hasSum_zeta_eight : HasSum (fun n : ℕ => (1 : ℝ) / (n : ℝ) ^ 8) (π ^ 8 / 9450) := by
  convert hasSum_zeta_nat (k := 4) (by norm_num) using 1
  rw [bernoulli_eq_bernoulli'_of_ne_one (by norm_num), ono70_bernoulli'_eight]
  simp [Nat.factorial]
  ring

lemma ono70_tsum_gS_two : ∑' n, ono70_gS 2 n = π ^ 2 / 6 := hasSum_zeta_two.tsum_eq
lemma ono70_tsum_gS_four : ∑' n, ono70_gS 4 n = π ^ 4 / 90 := hasSum_zeta_four.tsum_eq
lemma ono70_tsum_gS_eight : ∑' n, ono70_gS 8 n = π ^ 8 / 9450 := ono70_hasSum_zeta_eight.tsum_eq

theorem ono70_hasSum_moebius_two :
    HasSum (fun n : ℕ => ((μ n : ℤ) : ℝ) / (n : ℝ) ^ 2) (6 / π ^ 2) := by
  have hsum := (ono70_mS_norm_summable (s := 2) le_rfl).of_norm
  have h := ono70_mS_mul_gS (s := 2) le_rfl
  rw [ono70_tsum_gS_two] at h
  have hv : ∑' n, ono70_mS 2 n = 6 / π ^ 2 := by
    have : π ^ 2 ≠ 0 := by positivity
    field_simp; linarith
  rw [← hv]; exact hsum.hasSum

theorem ono70_hasSum_moebius_sq_two :
    HasSum (fun n : ℕ => ((μ n : ℤ) : ℝ) ^ 2 / (n : ℝ) ^ 2) (15 / π ^ 2) := by
  have hsum := (ono70_hS_norm_summable (s := 2) le_rfl).of_norm
  have h := ono70_hS_mul_gS2 (s := 2) le_rfl
  rw [ono70_tsum_gS_two, show 2 * 2 = 4 from rfl, ono70_tsum_gS_four] at h
  have hv : ∑' n, ono70_hS 2 n = 15 / π ^ 2 := by
    have : π ≠ 0 := by positivity
    field_simp at h ⊢; nlinarith [pow_pos Real.pi_pos 2]
  rw [← hv]; exact hsum.hasSum

theorem ono70_hasSum_moebius_four :
    HasSum (fun n : ℕ => ((μ n : ℤ) : ℝ) / (n : ℝ) ^ 4) (90 / π ^ 4) := by
  have hsum := (ono70_mS_norm_summable (s := 4) (by norm_num)).of_norm
  have h := ono70_mS_mul_gS (s := 4) (by norm_num)
  rw [ono70_tsum_gS_four] at h
  have hv : ∑' n, ono70_mS 4 n = 90 / π ^ 4 := by
    have : π ^ 4 ≠ 0 := by positivity
    field_simp; linarith
  rw [← hv]; exact hsum.hasSum

theorem ono70_hasSum_moebius_sq_four :
    HasSum (fun n : ℕ => ((μ n : ℤ) : ℝ) ^ 2 / (n : ℝ) ^ 4) (105 / π ^ 4) := by
  have hsum := (ono70_hS_norm_summable (s := 4) (by norm_num)).of_norm
  have h := ono70_hS_mul_gS2 (s := 4) (by norm_num)
  rw [ono70_tsum_gS_four, show 2 * 4 = 8 from rfl, ono70_tsum_gS_eight] at h
  have hv : ∑' n, ono70_hS 4 n = 105 / π ^ 4 := by
    have : π ≠ 0 := by positivity
    field_simp at h ⊢; nlinarith [pow_pos Real.pi_pos 4]
  rw [← hv]; exact hsum.hasSum


/-- Item (2)(b), unconditional: sum over squarefree n with odd Omega(n) of 1/n^2 = 9/(2 pi^2). -/
theorem ono70_item2b_sum_sq_proof : ono70_item2b_sum_sq :=
  ono70_item2b_of_dirichlet ono70_hasSum_moebius_sq_two ono70_hasSum_moebius_two

/-- Item (2)(c), unconditional: sum over squarefree n with odd Omega(n) of 1/n^4 = 15/(2 pi^4). -/
theorem ono70_item2c_sum_fourth_proof : ono70_item2c_sum_fourth :=
  ono70_item2c_of_dirichlet ono70_hasSum_moebius_sq_four ono70_hasSum_moebius_four

end Dirichlet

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
