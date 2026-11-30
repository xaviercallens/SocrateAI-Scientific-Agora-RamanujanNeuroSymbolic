import Mathlib

/-!
# Elenchus candidates: Ramanujan letter (Ono), page 73 (section V)

Source transcription: docs/elenchus/transcriptions/ramanujan-ono-73.md

Status: OPEN CANDIDATES, with one exception. Items (1), (2), (3), (4), (5), (6), (9),
(11) are statements only (`def ... : Prop`); none of them is proved, verified, or
marked Tier A, and every one needs T2 sign-off. The exception is item (8): its
literal text is REFUTED (`ramanujan73_item8_literal_false`, standard axioms only).

Item (3) was restated (2026-11-29, T2 item 180): its series converges only
conditionally (terms ~ (-1)^n 4/pi^(3/2) n^(-1/2)), and in Lean a real `tsum`
of a non-absolutely-summable series is 0, so the earlier `tsum` form was false.
It is now stated as the limit of the partial sums.

Image re-read of 2026-11-29 (section "Image re-read" of the transcription): every
item of the page is now legible.
* (2), (4), (5), (9): candidates added below, in the corrected readings
  ((1/4)^4 and 2 sqrt 2/(sqrt pi Gamma(3/4)^2) in (2); denominators 1^7, 2^7, 3^7
  in (5) and 1^7, 3^7 in (9); exponent 13 in (4)). They are stated with `HasSum`,
  which asserts (unconditional) convergence together with the value.
* (7) and (8) are legible and numerically FALSE as written. Their literal texts are
  recorded as `ramanujan73_item7_literal` and `ramanujan73_item8_literal`. These two
  must never be promoted.
  - (8): the left side is a sum of positive terms and the written right side is
    negative (about -0.0016657), so the negation is proved:
    `ramanujan73_item8_literal_false`.
  - (7): the two sides differ by 2.26e-10 (relative 7e-6). A rigorous refutation
    needs pi and e^pi to about ten digits because of cancellation on the right side;
    it is not short and is NOT done here. The literal statement stays unrefuted in Lean.
  No corrected version of (7) or (8) is stated: which correction Ramanujan intended
  (cosh for sinh in (7), the opposite sign in (8)) is a T2 decision.
* Item (10) is a claim with no closed form on the page; no candidate.
-/

open Real

namespace DualScale.Elenchus.Candidates

/-- Item (1): sum_{k>=1} 1/(k^3 2^k) = (log 2)^3 / 6 - (pi^2/12) log 2 + sum_{n>=0} 1/(2n+1)^3.
    The odd-cube sum on the right is Ramanujan's (1/1^3 + 1/3^3 + 1/5^3 + ...).
    Candidate statement; T2 to confirm the index reading. -/
def ramanujan73_item1_polylog : Prop :=
  (∑' n : ℕ, (1 : ℝ) / (((n : ℝ) + 1) ^ 3 * 2 ^ (n + 1)))
    = (Real.log 2) ^ 3 / 6 - Real.pi ^ 2 / 12 * Real.log 2
      + ∑' n : ℕ, (1 : ℝ) / (2 * (n : ℝ) + 1) ^ 3

/-- Item (3): sum_{n>=0} (-1)^n (4n+1) ((1/2)_n / n!)^3 = 2/pi.
    The Pochhammer ratio (1/2)_n / n! is written as the product of (2i+1)/(2i+2).
    Stated as convergence of partial sums, because the series is only
    conditionally convergent. Candidate statement; T2 to confirm. -/
def ramanujan73_item3_hypergeometric : Prop :=
  Filter.Tendsto
    (fun N : ℕ => ∑ n ∈ Finset.range N, (-1 : ℝ) ^ n * (4 * (n : ℝ) + 1)
      * (Finset.prod (Finset.range n) (fun i : ℕ => (2 * (i : ℝ) + 1) / (2 * (i : ℝ) + 2))) ^ 3)
    Filter.atTop (nhds (2 / Real.pi))

/-- Item (6): sum_{k>=0} (-1)^k / ((2k+1)^5 cosh((2k+1) pi / 2)) = pi^5 / 768.
    Candidate statement; T2 to confirm. -/
def ramanujan73_item6_cosh_sum : Prop :=
  (∑' k : ℕ, (-1 : ℝ) ^ k / ((2 * (k : ℝ) + 1) ^ 5 * Real.cosh ((2 * (k : ℝ) + 1) * Real.pi / 2)))
    = Real.pi ^ 5 / 768

/-- Item (11): (2/3) int_0^1 arctan(x)/x dx - int_0^{2-sqrt 3} arctan(x)/x dx = (pi/12) log(2 + sqrt 3).
    Numerically the two sides agree to 40 digits (mpmath, residual 6e-42); this is not a proof.
    Candidate statement; T2 to confirm. -/
def ramanujan73_item11_arctan_integral : Prop :=
  (2 / 3 : ℝ) * (∫ x in (0 : ℝ)..1, Real.arctan x / x)
    - (∫ x in (0 : ℝ)..(2 - Real.sqrt 3), Real.arctan x / x)
    = Real.pi / 12 * Real.log (2 + Real.sqrt 3)

/-! ## Items resolved by the image re-read of 2026-11-29 -/

/-- Item (2). Letter: "1 + 9 (1/4)^4 + 17 ((1.5)/(4.8))^4 + 25 ((1.5.9)/(4.8.12))^4 + &c.
    = 2 sqrt 2 / (sqrt pi {Gamma(3/4)}^2)".
    General term (8n+1) ((1/4)_n / n!)^4, with (1/4)_n / n! written as the product of
    (4i+1)/(4i+4) for i < n. The terms are of size n^(-2), so the series converges
    absolutely; `HasSum` states convergence and value together.
    Numerical check (mpmath, 40 digits): residual 5e-41. Not a proof. OPEN. -/
def ramanujan73_item2_quartic : Prop :=
  HasSum
    (fun n : ℕ => (8 * (n : ℝ) + 1)
      * (Finset.prod (Finset.range n) (fun i : ℕ => (4 * (i : ℝ) + 1) / (4 * (i : ℝ) + 4))) ^ 4)
    (2 * Real.sqrt 2 / (Real.sqrt Real.pi * Real.Gamma (3 / 4) ^ 2))

/-- Item (4). Letter: "1^13/(e^{2 pi} - 1) + 2^13/(e^{4 pi} - 1) + 3^13/(e^{6 pi} - 1) + &c.
    = 1/24". The Lean index k corresponds to Ramanujan's k + 1.
    Numerical check (mpmath, 40 digits): residual 0. Not a proof. OPEN. -/
def ramanujan73_item4_thirteenth_power : Prop :=
  HasSum
    (fun k : ℕ => ((k : ℝ) + 1) ^ 13 / (Real.exp (2 * Real.pi * ((k : ℝ) + 1)) - 1))
    (1 / 24)

/-- Item (5). Letter: "coth(pi)/1^7 + coth(2 pi)/2^7 + coth(3 pi)/3^7 + &c.
    = 19 pi^7 / 56700". coth is written cosh/sinh; the Lean index k corresponds to
    Ramanujan's k + 1. Numerical check (mpmath, 40 digits): residual 2e-41. Not a proof. OPEN. -/
def ramanujan73_item5_coth_sum : Prop :=
  HasSum
    (fun k : ℕ => Real.cosh (((k : ℝ) + 1) * Real.pi) / Real.sinh (((k : ℝ) + 1) * Real.pi)
      / ((k : ℝ) + 1) ^ 7)
    (19 * Real.pi ^ 7 / 56700)

/-- Item (9). Letter: "1/(1^7 cosh(pi sqrt 3/2)) - 1/(3^7 cosh(3 pi sqrt 3/2)) + &c.
    = pi^7 / 23040". Numerical check (mpmath, 40 digits): residual 3e-42. Not a proof. OPEN. -/
def ramanujan73_item9_cosh_sqrt3_sum : Prop :=
  HasSum
    (fun k : ℕ => (-1 : ℝ) ^ k
      / ((2 * (k : ℝ) + 1) ^ 7 * Real.cosh ((2 * (k : ℝ) + 1) * Real.pi * Real.sqrt 3 / 2)))
    (Real.pi ^ 7 / 23040)

/-! ## Items (7) and (8): literal texts, numerically false as written -/

/-- Item (7), LITERAL text. NUMERICALLY FALSE; never promote.
    Letter: "1/((1^2 + 2^2)(sinh 3 pi - sinh pi)) + 1/((2^2 + 3^2)(sinh 5 pi - sinh pi))
    + 1/((3^2 + 4^2)(sinh 7 pi - sinh pi)) + &c.
    = (1/pi + coth pi - (pi/2) tanh^2(pi/2)) / (2 sinh pi)".
    The Lean index k corresponds to Ramanujan's k + 1. mpmath (40 digits): left side
    3.236329522121e-5, right side 3.236352078421e-5, difference 2.26e-10. With cosh in
    place of sinh in the denominators the two sides agree to 40 digits; the ink says sinh.
    No refutation is proved in this file (it needs about ten digits of pi and e^pi). -/
def ramanujan73_item7_literal : Prop :=
  HasSum
    (fun k : ℕ => (1 : ℝ) / ((((k : ℝ) + 1) ^ 2 + ((k : ℝ) + 2) ^ 2)
      * (Real.sinh ((2 * (k : ℝ) + 3) * Real.pi) - Real.sinh Real.pi)))
    ((1 / Real.pi + Real.cosh Real.pi / Real.sinh Real.pi
        - Real.pi / 2 * Real.tanh (Real.pi / 2) ^ 2) / (2 * Real.sinh Real.pi))

/-- Item (8), LITERAL text. FALSE (refuted below); never promote.
    Letter: "1/((25 + 1^4/100)(e^pi + 1)) + 3/((25 + 3^4/100)(e^{3 pi} + 1))
    + 5/((25 + 5^4/100)(e^{5 pi} + 1)) + &c. = (pi/8) coth^2(5 pi/2) - 4689/11890".
    coth is written cosh/sinh. mpmath (40 digits): left side +0.0016656941951..., written
    right side -0.0016656941951...: equal in absolute value, opposite in sign. -/
def ramanujan73_item8_literal : Prop :=
  HasSum
    (fun k : ℕ => (2 * (k : ℝ) + 1)
      / ((25 + (2 * (k : ℝ) + 1) ^ 4 / 100) * (Real.exp ((2 * (k : ℝ) + 1) * Real.pi) + 1)))
    (Real.pi / 8 * (Real.cosh (5 * Real.pi / 2) / Real.sinh (5 * Real.pi / 2)) ^ 2
      - 4689 / 11890)

/-- The right side of item (8) as written is negative:
    (pi/8) coth^2(5 pi/2) < 4689/11890. Proof: pi < 3.1416, e^{5 pi/2} >= (1 + 5 pi/8)^4 >= 64,
    so sinh(5 pi/2) >= 31 and coth^2 = 1 + 1/sinh^2 <= 1.002. -/
theorem ramanujan73_item8_rhs_neg :
    Real.pi / 8 * (Real.cosh (5 * Real.pi / 2) / Real.sinh (5 * Real.pi / 2)) ^ 2
      - 4689 / 11890 < 0 := by
  have hπ3 : (3 : ℝ) < Real.pi := Real.pi_gt_three
  have hπ : Real.pi < 3.1416 := lt_trans Real.pi_lt_d20 (by norm_num)
  set y : ℝ := 5 * Real.pi / 2 with hy
  set e : ℝ := Real.exp (y / 4) with he
  have he1 : (2 : ℝ) + 7 / 8 ≤ e := by
    have := Real.add_one_le_exp (y / 4)
    rw [← he] at this
    linarith
  have hexp : Real.exp y = e * e * (e * e) := by
    rw [he, ← Real.exp_add, ← Real.exp_add]
    congr 1
    ring
  have h2 : (8 : ℝ) ≤ e * e := by nlinarith
  have h4 : (64 : ℝ) ≤ Real.exp y := by rw [hexp]; nlinarith
  have hneg : Real.exp (-y) ≤ 1 := by
    rw [Real.exp_le_one_iff]
    linarith
  have hs : (31 : ℝ) ≤ Real.sinh y := by
    rw [Real.sinh_eq]
    linarith
  have hs2 : (961 : ℝ) ≤ Real.sinh y ^ 2 := by nlinarith
  have hc : (Real.cosh y / Real.sinh y) ^ 2 ≤ 1 + 2 / 1000 := by
    rw [div_pow, Real.cosh_sq, div_le_iff₀ (by positivity)]
    nlinarith
  have hc0 : 0 ≤ (Real.cosh y / Real.sinh y) ^ 2 := sq_nonneg _
  have hprod : Real.pi * (Real.cosh y / Real.sinh y) ^ 2 ≤ 3.1416 * (1 + 2 / 1000) :=
    mul_le_mul hπ.le hc hc0 (by norm_num)
  norm_num at hprod ⊢
  linarith

/-- REFUTATION of the literal text of item (8): the series has nonnegative terms, so its
    sum cannot be the negative number written on the right. This refutes the statement as
    written (sign); it says nothing about the corrected statement with the opposite sign. -/
theorem ramanujan73_item8_literal_false : ¬ ramanujan73_item8_literal := by
  intro h
  have hnonneg : 0 ≤ ∑' k : ℕ, (2 * (k : ℝ) + 1)
      / ((25 + (2 * (k : ℝ) + 1) ^ 4 / 100) * (Real.exp ((2 * (k : ℝ) + 1) * Real.pi) + 1)) :=
    tsum_nonneg fun k => by positivity
  rw [h.tsum_eq] at hnonneg
  exact absurd ramanujan73_item8_rhs_neg (not_lt.mpr hnonneg)

end DualScale.Elenchus.Candidates
