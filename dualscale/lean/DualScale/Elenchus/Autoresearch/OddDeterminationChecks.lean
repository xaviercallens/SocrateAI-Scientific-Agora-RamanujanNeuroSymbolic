/-
# Controls for `OddDetermination.lean` (open item O2)

Written 2026-12-27 by an AI agent; compiled, not reviewed by a human. No novelty claim.

`OddDetermination.lean` gives polynomials `E n` with integer coefficients such that the even coefficients of a
solution of the law of H61 are `d₂ₙ = E n (d₁, d₃, …)`. This file checks that the statement says what it
should, in six ways.

  1. `E_low`: the first four are the polynomials of `H61Coefficients.coeff_tower`:
     `E 1 = 0`, `E 2 = -x₀ x₁`, `E 3 = -2 x₀ x₂ - x₁² + x₀³ x₁`, and the formula for `d₈`.
  2. `E_unique`: the family `E` is the only one with the property, already for the ring `ℤ[x₀, x₁, …]`.
  3. `E_mem_supported`: `E n` involves the variables `x₀, …, xₙ₋₁` only, so `d₂ₙ` is an integer polynomial in
     `d₁, d₃, …, d₂ₙ₋₁`. `E_coeff_pure_power`: for `n ≥ 1` no monomial of `E n` is a power of `x₀` alone.
     `O2` packages the statement of the open item.
  4. The hypotheses are needed. `two_torsion_counterexample`: over `ℤ/4`, `1` and `1 + 2 X²` both satisfy the
     law and have the same odd coefficients, so the hypothesis on `2` cannot be dropped.
     `E_zero_not_mem_span`: `E 0 = 1` is not in the ideal, so `n ≥ 1` is needed. `E_two_not_mem_span_two`:
     the generator `x₁` (that is `d₃`) cannot be left out of the ideal.
  5. `truncation_not_law`: the truncation `1 - X³` of the Catalan solution does not satisfy the law (the
     theorem forces `d₆ = -1`). `affine_of_odd_coeffs_zero`: if `d₃ = d₅ = … = 0` the solution is the affine
     one, `1 + d₁ X`.
  6. `rogersRamanujan_even_coeffs`: the statement applies to the zero of the series of H61 over `ℤ`
     (`H61Full.H61_rogersRamanujan`).
-/
import Mathlib.Tactic
import Mathlib.Data.ZMod.Basic
import Mathlib.RingTheory.MvPolynomial.Ideal
import Mathlib.Algebra.MvPolynomial.Supported
import DualScale.Elenchus.Autoresearch.OddDetermination
import DualScale.Elenchus.Autoresearch.H61Coefficients

namespace DualScale.Elenchus.Autoresearch.OddDeterminationChecks

open PowerSeries
open DualScale.Elenchus.Autoresearch.SymmetricInvolution
open DualScale.Elenchus.Autoresearch.OddDetermination

universe u

local notation "𝔓" => MvPolynomial ℕ ℤ

/-! ## 1. The first polynomials are those of the tower -/

/-- In `ℤ[x₀, x₁, …]⟦x⟧`, `2` is not a zero divisor. -/
theorem two_mul_eq_zero_series (r : 𝔓⟦X⟧) (h : 2 * r = 0) : r = 0 := by
  refine PowerSeries.ext fun k => ?_
  have hk := congrArg (coeff k) h
  rw [two_mul, map_add, map_zero, ← two_mul] at hk
  rw [map_zero]
  exact two_mul_eq_zero_mvPolynomial _ hk

/-- **The polynomials `E 1, …, E 4` are those of `coeff_tower`.** -/
theorem E_low :
    E 1 = 0 ∧
    E 2 = -(MvPolynomial.X 0 * MvPolynomial.X 1) ∧
    E 3 = -(2 * (MvPolynomial.X 0 * MvPolynomial.X 2)) - MvPolynomial.X 1 ^ 2
      + MvPolynomial.X 0 ^ 3 * MvPolynomial.X 1 ∧
    E 4 = -(3 * (MvPolynomial.X 1 * MvPolynomial.X 2)) - 3 * (MvPolynomial.X 0 * MvPolynomial.X 3)
      + 6 * (MvPolynomial.X 0 ^ 2 * MvPolynomial.X 1 ^ 2) + 5 * (MvPolynomial.X 0 ^ 3 * MvPolynomial.X 2)
      - 3 * (MvPolynomial.X 0 ^ 5 * MvPolynomial.X 1) := by
  obtain ⟨u0, ulaw, uodd⟩ := Duniv_spec
  have o1 : coeff 1 (Duniv : 𝔓⟦X⟧) = MvPolynomial.X 0 := uodd 0
  have o3 : coeff 3 (Duniv : 𝔓⟦X⟧) = MvPolynomial.X 1 := uodd 1
  have o5 : coeff 5 (Duniv : 𝔓⟦X⟧) = MvPolynomial.X 2 := uodd 2
  have o7 : coeff 7 (Duniv : 𝔓⟦X⟧) = MvPolynomial.X 3 := uodd 3
  have hmul : map (C (R := 𝔓)) (Duniv : 𝔓⟦X⟧) * map (C (R := 𝔓)) ((Duniv⁻¹ : 𝔓⟦X⟧ˣ) : 𝔓⟦X⟧) = 1 := by
    rw [← map_mul, Units.mul_inv, map_one]
  have hc0 : constantCoeff (map (C (R := 𝔓)) (Duniv : 𝔓⟦X⟧)) = 1 := by
    rw [← coeff_zero_eq_constantCoeff_apply, coeff_map, coeff_zero_eq_constantCoeff_apply, u0, map_one]
  have hlaw := map_law (C (R := 𝔓)) ulaw
  have hcoef : ∀ k, coeff k ((unitOf hmul : (𝔓⟦X⟧)⟦X⟧ˣ) : (𝔓⟦X⟧)⟦X⟧) = C (coeff k (Duniv : 𝔓⟦X⟧)) :=
    fun k => coeff_map _ k _
  obtain ⟨e2, e4, e6, e8⟩ :=
    H61Coefficients.coeff_tower two_mul_eq_zero_series (unitOf hmul) hc0 hlaw
  simp only [hcoef] at e2 e4 e6 e8
  have f2 := congrArg constantCoeff e2
  have f4 := congrArg constantCoeff e4
  have f6 := congrArg constantCoeff e6
  have f8 := congrArg constantCoeff e8
  simp only [constantCoeff_C, map_zero, map_neg, map_sub, map_add, map_mul, map_pow, map_ofNat,
    o1, o3, o5, o7] at f2 f4 f6 f8
  exact ⟨f2, f4, f6, f8⟩

/-! ## 2. The family `E` is unique -/

/-- A ring endomorphism of `ℤ[x₀, x₁, …]` that fixes the variables is the identity. -/
theorem map_eq_self (f : 𝔓 →+* 𝔓) (hX : ∀ i, f (MvPolynomial.X i) = MvPolynomial.X i) (p : 𝔓) :
    f p = p := by
  induction p using MvPolynomial.induction_on with
  | C a => exact (eq_intCast (f.comp MvPolynomial.C) a).trans (eq_intCast MvPolynomial.C a).symm
  | add p q hp hq => rw [map_add, hp, hq]
  | mul_X p i hp => rw [map_mul, hp, hX]

/-- **Uniqueness.** A family of polynomials that gives the even coefficients of every solution over
`ℤ[x₀, x₁, …]` is the family `E`. -/
theorem E_unique (E' : ℕ → 𝔓)
    (h : ∀ D : 𝔓⟦X⟧ˣ, constantCoeff (D : 𝔓⟦X⟧) = 1 → Law D → ∀ n,
      coeff (2 * n) (D : 𝔓⟦X⟧)
        = MvPolynomial.eval₂Hom (Int.castRingHom 𝔓) (fun m => coeff (2 * m + 1) (D : 𝔓⟦X⟧)) (E' n)) :
    E' = E := by
  obtain ⟨u0, ulaw, uodd⟩ := Duniv_spec
  funext n
  let f : 𝔓 →+* 𝔓 :=
    MvPolynomial.eval₂Hom (Int.castRingHom 𝔓) fun m => coeff (2 * m + 1) (Duniv : 𝔓⟦X⟧)
  have hfX : ∀ i, f (MvPolynomial.X i) = MvPolynomial.X i := fun i =>
    (MvPolynomial.eval₂Hom_X' _ _ i).trans (uodd i)
  have hn : coeff (2 * n) (Duniv : 𝔓⟦X⟧) = f (E' n) := h Duniv u0 ulaw n
  rw [map_eq_self f hfX] at hn
  exact hn.symm

/-! ## 3. `E n` involves `x₀, …, xₙ₋₁` only, and no pure power of `x₀` -/

/-- `E n` is fixed by every ring endomorphism of `ℤ[x₀, x₁, …]` that fixes `x₀, …, xₙ₋₁`. -/
theorem E_truncate (n : ℕ) (f : 𝔓 →+* 𝔓)
    (hlt : ∀ m, m < n → f (MvPolynomial.X m) = MvPolynomial.X m) : f (E n) = E n := by
  obtain ⟨u0, ulaw, uodd⟩ := Duniv_spec
  obtain ⟨D', h0', law', hodd'⟩ :=
    exists_law_with_odd_coeffs (R := 𝔓) fun m => f (MvPolynomial.X m)
  have hodd'' : ∀ m, coeff (2 * m + 1) (D' : 𝔓⟦X⟧) = f (MvPolynomial.X m) := hodd'
  have h1 : coeff (2 * n) (D' : 𝔓⟦X⟧) = f (E n) :=
    even_coeff_eq_map two_mul_eq_zero_mvPolynomial D' h0' law' f (fun m => (hodd'' m).symm) n
  have h2 : coeff (2 * n) (Duniv : 𝔓⟦X⟧) = coeff (2 * n) (D' : 𝔓⟦X⟧) :=
    even_coeff_determined two_mul_eq_zero_mvPolynomial Duniv D' u0 h0' ulaw law' n
      fun m hm => by rw [uodd m, hodd'' m, hlt m hm]
  exact (h2.trans h1).symm

/-- A ring endomorphism of `ℤ[x₀, x₁, …]` that sends every variable into the polynomials in the variables of
`s` sends everything there. -/
theorem map_mem_supported (s : Set ℕ) (f : 𝔓 →+* 𝔓)
    (hX : ∀ i, f (MvPolynomial.X i) ∈ MvPolynomial.supported ℤ s) (p : 𝔓) :
    f p ∈ MvPolynomial.supported ℤ s := by
  induction p using MvPolynomial.induction_on with
  | C a =>
    have h : f (MvPolynomial.C a) = MvPolynomial.C a :=
      (eq_intCast (f.comp MvPolynomial.C) a).trans (eq_intCast MvPolynomial.C a).symm
    rw [h, ← MvPolynomial.algebraMap_eq]
    exact Subalgebra.algebraMap_mem _ a
  | add p q hp hq =>
    rw [map_add]
    exact add_mem hp hq
  | mul_X p i hp =>
    rw [map_mul]
    exact mul_mem hp (hX i)

/-- **`E n` is a polynomial in `x₀, …, xₙ₋₁`**: `d₂ₙ` is an integer polynomial in `d₁, d₃, …, d₂ₙ₋₁`. -/
theorem E_mem_supported (n : ℕ) : E n ∈ MvPolynomial.supported ℤ {m : ℕ | m < n} := by
  let f : 𝔓 →+* 𝔓 :=
    (MvPolynomial.aeval (fun m : ℕ => if m < n then (MvPolynomial.X m : 𝔓) else 0) : 𝔓 →ₐ[ℤ] 𝔓)
  have hfX : ∀ m, f (MvPolynomial.X m) = if m < n then (MvPolynomial.X m : 𝔓) else 0 :=
    fun m => MvPolynomial.aeval_X _ m
  have hfix : f (E n) = E n := E_truncate n f fun m hm => by rw [hfX, ite_eq_left hm]
  rw [← hfix]
  refine map_mem_supported _ f (fun i => ?_) (E n)
  rw [hfX]
  by_cases hi : i < n
  · rw [ite_eq_left hi]
    exact MvPolynomial.X_mem_supported.mpr hi
  · rw [ite_eq_right hi]
    exact zero_mem _

/-- **No pure power of `d₁`.** For `n ≥ 1` the coefficient of `x₀ᵏ` in `E n` is zero, for every `k`. -/
theorem E_coeff_pure_power (n : ℕ) (hn : 1 ≤ n) (k : ℕ) :
    MvPolynomial.coeff (Finsupp.single 0 k) (E n) = 0 := by
  by_contra hne
  obtain ⟨i, hi, hik⟩ := MvPolynomial.mem_ideal_span_X_image.mp (E_mem_span n hn)
    (Finsupp.single 0 k) (MvPolynomial.mem_support_iff.mpr hne)
  have hi0 : i ≠ 0 := by
    have h1 : 1 ≤ i := hi
    omega
  exact hik (Finsupp.single_eq_of_ne hi0)

/-- **Open item O2 in one statement.** There are polynomials `E n` with integer coefficients, `E n` in the
variables `x₀, …, xₙ₋₁`, lying for `n ≥ 1` in the ideal generated by `x₁, x₂, …`, such that for every
commutative ring where `2` is not a zero divisor and every solution `D = 1 + d₁ X + d₂ X² + …` of the law
`D(X) · D(-X / D(X)) = 1`, the even coefficients are `d₂ₙ = E n (d₁, d₃, d₅, …)`. -/
theorem O2 :
    ∃ E : ℕ → MvPolynomial ℕ ℤ,
      (∀ n, E n ∈ MvPolynomial.supported ℤ {m : ℕ | m < n}) ∧
      (∀ n, 1 ≤ n →
        E n ∈ Ideal.span ((MvPolynomial.X : ℕ → MvPolynomial ℕ ℤ) '' {m : ℕ | 1 ≤ m})) ∧
      ∀ (R : Type u) [CommRing R], (∀ r : R, 2 * r = 0 → r = 0) → ∀ D : R⟦X⟧ˣ,
        constantCoeff (D : R⟦X⟧) = 1 → Law D → ∀ n,
          coeff (2 * n) (D : R⟦X⟧)
            = MvPolynomial.eval₂Hom (Int.castRingHom R) (fun m => coeff (2 * m + 1) (D : R⟦X⟧)) (E n) :=
  ⟨E, E_mem_supported, E_mem_span, fun _ _ h2 D h0 law n => even_coeff_eq_eval₂ h2 D h0 law n⟩

/-! ## 4. The hypotheses are needed -/

local notation "𝔇" => (1 + C (2 : ZMod 4) * X ^ 2 : (ZMod 4)⟦X⟧)

theorem mod_four_sq : 𝔇 * 𝔇 = 1 := by
  have h22 : (C (2 : ZMod 4) : (ZMod 4)⟦X⟧) + C 2 = 0 := by
    have h : (2 : ZMod 4) + 2 = 0 := by decide
    rw [← map_add, h, map_zero]
  have h4 : (C (2 : ZMod 4) : (ZMod 4)⟦X⟧) * C 2 = 0 := by
    have h : (2 : ZMod 4) * 2 = 0 := by decide
    rw [← map_mul, h, map_zero]
  linear_combination (X : (ZMod 4)⟦X⟧) ^ 2 * h22 + (X : (ZMod 4)⟦X⟧) ^ 4 * h4

/-- Over `ℤ/4`, `1 + 2 X²` satisfies the law. -/
theorem mod_four_law : Law (unitOf mod_four_sq) := by
  have ha : HasSubst (-X * 𝔇) := HasSubst.of_constantCoeff_zero' (by simp)
  have hs : (𝔇).subst (-X * 𝔇) = 1 + C (2 : ZMod 4) * (-X * 𝔇) ^ 2 := by
    rw [← substHom_apply ha, map_add, map_one, map_mul, map_pow, substHom_C, substHom_X]
  show 𝔇 * (𝔇).subst (-X * 𝔇) = 1
  rw [hs]
  linear_combination (C (2 : ZMod 4) * X ^ 2 * 𝔇 + 1) * mod_four_sq

/-- Over `ℤ/4`, the constant `1` satisfies the law. -/
theorem one_law : Law (unitOf (mul_one (1 : (ZMod 4)⟦X⟧))) := by
  have ha : HasSubst (-X * 1 : (ZMod 4)⟦X⟧) := HasSubst.of_constantCoeff_zero' (by simp)
  show (1 : (ZMod 4)⟦X⟧) * (1 : (ZMod 4)⟦X⟧).subst (-X * 1) = 1
  rw [← substHom_apply ha, map_one, mul_one]

/-- **The hypothesis on `2` cannot be dropped.** Over `ℤ/4`, `1 + 2 X²` and `1` are two solutions of the law
with the same odd coefficients (all zero) and different coefficients of degree 2. -/
theorem two_torsion_counterexample :
    ∃ D D' : (ZMod 4)⟦X⟧ˣ,
      constantCoeff (D : (ZMod 4)⟦X⟧) = 1 ∧ constantCoeff (D' : (ZMod 4)⟦X⟧) = 1 ∧ Law D ∧ Law D' ∧
      (∀ m, coeff (2 * m + 1) (D : (ZMod 4)⟦X⟧) = coeff (2 * m + 1) (D' : (ZMod 4)⟦X⟧)) ∧
      coeff 2 (D : (ZMod 4)⟦X⟧) ≠ coeff 2 (D' : (ZMod 4)⟦X⟧) := by
  refine ⟨unitOf mod_four_sq, unitOf (mul_one (1 : (ZMod 4)⟦X⟧)), ?_, ?_, mod_four_law, one_law, ?_, ?_⟩
  · show constantCoeff 𝔇 = 1
    simp
  · show constantCoeff (1 : (ZMod 4)⟦X⟧) = 1
    simp
  · intro m
    show coeff (2 * m + 1) 𝔇 = coeff (2 * m + 1) (1 : (ZMod 4)⟦X⟧)
    have h : ¬ 2 * m + 1 = 2 := by omega
    rw [map_add, coeff_C_mul, coeff_X_pow, ite_eq_right h, mul_zero, add_zero]
  · show coeff 2 𝔇 ≠ coeff 2 (1 : (ZMod 4)⟦X⟧)
    rw [map_add, coeff_C_mul, coeff_X_pow_self, coeff_one]
    decide

/-- So "`d₂ = 0`", the first relation of the tower, fails over `ℤ/4`. -/
theorem coeff_two_mod_four :
    ¬ ∀ D : (ZMod 4)⟦X⟧ˣ, constantCoeff (D : (ZMod 4)⟦X⟧) = 1 → Law D → coeff 2 (D : (ZMod 4)⟦X⟧) = 0 := by
  intro h
  have h2 := h (unitOf mod_four_sq) (by show constantCoeff 𝔇 = 1; simp) mod_four_law
  have h2' : coeff 2 𝔇 = 0 := h2
  rw [map_add, coeff_C_mul, coeff_X_pow_self, coeff_one] at h2'
  revert h2'
  decide

/-- The coefficient of degree 0. -/
theorem E_zero : E 0 = 1 := by
  have h := Duniv_spec.1
  rw [← coeff_zero_eq_constantCoeff_apply] at h
  exact h

/-- **`n ≥ 1` is needed**: `E 0 = 1` is not in the ideal generated by `x₁, x₂, …`. -/
theorem E_zero_not_mem_span :
    E 0 ∉ Ideal.span ((MvPolynomial.X : ℕ → 𝔓) '' {m : ℕ | 1 ≤ m}) := by
  intro h
  have hle : Ideal.span ((MvPolynomial.X : ℕ → 𝔓) '' {m : ℕ | 1 ≤ m})
      ≤ RingHom.ker (MvPolynomial.constantCoeff : 𝔓 →+* ℤ) := by
    rw [Ideal.span_le]
    rintro _ ⟨m, -, rfl⟩
    rw [SetLike.mem_coe, RingHom.mem_ker]
    exact MvPolynomial.constantCoeff_X ℤ m
  have h1 := hle h
  rw [RingHom.mem_ker, E_zero, map_one] at h1
  exact one_ne_zero h1

/-- **The generator `d₃` is needed**: `E 2 = -x₀ x₁` is not in the ideal generated by `x₂, x₃, …`. -/
theorem E_two_not_mem_span_two :
    E 2 ∉ Ideal.span ((MvPolynomial.X : ℕ → 𝔓) '' {m : ℕ | 2 ≤ m}) := by
  intro h
  let ev : 𝔓 →+* ℤ := MvPolynomial.eval fun m : ℕ => if m ≤ 1 then (1 : ℤ) else 0
  have hle : Ideal.span ((MvPolynomial.X : ℕ → 𝔓) '' {m : ℕ | 2 ≤ m}) ≤ RingHom.ker ev := by
    rw [Ideal.span_le]
    rintro _ ⟨m, hm, rfl⟩
    have hm2 : ¬ m ≤ 1 := by
      have h2 : 2 ≤ m := hm
      omega
    rw [SetLike.mem_coe, RingHom.mem_ker]
    show MvPolynomial.eval (fun m : ℕ => if m ≤ 1 then (1 : ℤ) else 0) (MvPolynomial.X m) = 0
    rw [MvPolynomial.eval_X, ite_eq_right hm2]
  have h0 := hle h
  rw [RingHom.mem_ker, E_low.2.1] at h0
  have h1 : ev (-(MvPolynomial.X 0 * MvPolynomial.X 1)) = -1 := by
    show MvPolynomial.eval (fun m : ℕ => if m ≤ 1 then (1 : ℤ) else 0)
      (-(MvPolynomial.X 0 * MvPolynomial.X 1)) = -1
    rw [map_neg, map_mul, MvPolynomial.eval_X, MvPolynomial.eval_X]
    norm_num
  rw [h1] at h0
  norm_num at h0

/-! ## 5. Two consequences -/

/-- **A mutant killed by the theorem.** The truncation `1 - X³` of the Catalan solution
`1 - X³ - X⁶ - 2 X⁹ - …` does not satisfy the law: with `d₁ = d₅ = 0` and `d₃ = -1` the law forces
`d₆ = -1`. -/
theorem truncation_not_law (D : ℤ⟦X⟧ˣ) (hD : (D : ℤ⟦X⟧) = 1 - X ^ 3) : ¬ Law D := by
  intro law
  have h2 : ∀ r : ℤ, 2 * r = 0 → r = 0 := fun r h => by omega
  have h0 : constantCoeff (D : ℤ⟦X⟧) = 1 := by
    rw [hD]
    simp
  have h := even_coeff_eq_eval₂ h2 D h0 law 3
  have hc : ∀ k, coeff k (D : ℤ⟦X⟧) = (if k = 0 then 1 else 0) - if k = 3 then 1 else 0 := fun k => by
    rw [hD, map_sub, coeff_one, coeff_X_pow]
  rw [E_low.2.2.1] at h
  simp only [map_add, map_sub, map_neg, map_mul, map_pow, map_ofNat, MvPolynomial.eval₂Hom_X', hc] at h
  norm_num at h

variable {R : Type u} [CommRing R]

/-- **The anomalies vanish only for the affine solution.** If `2` is not a zero divisor and
`d₃ = d₅ = … = 0`, then `D = 1 + d₁ X`. -/
theorem affine_of_odd_coeffs_zero (h2 : ∀ r : R, 2 * r = 0 → r = 0) (D : R⟦X⟧ˣ)
    (h0 : constantCoeff (D : R⟦X⟧) = 1) (law : Law D)
    (hz : ∀ m, 1 ≤ m → coeff (2 * m + 1) (D : R⟦X⟧) = 0) :
    (D : R⟦X⟧) = 1 + C (coeff 1 (D : R⟦X⟧)) * X := by
  obtain ⟨D', h0', law', hD'⟩ := exists_affine (coeff 1 (D : R⟦X⟧))
  rw [← hD']
  refine eq_of_odd_coeffs h2 (Units.mul_inv D) (Units.mul_inv D') h0 h0' law law' fun m => ?_
  rw [hD', coeff_affine]
  by_cases hm : m = 0
  · subst hm
    simp
  · have h1 : ¬ 2 * m + 1 = 0 := by omega
    have h3 : ¬ 2 * m + 1 = 1 := by omega
    rw [ite_eq_right h1, ite_eq_right h3]
    exact hz m (Nat.pos_of_ne_zero hm)

/-! ## 6. The zero of the series of H61 -/

/-- **The series of H61 over `ℤ`.** Its unique zero `D = 1 + O(u)` has even coefficients
`d₂ₙ = E n (d₁, d₃, …)`, and for `n ≥ 1` they lie in the ideal generated by `d₃, d₅, …`. Here the
coefficients `dₖ` are power series in `x` with integer coefficients. -/
theorem rogersRamanujan_even_coeffs :
    ∃ D : (PowerSeries (PowerSeries ℤ))ˣ,
      constantCoeff (D : PowerSeries (PowerSeries ℤ)) = 1 ∧
      H61Full.Gsum H61Full.qpochInv D X = 0 ∧
      (∀ n, coeff (2 * n) (D : PowerSeries (PowerSeries ℤ))
        = MvPolynomial.eval₂Hom (Int.castRingHom (PowerSeries ℤ))
            (fun m => coeff (2 * m + 1) (D : PowerSeries (PowerSeries ℤ))) (E n)) ∧
      ∀ n, 1 ≤ n → coeff (2 * n) (D : PowerSeries (PowerSeries ℤ))
        ∈ Ideal.span (Set.range fun m : ℕ => coeff (2 * m + 3) (D : PowerSeries (PowerSeries ℤ))) := by
  obtain ⟨D, h0, hG, -, law⟩ := H61Full.H61_rogersRamanujan (S := ℤ)
  exact ⟨D, h0, hG,
    fun n => even_coeff_eq_eval₂ H61Coefficients.two_mul_eq_zero_int D h0 law n,
    fun n hn => even_coeff_mem_span H61Coefficients.two_mul_eq_zero_int D h0 law n hn⟩

end DualScale.Elenchus.Autoresearch.OddDeterminationChecks

section AxiomCheck
open DualScale.Elenchus.Autoresearch.OddDeterminationChecks
#print axioms two_mul_eq_zero_series
#print axioms E_low
#print axioms map_eq_self
#print axioms E_unique
#print axioms E_truncate
#print axioms map_mem_supported
#print axioms E_mem_supported
#print axioms E_coeff_pure_power
#print axioms O2
#print axioms mod_four_sq
#print axioms mod_four_law
#print axioms one_law
#print axioms two_torsion_counterexample
#print axioms coeff_two_mod_four
#print axioms E_zero
#print axioms E_zero_not_mem_span
#print axioms E_two_not_mem_span_two
#print axioms truncation_not_law
#print axioms affine_of_odd_coeffs_zero
#print axioms rogersRamanujan_even_coeffs
end AxiomCheck
