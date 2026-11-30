import Mathlib.NumberTheory.Divisors
import Mathlib.RingTheory.PowerSeries.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.IntervalCases
import Mathlib.Tactic.NormNum

/-!
# Lost notebook: fourth powers (pages 93 to 96) and the coefficients of 1/E_6 (page 104)

Sources (transcriptions and ledgers under `docs/elenchus/lost_notebook/`):
* manuscript pages 93 to 96, letter to Hardy on sums of fourth powers:
  entries `p094-02` (the identity) and `p095-04` (the numbers 78 and 79);
* manuscript page 104, entry `p104-01` (the table p_0, ..., p_12).

## Proved

Part 1 (letter on fourth powers).
* `fourth_powers_identity` (`p094-02`): in every commutative ring,
  mu^4 + nu^4 + (mu + nu)^4 = 2 (mu^2 + mu nu + nu^2)^2.
* `seventyEight_as_written`, `seventyNine_as_written` (`p095-04`): the two decompositions
  78 = 4 * 2^4 + 14 * 1^4 and 79 = 4 * 2^4 + 15 * 1^4 as written.
* `seventyEight_eq_sum_18_fourth_powers`, `seventyNine_eq_sum_19_fourth_powers`: the same
  decompositions as explicit lists of 18, respectively 19, fourth powers.
* `seventyNine_not_sum_le_18_fourth_powers`: no list of at most 18 natural numbers has
  fourth powers adding up to 79 (and the `Fin 18 → ℕ` form
  `seventyNine_not_sum_18_fourth_powers`).
* `seventyEight_not_sum_le_17_fourth_powers`: no list of at most 17 natural numbers has
  fourth powers adding up to 78.
  The reduction to the fourth powers 0, 1, 16 (because 3^4 = 81 > 79) is proved in
  `fourthPowerSum_small`, it is not assumed.

Part 2 (page 104).
* `e6InvCoeff_zero`, `e6InvCoeff_succ`, `e6InvCoeff_recurrence`: the computable sequence
  `e6InvCoeff` satisfies p_0 = 1 and p_n = 504 * sum_{k=1}^{n} sigma_5(k) p_{n-k}.
* `e6Inv_mul_e6`: as formal power series over the integers,
  (sum p_n x^n) * (1 - 504 sum_{n>=1} sigma_5(n) x^n) = 1.
* `e6InvCoeff_table`: the thirteen values p_0, ..., p_12 of the table, all equal to the
  values as transcribed (no cell differs from the computed value); in particular
  `e6InvCoeff_twelve`: p_12 = 524663917940510191509934144603104.

## Not proved

* Nothing about "all numbers after a certain point" (the statements of the letter on 3s,
  3s + 1, 18, 19 or 16 fourth powers, entries `p094-03`, `p095-01` to `-05`): only the two
  numbers 78 and 79 are treated. That 19 fourth powers suffice for every number is not
  stated here.
* The page writes the denominator as the Lambert series
  1 - 504 (1^5 x/(1-x) + 2^5 x^2/(1-x^2) + ...). That the coefficient of x^n in
  sum_k k^5 x^k/(1-x^k) is sigma_5(n) (the sum of the fifth powers of the divisors of n) is
  the classical rearrangement; it is used as the definition of the denominator here and is
  not proved in this file. That this series is the Eisenstein series E_6 as a modular
  form is not used and not proved.
* The asymptotic series of entry `p104-02` (the six-term sum reproducing p_12) is not
  formalised.
-/

namespace DualScale.Elenchus.LostNotebook

/-! ## Part 1: the letter on sums of fourth powers (pages 93 to 96) -/

/-- Entry `p094-02`: mu^4 + nu^4 + (mu + nu)^4 = 2 (mu^2 + mu nu + nu^2)^2 in any
    commutative ring. -/
theorem fourth_powers_identity {R : Type*} [CommRing R] (μ ν : R) :
    μ ^ 4 + ν ^ 4 + (μ + ν) ^ 4 = 2 * (μ ^ 2 + μ * ν + ν ^ 2) ^ 2 := by
  ring

/-- Entry `p095-04`, first equation as written: 78 = 4 * 2^4 + 14 * 1^4. -/
theorem seventyEight_as_written : (78 : ℕ) = 4 * 2 ^ 4 + 14 * 1 ^ 4 := by norm_num

/-- Entry `p095-04`, second equation as written: 79 = 4 * 2^4 + 15 * 1^4. -/
theorem seventyNine_as_written : (79 : ℕ) = 4 * 2 ^ 4 + 15 * 1 ^ 4 := by norm_num

/-- The sum of the fourth powers of the entries of a list of natural numbers. -/
def fourthPowerSum (l : List ℕ) : ℕ := (l.map (· ^ 4)).sum

@[simp] lemma fourthPowerSum_nil : fourthPowerSum [] = 0 := rfl

@[simp] lemma fourthPowerSum_cons (x : ℕ) (l : List ℕ) :
    fourthPowerSum (x :: l) = x ^ 4 + fourthPowerSum l := by
  simp [fourthPowerSum]

/-- 78 is the sum of the 18 fourth powers of the letter: four times 2^4, fourteen times 1^4. -/
theorem seventyEight_eq_sum_18_fourth_powers :
    (List.replicate 4 2 ++ List.replicate 14 1).length = 18 ∧
      fourthPowerSum (List.replicate 4 2 ++ List.replicate 14 1) = 78 := by
  decide

/-- 79 is the sum of the 19 fourth powers of the letter: four times 2^4, fifteen times 1^4. -/
theorem seventyNine_eq_sum_19_fourth_powers :
    (List.replicate 4 2 ++ List.replicate 15 1).length = 19 ∧
      fourthPowerSum (List.replicate 4 2 ++ List.replicate 15 1) = 79 := by
  decide

/-- Reduction step. If the fourth powers of a list add up to at most 80, every entry is
    0, 1 or 2 (since 3^4 = 81), hence the sum is a + 16 b where a entries are 1 and b
    entries are 2; in particular a + b is at most the length of the list. -/
lemma fourthPowerSum_small (l : List ℕ) (h : fourthPowerSum l ≤ 80) :
    ∃ a b : ℕ, fourthPowerSum l = a + 16 * b ∧ a + b ≤ l.length := by
  induction l with
  | nil => exact ⟨0, 0, by simp⟩
  | cons x l ih =>
    rw [fourthPowerSum_cons] at h ⊢
    obtain ⟨a, b, hab, hlen⟩ := ih (by omega)
    have hx : x ≤ 2 := by
      by_contra hx
      have h3 : 3 ^ 4 ≤ x ^ 4 := Nat.pow_le_pow_left (by omega) 4
      omega
    rw [hab, List.length_cons]
    interval_cases x
    · exact ⟨a, b, by omega, by omega⟩
    · exact ⟨a + 1, b, by omega, by omega⟩
    · exact ⟨a, b + 1, by omega, by omega⟩

/-- 79 is not a sum of 18 or fewer fourth powers of natural numbers: for every list of at
    most 18 natural numbers, the sum of the fourth powers of its entries is not 79.
    (Zero entries are allowed, so "at most 18" and "exactly 18" are the same statement.) -/
theorem seventyNine_not_sum_le_18_fourth_powers (l : List ℕ) (hl : l.length ≤ 18) :
    fourthPowerSum l ≠ 79 := by
  intro h
  obtain ⟨a, b, hab, hlen⟩ := fourthPowerSum_small l (by omega)
  omega

/-- 78 is not a sum of 17 or fewer fourth powers of natural numbers. -/
theorem seventyEight_not_sum_le_17_fourth_powers (l : List ℕ) (hl : l.length ≤ 17) :
    fourthPowerSum l ≠ 78 := by
  intro h
  obtain ⟨a, b, hab, hlen⟩ := fourthPowerSum_small l (by omega)
  omega

/-- The same fact for families indexed by `Fin 18`: there are no natural numbers
    x_1, ..., x_18 with x_1^4 + ... + x_18^4 = 79. -/
theorem seventyNine_not_sum_18_fourth_powers (f : Fin 18 → ℕ) : ∑ i, f i ^ 4 ≠ 79 := by
  have h := seventyNine_not_sum_le_18_fourth_powers (List.ofFn f) (by simp)
  have e : fourthPowerSum (List.ofFn f) = ∑ i, f i ^ 4 := by
    rw [fourthPowerSum, List.map_ofFn, List.sum_ofFn]
    rfl
  rwa [e] at h

/-! ## Part 2: the coefficients of 1/E_6 (page 104, entry `p104-01`)

The page defines p_n by
  sum_{n>=0} p_n x^n = 1 / (1 - 504 (1^5 x/(1-x) + 2^5 x^2/(1-x^2) + ...)),
that is, with sigma_5(n) the sum of the fifth powers of the divisors of n,
  p_0 = 1,   p_n = 504 * sum_{k=1}^{n} sigma_5(k) p_{n-k}   (n >= 1).
All signs are positive, so the p_n are natural numbers. -/

/-- sigma_5(n): the sum of the fifth powers of the positive divisors of n (0 for n = 0).
    This is the coefficient of x^n in the Lambert series sum_{k>=1} k^5 x^k/(1-x^k). -/
def sigma5 (n : ℕ) : ℕ := ∑ d ∈ n.divisors, d ^ 5

/-- Reversed list `[p_n, ..., p_0]` of the coefficients of 1/E_6, built by the recurrence
    p_{n+1} = 504 * sum_{j=0}^{n} sigma_5(j+1) p_{n-j}. Computable, so that the kernel can
    evaluate it. -/
def e6InvList : ℕ → List ℕ
  | 0 => [1]
  | n + 1 =>
    (504 * ∑ j ∈ Finset.range (n + 1), sigma5 (j + 1) * (e6InvList n).getD j 0)
      :: e6InvList n

/-- p_n of page 104: the coefficient of x^n in 1/(1 - 504 sum_{k>=1} sigma_5(k) x^k).
    The link with this description is `e6InvCoeff_recurrence` and `e6Inv_mul_e6`. -/
def e6InvCoeff (n : ℕ) : ℕ := (e6InvList n).headI

lemma e6InvList_getD (n i : ℕ) (hi : i ≤ n) :
    (e6InvList n).getD i 0 = e6InvCoeff (n - i) := by
  induction n generalizing i with
  | zero =>
    obtain rfl : i = 0 := by omega
    rfl
  | succ n ih =>
    cases i with
    | zero => rfl
    | succ i =>
      have : (e6InvList (n + 1)).getD (i + 1) 0 = (e6InvList n).getD i 0 := rfl
      rw [this, ih i (by omega)]
      congr 1
      omega

/-- p_0 = 1. -/
lemma e6InvCoeff_zero : e6InvCoeff 0 = 1 := rfl

/-- p_{m+1} = 504 * sum_{j=0}^{m} sigma_5(j+1) p_{m-j}. -/
lemma e6InvCoeff_succ (m : ℕ) :
    e6InvCoeff (m + 1)
      = 504 * ∑ j ∈ Finset.range (m + 1), sigma5 (j + 1) * e6InvCoeff (m - j) := by
  have hc : e6InvCoeff (m + 1)
      = 504 * ∑ j ∈ Finset.range (m + 1), sigma5 (j + 1) * (e6InvList m).getD j 0 := rfl
  rw [hc]
  congr 1
  refine Finset.sum_congr rfl fun j hj => ?_
  rw [e6InvList_getD m j (by simpa [Nat.lt_succ_iff] using hj)]

/-- The recurrence in the form of the page: for n >= 1,
    p_n = 504 * sum_{k=1}^{n} sigma_5(k) p_{n-k}. -/
theorem e6InvCoeff_recurrence (n : ℕ) (hn : 1 ≤ n) :
    e6InvCoeff n = 504 * ∑ k ∈ Finset.Icc 1 n, sigma5 k * e6InvCoeff (n - k) := by
  obtain ⟨m, rfl⟩ : ∃ m, n = m + 1 := ⟨n - 1, by omega⟩
  rw [e6InvCoeff_succ, Finset.range_eq_Ico]
  congr 1
  have h := Finset.sum_Ico_add' (fun k => sigma5 k * e6InvCoeff (m + 1 - k)) 0 (m + 1) 1
  simp only [Nat.add_sub_add_right, zero_add] at h
  rw [h]
  refine Finset.sum_congr ?_ fun _ _ => rfl
  ext k
  simp only [Finset.mem_Ico, Finset.mem_Icc]
  omega

/-- The denominator of page 104 as a formal power series over the integers:
    1 - 504 sum_{n>=1} sigma_5(n) x^n (note that `sigma5 0 = 0`). -/
noncomputable def e6Series : PowerSeries ℤ :=
  1 - PowerSeries.C (504 : ℤ) * PowerSeries.mk fun n => (sigma5 n : ℤ)

/-- The generating function sum_{n>=0} p_n x^n is the inverse of the denominator of the
    page: (sum p_n x^n) * (1 - 504 sum_{n>=1} sigma_5(n) x^n) = 1 in Z[[x]]. -/
theorem e6Inv_mul_e6 :
    (PowerSeries.mk fun n => (e6InvCoeff n : ℤ)) * e6Series = 1 := by
  have hmul : ∀ n : ℕ,
      PowerSeries.coeff n
          ((PowerSeries.mk fun n => (sigma5 n : ℤ))
            * PowerSeries.mk fun n => (e6InvCoeff n : ℤ))
        = ∑ k ∈ Finset.range (n + 1), (sigma5 k : ℤ) * (e6InvCoeff (n - k) : ℤ) := by
    intro n
    rw [PowerSeries.coeff_mul,
      ← Finset.Nat.sum_antidiagonal_eq_sum_range_succ
        (fun i j => (sigma5 i : ℤ) * (e6InvCoeff j : ℤ)) n]
    simp [PowerSeries.coeff_mk]
  have hσ0 : sigma5 0 = 0 := rfl
  ext n
  rw [e6Series, mul_sub, mul_one, mul_left_comm, map_sub, PowerSeries.coeff_C_mul,
    mul_comm (PowerSeries.mk fun n => (e6InvCoeff n : ℤ)), hmul, PowerSeries.coeff_mk,
    PowerSeries.coeff_one]
  cases n with
  | zero => simp [hσ0, e6InvCoeff_zero]
  | succ m =>
    rw [Finset.sum_range_succ', e6InvCoeff_succ]
    simp [hσ0]

/-- The table of page 104 (entry `p104-01`): the thirteen values p_0, ..., p_12. Every
    value agrees with the cell as transcribed. -/
theorem e6InvCoeff_table :
    (List.range 13).map e6InvCoeff =
      [1, 504, 270648, 144912096, 77599626552, 41553943041744, 22251789971649504,
        11915647845248387520, 6380729991419236488504, 3416827666558895485479576,
        1829682703808504464920468048, 979779820147442370107345764512,
        524663917940510191509934144603104] := by
  decide +kernel

/-- The last value of the table: p_12 = 524663917940510191509934144603104. -/
theorem e6InvCoeff_twelve : e6InvCoeff 12 = 524663917940510191509934144603104 := by
  decide +kernel

end DualScale.Elenchus.LostNotebook
