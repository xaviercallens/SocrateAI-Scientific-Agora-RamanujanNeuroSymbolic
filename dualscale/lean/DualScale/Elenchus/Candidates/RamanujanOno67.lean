import Mathlib

/-!
# Elenchus candidates: Ramanujan letter (Ono), page 67 (section XI)

Source transcription: docs/elenchus/transcriptions/ramanujan-ono-67.md

Status: OPEN CANDIDATES. Nothing here is proved, verified, or marked Tier A.
These are statements only. No theorem is asserted. Every entry needs T2
sign-off on the meaning of the regularized value before any proof is attempted.

Only the two regularized items with an unambiguous formal meaning are stated.
Item (b) is not legible in the scan. Item (e) (the Gamma-ratio identity) has
an ambiguous finite-sum extent on the right side and is in the T2 queue.
-/

open Real Filter Topology

namespace DualScale.Elenchus.Candidates

/-- Item (a): 1 - 2 + 3 - 4 + ... = 1/4, read as the Abel sum
    lim_{r -> 1-} sum_k (-1)^k (k+1) r^k. The Abel sum of this series is 1/4,
    so this is a candidate statement of the regularized value. T2 to confirm
    that Abel summation is the intended meaning. -/
def ramanujan67_abel_one_minus_two_plus : Prop :=
  Tendsto (fun r : ℝ => ∑' k : ℕ, (-1 : ℝ) ^ k * ((k : ℝ) + 1) * r ^ k)
    (𝓝[<] (1 : ℝ)) (𝓝 (1 / 4 : ℝ))

/-- Item (c): 1 + 2 + 3 + ... = -1/12, read as the zeta-regularized value zeta(-1).
    Candidate statement only. The meaning of the regularization is a T2 question. -/
def ramanujan67_zeta_natural_sum : Prop :=
  riemannZeta (-1 : ℂ) = -(1 / 12 : ℂ)

/-- Item (d): 1^3 + 2^3 + 3^3 + ... = 1/120, read as zeta(-3).
    Candidate statement only. The regularization is a T2 question. -/
def ramanujan67_zeta_cube_sum : Prop :=
  riemannZeta (-3 : ℂ) = (1 / 120 : ℂ)

end DualScale.Elenchus.Candidates
