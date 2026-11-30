import Mathlib

/-!
# Ramanujan's congruence p(5n+4) = 0 mod 5: the formal deduction, conditional on two identities

Companion of PartitionResidues.lean (finite checks, unconditional). Here: a Lean proof of
`p(5n+4) = 0 (mod 5)` for ALL n, from two classical identities taken as explicit hypotheses.

## Statement

`ramanujan_mod5_of_euler_jacobi`: for `P = sum p(n) X^n` (`partSeries`, with
`p(n) = Fintype.card (Nat.Partition n)`), `E = sum_(k in Z) (-1)^k X^(k(3k-1)/2)`
(`eulerSeries`, Mathlib's `PowerSeries.pentagonalSeries`) and
`J = sum_(m>=0) (-1)^m (2m+1) X^(m(m+1)/2)` (`jacobiSeries`):

    (hEuler : P * E = 1)  (hJacobi : E^3 = J)  ->  5 divides p(5n+4)  for every n.

## What is proved (no sorry, no axiom beyond propext, Classical.choice, Quot.sound)

* `frob5`: over `ZMod 5`, `f^5 = f(X^5)` for every power series `f` (truncation argument and
  Mathlib's `ZMod.expand_card`).
* `five_dvd_of_pent_tri`: the arithmetic heart. If `a = k(3k-1)/2` and `b = m(m+1)/2` satisfy
  `a + b = 5n+4` then `5 | 2m+1` (because `(6k-1)^2 + 3(2m+1)^2 = 24(a+b)+4` and 2 is not a
  square mod 5).
* `five_dvd_coeff_euler_pow_four`: under `hJacobi`, the coefficient of `X^(5n+4)` in `E^4 = E * J`
  is divisible by 5.
* `ramanujan_mod5_of_euler_jacobi`: the deduction. In `ZMod 5`, `P * E(X^5) = P * E^5 = E^4`
  (using `P * E = 1` and `frob5`); the coefficient of `X^(5n+4)` gives
  `p(5n+4) + sum_(t>=1) e_t p(5(n-t)+4) = 0`, and strong induction on n finishes.

## What is NOT proved (the two hypotheses)

* `hEuler` is the product of two facts: `P = 1 / prod (1 - X^n)` (Euler, partition generating
  function) and `prod (1 - X^n) = E` (Euler's pentagonal number theorem). Mathlib has the
  second (`PowerSeries.WithPiTopology.tprod_one_sub_X_pow`, `hasProd_one_sub_X_pow`) and the
  product form of `P` (`Nat.Partition.hasProd_genFun`), but the two are not assembled here:
  it remains a hypothesis of this file. It is classical and true; checked here only on the
  first 80 coefficients in Python (evidence, not a proof).
* `hJacobi` is Jacobi's identity `prod (1 - X^n)^3 = sum (-1)^m (2m+1) X^(m(m+1)/2)`. It is
  not in Mathlib (no Jacobi triple product) and is not proved here. Classical and true;
  checked on the first 80 coefficients in Python only.
* Hence the congruence for all n is NOT an unconditional theorem of this repository. The
  unconditional content is the finite verification of PartitionResidues.lean
  (`ramanujan_mod5_upto250`, n up to 49) and the deduction proved here.
-/

open PowerSeries

namespace DualScale.Elenchus.LostNotebook.Mod5

instance charP5 : CharP (ZMod 5)⟦X⟧ 5 :=
  charP_of_injective_ringHom (f := PowerSeries.C) (PowerSeries.C_injective) 5

/-- Frobenius for power series over `ZMod 5`: `f^5 = f(X^5)`. -/
theorem frob5 (f : (ZMod 5)⟦X⟧) : f ^ 5 = PowerSeries.expand 5 (by norm_num) f := by
  have : Fact (Nat.Prime 5) := ⟨by norm_num⟩
  have hX : ∀ N : ℕ, f = (↑(PowerSeries.trunc N f) : (ZMod 5)⟦X⟧)
      + X ^ N * PowerSeries.mk (fun i => PowerSeries.coeff (i + N) f) := by
    intro N
    ext n
    simp only [map_add, PowerSeries.coeff_X_pow_mul', PowerSeries.coeff_mk, Polynomial.coeff_coe,
      PowerSeries.coeff_trunc]
    by_cases h : n < N
    · have h' : ¬ N ≤ n := by omega
      simp [h, h']
    · have h' : N ≤ n := by omega
      simp only [h, h', ite_false, ite_true, zero_add]
      rw [Nat.sub_add_cancel h']
  have h5 : ∀ p : Polynomial (ZMod 5),
      ((p : (ZMod 5)⟦X⟧)) ^ 5 = PowerSeries.expand 5 (by norm_num) (p : (ZMod 5)⟦X⟧) := by
    intro p
    ext n
    rw [← Polynomial.coe_pow, ← ZMod.expand_card p]
    rw [Polynomial.coeff_coe, PowerSeries.coeff_expand, Polynomial.coeff_expand (by norm_num)]
    by_cases h : 5 ∣ n
    · simp [h, Polynomial.coeff_coe]
    · simp [h]
  ext m
  obtain hf := hX (m + 1)
  set g : (ZMod 5)⟦X⟧ := PowerSeries.mk fun i => PowerSeries.coeff (i + (m + 1)) f with hg
  set q : (ZMod 5)⟦X⟧ := ↑(PowerSeries.trunc (m + 1) f) with hq
  have e1 : f ^ 5 = q ^ 5 + (X ^ (m + 1) * g) ^ 5 := by
    conv_lhs => rw [hf]
    exact add_pow_char _ _ _
  have e2 : PowerSeries.expand 5 (by norm_num) f
      = PowerSeries.expand 5 (by norm_num) q
        + PowerSeries.expand 5 (by norm_num) (X ^ (m + 1) * g) := by
    conv_lhs => rw [hf]
    exact map_add _ _ _
  have h5q := h5 (PowerSeries.trunc (m + 1) f)
  rw [e1, e2, h5q, map_add, map_add]
  have t1 : PowerSeries.coeff m ((X ^ (m + 1) * g) ^ 5) = 0 := by
    rw [mul_pow, ← pow_mul, PowerSeries.coeff_X_pow_mul']
    simp
    omega
  have t2 : PowerSeries.coeff m (PowerSeries.expand 5 (by norm_num) (X ^ (m + 1) * g)) = 0 := by
    rw [map_mul, map_pow, PowerSeries.expand_X, ← pow_mul, PowerSeries.coeff_X_pow_mul']
    simp
    omega
  rw [t1, t2]

/-! ## The series -/

/-- The partition generating series `sum_n p(n) X^n`, with `p(n) = Fintype.card (Nat.Partition n)`. -/
noncomputable def partSeries : ℤ⟦X⟧ := PowerSeries.mk fun n => (Fintype.card (Nat.Partition n) : ℤ)

/-- Euler's series `sum_k (-1)^k X^(k(3k-1)/2)` (k in Z), Mathlib's `PowerSeries.pentagonalSeries`.
    Mathlib proves it equals `prod_(n>=1) (1 - X^n)` (`PowerSeries.WithPiTopology.tprod_one_sub_X_pow`). -/
noncomputable def eulerSeries : ℤ⟦X⟧ := PowerSeries.pentagonalSeries ℤ

/-- The series of Jacobi's identity: `sum_(m>=0) (-1)^m (2m+1) X^(m(m+1)/2)`, written coefficient
    by coefficient (the coefficient of `X^n` sums over the `m` with `m(m+1)/2 = n`). -/
noncomputable def jacobiSeries : ℤ⟦X⟧ := PowerSeries.mk fun n =>
  ∑ m ∈ Finset.range (n + 1), if m * (m + 1) / 2 = n then (-1 : ℤ) ^ m * (2 * m + 1) else 0

lemma coeff_eulerSeries_zero : PowerSeries.coeff 0 eulerSeries = 1 := by
  have h := PowerSeries.coeff_pentagonalSeries_pentagonal ℤ 0
  have h0 : pentagonal 0 = 0 := by simp [pentagonal]
  rw [h0] at h
  simpa [eulerSeries] using h

/-- Arithmetic heart: if `a = k(3k-1)/2` is pentagonal and `a + b = 5n+4`, then every `m` with
    `m(m+1)/2 = b` has `5 | 2m+1`. -/
lemma five_dvd_of_pent_tri (k : ℤ) (a b m n : ℕ) (ha : pentagonal k = a)
    (hb : m * (m + 1) / 2 = b) (hab : a + b = 5 * n + 4) : (5 : ℤ) ∣ 2 * (m : ℤ) + 1 := by
  have hA : 2 * (a : ℤ) = k * (3 * k - 1) := by
    rw [← ha]; exact two_mul_natCast_pentagonal k
  have hB : 2 * (b : ℤ) = (m : ℤ) * (m + 1) := by
    have : 2 * b = m * (m + 1) := by
      rw [← hb]; exact Nat.two_mul_div_two_of_even (Nat.even_mul_succ_self m)
    exact_mod_cast this
  have hs : (a : ℤ) + b = 5 * n + 4 := by exact_mod_cast hab
  have heq : (6 * k - 1) ^ 2 + 3 * (2 * (m : ℤ) + 1) ^ 2 = 5 * (24 * n + 20) := by
    linear_combination (-12) * hA + (-12) * hB + 24 * hs
  have key : ∀ x y : ZMod 5, x ^ 2 + 3 * y ^ 2 = 0 → y = 0 := by decide
  have hz := congrArg (Int.cast : ℤ → ZMod 5) heq
  push_cast at hz
  have h5 : (5 : ZMod 5) = 0 := by decide
  rw [h5, zero_mul] at hz
  have := key _ _ hz
  have := (ZMod.intCast_zmod_eq_zero_iff_dvd (2 * (m : ℤ) + 1) 5).mp (by push_cast; exact this)
  exact_mod_cast this

lemma five_dvd_coeff_jacobi (k : ℤ) (a b n : ℕ) (ha : pentagonal k = a) (hab : a + b = 5 * n + 4) :
    (5 : ℤ) ∣ PowerSeries.coeff b jacobiSeries := by
  rw [jacobiSeries, PowerSeries.coeff_mk]
  refine Finset.dvd_sum fun m _ => ?_
  split_ifs with hm
  · exact Dvd.dvd.mul_left (five_dvd_of_pent_tri k a b m n ha hm hab) _
  · exact dvd_zero _

/-- Under Jacobi's identity `E^3 = J`, the coefficients of `E^4` at `5n+4` are divisible by 5. -/
theorem five_dvd_coeff_euler_pow_four (hJ : eulerSeries ^ 3 = jacobiSeries) (n : ℕ) :
    (5 : ℤ) ∣ PowerSeries.coeff (5 * n + 4) (eulerSeries ^ 4) := by
  have : eulerSeries ^ 4 = eulerSeries * jacobiSeries := by rw [← hJ]; ring
  rw [this, PowerSeries.coeff_mul]
  refine Finset.dvd_sum fun p hp => ?_
  rw [Finset.HasAntidiagonal.mem_antidiagonal] at hp
  by_cases h0 : PowerSeries.coeff p.1 eulerSeries = 0
  · rw [h0, zero_mul]; exact dvd_zero _
  · have hmem : p.1 ∈ Set.range pentagonal := by
      by_contra hn
      exact h0 (PowerSeries.coeff_pentagonalSeries_eq_zero ℤ hn)
    obtain ⟨k, hk⟩ := hmem
    exact Dvd.dvd.mul_left (five_dvd_coeff_jacobi k p.1 p.2 n hk hp) _

/-! ## The deduction mod 5 -/

/-- Ramanujan's congruence p(5n+4) = 0 mod 5, conditional on Euler's identity (`hEuler`:
    `(sum p(n) X^n) * (sum_k (-1)^k X^(k(3k-1)/2)) = 1`, the partition generating function times
    the pentagonal series) and on Jacobi's identity (`hJacobi`: `E^3 = sum (-1)^m (2m+1) X^(m(m+1)/2)`).
    Everything else is proved. -/
theorem ramanujan_mod5_of_euler_jacobi
    (hEuler : partSeries * eulerSeries = 1) (hJacobi : eulerSeries ^ 3 = jacobiSeries)
    (n : ℕ) : 5 ∣ Fintype.card (Nat.Partition (5 * n + 4)) := by
  have : Fact (Nat.Prime 5) := ⟨by norm_num⟩
  let π : ℤ⟦X⟧ →+* (ZMod 5)⟦X⟧ := PowerSeries.map (Int.castRingHom (ZMod 5))
  have hmul : π partSeries * π eulerSeries = 1 := by
    rw [← map_mul, hEuler, map_one]
  have h1 : π partSeries * PowerSeries.expand 5 (by norm_num) (π eulerSeries) = (π eulerSeries) ^ 4 := by
    rw [← frob5]
    calc π partSeries * π eulerSeries ^ 5 = (π partSeries * π eulerSeries) * π eulerSeries ^ 4 := by ring
      _ = _ := by rw [hmul, one_mul]
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    have hc : PowerSeries.coeff (5 * n + 4) ((π eulerSeries) ^ 4) = 0 := by
      rw [← map_pow, PowerSeries.coeff_map]
      have := (ZMod.intCast_zmod_eq_zero_iff_dvd _ 5).mpr (five_dvd_coeff_euler_pow_four hJacobi n)
      simpa using this
    rw [← h1, PowerSeries.coeff_mul, Finset.sum_eq_single (5 * n + 4, 0)] at hc
    · rw [PowerSeries.coeff_expand] at hc
      simp only [dvd_zero, ite_true, Nat.zero_div] at hc
      have h0 : PowerSeries.coeff 0 eulerSeries = 1 := coeff_eulerSeries_zero
      simp only [π, PowerSeries.coeff_map, h0, map_one, mul_one] at hc
      have hc' : ((Fintype.card (Nat.Partition (5 * n + 4)) : ℕ) : ZMod 5) = 0 := by
        simpa [partSeries, PowerSeries.coeff_map, PowerSeries.coeff_mk] using hc
      exact (ZMod.natCast_eq_zero_iff _ _).mp hc'
    · intro p hp hne
      rw [Finset.HasAntidiagonal.mem_antidiagonal] at hp
      rw [PowerSeries.coeff_expand]
      by_cases hd : 5 ∣ p.2
      · obtain ⟨t, ht⟩ := hd
        have ht1 : 1 ≤ t := by
          rcases Nat.eq_zero_or_pos t with h | h
          · exfalso; apply hne; ext <;> simp <;> omega
          · exact h
        have hi : p.1 = 5 * (n - t) + 4 := by omega
        have := ih (n - t) (by omega)
        have hz : PowerSeries.coeff p.1 (π partSeries) = 0 := by
          rw [hi]
          simpa [π, partSeries, PowerSeries.coeff_map, PowerSeries.coeff_mk] using
            ((ZMod.natCast_eq_zero_iff _ _).mpr this)
        rw [hz, zero_mul]
      · simp [hd]
    · intro hn
      exfalso; apply hn
      rw [Finset.HasAntidiagonal.mem_antidiagonal]; rfl

end DualScale.Elenchus.LostNotebook.Mod5
