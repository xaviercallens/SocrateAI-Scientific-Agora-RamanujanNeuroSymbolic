import Mathlib

/-!
# Elenchus candidates: Ramanujan letter (Ono), page 76 (section IX, continued fractions)

Source transcription: docs/elenchus/transcriptions/ramanujan-ono-76.md

Status: OPEN CANDIDATES. Nothing here is verified or marked Tier A.
These are statements only. They assert nothing and have no placeholder proofs.

A continued fraction a0/(b0 +) a1/(b1 +) a2/(b2 +) ... is read as the limit of its
finite truncations `ono76CF a b N 0` as N tends to infinity.

Stated: items (1), (5), (6).
Not stated:
* (2), (3): the nesting is illegible.
* (4): v is illegible. Also, the transcribed numerator 1 - 3u + 4u^2 - 3u^3 + u^4
  differs from the published form 1 - 2u + 4u^2 - 3u^3 + u^4. This goes to T2.
* (7): a claim with no closed form.

Layer-0 checks (mpmath, backward recurrence):
* (1): x = 2 agrees to 6e-10 at depth 20000, and x = 7/3 to 2e-11. At x = 1 the
  convergence is slow (3.14164 vs pi at depth 20000).
* (5): depth 60 agrees to all 50 digits.
* (6), with numerators (-1)^k e^(-k pi): depth 60 agrees to all 50 digits.
-/

open Real Filter Topology

namespace DualScale.Elenchus.Candidates

/-- Finite truncation: `ono76CF a b n k` = a_k/(b_k + a_{k+1}/(b_{k+1} + ... + a_{k+n}/b_{k+n})). -/
noncomputable def ono76CF (a b : ℕ → ℝ) : ℕ → ℕ → ℝ
  | 0, k => a k / b k
  | n + 1, k => a k / (b k + ono76CF a b n (k + 1))

/-- Item (1): for x > 0,
    4/(x +) 1^2/(2x +) 3^2/(2x +) 5^2/(2x +) ... = (Gamma((x+1)/4) / Gamma((x+3)/4))^2.
    The hypothesis x > 0 is the range checked at Layer 0. -/
def ono76_item1_gamma_cf : Prop :=
  ∀ x : ℝ, 0 < x →
    Tendsto
      (fun N : ℕ =>
        ono76CF (fun k => if k = 0 then 4 else (2 * (k : ℝ) - 1) ^ 2)
          (fun k => if k = 0 then x else 2 * x) N 0)
      atTop
      (𝓝 ((Real.Gamma ((x + 1) / 4) / Real.Gamma ((x + 3) / 4)) ^ 2))

/-- Item (5): 1/(1 +) e^{-2 pi}/(1 +) e^{-4 pi}/(1 +) ...
    = (sqrt((5 + sqrt 5)/2) - (sqrt 5 + 1)/2) e^{2 pi/5}. -/
def ono76_item5_rogers_ramanujan_2pi : Prop :=
  Tendsto
    (fun N : ℕ =>
      ono76CF (fun k => if k = 0 then 1 else Real.exp (-(2 * Real.pi * k))) (fun _ => 1) N 0)
    atTop
    (𝓝 ((Real.sqrt ((5 + Real.sqrt 5) / 2) - (Real.sqrt 5 + 1) / 2)
          * Real.exp (2 * Real.pi / 5)))

/-- Item (6), with the sign pattern read as alternating:
    1/(1 -) e^{-pi}/(1 +) e^{-2 pi}/(1 -) e^{-3 pi}/(1 +) ...
    = (sqrt((5 - sqrt 5)/2) - (sqrt 5 - 1)/2) e^{pi/5}.
    The signs are encoded as numerators (-1)^k e^{-k pi}. The sign pattern is
    partly illegible in the scan, so T2 must confirm it. -/
def ono76_item6_rogers_ramanujan_pi : Prop :=
  Tendsto
    (fun N : ℕ =>
      ono76CF (fun k => if k = 0 then 1 else (-1) ^ k * Real.exp (-(Real.pi * k)))
        (fun _ => 1) N 0)
    atTop
    (𝓝 ((Real.sqrt ((5 - Real.sqrt 5) / 2) - (Real.sqrt 5 - 1) / 2)
          * Real.exp (Real.pi / 5)))

end DualScale.Elenchus.Candidates
