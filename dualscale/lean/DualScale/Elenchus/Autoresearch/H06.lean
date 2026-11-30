import Mathlib.Tactic
import Mathlib.RingTheory.PowerSeries.Expand
import Mathlib.RingTheory.PowerSeries.Inverse
import Mathlib.RingTheory.PowerSeries.Trunc
import Mathlib.Combinatorics.Enumerative.Pentagonal.PowerSeries
import Mathlib.FieldTheory.Finite.Basic

/-!
# H06: congruences for `∏ (1 - q^m)^{-k}` at `k ≡ -3 (mod ℓ)`

Source: `docs/elenchus/autoresearch/hypotheses/H06.md`, `deep/H06.md`, `SELECTION_FINAL.md` §3.1.
Known result (Kiming–Olsson 1992 for `k = ℓ - 3`; the general `k = jℓ - 3` is a corollary of the same
argument). This file is a formalisation exercise, not a discovery.

## What is proved (no `sorry`, no axiom beyond propext, Classical.choice, Quot.sound)

Notation: `ℓ` is a prime, `𝔽 = ZMod ℓ`, `E ∈ 𝔽⟦q⟧` is a power series with constant coefficient 1,
`jacobiCube 𝔽 = ∑_{m ≥ 0} (-1)^m (2m+1) q^{m(m+1)/2}` (Jacobi's series for `η³`, written with
`2m+1` cast into `𝔽`), and `⁻¹` is the inverse of a power series over a field.

* `frobenius_powerSeries`: for EVERY `E : (ZMod ℓ)⟦X⟧`, `E ^ ℓ = expand ℓ E` (the Frobenius identity
  `E(q)^ℓ = E(q^ℓ)` in characteristic ℓ). Unconditional; it is proved here, not assumed.
* `inv_pow_eq_jacobiCube_mul_expand`: if `E^3 = jacobiCube`, `constantCoeff E = 1` and `3 ≤ j * ℓ`
  then `(E^(j*ℓ-3))⁻¹ = jacobiCube * expand ℓ ((E^j)⁻¹)`.
* `coeff_jacobiCube_eq_zero_of_dvd`: the coefficient of `q^a` in `jacobiCube` is `0` in `ZMod ℓ`
  whenever `ℓ ∣ 8a+1`.
* `H06_conditional` (the main theorem). Let ℓ be prime, `3 ≤ j*ℓ`, `E : (ZMod ℓ)⟦X⟧` with
  `constantCoeff E = 1` and `E^3 = jacobiCube (ZMod ℓ)`; let `8b+1 ≡ 0 (mod ℓ)`. Then for all n,
  `coeff (ℓ*n+b) ((E^(j*ℓ-3))⁻¹) = 0` in `ZMod ℓ`.
  Compared with the plan in `SELECTION_FINAL.md`: the hypotheses `ℓ ≠ 2` and `0 < j` are dropped
  (they are not used: `0 < j` follows from `3 ≤ jℓ`; for `ℓ = 2` no `b` exists since `8b+1` is
  odd, so the statement is vacuous there but not false), and the Frobenius hypothesis `hFrob` is
  PROVED (`frobenius_powerSeries`) instead of assumed. Every remaining hypothesis is used.
* `H06_euler`: the same statement for the genuine Euler series `E = pentagonalSeries (ZMod ℓ)`
  of Mathlib (`∏_{m≥1}(1 - q^m)` by `PowerSeries.WithPiTopology.tprod_one_sub_X_pow`; the constant coefficient
  and Frobenius hypotheses are discharged), with `E⁻¹`-power `(∏ (1-q^m))^{-(jℓ-3)}`, i.e. the
  coefficients of the `(jℓ-3)`-coloured partition function. Its only hypothesis is
  `hJac : pentagonalSeries (ZMod ℓ) ^ 3 = jacobiCube (ZMod ℓ)`, Jacobi's `η³` identity reduced mod ℓ.
* `jacobiCube_int_coeff_*`: sanity checks of the definition on coefficients 0..3 over ℤ.

## What is NOT proved

* Jacobi's identity `∏(1-q^m)^3 = ∑ (-1)^m (2m+1) q^{m(m+1)/2}` is not in Mathlib and is NOT proved
  here; it is the hypothesis `hJac` / `hE3` (explicit parameter, R1). Hence `H06_euler` is
  conditional on a classical, true identity; this file does not establish it. Unconditional
  version: open (needs the Jacobi triple product).
* Nothing about moduli ℓ², other classes mod ℓ, or negative `k` (the plan's side remarks).
* A finite agreement (48142 cases, Python) is evidence only; the theorems here are for all ℓ, j, n.
-/

open PowerSeries

namespace DualScale.Elenchus.Autoresearch.H06

/-- Jacobi's series `∑_{m ≥ 0} (-1)^m (2m+1) q^{m(m+1)/2}` (`= η³` up to the factor `q^{1/8}`),
coefficient of `q^n` written as a sum over the unique `m` with `m(m+1)/2 = n`. -/
def jacobiCube (R : Type*) [CommRing R] : PowerSeries R :=
  PowerSeries.mk fun n => ∑ m ∈ Finset.range (n + 1),
    if m * (m + 1) / 2 = n then ((-1 : R) ^ m * (2 * (m : R) + 1)) else 0

theorem jacobiCube_int_coeff_0 : coeff 0 (jacobiCube ℤ) = 1 := by
  simp [jacobiCube]
theorem jacobiCube_int_coeff_1 : coeff 1 (jacobiCube ℤ) = -3 := by
  simp [jacobiCube, Finset.sum_range_succ]
theorem jacobiCube_int_coeff_2 : coeff 2 (jacobiCube ℤ) = 0 := by
  simp [jacobiCube, Finset.sum_range_succ]
theorem jacobiCube_int_coeff_3 : coeff 3 (jacobiCube ℤ) = 5 := by
  simp [jacobiCube, Finset.sum_range_succ]

/-- Frobenius in characteristic ℓ: `E(q)^ℓ = E(q^ℓ)` for every power series over `ZMod ℓ`. -/
theorem frobenius_powerSeries (l : ℕ) [hl : Fact l.Prime] (E : PowerSeries (ZMod l)) :
    E ^ l = expand l hl.out.ne_zero E := by
  ext m
  have hlt : m < m + 1 := Nat.lt_succ_self m
  have h1 : coeff m (E ^ l) = coeff m (((trunc (m + 1) E : Polynomial (ZMod l)) : PowerSeries (ZMod l)) ^ l) := by
    rw [← coeff_coe_trunc_of_lt hlt (f := E ^ l), ← coeff_coe_trunc_of_lt hlt
      (f := ((trunc (m + 1) E : Polynomial (ZMod l)) : PowerSeries (ZMod l)) ^ l),
      trunc_trunc_pow]
  rw [h1, ← Polynomial.coe_pow, ← ZMod.expand_card, Polynomial.coeff_coe, Polynomial.coeff_expand hl.out.pos,
    coeff_expand]
  split_ifs with h
  · rw [coeff_trunc]; simp [lt_of_le_of_lt (Nat.div_le_self _ _) hlt]
  · rfl

/-- `(2m+1)^2 = 8 (m(m+1)/2) + 1` in `ℕ`. -/
theorem sq_two_mul_add_one (m : ℕ) : (2 * m + 1) ^ 2 = 8 * (m * (m + 1) / 2) + 1 := by
  obtain ⟨k, hk⟩ := Nat.even_mul_succ_self m
  rw [hk]
  have : (k + k) / 2 = k := by omega
  rw [this]
  nlinarith [hk]

theorem coeff_jacobiCube_eq_zero_of_dvd (l : ℕ) [hl : Fact l.Prime] (a : ℕ) (ha : l ∣ 8 * a + 1) :
    coeff a (jacobiCube (ZMod l)) = 0 := by
  rw [jacobiCube, coeff_mk]
  refine Finset.sum_eq_zero fun m _ => ?_
  split_ifs with h
  · have h8 : l ∣ (2 * m + 1) ^ 2 := by rw [sq_two_mul_add_one, h]; exact ha
    have h0 : (((2 * m + 1) ^ 2 : ℕ) : ZMod l) = 0 := (ZMod.natCast_eq_zero_iff _ _).mpr h8
    have h1 : (2 * (m : ZMod l) + 1) = 0 := by
      have : (2 * (m : ZMod l) + 1) ^ 2 = 0 := by exact_mod_cast h0
      exact pow_eq_zero_iff (two_ne_zero) |>.mp this
    rw [h1, mul_zero]
  · rfl

theorem inv_pow_eq_jacobiCube_mul_expand (l : ℕ) [hl : Fact l.Prime] (j : ℕ) (hjl : 3 ≤ j * l)
    (E : PowerSeries (ZMod l)) (hE0 : constantCoeff E = 1)
    (hE3 : E ^ 3 = jacobiCube (ZMod l)) :
    (E ^ (j * l - 3))⁻¹ = jacobiCube (ZMod l) * expand l hl.out.ne_zero ((E ^ j)⁻¹) := by
  have hc : ∀ k : ℕ, constantCoeff (E ^ k) ≠ 0 := fun k => by simp [hE0]
  rw [PowerSeries.inv_eq_iff_mul_eq_one (hc _), ← hE3]
  have hpow : E ^ (j * l - 3) * E ^ 3 = expand l hl.out.ne_zero (E ^ j) := by
    rw [← pow_add, Nat.sub_add_cancel hjl, mul_comm, pow_mul, frobenius_powerSeries, map_pow]
  calc E ^ 3 * expand l hl.out.ne_zero ((E ^ j)⁻¹) * E ^ (j * l - 3)
      = expand l hl.out.ne_zero ((E ^ j)⁻¹) * (E ^ (j * l - 3) * E ^ 3) := by ring
    _ = 1 := by
      rw [hpow, ← map_mul, PowerSeries.inv_mul_cancel _ (hc j), map_one]

/-- **H06, conditional on Jacobi's `η³` identity** (hypothesis `hE3`, explicit; R1). For a prime ℓ,
`3 ≤ jℓ`, a power series `E` over `ZMod ℓ` with constant term 1 and `E³ = ∑ (-1)^m (2m+1) q^{m(m+1)/2}`
and `8b+1 ≡ 0 (mod ℓ)`: the coefficient of `q^{ℓn+b}` in `1/E^{jℓ-3}` vanishes in `ZMod ℓ`. -/
theorem H06_conditional (l : ℕ) [hl : Fact l.Prime] (j : ℕ) (hjl : 3 ≤ j * l)
    (E : PowerSeries (ZMod l)) (hE0 : constantCoeff E = 1)
    (hE3 : E ^ 3 = jacobiCube (ZMod l))
    (b : ℕ) (hb : 8 * b + 1 ≡ 0 [MOD l]) (n : ℕ) :
    coeff (l * n + b) ((E ^ (j * l - 3))⁻¹) = 0 := by
  rw [inv_pow_eq_jacobiCube_mul_expand l j hjl E hE0 hE3, coeff_mul]
  refine Finset.sum_eq_zero fun p hp => ?_
  rw [Finset.mem_antidiagonal] at hp
  rw [coeff_expand]
  split_ifs with hd
  · have hb' : l ∣ 8 * b + 1 := (Nat.modEq_zero_iff_dvd).mp hb
    have hp1 : l ∣ 8 * p.1 + 1 := by
      have e : 8 * p.1 + 1 + 8 * p.2 = 8 * (l * n) + (8 * b + 1) := by omega
      have h2 : l ∣ 8 * p.1 + 1 + 8 * p.2 := by
        rw [e]; exact dvd_add (Dvd.dvd.mul_left (dvd_mul_right l n) 8) hb'
      exact (Nat.dvd_add_left (Dvd.dvd.mul_left hd 8)).mp h2
    rw [coeff_jacobiCube_eq_zero_of_dvd l p.1 hp1, zero_mul]
  · rw [mul_zero]

/-- **H06 for the genuine Euler series**: `E = pentagonalSeries (ZMod ℓ)` (Mathlib's `∏(1 - q^m)`),
conditional only on Jacobi's identity mod ℓ (`hJac`). -/
theorem H06_euler (l : ℕ) [hl : Fact l.Prime] (j : ℕ) (hjl : 3 ≤ j * l)
    (hJac : PowerSeries.pentagonalSeries (ZMod l) ^ 3 = jacobiCube (ZMod l))
    (b : ℕ) (hb : 8 * b + 1 ≡ 0 [MOD l]) (n : ℕ) :
    coeff (l * n + b) ((PowerSeries.pentagonalSeries (ZMod l) ^ (j * l - 3))⁻¹) = 0 := by
  refine H06_conditional l j hjl _ ?_ hJac b hb n
  have h := PowerSeries.coeff_pentagonalSeries_pentagonal (R := ZMod l) 0
  have h0 : pentagonal 0 = 0 := by simp [pentagonal]
  rw [h0] at h
  rw [← coeff_zero_eq_constantCoeff_apply, h]
  simp

end DualScale.Elenchus.Autoresearch.H06
