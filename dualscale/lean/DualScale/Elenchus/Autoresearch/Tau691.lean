import DualScale.Elenchus.Autoresearch.TauCongruences
import Mathlib.NumberTheory.ArithmeticFunction.Misc

/-!
# The 691 bridge: `τ(n) ≡ σ₁₁(n) (mod 691)` and Niemeier theta series

Tier L (conditional). Classical mathematics (Ramanujan 1916); nothing here is new.

`tau` is the function of `TauCongruences`, the coefficient of `X * ∏ (1 - Xⁿ)^24`.
The Eisenstein series are *formal* integer power series built from divisor sums:

* `E4 = 1 + 240 ∑ σ₃(n) Xⁿ`, `E6 = 1 - 504 ∑ σ₅(n) Xⁿ`,
* `E12num = 691 + 65520 ∑ σ₁₁(n) Xⁿ` (that is, `691 · E₁₂`).

## What is proved

* `tau_sigma_691`: **if** `1728 Δ = E4³ - E6²` (`DeltaIdentity`) **and**
  `691 E₁₂ = 441 E4³ + 250 E6²` (`E12Identity`) hold as formal power series,
  **then** `691 ∣ τ(n) - σ₁₁(n)` for every `n`. The two identities are explicit hypotheses,
  not axioms.
* `tau_sigma_691_iff_theta` (unconditional equivalence): the congruence for all `n` holds
  iff, for a given `h`, the series `E₁₂ + (24h - 65520/691) Δ` has integer coefficients.
  This is the shape of the theta series of a Niemeier lattice with Coxeter number `h`.
* `theta_coeff_zero`, `theta_coeff_one`, `theta_coeff_two` (unconditional, for any such
  integral series): the coefficients are `1`, `24 h` and `196560 - 576 h`. With `h = 0`
  the last value is `196560`.
* `tau_sigma_691_two` (unconditional): `τ(2) - σ₁₁(2) = -3 · 691`.

## What is NOT proved here

* `DeltaIdentity` and `E12Identity` are hypotheses in this file, checked only on the
  coefficients of `X⁰` and `X¹` (`deltaIdentity_coeff_zero/one`,
  `e12Identity_coeff_zero/one`). Both are proved in `Tau691Unconditional`, which gives the
  congruence with no hypothesis (`ramanujan_tau_691`).
* Nothing about lattices: no lattice is defined in this package, and no series is shown to be
  a theta series. `IsNiemeierTheta` is only the algebraic shape of such a series. The Leech
  lattice and the 23 Niemeier lattices with roots are shown to have this shape in the separate
  package `dualscale/lean-niemeier` (other toolchain, TauCeti as trust base).

No custom axiom, no unfinished proof, no `native_decide`.
-/

open PowerSeries

namespace DualScale.Elenchus.Autoresearch.Tau691

open DualScale.Elenchus.Autoresearch.TauCongruences

/-! ## Formal Eisenstein series -/

/-- `∑ σ_k(n) Xⁿ` as an integer power series (`σ_k(0) = 0`). -/
noncomputable def sigmaSeries (k : ℕ) : ℤ⟦X⟧ :=
  PowerSeries.mk fun n => ((ArithmeticFunction.sigma k n : ℕ) : ℤ)

/-- `E₄ = 1 + 240 ∑ σ₃(n) Xⁿ`. -/
noncomputable def E4 : ℤ⟦X⟧ := 1 + (240 : ℤ) • sigmaSeries 3

/-- `E₆ = 1 - 504 ∑ σ₅(n) Xⁿ`. -/
noncomputable def E6 : ℤ⟦X⟧ := 1 - (504 : ℤ) • sigmaSeries 5

/-- `691 · E₁₂ = 691 + 65520 ∑ σ₁₁(n) Xⁿ`. -/
noncomputable def E12num : ℤ⟦X⟧ := (691 : ℤ) • (1 : ℤ⟦X⟧) + (65520 : ℤ) • sigmaSeries 11

/-- Hypothesis: `1728 Δ = E₄³ - E₆²` as formal power series. -/
def DeltaIdentity : Prop := (1728 : ℤ) • tauSeries = E4 ^ 3 - E6 ^ 2

/-- Hypothesis: `691 E₁₂ = 441 E₄³ + 250 E₆²` as formal power series. -/
def E12Identity : Prop := E12num = (441 : ℤ) • E4 ^ 3 + (250 : ℤ) • E6 ^ 2

lemma coeff_zsmul' (n : ℕ) (a : ℤ) (f : ℤ⟦X⟧) : coeff n (a • f) = a • coeff n f :=
  map_zsmul (coeff n) a f

lemma coeff_sigmaSeries (k n : ℕ) :
    coeff n (sigmaSeries k) = ((ArithmeticFunction.sigma k n : ℕ) : ℤ) := coeff_mk _ _

lemma coeff_E12num (n : ℕ) :
    coeff n E12num =
      691 * (if n = 0 then 1 else 0) + 65520 * ((ArithmeticFunction.sigma 11 n : ℕ) : ℤ) := by
  rw [E12num, map_add, coeff_zsmul', coeff_zsmul', coeff_one,
    coeff_sigmaSeries, smul_eq_mul, smul_eq_mul]

lemma sigma_eleven_zero : ArithmeticFunction.sigma 11 0 = 0 := by simp

lemma sigma_eleven_one : ArithmeticFunction.sigma 11 1 = 1 := ArithmeticFunction.sigma_one 11

lemma sigma_eleven_two : ArithmeticFunction.sigma 11 2 = 2049 := by
  rw [ArithmeticFunction.sigma_apply, Nat.Prime.divisors Nat.prime_two]; decide

lemma sigma_nine_two : ArithmeticFunction.sigma 9 2 = 513 := by
  rw [ArithmeticFunction.sigma_apply, Nat.Prime.divisors Nat.prime_two]; decide

/-! ## The congruence from the two Eisenstein identities -/

/-- Eliminating `E₄³` between the two identities: `691 E₁₂ = 691 E₆² + 762048 Δ`. -/
lemma E12num_eq (hΔ : DeltaIdentity) (hE : E12Identity) :
    E12num = (691 : ℤ) • E6 ^ 2 + (762048 : ℤ) • tauSeries := by
  have hΔ' : (1728 : ℤ) • tauSeries = E4 ^ 3 - E6 ^ 2 := hΔ
  have hE' : E12num = (441 : ℤ) • E4 ^ 3 + (250 : ℤ) • E6 ^ 2 := hE
  have h3 : E4 ^ 3 = (1728 : ℤ) • tauSeries + E6 ^ 2 := by rw [hΔ']; ring
  rw [hE', h3]
  module

/-- **Ramanujan's congruence `τ(n) ≡ σ₁₁(n) (mod 691)`**, conditional on the two classical
identities `1728 Δ = E₄³ - E₆²` and `691 E₁₂ = 441 E₄³ + 250 E₆²`. -/
theorem tau_sigma_691 (hΔ : DeltaIdentity) (hE : E12Identity) (n : ℕ) :
    (691 : ℤ) ∣ tau n - ((ArithmeticFunction.sigma 11 n : ℕ) : ℤ) := by
  have e := congrArg (coeff n) (E12num_eq hΔ hE)
  rw [coeff_E12num, map_add, coeff_zsmul', coeff_zsmul', smul_eq_mul,
    smul_eq_mul] at e
  have e' : 691 * (if n = 0 then 1 else 0) +
      65520 * ((ArithmeticFunction.sigma 11 n : ℕ) : ℤ) =
      691 * coeff n (E6 ^ 2) + 762048 * tau n := e
  generalize coeff n (E6 ^ 2) = c at e'
  split_ifs at e' <;> omega

/-! ## Niemeier shape: integrality of `E₁₂ + (24h - 65520/691) Δ` -/

/-- `Θ` is an integer power series with `691 Θ = 691 E₁₂ + (691·24h - 65520) Δ`, that is
`Θ = E₁₂ + (24h - 65520/691) Δ`. This is the form of the theta series of an even unimodular
lattice of rank 24 whose root system has Coxeter number `h` (`h = 0` for no roots). -/
def IsNiemeierTheta (h : ℤ) (Θ : ℤ⟦X⟧) : Prop :=
  (691 : ℤ) • Θ = E12num + (691 * 24 * h - 65520) • tauSeries

lemma coeff_theta {h : ℤ} {Θ : ℤ⟦X⟧} (hΘ : IsNiemeierTheta h Θ) (n : ℕ) :
    691 * coeff n Θ = 691 * (if n = 0 then 1 else 0) +
      65520 * ((ArithmeticFunction.sigma 11 n : ℕ) : ℤ) + (691 * 24 * h - 65520) * tau n := by
  have e := congrArg (coeff n)
    (show (691 : ℤ) • Θ = E12num + (691 * 24 * h - 65520) • tauSeries from hΘ)
  rw [map_add, coeff_zsmul', coeff_zsmul', coeff_E12num, smul_eq_mul,
    smul_eq_mul] at e
  exact e

/-- The integrality of one series of Niemeier shape gives the 691 congruence, with no
other hypothesis. -/
theorem tau_sigma_691_of_theta {h : ℤ} {Θ : ℤ⟦X⟧} (hΘ : IsNiemeierTheta h Θ) (n : ℕ) :
    (691 : ℤ) ∣ tau n - ((ArithmeticFunction.sigma 11 n : ℕ) : ℤ) := by
  have e := coeff_theta hΘ n
  have r : (691 * 24 * h - 65520) * tau n = 691 * (24 * h * tau n) - 65520 * tau n := by ring
  rw [r] at e
  generalize 24 * h * tau n = u at e
  generalize coeff n Θ = θ at e
  split_ifs at e <;> omega

/-- Conversely, the 691 congruence makes `E₁₂ + (24h - 65520/691) Δ` integral for every `h`. -/
theorem exists_theta_of_tau_sigma_691
    (hτ : ∀ n : ℕ, (691 : ℤ) ∣ tau n - ((ArithmeticFunction.sigma 11 n : ℕ) : ℤ)) (h : ℤ) :
    ∃ Θ : ℤ⟦X⟧, IsNiemeierTheta h Θ := by
  choose k hk using hτ
  refine ⟨PowerSeries.mk fun n =>
    (if n = 0 then 1 else 0) - 65520 * k n + 24 * h * coeff n tauSeries, ?_⟩
  unfold IsNiemeierTheta
  ext n
  rw [map_add, coeff_zsmul', coeff_zsmul', coeff_E12num, coeff_mk,
    smul_eq_mul, smul_eq_mul]
  have hk' : coeff n tauSeries - ((ArithmeticFunction.sigma 11 n : ℕ) : ℤ) = 691 * k n := hk n
  linear_combination (65520 : ℤ) * hk'

/-- **The 691 bridge.** `τ(n) ≡ σ₁₁(n) (mod 691)` for all `n` is equivalent to the
integrality of the Niemeier-shaped series `E₁₂ + (24h - 65520/691) Δ`, for any fixed `h`. -/
theorem tau_sigma_691_iff_theta (h : ℤ) :
    (∀ n : ℕ, (691 : ℤ) ∣ tau n - ((ArithmeticFunction.sigma 11 n : ℕ) : ℤ)) ↔
      ∃ Θ : ℤ⟦X⟧, IsNiemeierTheta h Θ :=
  ⟨fun hτ => exists_theta_of_tau_sigma_691 hτ h,
    fun ⟨_, hΘ⟩ n => tau_sigma_691_of_theta hΘ n⟩

/-- A series of Niemeier shape has constant term `1`. -/
theorem theta_coeff_zero {h : ℤ} {Θ : ℤ⟦X⟧} (hΘ : IsNiemeierTheta h Θ) : coeff 0 Θ = 1 := by
  have e := coeff_theta hΘ 0
  rw [tau_zero, sigma_eleven_zero] at e
  simp only [↓reduceIte] at e
  omega

/-- A series of Niemeier shape has `X`-coefficient `24 h` (the number of roots). -/
theorem theta_coeff_one {h : ℤ} {Θ : ℤ⟦X⟧} (hΘ : IsNiemeierTheta h Θ) :
    coeff 1 Θ = 24 * h := by
  have e := coeff_theta hΘ 1
  rw [tau_one, sigma_eleven_one] at e
  simp only [one_ne_zero, ↓reduceIte] at e
  omega

/-- A series of Niemeier shape has `X²`-coefficient `196560 - 576 h`; for `h = 0` this is
`196560`. Uses `σ₁₁(2) - τ(2) = 3 · 691`. -/
theorem theta_coeff_two {h : ℤ} {Θ : ℤ⟦X⟧} (hΘ : IsNiemeierTheta h Θ) :
    coeff 2 Θ = 196560 - 576 * h := by
  have e := coeff_theta hΘ 2
  rw [tau_two, sigma_eleven_two] at e
  simp only [OfNat.ofNat_ne_zero, ↓reduceIte] at e
  omega

/-! ## Unconditional checks -/

/-- The congruence at `n = 2`, with the quotient: `τ(2) - σ₁₁(2) = -3 · 691`. -/
theorem tau_sigma_691_two :
    tau 2 - ((ArithmeticFunction.sigma 11 2 : ℕ) : ℤ) = 691 * (-3) := by
  rw [tau_two, sigma_eleven_two]; norm_num

lemma coeff_zero_pow_of_one {f : ℤ⟦X⟧} (hf : coeff 0 f = 1) (k : ℕ) : coeff 0 (f ^ k) = 1 := by
  rw [coeff_zero_eq_constantCoeff, map_pow, ← coeff_zero_eq_constantCoeff, hf, one_pow]

lemma coeff_one_pow_of_one {f : ℤ⟦X⟧} (hf : coeff 0 f = 1) (k : ℕ) :
    coeff 1 (f ^ k) = k * coeff 1 f := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [pow_succ, coeff_mul, Finset.Nat.antidiagonal_succ, Finset.sum_cons]
    simp only [Finset.Nat.antidiagonal_zero, Finset.sum_map, Finset.sum_singleton,
      Function.Embedding.prodMap, Function.Embedding.coeFn_mk, Prod.map,
      Function.Embedding.refl_apply]
    simp only [Nat.succ_eq_add_one, zero_add, ih, coeff_zero_pow_of_one hf, hf]
    push_cast; ring

lemma coeff_zero_E4 : coeff 0 E4 = 1 := by
  rw [E4, map_add, coeff_zsmul', coeff_sigmaSeries, coeff_one]; simp

lemma coeff_one_E4 : coeff 1 E4 = 240 := by
  rw [E4, map_add, coeff_zsmul', coeff_sigmaSeries, coeff_one,
    ArithmeticFunction.sigma_one]; simp

lemma coeff_zero_E6 : coeff 0 E6 = 1 := by
  rw [E6, map_sub, coeff_zsmul', coeff_sigmaSeries, coeff_one]; simp

lemma coeff_one_E6 : coeff 1 E6 = -504 := by
  rw [E6, map_sub, coeff_zsmul', coeff_sigmaSeries, coeff_one,
    ArithmeticFunction.sigma_one]; simp

/-- `DeltaIdentity` holds on the constant coefficient. -/
theorem deltaIdentity_coeff_zero :
    coeff 0 ((1728 : ℤ) • tauSeries) = coeff 0 (E4 ^ 3 - E6 ^ 2) := by
  have h0 : coeff 0 tauSeries = 0 := tau_zero
  rw [map_sub, coeff_zsmul', coeff_zero_pow_of_one coeff_zero_E4,
    coeff_zero_pow_of_one coeff_zero_E6, h0]
  norm_num

/-- `DeltaIdentity` holds on the coefficient of `X`: `1728 = 3·240 + 2·504`. -/
theorem deltaIdentity_coeff_one :
    coeff 1 ((1728 : ℤ) • tauSeries) = coeff 1 (E4 ^ 3 - E6 ^ 2) := by
  have h1 : coeff 1 tauSeries = 1 := tau_one
  rw [map_sub, coeff_zsmul', coeff_one_pow_of_one coeff_zero_E4,
    coeff_one_pow_of_one coeff_zero_E6, coeff_one_E4, coeff_one_E6, h1]
  norm_num

/-- `E12Identity` holds on the constant coefficient: `691 = 441 + 250`. -/
theorem e12Identity_coeff_zero :
    coeff 0 E12num = coeff 0 ((441 : ℤ) • E4 ^ 3 + (250 : ℤ) • E6 ^ 2) := by
  rw [coeff_E12num, sigma_eleven_zero, map_add, coeff_zsmul', coeff_zsmul',
    coeff_zero_pow_of_one coeff_zero_E4, coeff_zero_pow_of_one coeff_zero_E6]
  norm_num

/-- `E12Identity` holds on the coefficient of `X`: `65520 = 441·720 - 250·1008`. -/
theorem e12Identity_coeff_one :
    coeff 1 E12num = coeff 1 ((441 : ℤ) • E4 ^ 3 + (250 : ℤ) • E6 ^ 2) := by
  rw [coeff_E12num, sigma_eleven_one, map_add, coeff_zsmul', coeff_zsmul',
    coeff_one_pow_of_one coeff_zero_E4, coeff_one_pow_of_one coeff_zero_E6, coeff_one_E4,
    coeff_one_E6]
  norm_num

/-! ## Negative controls -/

/-- The modulus matters: the congruence fails mod 5 at `n = 2`. -/
theorem neg_ctrl_mod_five :
    ¬ (5 : ℤ) ∣ tau 2 - ((ArithmeticFunction.sigma 11 2 : ℕ) : ℤ) := by
  rw [tau_two, sigma_eleven_two]; omega

/-- The weight matters: `σ₉` in place of `σ₁₁` fails mod 691 at `n = 2`. -/
theorem neg_ctrl_sigma_nine :
    ¬ (691 : ℤ) ∣ tau 2 - ((ArithmeticFunction.sigma 9 2 : ℕ) : ℤ) := by
  rw [tau_two, sigma_nine_two]; omega

/-- The constant `65520` matters: with `h = 0`, a series `Θ` with `691 Θ = E12num - 65521 Δ`
would need `691 ∣ 65520 - 65521` on the coefficient of `X`. -/
theorem neg_ctrl_constant (Θ : ℤ⟦X⟧) : (691 : ℤ) • Θ ≠ E12num + (-65521 : ℤ) • tauSeries := by
  intro hΘ
  have e := congrArg (coeff 1) hΘ
  have h1 : coeff 1 tauSeries = 1 := tau_one
  rw [map_add, coeff_zsmul', coeff_zsmul', coeff_E12num, sigma_eleven_one,
    h1, smul_eq_mul, smul_eq_mul] at e
  generalize coeff 1 Θ = θ at e
  split_ifs at e <;> omega

end DualScale.Elenchus.Autoresearch.Tau691
