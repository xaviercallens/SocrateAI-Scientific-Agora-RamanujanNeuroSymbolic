/-
The Hecke relations for the integer `τ` of `../lean`, and a multiplicative relation between
the shells of a Niemeier lattice and those of the Leech lattice.
-/
import Niemeier.Rootful
import TauCeti.NumberTheory.ModularForms.LevelOne.DiscriminantEigenform

/-!
# Hecke relations for `τ`, and shells at coprime indices

## What is proved

* `tau_mul_coprime`: `τ(mn) = τ(m) τ(n)` for coprime `m`, `n`, for the integer `τ` defined
  from the formal product in `../lean`.
* `tau_prime_pow`: `τ(p^(r+2)) = τ(p) τ(p^(r+1)) - p¹¹ τ(p^r)` for `p` prime; `tau_prime_sq`.
  Source of both: TauCeti's `ModularForm.discriminant_qExpansion_coeff_mul` and
  `discriminant_qExpansion_coeff_prime_pow_add_two` (Mordell 1917, bib key `Mordell1917`;
  proved there with Hecke operators).
  These two statements are about Mathlib's `ModularForm.discriminant` and `qExpansion` only,
  so no definition of TauCeti enters their meaning. What is added here is the transfer to
  the integer `τ` by `qExpansion_discriminant_coeff`.
* `niemeier_mul` (round 4, H59): for a Niemeier lattice `N` with Coxeter number `h`, the
  Leech lattice `Λ` and coprime `m, n ≥ 1`,
  `65520 (24 h · r_N(2mn) - r_N(2m) r_N(2n)) = (691 · 24 h - 65520) · r_Λ(2m) r_Λ(2n)`.
* `leech_mul`: for `h = 0` the identity `niemeier_mul` would say nothing (both sides are the
  same product), so the Leech case is given in the form
  `691 r_Λ(2mn) = 65520 (σ₁₁(m) σ₁₁(n) - τ(m) τ(n))`.

## What is NOT proved

* `niemeier_mul` is an algebraic consequence of `r_N(2m) = (65520/691)(σ₁₁(m) - τ(m)) +
  24 h τ(m)` and of the multiplicativity of `σ₁₁` and `τ`. It is not a new arithmetic fact.
* Nothing on Lehmer's question whether `τ(n)` vanishes.

No custom axiom, no unfinished proof.
-/

open PowerSeries
open scoped ArithmeticFunction.sigma

namespace DualScale.Niemeier

open DualScale.Elenchus.Autoresearch.TauCongruences
open DualScale.Elenchus.Autoresearch.Tau691
open TauCeti TauCeti.IntegralLattice

/-! ## Hecke relations for the integer `τ` -/

/-- **`τ` is multiplicative**: `τ(mn) = τ(m) τ(n)` for coprime `m`, `n`. -/
theorem tau_mul_coprime {m n : ℕ} (hmn : Nat.Coprime m n) : tau (m * n) = tau m * tau n := by
  have h := TauCeti.ModularForm.discriminant_qExpansion_coeff_mul hmn
  simp only [qExpansion_discriminant_coeff] at h
  exact_mod_cast h

/-- **Mordell's recurrence**: `τ(p^(r+2)) = τ(p) τ(p^(r+1)) - p¹¹ τ(p^r)` for `p` prime. -/
theorem tau_prime_pow {p : ℕ} (hp : p.Prime) (r : ℕ) :
    tau (p ^ (r + 2)) = tau p * tau (p ^ (r + 1)) - (p : ℤ) ^ 11 * tau (p ^ r) := by
  have h := TauCeti.ModularForm.discriminant_qExpansion_coeff_prime_pow_add_two hp r
  simp only [qExpansion_discriminant_coeff] at h
  exact_mod_cast h

/-- `τ(p²) = τ(p)² - p¹¹` for `p` prime. -/
theorem tau_prime_sq {p : ℕ} (hp : p.Prime) : tau (p ^ 2) = tau p ^ 2 - (p : ℤ) ^ 11 := by
  have h := tau_prime_pow hp 0
  simp only [zero_add, pow_one, pow_zero, tau_one, mul_one] at h
  rw [h]; ring

/-- Check on a known value: `τ(4) = τ(2)² - 2¹¹ = -1472`. -/
theorem tau_four : tau 4 = -1472 := by
  have h := tau_prime_sq Nat.prime_two
  rw [tau_two] at h
  norm_num at h
  exact h

/-! ## Shells at coprime indices -/

/-- **Round 4, H59.** For coprime `m, n ≥ 1`,
`65520 (24 h · r_N(2mn) - r_N(2m) r_N(2n)) = (691 · 24 h - 65520) · r_Λ(2m) r_Λ(2n)`. -/
theorem niemeier_mul (r : RootfulNiemeierType) {m n : ℕ} (hm : m ≠ 0) (hn : n ≠ 0)
    (hmn : Nat.Coprime m n) :
    65520 * (24 * (r.coxeterNumber : ℤ) * coeff (m * n) (thetaZ r.lattice) -
        coeff m (thetaZ r.lattice) * coeff n (thetaZ r.lattice)) =
      (691 * 24 * (r.coxeterNumber : ℤ) - 65520) *
        (coeff m (thetaZ leechLattice) * coeff n (thetaZ leechLattice)) := by
  have hA := coeff_theta (niemeier_isNiemeierTheta r) (m * n)
  have hB := coeff_theta (niemeier_isNiemeierTheta r) m
  have hB' := coeff_theta (niemeier_isNiemeierTheta r) n
  have hL := coeff_theta leech_isNiemeierTheta m
  have hL' := coeff_theta leech_isNiemeierTheta n
  have hσ : ((σ 11 (m * n) : ℕ) : ℤ) = ((σ 11 m : ℕ) : ℤ) * ((σ 11 n : ℕ) : ℤ) := by
    rw [ArithmeticFunction.isMultiplicative_sigma.map_mul_of_coprime hmn, Nat.cast_mul]
  have hmn0 : m * n ≠ 0 := mul_ne_zero hm hn
  rw [hσ, tau_mul_coprime hmn] at hA
  simp only [hmn0, hm, hn, ↓reduceIte] at hA hB hB' hL hL'
  have key : (691 : ℤ) ^ 2 *
      (65520 * (24 * (r.coxeterNumber : ℤ) * coeff (m * n) (thetaZ r.lattice) -
        coeff m (thetaZ r.lattice) * coeff n (thetaZ r.lattice)) -
      (691 * 24 * (r.coxeterNumber : ℤ) - 65520) *
        (coeff m (thetaZ leechLattice) * coeff n (thetaZ leechLattice))) = 0 := by
    linear_combination (65520 * 24 * (r.coxeterNumber : ℤ) * 691) * hA -
      65520 * (691 * coeff n (thetaZ r.lattice)) * hB -
      65520 * (65520 * ((σ 11 m : ℕ) : ℤ) +
        (691 * 24 * (r.coxeterNumber : ℤ) - 65520) * tau m) * hB' -
      (691 * 24 * (r.coxeterNumber : ℤ) - 65520) * (691 * coeff n (thetaZ leechLattice)) * hL -
      (691 * 24 * (r.coxeterNumber : ℤ) - 65520) *
        (65520 * (((σ 11 m : ℕ) : ℤ) - tau m)) * hL'
  have h691 : (691 : ℤ) ^ 2 ≠ 0 := by norm_num
  have := (mul_eq_zero.mp key).resolve_left h691
  linarith

/-- The Leech lattice at coprime indices:
`691 · r_Λ(2mn) = 65520 (σ₁₁(m) σ₁₁(n) - τ(m) τ(n))`. -/
theorem leech_mul {m n : ℕ} (hm : m ≠ 0) (hn : n ≠ 0) (hmn : Nat.Coprime m n) :
    691 * coeff (m * n) (thetaZ leechLattice) =
      65520 * (((σ 11 m : ℕ) : ℤ) * ((σ 11 n : ℕ) : ℤ) - tau m * tau n) := by
  have hA := coeff_theta leech_isNiemeierTheta (m * n)
  have hσ : ((σ 11 (m * n) : ℕ) : ℤ) = ((σ 11 m : ℕ) : ℤ) * ((σ 11 n : ℕ) : ℤ) := by
    rw [ArithmeticFunction.isMultiplicative_sigma.map_mul_of_coprime hmn, Nat.cast_mul]
  have hmn0 : m * n ≠ 0 := mul_ne_zero hm hn
  rw [hσ, tau_mul_coprime hmn] at hA
  simp only [hmn0, ↓reduceIte] at hA
  linarith

end DualScale.Niemeier

open DualScale.Niemeier in
#print axioms tau_mul_coprime
open DualScale.Niemeier in
#print axioms tau_prime_pow
open DualScale.Niemeier in
#print axioms tau_prime_sq
open DualScale.Niemeier in
#print axioms tau_four
open DualScale.Niemeier in
#print axioms niemeier_mul
open DualScale.Niemeier in
#print axioms leech_mul
