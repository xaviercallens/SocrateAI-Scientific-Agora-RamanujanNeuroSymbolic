/-
Eight statements about Ramanujan's tau function, without their proofs.
-/
import Mathlib

/-!
# What a reader has to read

This file imports Mathlib only. It holds two definitions and eight statements. Each `sorry` is
deliberate: the proofs are in `../Niemeier`, and `lake comparator` checks that they prove exactly
these statements (`README.md` in this directory). Nothing imports this file.
-/

open PowerSeries

namespace DualScale.Elenchus.Autoresearch.TauCongruences

/-- `Δ = q ∏_(m ≥ 1) (1 - q^m)^24` as a formal power series over `ℤ`. By Euler's pentagonal number
theorem, `pentagonalSeries ℤ` (Mathlib) is `∏_(m ≥ 1) (1 - q^m)`. -/
noncomputable def tauSeries : ℤ⟦X⟧ := X * pentagonalSeries ℤ ^ 24

/-- Ramanujan's tau function: the coefficient of `q^n` in `Δ`. -/
noncomputable def tau (n : ℕ) : ℤ := coeff n tauSeries

end DualScale.Elenchus.Autoresearch.TauCongruences

open DualScale.Elenchus.Autoresearch.TauCongruences

namespace DualScale.Niemeier

/-- Ramanujan's first conjecture (Mordell 1917): `τ` is multiplicative. -/
theorem tau_mul_coprime {m n : ℕ} (hmn : Nat.Coprime m n) : tau (m * n) = tau m * tau n := sorry

/-- Ramanujan's second conjecture (Mordell 1917): the recurrence on the powers of a prime. -/
theorem tau_prime_pow {p : ℕ} (hp : p.Prime) (r : ℕ) :
    tau (p ^ (r + 2)) = tau p * tau (p ^ (r + 1)) - (p : ℤ) ^ 11 * tau (p ^ r) := sorry

/-- An explicit bound of Hecke's order `n⁶`. This is weaker than Ramanujan's third conjecture
(Deligne 1974), which is not stated here. -/
theorem abs_tau_le {n : ℕ} (hn : 1 ≤ n) : |(tau n : ℝ)| ≤ 6 / 5 * (n : ℝ) ^ 6 := sorry

namespace Ramanujan

/-- `τ(n) ≡ n² σ₁(n) (mod 36)` for every `n`. -/
theorem tau_mod36 (n : ℕ) :
    (36 : ℤ) ∣ tau n - (n : ℤ) ^ 2 * ((ArithmeticFunction.sigma 1 n : ℕ) : ℤ) := sorry

end Ramanujan

namespace Congruences

/-- `τ(n) ≡ n² σ₇(n) (mod 540)` for every `n`. -/
theorem tau_mod540 (n : ℕ) :
    (540 : ℤ) ∣ tau n - (n : ℤ) ^ 2 * ((ArithmeticFunction.sigma 7 n : ℕ) : ℤ) := sorry

/-- `τ(n) ≡ n σ₉(n) (mod 1050)` for every `n`. -/
theorem tau_mod1050 (n : ℕ) :
    (1050 : ℤ) ∣ tau n - n * ((ArithmeticFunction.sigma 9 n : ℕ) : ℤ) := sorry

/-- `τ(n) ≡ n σ₉(n) (mod 49)` when `n` is a quadratic non-residue modulo 7. -/
theorem tau_mod49 (n : ℕ) (hn : n % 7 = 3 ∨ n % 7 = 5 ∨ n % 7 = 6) :
    (49 : ℤ) ∣ tau n - n * ((ArithmeticFunction.sigma 9 n : ℕ) : ℤ) := sorry

/-- `τ(n) ≡ 5 n² σ₇(n) - 4 n σ₉(n) (mod 125)` when `5 ∤ n`. -/
theorem tau_mod125 (n : ℕ) (hn : ¬ 5 ∣ n) :
    (125 : ℤ) ∣ tau n - 5 * (n : ℤ) ^ 2 * ((ArithmeticFunction.sigma 7 n : ℕ) : ℤ) +
      4 * n * ((ArithmeticFunction.sigma 9 n : ℕ) : ℤ) := sorry

end Congruences

end DualScale.Niemeier
