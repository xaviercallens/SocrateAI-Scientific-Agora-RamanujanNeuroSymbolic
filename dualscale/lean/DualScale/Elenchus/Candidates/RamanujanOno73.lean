import Mathlib

/-!
# Elenchus candidates: Ramanujan letter (Ono), page 73 (section V)

Source transcription: docs/elenchus/transcriptions/ramanujan-ono-73.md

Status: OPEN CANDIDATES. Nothing here is proved, verified, or marked Tier A.
These are statements only. No theorem is asserted, so no proof obligation
and no `sorry` appear. Every entry needs T2 sign-off.

Item (3) was restated (2026-11-29, T2 item 180): its series converges only
conditionally (terms ~ (-1)^n 4/pi^(3/2) n^(-1/2)), and in Lean a real `tsum`
of a non-absolutely-summable series is 0, so the earlier `tsum` form was false.
It is now stated as the limit of the partial sums.

Items (1), (3), (6), (11) are cleanly legible and are stated below.
Items (2), (4), (5), (7), (8), (9) have uncertain glyphs and are in the T2 queue
without a Lean statement. Item (10) is not an identity.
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

end DualScale.Elenchus.Candidates
