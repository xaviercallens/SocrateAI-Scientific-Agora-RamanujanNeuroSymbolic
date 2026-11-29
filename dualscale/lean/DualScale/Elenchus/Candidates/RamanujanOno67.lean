import Mathlib

/-!
# Elenchus candidates: Ramanujan letter (Ono), page 67 (section XI)

Source transcription: docs/elenchus/transcriptions/ramanujan-ono-67.md

Status: the three statements below are PROVED in Lean from Mathlib, with no
hypotheses, axioms or `sorry` (see the Proofs section). What is proved is the
formal reading: an Abel sum for (a) and zeta values for (c), (d). Whether these
regularizations are what Ramanujan meant is an interpretive T2 question; it
does not affect the correctness of the proofs.

Three regularized items with an unambiguous formal meaning are stated.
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

/-! ## Proofs (Mathlib only, no hypotheses)

These close the three statements above. They prove the *regularized* readings
chosen in the definitions; whether those readings are what Ramanujan meant is
a separate interpretive question, recorded in the T2 queue. -/

/-- zeta(-1) = -1/12, from zeta(-k) = (-1)^k B_{k+1}/(k+1) with B_2 = 1/6. -/
theorem ramanujan67_zeta_natural_sum_proof : ramanujan67_zeta_natural_sum := by
  unfold ramanujan67_zeta_natural_sum
  have h := riemannZeta_neg_nat_eq_bernoulli 1
  rw [bernoulli_two] at h
  push_cast at h
  rw [h]
  norm_num

/-- zeta(-3) = 1/120, from B_4 = -1/30. -/
theorem ramanujan67_zeta_cube_sum_proof : ramanujan67_zeta_cube_sum := by
  unfold ramanujan67_zeta_cube_sum
  have h := riemannZeta_neg_nat_eq_bernoulli 3
  rw [bernoulli_eq_bernoulli'_of_ne_one (by norm_num), bernoulli'_four] at h
  push_cast at h
  rw [h]
  norm_num

/-- For |r| < 1: sum_k (-1)^k (k+1) r^k = 1/(1+r)^2. -/
lemma ramanujan67_abel_series_closed_form {r : ℝ} (hr : |r| < 1) :
    ∑' k : ℕ, (-1 : ℝ) ^ k * ((k : ℝ) + 1) * r ^ k = 1 / (1 + r) ^ 2 := by
  have hx : ‖(-r)‖ < 1 := by simpa [Real.norm_eq_abs, abs_neg] using hr
  have h1 := hasSum_coe_mul_geometric_of_norm_lt_one hx
  have h2 := hasSum_geometric_of_norm_lt_one hx
  have h3 := h1.add h2
  have hne : (1 : ℝ) + r ≠ 0 := by
    have := (abs_lt.mp hr).1
    linarith
  have heq : (fun k : ℕ => (-1 : ℝ) ^ k * ((k : ℝ) + 1) * r ^ k)
      = (fun k : ℕ => (k : ℝ) * (-r) ^ k + (-r) ^ k) := by
    funext k
    rw [neg_pow]
    ring
  rw [heq, h3.tsum_eq]
  have : (1 : ℝ) - -r = 1 + r := by ring
  rw [this]
  field_simp
  ring

/-- Item (a): the Abel sum of 1 - 2 + 3 - 4 + ... is 1/4. -/
theorem ramanujan67_abel_one_minus_two_plus_proof : ramanujan67_abel_one_minus_two_plus := by
  unfold ramanujan67_abel_one_minus_two_plus
  have hcont : Tendsto (fun r : ℝ => 1 / (1 + r) ^ 2) (𝓝[<] (1 : ℝ)) (𝓝 (1 / 4 : ℝ)) := by
    have : ContinuousAt (fun r : ℝ => 1 / (1 + r) ^ 2) 1 := by
      apply ContinuousAt.div continuousAt_const
      · fun_prop
      · norm_num
    have h := this.tendsto.mono_left (nhdsWithin_le_nhds (s := Set.Iio (1 : ℝ)))
    convert h using 2
    norm_num
  refine hcont.congr' ?_
  have hmem : Set.Ioo (0 : ℝ) 1 ∈ 𝓝[<] (1 : ℝ) := Ioo_mem_nhdsLT (by norm_num)
  filter_upwards [hmem] with r hr
  rw [ramanujan67_abel_series_closed_form]
  rw [abs_lt]
  constructor <;> linarith [hr.1, hr.2]

end DualScale.Elenchus.Candidates
