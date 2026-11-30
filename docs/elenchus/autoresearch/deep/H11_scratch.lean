import Mathlib
open Real

/-- Conditional statement (R1: all analytic input is an explicit hypothesis, no axiom).
`d n` : coefficient, `kl n k` : Kloosterman sum, `I13` : modified Bessel function of order 13 (given as a function,
NOT defined in Mathlib), Rademacher series assumed as hypothesis `hR`. -/
def KminLe (d : ℕ → ℤ) (term : ℕ → ℕ → ℝ) (n K : ℕ) : Prop :=
  ∀ K' ≥ K, |(∑ k ∈ Finset.Icc 1 K', term n k) - (d n : ℝ)| < 1 / 2

def claimH11 (d : ℕ → ℤ) (term : ℕ → ℕ → ℝ) : Prop :=
  ∀ n ≥ 2, KminLe d term n (⌈(8 * π / 13) * Real.sqrt n / Real.log n⌉₊)

#check @Nat.totient
#check @Real.besselI
#check @Real.summable_nat_rpow_inv
#check @ModularForm
#check @EisensteinSeries
#check @DedekindEta
#check @ArithmeticFunction.sigma
#check @Complex.exp
#check @Real.add_pow_le_pow_mul_pow_of_sq_le_sq
