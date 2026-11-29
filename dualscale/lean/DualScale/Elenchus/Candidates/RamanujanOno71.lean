import Mathlib

/-!
# Elenchus candidates: Ramanujan letter (Ono), page 71 (section IV, item 1)

Source transcription: docs/elenchus/transcriptions/ramanujan-ono-71.md

Status: OPEN CANDIDATE. Nothing here is verified or marked Tier A.
This is a statement only. It asserts nothing and has no placeholder proof.

Reading choices that need T2 sign-off:
* The glyph read as "6" is taken to be the parameter b.
* The hypotheses 0 < a and a < b + 1/2 are chosen for convergence. The integrand
  equals |Gamma(a + i x)|^2 Gamma(b+1)^2 / (Gamma(a)^2 |Gamma(b+1+i x)|^2), which
  decays like x^(2(a - b - 1)). It is integrable on (0, infinity) iff a < b + 1/2.
* In Lean, `∏'` is 1 for a non-multipliable product and the Bochner integral is 0
  for a non-integrable function. Under these hypotheses neither junk value should
  occur, but that is part of what T2 must confirm.

Layer-0 check (mpmath quadrature): (a, b) = (1, 2) gives 1.0471975511966 on both
sides. (a, b) = (1/2, 1) gave 0.636639 vs 0.636620 in the first run.
Independent audit (2026-11-29): using the exact Gamma form of the product,
prod_k (1 + x^2/(c+k)^2) = Gamma(c)^2 / |Gamma(c + i x)|^2, the two sides agree to
30 digits at (1, 2), (1/2, 1) and (0.3, 0.7); at (1/2, 1) both equal 2/pi. The
earlier gap was a quadrature error in the truncated product, not a defect in the
formula. This is numerical evidence only; the statement remains OPEN.
-/

open Real MeasureTheory

namespace DualScale.Elenchus.Candidates

/-- Section IV (1): for 0 < a < b + 1/2,
    int_0^infty prod_{k >= 0} (1 + (x/(b+k+1))^2) / (1 + (x/(a+k))^2) dx
      = (sqrt pi / 2) Gamma(a + 1/2) Gamma(b + 1) Gamma(b - a + 1/2)
          / (Gamma(a) Gamma(b + 1/2) Gamma(b - a + 1)). -/
def ono71_item1_gamma_product_integral : Prop :=
  ∀ a b : ℝ, 0 < a → a < b + 1 / 2 →
    (∫ x in Set.Ioi (0 : ℝ),
        ∏' k : ℕ, (1 + (x / (b + k + 1)) ^ 2) / (1 + (x / (a + k)) ^ 2))
      = Real.sqrt Real.pi / 2
          * (Real.Gamma (a + 1 / 2) * Real.Gamma (b + 1) * Real.Gamma (b - a + 1 / 2))
          / (Real.Gamma a * Real.Gamma (b + 1 / 2) * Real.Gamma (b - a + 1))

end DualScale.Elenchus.Candidates
