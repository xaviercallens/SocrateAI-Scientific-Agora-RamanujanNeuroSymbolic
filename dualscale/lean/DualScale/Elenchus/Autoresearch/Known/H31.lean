import DualScale.Elenchus.Autoresearch.H06
import DualScale.Elenchus.LostNotebook.PartitionMod5

/-!
# H31 (known): Frobenius for eta powers and `l`-fold coloured partitions

Statement tested (docs/elenchus/autoresearch/hypotheses/H31.md): for every prime `l`,
`∏ (1 - q^m)^l ≡ ∏ (1 - q^(l m)) (mod l)` as power series, hence the number of `l`-coloured
partitions `p_{-l}(n)` satisfies `p_{-l}(n) ≡ p(n/l) (mod l)` if `l ∣ n` and `≡ 0 (mod l)` otherwise.

Status of the claim: KNOWN (freshman's dream; Kiming–Olsson 1992 use it). This file is a
formalisation, not a discovery.

## Tier tags (no `sorry`, no `axiom`, no `native_decide`)

* `finite_product_frobenius` [GENERAL]: for every prime `l` and every `M`, in `(ZMod l)[X]`,
  `∏_{m<M} (1 - X^(m+1))^l = ∏_{m<M} (1 - X^(l (m+1)))`. All `M`, all primes.
* `coeff_pow_prime` [GENERAL]: for every `E : (ZMod l)⟦X⟧` and every `n`,
  `coeff n (E^l) = if l ∣ n then coeff (n/l) E else 0`.
* `euler_pow_prime_coeff` [GENERAL]: the same for Mathlib's Euler product
  `pentagonalSeries (ZMod l) = ∏_{m≥1}(1 - X^m)` (the infinite product, through Mathlib's
  `tprod_one_sub_X_pow` identification): the coefficients of `(∏(1-q^m))^l` vanish off
  multiples of `l`, and at `l k` equal those of `∏(1-q^m)`.
* `coloured_partitions_mod_prime` [GENERAL]: with `partSeries = ∑ p(n) X^n`
  (`p(n) = Fintype.card (Nat.Partition n)`), the coefficient of `X^n` in `partSeries^l`
  (this is by definition the number `p_{-l}(n)` of `l`-coloured partitions, `l` colours each
  carrying an independent partition) satisfies, in `ZMod l`: `= p(n/l)` if `l ∣ n`, `= 0` otherwise.
* `coloured_partitions_dvd_of_not_dvd`, `coloured_partitions_mul_prime` [GENERAL]: the two
  halves as divisibility `l ∣ p_{-l}(n)` for `l ∤ n` and `p_{-l}(lk) ≡ p(k)`.
* `eta_tprod_pow_prime_coeff` [GENERAL]: coefficient statement for the literal `∏'` product.

## Not proved

* Nothing about the 12/12 perturbed controls of the Python run (`k = l+1`, `2l+1` have nonzero
  coefficients off multiples of `l`); those are finite experiments, not Lean statements.
-/

open PowerSeries
open scoped PowerSeries.WithPiTopology

namespace DualScale.Elenchus.Autoresearch.Known.H31

/-- [GENERAL] Finite-product Frobenius: `∏_{m<M} (1 - X^(m+1))^l = ∏_{m<M} (1 - X^(l (m+1)))`
in `(ZMod l)[X]`, for every prime `l` and every `M`. -/
theorem finite_product_frobenius (l : ℕ) [hl : Fact l.Prime] (M : ℕ) :
    (∏ m ∈ Finset.range M, (1 - (Polynomial.X : Polynomial (ZMod l)) ^ (m + 1)) ^ l)
      = ∏ m ∈ Finset.range M, (1 - (Polynomial.X : Polynomial (ZMod l)) ^ (l * (m + 1))) := by
  refine Finset.prod_congr rfl fun m _ => ?_
  rw [← ZMod.expand_card, map_sub, map_one, map_pow, Polynomial.expand_X, ← pow_mul, mul_comm]

/-- [GENERAL] Coefficients of an `l`-th power over `ZMod l`. -/
theorem coeff_pow_prime (l : ℕ) [hl : Fact l.Prime] (E : PowerSeries (ZMod l)) (n : ℕ) :
    coeff n (E ^ l) = if l ∣ n then coeff (n / l) E else 0 := by
  rw [DualScale.Elenchus.Autoresearch.H06.frobenius_powerSeries, coeff_expand]

/-- [GENERAL] Euler's product `∏_{m≥1}(1 - X^m)` (Mathlib's `pentagonalSeries`) raised to the
prime power `l`, over `ZMod l`: coefficients supported on multiples of `l`. -/
theorem euler_pow_prime_coeff (l : ℕ) [hl : Fact l.Prime] (n : ℕ) :
    coeff n (PowerSeries.pentagonalSeries (ZMod l) ^ l)
      = if l ∣ n then coeff (n / l) (PowerSeries.pentagonalSeries (ZMod l)) else 0 :=
  coeff_pow_prime l _ n

/-- [GENERAL] The same statement written with the infinite product `∏_{m≥1}(1 - X^m)`
(`PowerSeries.WithPiTopology.tprod_one_sub_X_pow` identifies it with `pentagonalSeries`).
The topology on `ZMod l` only serves to give meaning to `∏'`; any separated one works. -/
theorem eta_tprod_pow_prime_coeff (l : ℕ) [hl : Fact l.Prime] [TopologicalSpace (ZMod l)]
    [T2Space (ZMod l)] (n : ℕ) :
    coeff n ((∏' m : ℕ, (1 - X ^ (m + 1) : (ZMod l)⟦X⟧)) ^ l)
      = if l ∣ n then coeff (n / l) (∏' m : ℕ, (1 - X ^ (m + 1) : (ZMod l)⟦X⟧)) else 0 := by
  rw [PowerSeries.WithPiTopology.tprod_one_sub_X_pow]
  exact coeff_pow_prime l _ n

/-- [GENERAL] `l`-coloured partitions modulo `l`. `partSeries = ∑ p(n) X^n` with
`p(n) = Fintype.card (Nat.Partition n)`; the coefficient of `X^n` in `partSeries ^ l` is the
number `p_{-l}(n)` of `l`-coloured partitions of `n`. In `ZMod l` it equals `p(n/l)` when
`l ∣ n` and `0` otherwise. -/
theorem coloured_partitions_mod_prime (l : ℕ) [hl : Fact l.Prime] (n : ℕ) :
    ((coeff n (DualScale.Elenchus.LostNotebook.Mod5.partSeries ^ l) : ℤ) : ZMod l)
      = if l ∣ n then ((Fintype.card (Nat.Partition (n / l)) : ℕ) : ZMod l) else 0 := by
  have h : ((coeff n (DualScale.Elenchus.LostNotebook.Mod5.partSeries ^ l) : ℤ) : ZMod l)
      = coeff n (PowerSeries.map (Int.castRingHom (ZMod l))
          (DualScale.Elenchus.LostNotebook.Mod5.partSeries ^ l)) := by
    rw [coeff_map]; rfl
  rw [h, map_pow, coeff_pow_prime, coeff_map]
  split_ifs
  · simp [DualScale.Elenchus.LostNotebook.Mod5.partSeries]
  · rfl

/-- [GENERAL] Natural-number form: `l ∤ n` implies `l ∣ p_{-l}(n)`; and for `n = l k`,
`p_{-l}(l k) ≡ p(k) (mod l)`. -/
theorem coloured_partitions_dvd_of_not_dvd (l : ℕ) [hl : Fact l.Prime] (n : ℕ) (hn : ¬ l ∣ n) :
    (l : ℤ) ∣ coeff n (DualScale.Elenchus.LostNotebook.Mod5.partSeries ^ l) := by
  have := coloured_partitions_mod_prime l n
  rw [if_neg hn] at this
  exact (ZMod.intCast_zmod_eq_zero_iff_dvd _ l).mp this

theorem coloured_partitions_mul_prime (l : ℕ) [hl : Fact l.Prime] (k : ℕ) :
    ((coeff (l * k) (DualScale.Elenchus.LostNotebook.Mod5.partSeries ^ l) : ℤ) : ZMod l)
      = ((Fintype.card (Nat.Partition k) : ℕ) : ZMod l) := by
  have := coloured_partitions_mod_prime l (l * k)
  rwa [if_pos (dvd_mul_right l k), Nat.mul_div_cancel_left _ hl.out.pos] at this

end DualScale.Elenchus.Autoresearch.Known.H31
