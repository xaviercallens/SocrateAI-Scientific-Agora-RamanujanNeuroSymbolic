/-
The algebra of the theta mirror, in general form.

Everything here is stated for abstract functions that satisfy the mirror relation as a HYPOTHESIS. For the
theta series of a lattice of covolume 1 in dimension `n` that relation is Poisson's summation formula,
`θ_Λ*(1/s) = s^(n/2) θ_Λ(s)`; it is NOT proved here (classical, tier L). What is proved is what follows
from it by algebra and elementary analysis. Written by an AI (Claude); see README.md.
-/
import Mathlib

open Real Set MeasureTheory

namespace Mirror

/-! ## 1. The difference of a lattice and its dual is antisymmetric under the mirror -/

/-- If `θ` and `θd` are exchanged by the mirror (both directions of Poisson's formula), their difference
`Δ = θ - θd` satisfies `Δ(1/s) = -s^a Δ(s)`. -/
theorem delta_antisymm (θ θd : ℝ → ℝ) (a : ℝ)
    (h₁ : ∀ s, 0 < s → θ (1 / s) = s ^ a * θd s)
    (h₂ : ∀ s, 0 < s → θd (1 / s) = s ^ a * θ s) (s : ℝ) (hs : 0 < s) :
    θ (1 / s) - θd (1 / s) = -(s ^ a * (θ s - θd s)) := by
  rw [h₁ s hs, h₂ s hs]; ring

/-- The fixed point `s = 1` of the mirror is always a balance point: `θ(1) = θd(1)`. -/
theorem balance_at_one (θ θd : ℝ → ℝ) (a : ℝ)
    (h₁ : ∀ s, 0 < s → θ (1 / s) = s ^ a * θd s) : θ 1 = θd 1 := by
  have h := h₁ 1 one_pos
  simpa using h

/-! ## 2. The optimum changes sides at the fixed point -/

/-- If `L₀` minimises `θ · s` in a family closed under an involutive duality that satisfies the mirror
relation, then its dual minimises `θ · (1/s)`. -/
theorem dual_minimises {α : Type*} (θ : α → ℝ → ℝ) (dual : α → α) (a : ℝ)
    (hdd : ∀ L, dual (dual L) = L)
    (hm : ∀ L s, 0 < s → θ (dual L) (1 / s) = s ^ a * θ L s)
    (L₀ : α) (s : ℝ) (hs : 0 < s) (hmin : ∀ L, θ L₀ s ≤ θ L s) (L : α) :
    θ (dual L₀) (1 / s) ≤ θ L (1 / s) := by
  have hL : θ L (1 / s) = s ^ a * θ (dual L) s := by
    have := hm (dual L) s hs
    rwa [hdd] at this
  rw [hm L₀ s hs, hL]
  exact mul_le_mul_of_nonneg_left (hmin (dual L)) (rpow_pos_of_pos hs a).le

/-- An isodual minimiser (`dual L₀ = L₀`) minimises on both sides of the mirror: no change of sides. -/
theorem isodual_minimises_both {α : Type*} (θ : α → ℝ → ℝ) (dual : α → α) (a : ℝ)
    (hdd : ∀ L, dual (dual L) = L)
    (hm : ∀ L s, 0 < s → θ (dual L) (1 / s) = s ^ a * θ L s)
    (L₀ : α) (hiso : dual L₀ = L₀) (s : ℝ) (hs : 0 < s) (hmin : ∀ L, θ L₀ s ≤ θ L s) (L : α) :
    θ L₀ (1 / s) ≤ θ L (1 / s) := by
  have := dual_minimises θ dual a hdd hm L₀ s hs hmin L
  rwa [hiso] at this

/-! ## 3. Power laws: the Mellin transform is antisymmetric, with a zero at `a/2` -/

/-- If `f(1/t) = -t^a f(t)` for `t > 0`, the Mellin transform satisfies `M(-s) = -M(s + a)`. No
convergence is assumed (Mathlib's Mellin transform is `0` when the integral diverges). -/
theorem mellin_antisymm (f : ℝ → ℂ) (a : ℂ)
    (hf : ∀ t : ℝ, 0 < t → f t⁻¹ = -((t : ℂ) ^ a • f t)) (s : ℂ) :
    mellin f (-s) = -mellin f (s + a) := by
  have h1 : mellin (fun t => f t⁻¹) s = mellin (fun t => (-1 : ℂ) • ((t : ℂ) ^ a • f t)) s := by
    refine setIntegral_congr_fun measurableSet_Ioi fun t ht => ?_
    simp only [hf t ht, neg_smul, one_smul]
  rw [mellin_comp_inv, mellin_const_smul, mellin_cpow_smul] at h1
  simpa using h1

/-- The balance point of the power laws: the Mellin transform vanishes at `a/2`. For the theta series
of a lattice and its dual in dimension `n`, `a = n/2`, so the zero is at `z = n/4`, that is at the Riesz
exponent `p = 2z = n/2`. -/
theorem mellin_zero_at_half (f : ℝ → ℂ) (a : ℂ)
    (hf : ∀ t : ℝ, 0 < t → f t⁻¹ = -((t : ℂ) ^ a • f t)) : mellin f (a / 2) = 0 := by
  have h := mellin_antisymm f a hf (-(a / 2))
  have e : -(a / 2) + a = a / 2 := by ring
  rw [neg_neg, e] at h
  have h2 : (2 : ℂ) * mellin f (a / 2) = 0 := by linear_combination h
  simpa using h2

/-! ## 4. A second balance point exists when the two verdicts disagree -/

/-- Intermediate values: if the difference is continuous and has opposite signs at two scales, the two
lattices balance somewhere in between. -/
theorem exists_balance (D : ℝ → ℝ) (s₁ s₂ : ℝ) (h12 : s₁ ≤ s₂) (hc : ContinuousOn D (Icc s₁ s₂))
    (h₁ : D s₁ < 0) (h₂ : 0 < D s₂) : ∃ s ∈ Icc s₁ s₂, D s = 0 :=
  intermediate_value_Icc h12 hc ⟨h₁.le, h₂.le⟩

/-- The same with the signs the other way round. -/
theorem exists_balance' (D : ℝ → ℝ) (s₁ s₂ : ℝ) (h12 : s₁ ≤ s₂) (hc : ContinuousOn D (Icc s₁ s₂))
    (h₁ : 0 < D s₁) (h₂ : D s₂ < 0) : ∃ s ∈ Icc s₁ s₂, D s = 0 :=
  intermediate_value_Icc' h12 hc ⟨h₂.le, h₁.le⟩

/-- The slope of the difference at the fixed point. If `θd(s) = s^(-a) θ(1/s)` (the mirror), then
`D(s) = θ(s) - θd(s)` has derivative `2 θ'(1) + a θ(1)` at `s = 1`. For a lattice in dimension `n`
(`a = n/2`) this is `J(Λ) = Σ_v (n/2 - 2π|v|²) e^(-π|v|²)` of H180, once `θ` is differentiated term by
term (not done here). -/
theorem slope_at_fixed_point (θ : ℝ → ℝ) (θ' a : ℝ) (hθ : HasDerivAt θ θ' 1) :
    HasDerivAt (fun s : ℝ => θ s - s ^ (-a) * θ s⁻¹) (2 * θ' + a * θ 1) 1 := by
  have h1 : HasDerivAt (fun s : ℝ => s ^ (-a)) (-a * (1 : ℝ) ^ (-a - 1)) 1 :=
    Real.hasDerivAt_rpow_const (Or.inl one_ne_zero)
  have h2 : HasDerivAt (fun s : ℝ => s⁻¹) (-((1 : ℝ) ^ 2)⁻¹) 1 := hasDerivAt_inv one_ne_zero
  have hθ' : HasDerivAt θ θ' ((1 : ℝ)⁻¹) := by rwa [inv_one]
  have h3 : HasDerivAt (fun s : ℝ => θ s⁻¹) (θ' * -((1 : ℝ) ^ 2)⁻¹) 1 := hθ'.comp 1 h2
  have h4 := hθ.sub (h1.mul h3)
  have e : 2 * θ' + a * θ 1 =
      θ' - (-a * (1 : ℝ) ^ (-a - 1) * θ (1 : ℝ)⁻¹ + (1 : ℝ) ^ (-a) * (θ' * -((1 : ℝ) ^ 2)⁻¹)) := by
    simp only [Real.one_rpow, one_pow, inv_one]
    ring
  rw [e]
  exact h4

/-! ## 5. The fixed point of the hard hexagons: the quartic of `z*` -/

/-- The quartic of H171 is invariant under `z ↦ -1/z`. -/
theorem quartic_reciprocal (z : ℝ) (hz : z ≠ 0) :
    z ^ 4 * ((-1 / z) ^ 4 - 522 * (-1 / z) ^ 3 - 10006 * (-1 / z) ^ 2 + 522 * (-1 / z) + 1) =
      z ^ 4 - 522 * z ^ 3 - 10006 * z ^ 2 + 522 * z + 1 := by
  field_simp
  ring

/-- If `z - 11 - 1/z = 125 φ³` with `φ³ = 2 + √5` (Ramanujan's relation `z - 11 - 1/z = (η(τ)/η(5τ))⁶`
taken at `τ = i`, where the right-hand side is `125 φ³`: a HYPOTHESIS here), then `z` is a root of the
quartic found numerically in H171. -/
theorem quartic_of_fixed_point (z : ℝ) (hz : z ≠ 0) (h : z - 11 - 1 / z = 125 * (2 + √5)) :
    z ^ 4 - 522 * z ^ 3 - 10006 * z ^ 2 + 522 * z + 1 = 0 := by
  have hs : (√5 : ℝ) ^ 2 - 5 = 0 := by
    rw [sq_sqrt (by norm_num : (0 : ℝ) ≤ 5)]; ring
  have key : z ^ 2 - (261 + 125 * √5) * z - 1 = z * (z - 11 - 1 / z - 125 * (2 + √5)) := by
    field_simp
    ring
  have h' : z ^ 2 - (261 + 125 * √5) * z - 1 = 0 := by
    rw [key, sub_eq_zero.mpr h, mul_zero]
  linear_combination (z ^ 2 - (261 - 125 * √5) * z - 1) * h' + 15625 * z ^ 2 * hs

/-- `φ³ = 2 + √5` for the golden ratio `φ = (1 + √5)/2`. -/
theorem golden_cube : ((1 + √5) / 2 : ℝ) ^ 3 = 2 + √5 := by
  have hs : (√5 : ℝ) ^ 2 = 5 := sq_sqrt (by norm_num)
  have h3 : (√5 : ℝ) ^ 3 = 5 * √5 := by rw [pow_succ, hs]
  ring_nf
  rw [h3, hs]
  ring

end Mirror
