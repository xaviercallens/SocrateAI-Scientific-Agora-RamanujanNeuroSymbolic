import DualScale.Elenchus.Autoresearch.RamanujanCongruences

/-!
# Ramanujan's tau function: parity and vanishing modulo 3, 5, 7, 23

Formalisation of classical results (Ramanujan, "On certain arithmetical functions", 1916, and
later Wilton, Bambah, Lehmer for the same congruences). Nothing here is new mathematics. The proofs
use no modular-forms theory: only the pentagonal number theorem (Mathlib), Jacobi's cube identity
(`JacobiCube.jacobi_cube`, proved in this repository), and Frobenius `f^l = f(X^l)` over `ZMod l`
(`H06.frobenius_powerSeries`).

## Definition

`tauSeries = X * (pentagonalSeries ℤ)^24` and `tau n = coeff n tauSeries`. By Mathlib's pentagonal
number theorem `pentagonalSeries ℤ = ∏' n, (1 - X^(n+1))`, so `tauSeries` is
`Δ = q ∏_{m ≥ 1} (1 - q^m)^24` as a formal power series: `tauSeries_eq_tprod`. No truncation and no
stabilisation argument is involved (compare `H21.tau`, defined with `n` factors).

## What is proved (no unfinished proof, no axiom beyond propext, Classical.choice, Quot.sound)

* `tau_odd_iff`: `tau n` is odd iff `n` is an odd square.
  (`E^24 = (E^3)^8 = J^8 = J(X^8)` over `ZMod 2`, and `J = ∑ X^(m(m+1)/2)` there.)
* `tau_mod3`: `3 ∣ tau (3n)`. (`E^24 = J^2 * (J^2)(X^3)^3`-type splitting `24 = 6 + 3*6`; `-1` is
  not a square mod 3.)
* `tau_mod5`: `5 ∣ tau (5n)`. (`24 = 4 + 5*4` and `Mod5.five_dvd_coeff_euler_pow_four`.)
* `tau_mod7`: `7 ∣ tau n` when `n ≡ 0, 3, 5, 6 (mod 7)`. (`24 = 3 + 7*3`; `8a+1` must be a square.)
* `tau_mod23`: `23 ∣ tau n` when `n` is not a square mod 23. (`24 = 1 + 23*1`; a pentagonal
  exponent `a` has `24a+1 = (6k-1)^2`.)
* Values `tau_one`, `tau_two` and negative controls `neg_ctrl_*`: `tau 2 = -24` is divisible by
  none of 5, 7, 23, so the residue conditions of `tau_mod5`, `tau_mod7`, `tau_mod23` cannot be
  dropped.

## What is NOT proved in this file

The full congruences `tau n ≡ n σ_1(n) (mod 5)`, `≡ n σ_3(n) (mod 7)`, `≡ n^2 σ_1(n) (mod 3)` and
`≡ σ_11(n) (mod 691)`; only their vanishing consequences on the stated residue classes. For
example `3 ∣ tau n` also holds for `n ≡ 2 (mod 3)`, which this method does not give.

Proved in later files: modulo 691 in `Tau691Unconditional.ramanujan_tau_691`; modulo 5 and 7 in
`TauDerivative.tau_mod5_full` and `tau_mod7_full`; `3 ∣ tau n` for `n ≡ 2 (mod 3)` in
`TauDerivative.tau_mod3_two`. The full congruence modulo 3, for every `n` (indeed modulo 36), is
`tau_mod36` in `dualscale/lean-niemeier/Niemeier/Ramanujan.lean`. That is a separate package: the
proof uses Ramanujan's differential equations, which only a newer Mathlib provides, so the
statement is not available under the toolchain of this package.
-/

open PowerSeries
open scoped PowerSeries.WithPiTopology

namespace DualScale.Elenchus.Autoresearch.TauCongruences

open DualScale.Elenchus.LostNotebook

/-! ## Definition and basic values -/

/-- `Δ = q ∏_{m≥1} (1 - q^m)^24` as a formal power series over `ℤ`. -/
noncomputable def tauSeries : ℤ⟦X⟧ := X * pentagonalSeries ℤ ^ 24

/-- Ramanujan's tau function: the coefficient of `q^n` in `Δ`. -/
noncomputable def tau (n : ℕ) : ℤ := coeff n tauSeries

/-- Faithfulness of the definition: `tauSeries` is `X * (∏_{n≥1} (1 - X^n))^24`. -/
theorem tauSeries_eq_tprod :
    tauSeries = X * (∏' n : ℕ, (1 - X ^ (n + 1) : ℤ⟦X⟧)) ^ 24 := by
  rw [PowerSeries.WithPiTopology.tprod_one_sub_X_pow]; rfl

theorem tau_zero : tau 0 = 0 := by simp [tau, tauSeries]

theorem tau_succ (N : ℕ) : tau (N + 1) = coeff N (pentagonalSeries ℤ ^ 24) := by
  simp [tau, tauSeries, coeff_succ_X_mul]

/-- Reduction mod `l` of `tau (N+1)` is a coefficient of `E^24` over `ZMod l`. -/
lemma tau_succ_cast (l N : ℕ) :
    ((tau (N + 1) : ℤ) : ZMod l) = coeff N (pentagonalSeries (ZMod l) ^ 24) := by
  rw [tau_succ, ← RamanujanCongruences.map_pentagonalSeries, ← map_pow, coeff_map]
  rfl

lemma coeff_zero_pentagonal : coeff 0 (pentagonalSeries ℤ) = 1 := Mod5.coeff_eulerSeries_zero

lemma coeff_one_pentagonal : coeff 1 (pentagonalSeries ℤ) = -1 := by
  have h := PowerSeries.coeff_pentagonalSeries_pentagonal ℤ 1
  have h1 : pentagonal 1 = 1 := by simp [pentagonal]
  rw [h1] at h
  simpa using h

lemma coeff_zero_pow (k : ℕ) : coeff 0 (pentagonalSeries ℤ ^ k) = 1 := by
  rw [coeff_zero_eq_constantCoeff, map_pow, ← coeff_zero_eq_constantCoeff, coeff_zero_pentagonal,
    one_pow]

lemma coeff_one_pow' (k : ℕ) : coeff 1 (pentagonalSeries ℤ ^ k) = -(k : ℤ) := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [pow_succ, coeff_mul, Finset.Nat.antidiagonal_succ, Finset.sum_cons]
    simp only [Finset.Nat.antidiagonal_zero, Finset.sum_map, Finset.sum_singleton,
      Function.Embedding.prodMap, Function.Embedding.coeFn_mk, Prod.map, Function.Embedding.refl_apply]
    simp only [Nat.succ_eq_add_one, zero_add, ih, coeff_zero_pow, coeff_zero_pentagonal,
      coeff_one_pentagonal]
    push_cast; ring

theorem tau_one : tau 1 = 1 := by rw [tau_succ, coeff_zero_pow]

theorem tau_two : tau 2 = -24 := by rw [tau_succ, coeff_one_pow']; rfl

/-! ## Generic tools -/

/-- `E^(r + l j) = E^r * (E^j)(X^l)` over `ZMod l` (Frobenius). -/
lemma pow_add_mul_expand (l : ℕ) [hl : Fact l.Prime] (E : (ZMod l)⟦X⟧) (r j : ℕ) :
    E ^ (r + l * j) = E ^ r * expand l hl.out.ne_zero (E ^ j) := by
  rw [map_pow, ← H06.frobenius_powerSeries, ← pow_mul, ← pow_add]

/-- If `A` has no coefficient in the residue class of `N` mod `l`, then `A * B(X^l)` has
coefficient `0` at `N`. -/
lemma coeff_mul_expand_eq_zero (l : ℕ) [hl : Fact l.Prime] (A B : (ZMod l)⟦X⟧) (N : ℕ)
    (h : ∀ a : ℕ, a % l = N % l → coeff a A = 0) :
    coeff N (A * expand l hl.out.ne_zero B) = 0 := by
  rw [coeff_mul]
  refine Finset.sum_eq_zero fun p hp => ?_
  rw [Finset.HasAntidiagonal.mem_antidiagonal] at hp
  rw [coeff_expand]
  split_ifs with hd
  · obtain ⟨t, ht⟩ := hd
    have hmod : p.1 % l = N % l := by rw [← hp, ht, Nat.add_mul_mod_self_left]
    rw [h _ hmod, zero_mul]
  · rw [mul_zero]

/-- The coefficient of `X^a` in Jacobi's series vanishes mod `l` when `8a+1` is not a square
mod `l` (there is no `m` with `m(m+1)/2 = a`, since then `8a+1 = (2m+1)^2`). -/
lemma coeff_jacobiCube_eq_zero_of_not_sq (l a : ℕ)
    (h : ∀ x : ZMod l, x * x ≠ ((8 * a + 1 : ℕ) : ZMod l)) :
    coeff a (H06.jacobiCube (ZMod l)) = 0 := by
  rw [H06.jacobiCube, coeff_mk]
  refine Finset.sum_eq_zero fun m _ => ?_
  split_ifs with hm
  · exfalso
    apply h ((2 * m + 1 : ℕ) : ZMod l)
    rw [← Nat.cast_mul, ← hm, ← H06.sq_two_mul_add_one, sq]
  · rfl

/-! ## Modulo 7 -/

lemma not_sq_seven_three : ∀ x : ZMod 7, x * x ≠ ((2 + 1 : ℕ) : ZMod 7) := by decide
lemma not_sq_seven_five : ∀ x : ZMod 7, x * x ≠ ((4 + 1 : ℕ) : ZMod 7) := by decide
lemma not_sq_seven_six : ∀ x : ZMod 7, x * x ≠ ((5 + 1 : ℕ) : ZMod 7) := by decide

/-- Ramanujan: `tau n ≡ 0 (mod 7)` for `n ≡ 0, 3, 5, 6 (mod 7)`. -/
theorem tau_mod7 (n : ℕ) (h : n % 7 = 0 ∨ n % 7 = 3 ∨ n % 7 = 5 ∨ n % 7 = 6) :
    (7 : ℤ) ∣ tau n := by
  have : Fact (Nat.Prime 7) := ⟨by norm_num⟩
  obtain _ | N := n
  · rw [tau_zero]; exact dvd_zero _
  refine (ZMod.intCast_zmod_eq_zero_iff_dvd _ 7).mp ?_
  rw [tau_succ_cast, show (24 : ℕ) = 3 + 7 * 3 from rfl,
    pow_add_mul_expand, RamanujanCongruences.jacobi_cube_zmod]
  apply coeff_mul_expand_eq_zero
  intro a ha
  by_cases h6 : a % 7 = 6
  · exact H06.coeff_jacobiCube_eq_zero_of_dvd 7 a (by omega)
  · apply coeff_jacobiCube_eq_zero_of_not_sq
    have h8 : ((8 * a + 1 : ℕ) : ZMod 7) = ((a % 7 + 1 : ℕ) : ZMod 7) := by
      rw [ZMod.natCast_eq_natCast_iff]
      show (8 * a + 1) % 7 = (a % 7 + 1) % 7
      omega
    rw [h8]
    have hr : a % 7 = 2 ∨ a % 7 = 4 ∨ a % 7 = 5 := by omega
    rcases hr with hr | hr | hr <;> rw [hr]
    · exact not_sq_seven_three
    · exact not_sq_seven_five
    · exact not_sq_seven_six

/-! ## Modulo 23 -/

lemma twentyFour_eq_one : (24 : ZMod 23) = 1 := by decide

/-- Ramanujan: `tau n ≡ 0 (mod 23)` when `n` is a quadratic non-residue mod 23. -/
theorem tau_mod23 (n : ℕ) (h : ∀ x : ZMod 23, x * x ≠ (n : ZMod 23)) : (23 : ℤ) ∣ tau n := by
  have : Fact (Nat.Prime 23) := ⟨by norm_num⟩
  obtain _ | N := n
  · rw [tau_zero]; exact dvd_zero _
  refine (ZMod.intCast_zmod_eq_zero_iff_dvd _ 23).mp ?_
  rw [tau_succ_cast, show (24 : ℕ) = 1 + 23 * 1 from rfl,
    pow_add_mul_expand, pow_one]
  apply coeff_mul_expand_eq_zero
  intro a ha
  refine coeff_pentagonalSeries_eq_zero (ZMod 23) ?_
  rintro ⟨k, hk⟩
  apply h ((6 * k - 1 : ℤ) : ZMod 23)
  have h2 := two_mul_natCast_pentagonal k
  rw [hk] at h2
  have hsq : (6 * k - 1) * (6 * k - 1) = 24 * (a : ℤ) + 1 := by
    linear_combination (-12) * h2
  have hz := congrArg (Int.cast : ℤ → ZMod 23) hsq
  have h24 := twentyFour_eq_one
  have haN : ((a : ℕ) : ZMod 23) = ((N : ℕ) : ZMod 23) := by
    rw [ZMod.natCast_eq_natCast_iff]; exact ha
  push_cast at hz ⊢
  rw [hz, h24, one_mul, haN]

/-! ## Modulo 5 -/

/-- Ramanujan: `tau (5n) ≡ 0 (mod 5)`. -/
theorem tau_mod5 (n : ℕ) : (5 : ℤ) ∣ tau (5 * n) := by
  have : Fact (Nat.Prime 5) := ⟨by norm_num⟩
  obtain _ | m := n
  · rw [Nat.mul_zero, tau_zero]; exact dvd_zero _
  have e : 5 * (m + 1) = (5 * m + 4) + 1 := by ring
  rw [e]
  refine (ZMod.intCast_zmod_eq_zero_iff_dvd _ 5).mp ?_
  rw [tau_succ_cast, show (24 : ℕ) = 4 + 5 * 4 from rfl,
    pow_add_mul_expand]
  apply coeff_mul_expand_eq_zero
  intro a ha
  obtain ⟨c, hc⟩ : ∃ c, a = 5 * c + 4 := ⟨a / 5, by omega⟩
  subst hc
  rw [← RamanujanCongruences.map_pentagonalSeries, ← map_pow, coeff_map]
  exact (ZMod.intCast_zmod_eq_zero_iff_dvd _ 5).mpr
    (Mod5.five_dvd_coeff_euler_pow_four RamanujanCongruences.jacobi_cube_mod5form c)

/-! ## Modulo 3 -/

/-- Over `ZMod 3`: a product of two Jacobi coefficients at exponents `a + b ≡ 2 (mod 3)` vanishes
(`(2m+1)^2 + (2m'+1)^2 = 8(a+b)+2 ≡ 0` and `-1` is not a square mod 3). -/
lemma coeff_jacobi_mul_three (a b : ℕ) (hab : (a + b) % 3 = 2) :
    coeff a (H06.jacobiCube (ZMod 3)) * coeff b (H06.jacobiCube (ZMod 3)) = 0 := by
  by_cases hb0 : coeff b (H06.jacobiCube (ZMod 3)) = 0
  · rw [hb0, mul_zero]
  · have hb' := hb0
    rw [H06.jacobiCube, coeff_mk] at hb'
    obtain ⟨m', _, hm'⟩ := Finset.exists_ne_zero_of_sum_ne_zero hb'
    have hm'2 : m' * (m' + 1) / 2 = b := by
      by_contra hne; exact hm' (by simp [hne])
    have ha0 : coeff a (H06.jacobiCube (ZMod 3)) = 0 := by
      rw [H06.jacobiCube, coeff_mk]
      refine Finset.sum_eq_zero fun m _ => ?_
      split_ifs with hm
      · have e := H06.sq_two_mul_add_one m
        have e' := H06.sq_two_mul_add_one m'
        rw [hm] at e; rw [hm'2] at e'
        have hsum : ((2 * m + 1) ^ 2 + (2 * m' + 1) ^ 2 : ℕ) = 3 * ((8 * (a + b) + 2) / 3) := by
          rw [e, e']; omega
        have hz := congrArg (Nat.cast : ℕ → ZMod 3) hsum
        have h3 : (3 : ZMod 3) = 0 := by decide
        push_cast at hz
        rw [h3, zero_mul] at hz
        have key : ∀ x y : ZMod 3, x ^ 2 + y ^ 2 = 0 → x = 0 := by decide
        rw [key _ _ hz, mul_zero]
      · rfl
    rw [ha0, zero_mul]

/-- `tau (3n) ≡ 0 (mod 3)`. -/
theorem tau_mod3 (n : ℕ) : (3 : ℤ) ∣ tau (3 * n) := by
  have : Fact (Nat.Prime 3) := ⟨by norm_num⟩
  obtain _ | m := n
  · rw [Nat.mul_zero, tau_zero]; exact dvd_zero _
  have e : 3 * (m + 1) = (3 * m + 2) + 1 := by ring
  rw [e]
  refine (ZMod.intCast_zmod_eq_zero_iff_dvd _ 3).mp ?_
  rw [tau_succ_cast, show (24 : ℕ) = 6 + 3 * 6 from rfl,
    pow_add_mul_expand]
  apply coeff_mul_expand_eq_zero
  intro a ha
  have hJ : pentagonalSeries (ZMod 3) ^ 6
      = H06.jacobiCube (ZMod 3) * H06.jacobiCube (ZMod 3) := by
    rw [← RamanujanCongruences.jacobi_cube_zmod]; ring
  rw [hJ, coeff_mul]
  refine Finset.sum_eq_zero fun p hp => ?_
  rw [Finset.HasAntidiagonal.mem_antidiagonal] at hp
  exact coeff_jacobi_mul_three p.1 p.2 (by omega)

/-! ## Parity -/

lemma tri_inj {m m' a : ℕ} (h : m * (m + 1) / 2 = a) (h' : m' * (m' + 1) / 2 = a) : m = m' := by
  have e := H06.sq_two_mul_add_one m
  have e' := H06.sq_two_mul_add_one m'
  rw [h] at e; rw [h'] at e'
  have hsq : (2 * m + 1) ^ 2 = (2 * m' + 1) ^ 2 := by rw [e, e']
  have := Nat.pow_left_injective (two_ne_zero) hsq
  omega

lemma le_tri (m : ℕ) : m ≤ m * (m + 1) / 2 := by
  rcases Nat.eq_zero_or_pos m with h0 | h0
  · simp [h0]
  · rw [Nat.le_div_iff_mul_le (by norm_num)]; nlinarith

open Classical in
/-- Over `ZMod 2`, Jacobi's series is the indicator of the triangular numbers. -/
lemma coeff_jacobiCube_two (a : ℕ) :
    coeff a (H06.jacobiCube (ZMod 2)) = if ∃ m : ℕ, m * (m + 1) / 2 = a then 1 else 0 := by
  have hterm : ∀ m : ℕ, ((-1 : ZMod 2) ^ m * (2 * (m : ZMod 2) + 1)) = 1 := by
    intro m
    have h2 : (2 : ZMod 2) = 0 := by decide
    have h1 : (-1 : ZMod 2) = 1 := by decide
    rw [h2, h1, zero_mul, zero_add, one_pow, one_mul]
  rw [H06.jacobiCube, coeff_mk]
  split_ifs with h
  · obtain ⟨m, hm⟩ := h
    rw [Finset.sum_eq_single m]
    · rw [hterm]; simp [hm]
    · intro m' _ hne
      simp only [ite_eq_right_iff]
      intro h'; exact absurd (tri_inj h' hm) hne
    · intro hmem
      exfalso; apply hmem; rw [Finset.mem_range]
      have := le_tri m
      omega
  · refine Finset.sum_eq_zero fun m _ => ?_
    simp only [ite_eq_right_iff]
    intro hm; exact absurd ⟨m, hm⟩ h

/-- Ramanujan: `tau n` is odd exactly when `n` is an odd square. -/
theorem tau_odd_iff (n : ℕ) : Odd (tau n) ↔ ∃ m : ℕ, n = (2 * m + 1) ^ 2 := by
  have : Fact (Nat.Prime 2) := ⟨Nat.prime_two⟩
  obtain _ | N := n
  · rw [tau_zero]
    constructor
    · intro h; exact absurd h (by decide)
    · rintro ⟨m, hm⟩
      have : 0 < (2 * m + 1) ^ 2 := by positivity
      omega
  rw [← ZMod.intCast_eq_one_iff_odd, tau_succ_cast]
  have hE : pentagonalSeries (ZMod 2) ^ 24
      = expand 2 (Fact.out : Nat.Prime 2).ne_zero (expand 2 (Fact.out : Nat.Prime 2).ne_zero
          (expand 2 (Fact.out : Nat.Prime 2).ne_zero (H06.jacobiCube (ZMod 2)))) := by
    rw [← RamanujanCongruences.jacobi_cube_zmod, ← H06.frobenius_powerSeries,
      ← H06.frobenius_powerSeries, ← H06.frobenius_powerSeries]
    ring
  rw [hE, coeff_expand, coeff_expand, coeff_expand, coeff_jacobiCube_two]
  constructor
  · intro h
    split_ifs at h with h1 h2 h3 h4
    · obtain ⟨m, hm⟩ := h4
      refine ⟨m, ?_⟩
      rw [H06.sq_two_mul_add_one, hm]
      omega
    all_goals exact absurd h (by decide)
  · rintro ⟨m, hm⟩
    have e := H06.sq_two_mul_add_one m
    obtain ⟨t, ht⟩ : ∃ t, m * (m + 1) / 2 = t := ⟨_, rfl⟩
    rw [ht] at e
    have hN : N = 8 * t := by omega
    subst hN
    have h1 : 2 ∣ 8 * t := by omega
    have h2 : 2 ∣ 8 * t / 2 := by omega
    have h3 : 2 ∣ 8 * t / 2 / 2 := by omega
    have h4 : ∃ m : ℕ, m * (m + 1) / 2 = 8 * t / 2 / 2 / 2 := ⟨m, by rw [ht]; omega⟩
    simp [h1, h2, h3, h4]

/-! ## Negative controls -/

/-- `2` is a square mod 7 and `tau 2` is not divisible by 7: the residue condition of
`tau_mod7` cannot be dropped. -/
theorem neg_ctrl_tau_two_mod7 : ¬ (7 : ℤ) ∣ tau 2 := by rw [tau_two]; decide

/-- `2 = 5^2` mod 23 and `tau 2` is not divisible by 23. -/
theorem neg_ctrl_tau_two_mod23 : ¬ (23 : ℤ) ∣ tau 2 := by rw [tau_two]; decide

/-- `tau 2` is not divisible by 5: `tau_mod5` needs `5 ∣ n`. -/
theorem neg_ctrl_tau_two_mod5 : ¬ (5 : ℤ) ∣ tau 2 := by rw [tau_two]; decide

/-- `tau 2` is even (2 is not an odd square) and `tau 1` is odd, as `tau_odd_iff` says. -/
theorem tau_two_even : ¬ Odd (tau 2) := by rw [tau_two]; decide

end DualScale.Elenchus.Autoresearch.TauCongruences
