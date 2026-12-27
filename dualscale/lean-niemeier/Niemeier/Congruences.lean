/-
Congruences for Ramanujan's tau function modulo 27, 25, 49 and 125: two exact identities
between `Δ` and derivatives of Eisenstein series, then a first-order analysis modulo 5 and 7.
-/
import Niemeier.Ramanujan

/-!
# `τ` modulo 27, 25, 49 and 125

Write `θ = X d/dX`, `P = 1 - 24 ∑ σ₁(n) Xⁿ`, `Q = 1 + 240 ∑ σ₃(n) Xⁿ`, `R = 1 - 504 ∑ σ₅(n) Xⁿ`
(the formal series `TauDerivative.E2`, `E4`, `E6` of `../lean`) and `Δ = ∑ τ(n) Xⁿ`.

## What is proved

* `e10Identity`: `Q R = 1 - 264 ∑ σ₉(n) Xⁿ` (`E₄ E₆ = E₁₀`). Proof: the difference is a level-one
  form of weight 10 with vanishing constant term, so it is zero by Mathlib's Sturm bound.
* `tauSeries_eq_sigma_seven`: `Δ = θ²(∑ σ₇(n) Xⁿ) - 540 (θ ∑ σ₃(n) Xⁿ)²` in `ℤ⟦X⟧`.
  Hence `tau_mod540`: `540 ∣ τ(n) - n² σ₇(n)` for every `n`, and `tau_mod27`.
  `neg_ctrl_1080`, `neg_ctrl_81`: the moduli `1080` and `81` fail at `n = 2`.
* `tauSeries_sub_theta_sigma_nine`: `132 (Δ - θ ∑ σ₉(n) Xⁿ) = 175 x` with
  `x = R θ(∑ σ₃(n) Xⁿ) - Q θ(∑ σ₅(n) Xⁿ)` (`xSeries`).
  Hence `tau_mod175`, `tau_mod25`, and with `tau_mod36` of `Ramanujan.lean`,
  `tau_mod1050`: `1050 ∣ τ(n) - n σ₉(n)` for every `n`. `neg_ctrl_2100`: `2100` fails at `n = 2`.
* `tau_mod49`: `49 ∣ τ(n) - n σ₉(n)` when `n` is a quadratic non-residue modulo 7
  (`n ≡ 3, 5, 6`). `neg_ctrl_49`: it fails at `n = 2`, a residue. `neg_ctrl_343`: on the
  non-residues the modulus `343` fails at `n = 3`.
* `tau_mod125`: `125 ∣ τ(n) - 5 n² σ₇(n) + 4 n σ₉(n)` when `5 ∤ n`.
  `neg_ctrl_625`: the modulus `625` fails at `n = 2`. `neg_ctrl_125_five`: the hypothesis
  `5 ∤ n` cannot be dropped, the congruence fails at `n = 5`.

## How the last two are proved

Both use the two identities above and one more power of the prime, obtained by reducing
modulo `p` a series that the identities divide by `p`.

Modulo 7 one has `R ≡ 1` and `P ≡ Q²`, so with `q = Q mod 7` Ramanujan's equation for `Q` reads
`θq = 5q³ + 2`: every series in play is a polynomial in `q`, and `θ` acts on such polynomials as
the derivation `(5q³ + 2) d/dq`. Modulo 5 one has `Q ≡ 1`, `R ≡ P`, and with `p = P mod 5`,
`θp = 3p² + 2`. The only arithmetic input is `n σ_{p-2}(n) ≡ n^{p-1} σ₁(n) (mod p)`
(`natCast_mul_sigma`, from `d ↦ n/d` and Fermat). The two polynomial identities

* modulo 7: `θ⁴ x̄ = θ x̄`, so `(n⁴ - n) xₙ ≡ 0`, so `7 ∣ xₙ` when `n³ ≡ -1`;
* modulo 5: `θ (x̄ + 2 (θ ∑ σ₃ Xⁿ)²) = 0`, so `5 ∣ xₙ + 2 bₙ` when `5 ∤ n`

are checked on coefficient lists (`ev`, `ladd`, `lmul`, `lder`) by `decide +kernel`.

## What is NOT proved

* Nothing modulo `2¹¹`. The classical congruence `τ(n) ≡ σ₁₁(n) (mod 2¹¹)` for `n ≡ 1 (mod 8)`
  is a statement of level 64; the method of this file (identities of level one, one extra power
  of the prime) does not reach it. Modulo powers of two the package only has
  `τ(n) ≡ n² σ₁(n) (mod 4)` and `8 ∣ τ(2n)`.
* Modulo `5³` only the form above, for `5 ∤ n`. The classical form
  `τ(n) ≡ n⁻³⁰ σ₇₁(n) (mod 5³)` is not derived from it.
* Modulo `7²` only on the non-residues. For `n ≡ 0, 1, 2, 4 (mod 7)` nothing is proved beyond the
  modulus 7, and the congruence `τ(n) ≡ n σ₉(n) (mod 49)` itself fails in each of these four
  classes (first at `n = 7, 8, 2, 4`; only `n = 2` is a Lean control, the three others are an
  exact computation outside Lean).
* Nothing modulo `3⁴` or higher.
* These are classical results (Ramanujan, Bambah, Lahiri, Kolberg, Swinnerton-Dyer, in other
  forms). No claim of novelty.

No custom axiom, no unfinished proof.
-/

open PowerSeries

namespace DualScale.Niemeier.Congruences

open DualScale.Elenchus.Autoresearch
open DualScale.Elenchus.Autoresearch.TauCongruences
open DualScale.Elenchus.Autoresearch.Tau691
open DualScale.Niemeier.Ramanujan

local notation "θ" => TauDerivative.theta

/-! ## `E₄ E₆ = E₁₀` -/

section Eisenstein

open Filter Topology
open UpperHalfPlane hiding I σ
open ModularForm EisensteinSeries MatrixGroups

theorem qExpansion_E10 :
    qExpansion 1 (E (by norm_num : 3 ≤ 10)) =
      PowerSeries.map (Int.castRingHom ℂ) (1 + (-264 : ℤ) • sigmaSeries 9) := by
  ext m
  rw [E_qExpansion_coeff _ ⟨5, rfl⟩ m, coeff_map, coeff_one_add_zsmul_sigma]
  have hb : bernoulli 10 = 5 / 66 := by decide +kernel
  split_ifs with hm
  · subst hm; simp
  · rw [hb]; push_cast; norm_num

/-- `E₁₀ - E₄ E₆` as a modular form of weight 10. -/
noncomputable def e10Diff : ModularForm 𝒮ℒ 10 :=
  ModularForm.mcast (by decide) (E (by norm_num : 3 ≤ 10)) -
    ModularForm.mcast (by decide) (E₄.mul E₆)

lemma e10Diff_qExpansion :
    qExpansion 1 e10Diff = PowerSeries.map (Int.castRingHom ℂ)
      ((1 + (-264 : ℤ) • sigmaSeries 9) - E4 * E6) := by
  simp only [e10Diff, FunLike.coe_sub, coe_mcast,
    ModularForm.qExpansion_sub one_pos one_mem_strictPeriods_SL,
    ModularForm.qExpansion_mul one_pos one_mem_strictPeriods_SL]
  rw [qExpansion_E10, qExpansion_E4, qExpansion_E6, map_sub, map_mul]

/-- **`E₄ E₆ = E₁₀`** as formal power series: `E4 * E6 = 1 - 264 ∑ σ₉(n) Xⁿ`. -/
theorem e10Identity : E4 * E6 = 1 + (-264 : ℤ) • sigmaSeries 9 := by
  have hz : e10Diff = 0 := by
    refine sturm_bound_levelOne (lt_of_lt_of_le ?_ (nat_le_order _ 1 ?_))
    · exact_mod_cast (by decide : (10 : ℤ).toNat / 12 < 1)
    · intro i hi
      rw [e10Diff_qExpansion, coeff_map, map_sub, coeff_one_add_zsmul_sigma]
      interval_cases i
      have h0 : coeff 0 (E4 * E6) = 1 := by
        rw [coeff_mul, Finset.Nat.antidiagonal_zero, Finset.sum_singleton, coeff_zero_E4,
          coeff_zero_E6, mul_one]
      rw [h0]; simp
  have h0 : qExpansion 1 (⇑e10Diff) = 0 := by rw [hz, FunLike.coe_zero, qExpansion_zero]
  rw [e10Diff_qExpansion] at h0
  have := map_int_injective (h0.trans (map_zero _).symm)
  exact (sub_eq_zero.mp this).symm

end Eisenstein

/-! ## Derivatives of the Eisenstein series -/

lemma E4_eq_sigma : E4 = 1 + 240 * sigmaSeries 3 := by rw [E4, zsmul_eq_mul]; norm_num

lemma E6_eq_sigma : E6 = 1 - 504 * sigmaSeries 5 := by rw [E6, zsmul_eq_mul]; norm_num

lemma theta_E4_sigma : θ E4 = 240 * θ (sigmaSeries 3) := by
  rw [E4_eq_sigma, TauDerivative.theta_add, TauDerivative.theta_one, theta_ofNat_mul]; ring

lemma theta_E6_sigma : θ E6 = -(504 * θ (sigmaSeries 5)) := by
  rw [E6_eq_sigma, TauDerivative.theta_sub, TauDerivative.theta_one, theta_ofNat_mul]; ring

/-- Ramanujan's equation for `P`: `12 θP = P² - Q`. -/
lemma ram_P : (12 : ℤ⟦X⟧) * θ TauDerivative.E2 = TauDerivative.E2 ^ 2 - E4 := by
  have h := ramanujan_E2
  simp only [zsmul_eq_mul, Int.cast_ofNat] at h
  linear_combination h

/-- Ramanujan's equation for `Q`: `3 θQ = P Q - R`. -/
lemma ram_Q : (3 : ℤ⟦X⟧) * θ E4 = TauDerivative.E2 * E4 - E6 := by
  have h := ramanujan_E4
  simp only [zsmul_eq_mul, Int.cast_ofNat] at h
  linear_combination h

/-- Ramanujan's equation for `R`: `2 θR = P R - Q²`. -/
lemma ram_R : (2 : ℤ⟦X⟧) * θ E6 = TauDerivative.E2 * E6 - E4 ^ 2 := by
  have h := ramanujan_E6
  simp only [zsmul_eq_mul, Int.cast_ofNat] at h
  linear_combination h

/-- The derivative of Ramanujan's equation for `Q`: `3 θ²Q = θP · Q + P θQ - θR`. -/
lemma ram_Q2 : (3 : ℤ⟦X⟧) * θ (θ E4) =
    θ TauDerivative.E2 * E4 + TauDerivative.E2 * θ E4 - θ E6 := by
  have h := congrArg θ ram_Q
  rw [theta_ofNat_mul, TauDerivative.theta_sub, TauDerivative.theta_mul] at h
  exact h

/-- Two derivatives of `Q² = 1 + 480 ∑ σ₇(n) Xⁿ`. -/
lemma theta_theta_E8 :
    (480 : ℤ⟦X⟧) * θ (θ (sigmaSeries 7)) = 2 * θ E4 ^ 2 + 2 * E4 * θ (θ E4) := by
  have h8 : E4 ^ 2 = 1 + 480 * sigmaSeries 7 := by
    rw [e8Identity, zsmul_eq_mul]; norm_num
  have e1 : θ (E4 ^ 2) = 2 * E4 * θ E4 := TauDerivative.theta_sq E4
  have e2 : θ (2 * E4 * θ E4) = 2 * θ E4 * θ E4 + 2 * E4 * θ (θ E4) := by
    rw [TauDerivative.theta_mul, theta_ofNat_mul]
  have e3 : θ (θ (1 + 480 * sigmaSeries 7)) = 480 * θ (θ (sigmaSeries 7)) := by
    rw [TauDerivative.theta_add, TauDerivative.theta_one, zero_add, theta_ofNat_mul,
      theta_ofNat_mul]
  rw [← e3, ← h8, e1, e2]; ring

/-- One derivative of `Q R = 1 - 264 ∑ σ₉(n) Xⁿ`. -/
lemma theta_E10 : (264 : ℤ⟦X⟧) * θ (sigmaSeries 9) = -(θ E4 * E6 + E4 * θ E6) := by
  have h10 : E4 * E6 = 1 - 264 * sigmaSeries 9 := by
    rw [e10Identity, zsmul_eq_mul, Int.cast_neg, Int.cast_ofNat]; ring
  have h : θ (E4 * E6) = θ (1 - 264 * sigmaSeries 9) := by rw [h10]
  rw [TauDerivative.theta_mul, TauDerivative.theta_sub, TauDerivative.theta_one, theta_ofNat_mul,
    zero_sub] at h
  linear_combination h

lemma delta_mul : (1728 : ℤ⟦X⟧) * tauSeries = E4 ^ 3 - E6 ^ 2 := by
  have h := deltaIdentity
  rw [DeltaIdentity, zsmul_eq_mul] at h
  simpa using h

lemma ofNat_ne_zero' (c : ℕ) [c.AtLeastTwo] : (OfNat.ofNat c : ℤ⟦X⟧) ≠ 0 := by
  rw [← map_ofNat (C : ℤ →+* ℤ⟦X⟧) c]
  exact (map_ne_zero_iff _ PowerSeries.C_injective).mpr (OfNat.ofNat_ne_zero c)

/-! ## `Δ = θ²(∑ σ₇ Xⁿ) - 540 (θ ∑ σ₃ Xⁿ)²`: modulo 540 and 27 -/

/-- The polynomial identity behind `tauSeries_eq_sigma_seven`, in any commutative ring. -/
lemma alg540 {S : Type*} [CommRing S] (P Q R p1 a b a2 tb g2 D : S)
    (hP : 12 * p1 = P ^ 2 - Q) (hQ : 3 * a = P * Q - R) (hR : 2 * b = P * R - Q ^ 2)
    (hQ2 : 3 * a2 = p1 * Q + P * a - b) (ha : a = 240 * tb)
    (hG : 480 * g2 = 2 * a ^ 2 + 2 * Q * a2) (hD : 1728 * D = Q ^ 3 - R ^ 2) :
    8640 * D = 8640 * (g2 - 540 * tb ^ 2) := by
  linear_combination 5 * hD - 18 * hG - 81 * (a + 240 * tb) * ha + 5 * (3 * a + P * Q - R) * hQ
    - 12 * Q * hQ2 - Q ^ 2 * hP - 4 * P * Q * hQ + 6 * Q * hR

/-- **`Δ = θ²(∑ σ₇(n) Xⁿ) - 540 (θ ∑ σ₃(n) Xⁿ)²`** in `ℤ⟦X⟧`. -/
theorem tauSeries_eq_sigma_seven :
    tauSeries = θ (θ (sigmaSeries 7)) - (540 : ℤ) • θ (sigmaSeries 3) ^ 2 := by
  have h := alg540 TauDerivative.E2 E4 E6 (θ TauDerivative.E2) (θ E4) (θ E6) (θ (θ E4))
    (θ (sigmaSeries 3)) (θ (θ (sigmaSeries 7))) tauSeries ram_P ram_Q ram_R ram_Q2
    theta_E4_sigma theta_theta_E8 delta_mul
  rw [mul_left_cancel₀ (ofNat_ne_zero' 8640) h, zsmul_eq_mul]
  norm_num

/-- `τ(n) = n² σ₇(n) - 540 bₙ`, with `bₙ` the coefficient of `(θ ∑ σ₃ Xⁿ)²`. -/
theorem tau_eq_sq_sigma_seven (n : ℕ) :
    tau n = (n : ℤ) ^ 2 * ((ArithmeticFunction.sigma 7 n : ℕ) : ℤ) -
      540 * coeff n (θ (sigmaSeries 3) ^ 2) := by
  have h := congrArg (coeff n) tauSeries_eq_sigma_seven
  rw [map_sub, coeff_zsmul', smul_eq_mul, TauDerivative.coeff_theta, TauDerivative.coeff_theta,
    coeff_sigmaSeries] at h
  rw [tau, h]; ring

/-- **`τ(n) ≡ n² σ₇(n) (mod 540)`** for every `n`. -/
theorem tau_mod540 (n : ℕ) :
    (540 : ℤ) ∣ tau n - (n : ℤ) ^ 2 * ((ArithmeticFunction.sigma 7 n : ℕ) : ℤ) :=
  ⟨-coeff n (θ (sigmaSeries 3) ^ 2), by rw [tau_eq_sq_sigma_seven]; ring⟩

/-- **`τ(n) ≡ n² σ₇(n) (mod 27)`** for every `n`. -/
theorem tau_mod27 (n : ℕ) :
    (27 : ℤ) ∣ tau n - (n : ℤ) ^ 2 * ((ArithmeticFunction.sigma 7 n : ℕ) : ℤ) :=
  Dvd.dvd.trans (by norm_num) (tau_mod540 n)

lemma sigma_seven_two : ArithmeticFunction.sigma 7 2 = 129 := by
  rw [ArithmeticFunction.sigma_apply, Nat.Prime.divisors Nat.prime_two]; decide

/-- Perturbed statement: the modulus `1080` fails at `n = 2`
(`τ(2) - 4 σ₇(2) = -24 - 516 = -540`). -/
theorem neg_ctrl_1080 :
    ¬ (1080 : ℤ) ∣ tau 2 - ((2 : ℕ) : ℤ) ^ 2 * ((ArithmeticFunction.sigma 7 2 : ℕ) : ℤ) := by
  rw [tau_two, sigma_seven_two]
  decide

/-- Perturbed statement: the modulus `81` fails at `n = 2`. -/
theorem neg_ctrl_81 :
    ¬ (81 : ℤ) ∣ tau 2 - ((2 : ℕ) : ℤ) ^ 2 * ((ArithmeticFunction.sigma 7 2 : ℕ) : ℤ) := by
  rw [tau_two, sigma_seven_two]
  decide

/-! ## `132 (Δ - θ ∑ σ₉ Xⁿ) = 175 x`: modulo 175, 25 and 1050 -/

/-- The series `x = R θ(∑ σ₃(n) Xⁿ) - Q θ(∑ σ₅(n) Xⁿ)`. -/
noncomputable def xSeries : ℤ⟦X⟧ := E6 * θ (sigmaSeries 3) - E4 * θ (sigmaSeries 5)

/-- The polynomial identity behind `tauSeries_sub_theta_sigma_nine`. -/
lemma alg175 {S : Type*} [CommRing S] (P Q R a b tb tc tH D : S)
    (hQ : 3 * a = P * Q - R) (hR : 2 * b = P * R - Q ^ 2) (ha : a = 240 * tb)
    (hb : b = -(504 * tc)) (hH : 264 * tH = -(a * R + Q * b)) (hD : 1728 * D = Q ^ 3 - R ^ 2) :
    144 * (132 * (D - tH)) = 144 * (175 * (R * tb - Q * tc)) := by
  linear_combination 11 * hD - 72 * hH + 105 * R * ha + 50 * Q * hb - 11 * R * hQ + 11 * Q * hR

/-- **`132 (Δ - θ ∑ σ₉(n) Xⁿ) = 175 x`** in `ℤ⟦X⟧`. -/
theorem tauSeries_sub_theta_sigma_nine :
    (132 : ℤ) • (tauSeries - θ (sigmaSeries 9)) = (175 : ℤ) • xSeries := by
  have h := alg175 TauDerivative.E2 E4 E6 (θ E4) (θ E6) (θ (sigmaSeries 3)) (θ (sigmaSeries 5))
    (θ (sigmaSeries 9)) tauSeries ram_Q ram_R theta_E4_sigma theta_E6_sigma theta_E10 delta_mul
  have h' := mul_left_cancel₀ (ofNat_ne_zero' 144) h
  simp only [xSeries, zsmul_eq_mul, Int.cast_ofNat]
  exact h'

/-- `132 (τ(n) - n σ₉(n)) = 175 xₙ`. -/
theorem tau_sub_sigma_nine (n : ℕ) :
    132 * (tau n - n * ((ArithmeticFunction.sigma 9 n : ℕ) : ℤ)) = 175 * coeff n xSeries := by
  have h := congrArg (coeff n) tauSeries_sub_theta_sigma_nine
  rw [coeff_zsmul', coeff_zsmul', map_sub, TauDerivative.coeff_theta, coeff_sigmaSeries,
    smul_eq_mul, smul_eq_mul] at h
  exact h

/-- **`τ(n) ≡ n σ₉(n) (mod 175)`** for every `n`. -/
theorem tau_mod175 (n : ℕ) :
    (175 : ℤ) ∣ tau n - n * ((ArithmeticFunction.sigma 9 n : ℕ) : ℤ) := by
  have h : (175 : ℤ) ∣ 132 * (tau n - n * ((ArithmeticFunction.sigma 9 n : ℕ) : ℤ)) :=
    ⟨coeff n xSeries, tau_sub_sigma_nine n⟩
  exact IsCoprime.dvd_of_dvd_mul_left (⟨43, -57, by norm_num⟩ : IsCoprime (175 : ℤ) 132) h

/-- **`τ(n) ≡ n σ₉(n) (mod 25)`** for every `n`. -/
theorem tau_mod25 (n : ℕ) :
    (25 : ℤ) ∣ tau n - n * ((ArithmeticFunction.sigma 9 n : ℕ) : ℤ) :=
  Dvd.dvd.trans (by norm_num) (tau_mod175 n)

lemma six_dvd_pow_nine_sub (d : ℤ) : (6 : ℤ) ∣ d ^ 9 - d := by
  have h : ∀ x : ZMod 6, x ^ 9 - x = 0 := by decide
  have h6 : ((d ^ 9 - d : ℤ) : ZMod 6) = 0 := by push_cast; exact h _
  exact_mod_cast (ZMod.intCast_zmod_eq_zero_iff_dvd _ 6).mp h6

lemma six_dvd_sigma_nine_sub (n : ℕ) :
    (6 : ℤ) ∣ ((ArithmeticFunction.sigma 9 n : ℕ) : ℤ) -
      ((ArithmeticFunction.sigma 1 n : ℕ) : ℤ) := by
  rw [ArithmeticFunction.sigma_apply, ArithmeticFunction.sigma_apply, Nat.cast_sum, Nat.cast_sum,
    ← Finset.sum_sub_distrib]
  refine Finset.dvd_sum fun d _ => ?_
  have := six_dvd_pow_nine_sub (d : ℤ)
  simpa using this

/-- `3 ∣ σ₁(n)` for `n ≡ 2 (mod 3)`, from the two congruences for `τ` modulo 3. -/
lemma three_dvd_sigma_one (k : ℕ) :
    (3 : ℤ) ∣ ((ArithmeticFunction.sigma 1 (3 * k + 2) : ℕ) : ℤ) := by
  obtain ⟨c, hc⟩ := dvd_sub (TauDerivative.tau_mod3_two k) (tau_mod3_full (3 * k + 2))
  push_cast at hc
  exact ⟨c - (3 * (k : ℤ) ^ 2 + 4 * k + 1) * ((ArithmeticFunction.sigma 1 (3 * k + 2) : ℕ) : ℤ),
    by linear_combination hc⟩

lemma three_dvd_aux (n : ℕ) :
    (3 : ℤ) ∣ (n : ℤ) * ((n : ℤ) - 1) * ((ArithmeticFunction.sigma 1 n : ℕ) : ℤ) := by
  obtain ⟨k, rfl | rfl | rfl⟩ : ∃ k, n = 3 * k ∨ n = 3 * k + 1 ∨ n = 3 * k + 2 :=
    ⟨n / 3, by omega⟩
  · exact Dvd.dvd.mul_right (Dvd.dvd.mul_right (by omega) _) _
  · exact Dvd.dvd.mul_right (Dvd.dvd.mul_left (by omega) _) _
  · exact Dvd.dvd.mul_left (three_dvd_sigma_one k) _

/-- `τ(n) ≡ n σ₉(n) (mod 6)`, from `τ(n) ≡ n² σ₁(n) (mod 36)`. -/
theorem tau_mod6_sigma_nine (n : ℕ) :
    (6 : ℤ) ∣ tau n - n * ((ArithmeticFunction.sigma 9 n : ℕ) : ℤ) := by
  have h36 : (6 : ℤ) ∣ tau n - (n : ℤ) ^ 2 * ((ArithmeticFunction.sigma 1 n : ℕ) : ℤ) :=
    Dvd.dvd.trans (by norm_num) (tau_mod36 n)
  have h9 := Dvd.dvd.mul_left (six_dvd_sigma_nine_sub n) (n : ℤ)
  have h2 : (2 : ℤ) ∣ (n : ℤ) * ((n : ℤ) - 1) * ((ArithmeticFunction.sigma 1 n : ℕ) : ℤ) :=
    Dvd.dvd.mul_right (Int.even_mul_pred_self (n : ℤ)).two_dvd _
  have h6 : (6 : ℤ) ∣ (n : ℤ) * ((n : ℤ) - 1) * ((ArithmeticFunction.sigma 1 n : ℕ) : ℤ) := by
    have h := IsCoprime.mul_dvd (⟨-1, 1, by norm_num⟩ : IsCoprime (2 : ℤ) 3) h2 (three_dvd_aux n)
    rw [show (6 : ℤ) = 2 * 3 by norm_num]
    exact h
  have e : tau n - n * ((ArithmeticFunction.sigma 9 n : ℕ) : ℤ) =
      (tau n - (n : ℤ) ^ 2 * ((ArithmeticFunction.sigma 1 n : ℕ) : ℤ)) -
        n * (((ArithmeticFunction.sigma 9 n : ℕ) : ℤ) - ((ArithmeticFunction.sigma 1 n : ℕ) : ℤ)) +
        n * ((n : ℤ) - 1) * ((ArithmeticFunction.sigma 1 n : ℕ) : ℤ) := by ring
  rw [e]
  exact dvd_add (dvd_sub h36 h9) h6

/-- **`τ(n) ≡ n σ₉(n) (mod 1050)`** for every `n`. -/
theorem tau_mod1050 (n : ℕ) :
    (1050 : ℤ) ∣ tau n - n * ((ArithmeticFunction.sigma 9 n : ℕ) : ℤ) := by
  have h := IsCoprime.mul_dvd (⟨1, -29, by norm_num⟩ : IsCoprime (175 : ℤ) 6) (tau_mod175 n)
    (tau_mod6_sigma_nine n)
  rw [show (1050 : ℤ) = 175 * 6 by norm_num]
  exact h

/-- Perturbed statement: the modulus `2100` fails at `n = 2`
(`τ(2) - 2 σ₉(2) = -24 - 1026 = -1050`). -/
theorem neg_ctrl_2100 :
    ¬ (2100 : ℤ) ∣ tau 2 - ((2 : ℕ) : ℤ) * ((ArithmeticFunction.sigma 9 2 : ℕ) : ℤ) := by
  rw [tau_two, sigma_nine_two]
  decide

/-! ## The values `τ(3)`, `τ(4)`, `τ(5)`, for two more controls -/

private lemma sigma_one_one : ArithmeticFunction.sigma 1 1 = 1 := by
  rw [ArithmeticFunction.sigma_apply]; decide

private lemma sigma_one_three : ArithmeticFunction.sigma 1 3 = 4 := by
  rw [ArithmeticFunction.sigma_apply, Nat.Prime.divisors Nat.prime_three]; decide

private lemma sigma_one_four : ArithmeticFunction.sigma 1 4 = 7 := by
  rw [ArithmeticFunction.sigma_apply]; decide

/-- `τ(3) = 252`, from the recurrence `(n - 1) τ(n) = -24 ∑ σ₁(k) τ(n - k)`. -/
private lemma tau_three : tau 3 = 252 := by
  have h := TauDerivative.tau_recurrence 3
  rw [Finset.Nat.sum_antidiagonal_eq_sum_range_succ_mk] at h
  simp only [Finset.sum_range_succ, Finset.sum_range_zero] at h
  norm_num [TauCongruences.tau_zero, TauCongruences.tau_one, TauCongruences.tau_two,
    TauDerivative.sigma_one_two, sigma_one_one] at h
  linarith

/-- `τ(4) = -1472`. -/
private lemma tau_four : tau 4 = -1472 := by
  have h := TauDerivative.tau_recurrence 4
  rw [Finset.Nat.sum_antidiagonal_eq_sum_range_succ_mk] at h
  simp only [Finset.sum_range_succ, Finset.sum_range_zero] at h
  norm_num [TauCongruences.tau_zero, TauCongruences.tau_one, TauCongruences.tau_two, tau_three,
    TauDerivative.sigma_one_two, sigma_one_one, sigma_one_three] at h
  linarith

/-- `τ(5) = 4830`. -/
private lemma tau_five : tau 5 = 4830 := by
  have h := TauDerivative.tau_recurrence 5
  rw [Finset.Nat.sum_antidiagonal_eq_sum_range_succ_mk] at h
  simp only [Finset.sum_range_succ, Finset.sum_range_zero] at h
  norm_num [TauCongruences.tau_zero, TauCongruences.tau_one, TauCongruences.tau_two, tau_three,
    tau_four, TauDerivative.sigma_one_two, sigma_one_one, sigma_one_three, sigma_one_four] at h
  linarith

private lemma sigma_nine_three : ArithmeticFunction.sigma 9 3 = 19684 := by
  rw [ArithmeticFunction.sigma_apply, Nat.Prime.divisors Nat.prime_three]; decide

private lemma sigma_seven_five : ArithmeticFunction.sigma 7 5 = 78126 := by
  rw [ArithmeticFunction.sigma_apply, Nat.Prime.divisors Nat.prime_five]; decide

private lemma sigma_nine_five : ArithmeticFunction.sigma 9 5 = 1953126 := by
  rw [ArithmeticFunction.sigma_apply, Nat.Prime.divisors Nat.prime_five]; decide

/-! ## Polynomials in one series, as coefficient lists modulo `m` -/

section Lists

variable {m : ℕ}

/-- Horner evaluation at `q` of a list of coefficients, constant term first. -/
noncomputable def ev (q : (ZMod m)⟦X⟧) : List ℕ → (ZMod m)⟦X⟧
  | [] => 0
  | a :: l => C (a : ZMod m) + q * ev q l

/-- Sum of two coefficient lists, entries reduced modulo `m`. -/
def ladd (m : ℕ) : List ℕ → List ℕ → List ℕ
  | [], l' => l'
  | a :: l, [] => a :: l
  | a :: l, b :: l' => ((a + b) % m) :: ladd m l l'

/-- Multiple of a coefficient list. -/
def lsmul (m c : ℕ) : List ℕ → List ℕ
  | [] => []
  | a :: l => ((c * a) % m) :: lsmul m c l

/-- Product of two coefficient lists. -/
def lmul (m : ℕ) : List ℕ → List ℕ → List ℕ
  | [], _ => []
  | a :: l, l' => ladd m (lsmul m a l') (0 :: lmul m l l')

/-- Formal derivative of a coefficient list (from `(a + q r)' = r + q r'`). -/
def lder (m : ℕ) : List ℕ → List ℕ
  | [] => []
  | _ :: l => ladd m l (0 :: lder m l)

/-- All entries are zero. -/
def lzero : List ℕ → Bool
  | [] => true
  | a :: l => (a == 0) && lzero l

/-- The derivation `f ↦ dq · f'` on coefficient lists. -/
def lD (m : ℕ) (dq l : List ℕ) : List ℕ := lmul m dq (lder m l)

lemma ev_nil (q : (ZMod m)⟦X⟧) : ev q [] = 0 := rfl

lemma ev_cons (q : (ZMod m)⟦X⟧) (a : ℕ) (l : List ℕ) :
    ev q (a :: l) = C (a : ZMod m) + q * ev q l := rfl

lemma ev_ladd (q : (ZMod m)⟦X⟧) : ∀ l l' : List ℕ, ev q (ladd m l l') = ev q l + ev q l'
  | [], l' => by rw [ladd, ev_nil, zero_add]
  | a :: l, [] => by rw [ladd, ev_nil, add_zero]
  | a :: l, b :: l' => by
    rw [ladd, ev_cons, ev_cons, ev_cons, ev_ladd q l l', ZMod.natCast_mod, Nat.cast_add, map_add]
    ring

lemma ev_lsmul (q : (ZMod m)⟦X⟧) (c : ℕ) :
    ∀ l : List ℕ, ev q (lsmul m c l) = C (c : ZMod m) * ev q l
  | [] => by rw [lsmul, ev_nil, mul_zero]
  | a :: l => by
    rw [lsmul, ev_cons, ev_cons, ev_lsmul q c l, ZMod.natCast_mod, Nat.cast_mul, map_mul]
    ring

lemma ev_lmul (q : (ZMod m)⟦X⟧) : ∀ l l' : List ℕ, ev q (lmul m l l') = ev q l * ev q l'
  | [], l' => by rw [lmul, ev_nil, zero_mul]
  | a :: l, l' => by
    rw [lmul, ev_ladd, ev_lsmul, ev_cons, ev_cons, ev_lmul q l l', Nat.cast_zero, map_zero]
    ring

lemma theta_zero' {R : Type*} [CommRing R] : θ (0 : R⟦X⟧) = 0 := by
  ext n; simp

/-- Chain rule: `θ (f(q)) = θq · f'(q)`. -/
lemma theta_ev (q : (ZMod m)⟦X⟧) : ∀ l : List ℕ, θ (ev q l) = θ q * ev q (lder m l)
  | [] => by rw [lder, ev_nil, theta_zero', mul_zero]
  | a :: l => by
    rw [lder, ev_cons, ev_ladd, ev_cons, TauDerivative.theta_add, TauDerivative.theta_C,
      TauDerivative.theta_mul, theta_ev q l, Nat.cast_zero, map_zero]
    ring

lemma ev_eq_zero (q : (ZMod m)⟦X⟧) : ∀ l : List ℕ, lzero l = true → ev q l = 0
  | [], _ => rfl
  | a :: l, h => by
    rw [lzero, Bool.and_eq_true, beq_iff_eq] at h
    rw [ev_cons, h.1, ev_eq_zero q l h.2, Nat.cast_zero, map_zero, mul_zero, add_zero]

/-- If `θq` is the polynomial `dq` in `q`, then `θ` acts on polynomials in `q` as `lD`. -/
lemma theta_ev_D {q : (ZMod m)⟦X⟧} {dq : List ℕ} (hq : θ q = ev q dq) (l : List ℕ) :
    θ (ev q l) = ev q (lD m dq l) := by
  rw [theta_ev, hq, lD, ev_lmul]

lemma theta_iterate_ev {q : (ZMod m)⟦X⟧} {dq : List ℕ} (hq : θ q = ev q dq) (k : ℕ) :
    ∀ l : List ℕ, θ^[k] (ev q l) = ev q ((lD m dq)^[k] l) := by
  induction k with
  | zero => intro l; rfl
  | succ k ih =>
    intro l
    rw [Function.iterate_succ_apply, Function.iterate_succ_apply, theta_ev_D hq, ih]

end Lists

lemma coeff_theta_iterate {R : Type*} [CommRing R] (k n : ℕ) (f : R⟦X⟧) :
    coeff n (θ^[k] f) = (n : R) ^ k * coeff n f := by
  induction k generalizing f with
  | zero => simp
  | succ k ih => rw [Function.iterate_succ_apply, ih, TauDerivative.coeff_theta]; ring

/-! ## The arithmetic input: `n σ_{p-2}(n) ≡ n^{p-1} σ₁(n) (mod p)` -/

/-- For a prime `p = k + 2`: `n σ_k(n) ≡ n^{k+1} σ₁(n) (mod p)`.
Proof: if `p ∣ n` both sides vanish; otherwise `n^{k+1} ≡ 1`, and with `n = d e`,
`n d^k = e d^{k+1} ≡ e`, so the left side is `∑ n/d = σ₁(n)`. -/
lemma natCast_mul_sigma (p k : ℕ) [Fact p.Prime] (hk : k + 2 = p) (n : ℕ) :
    (n : ZMod p) * ((ArithmeticFunction.sigma k n : ℕ) : ZMod p) =
      (n : ZMod p) ^ (k + 1) * ((ArithmeticFunction.sigma 1 n : ℕ) : ZMod p) := by
  have hp1 : p - 1 = k + 1 := by omega
  have hfermat : ∀ a : ZMod p, a ≠ 0 → a ^ (k + 1) = 1 := fun a ha => by
    rw [← hp1]; exact ZMod.pow_card_sub_one_eq_one ha
  by_cases hn : (n : ZMod p) = 0
  · rw [hn, zero_mul, zero_pow (Nat.succ_ne_zero k), zero_mul]
  · have h1 : ((ArithmeticFunction.sigma 1 n : ℕ) : ZMod p) =
        ∑ d ∈ n.divisors, ((n / d : ℕ) : ZMod p) := by
      rw [ArithmeticFunction.sigma_one_apply, Nat.cast_sum]
      exact (Nat.sum_div_divisors n fun d => ((d : ℕ) : ZMod p)).symm
    have hk' : ((ArithmeticFunction.sigma k n : ℕ) : ZMod p) =
        ∑ d ∈ n.divisors, (d : ZMod p) ^ k := by
      rw [ArithmeticFunction.sigma_apply, Nat.cast_sum]
      exact Finset.sum_congr rfl fun d _ => Nat.cast_pow d k
    rw [hfermat _ hn, one_mul, h1, hk', Finset.mul_sum]
    refine Finset.sum_congr rfl fun d hd => ?_
    obtain ⟨e, he⟩ := Nat.dvd_of_mem_divisors hd
    have hd0 : (d : ZMod p) ≠ 0 := by
      intro h0; apply hn; rw [he, Nat.cast_mul, h0, zero_mul]
    have hdpos : 0 < d := Nat.pos_of_mem_divisors hd
    have hdiv : n / d = e := by rw [he, Nat.mul_div_cancel_left e hdpos]
    have hcast : (n : ZMod p) = (d : ZMod p) * (e : ZMod p) := by rw [he, Nat.cast_mul]
    rw [hdiv, hcast]
    linear_combination (e : ZMod p) * hfermat _ hd0

/-- For a prime `p = k + 2` and `j = k + 1`: `θ(∑ σ_k Xⁿ) ≡ θʲ(∑ σ₁ Xⁿ) (mod p)`. -/
lemma theta_red_sigma (p k j : ℕ) [Fact p.Prime] (hj : j = k + 1) (hk : k + 2 = p) :
    θ (TauDerivative.red p (sigmaSeries k)) = θ^[j] (TauDerivative.red p (sigmaSeries 1)) := by
  subst hj
  ext n
  rw [TauDerivative.coeff_theta, coeff_theta_iterate, coeff_map, coeff_map, coeff_sigmaSeries,
    coeff_sigmaSeries]
  simp only [eq_intCast, Int.cast_natCast]
  exact natCast_mul_sigma p k hk n

/-! ## Modulo 49 on the quadratic non-residues -/

section Seven

/-- `θq = 2 + 5q³` for `q = Q mod 7`. -/
lemma theta_q7 :
    θ (TauDerivative.red 7 E4) = C (2 : ZMod 7) + C 5 * TauDerivative.red 7 E4 ^ 3 := by
  have h := congrArg (TauDerivative.red 7) ramanujan_E4
  rw [map_add, TauDerivative.red_zsmul, map_mul, TauDerivative.red_E6_seven,
    ← TauDerivative.red_E4_sq_seven, ← TauDerivative.theta_map] at h
  have h15 : C (5 : ZMod 7) * C ((3 : ℤ) : ZMod 7) = 1 := by
    rw [← map_mul, show (5 : ZMod 7) * ((3 : ℤ) : ZMod 7) = 1 by decide, map_one]
  have h7 : C (2 : ZMod 7) + C 5 = 0 := by
    rw [← map_add, show (2 : ZMod 7) + 5 = 0 by decide, map_zero]
  linear_combination (C (5 : ZMod 7)) * h - θ (TauDerivative.red 7 E4) * h15 - h7

/-- The coefficients of `θq = 2 + 5q³`. -/
def dq7 : List ℕ := [2, 0, 0, 5]

lemma theta_q7_ev : θ (TauDerivative.red 7 E4) = ev (TauDerivative.red 7 E4) dq7 := by
  rw [theta_q7]
  simp only [dq7, ev_cons, ev_nil, Nat.cast_ofNat, Nat.cast_zero, map_zero]
  ring

/-- `θ(∑ σ₃ Xⁿ) ≡ 4 θq (mod 7)`, from `Q = 1 + 240 ∑ σ₃ Xⁿ`. -/
lemma theta_red7_B :
    θ (TauDerivative.red 7 (sigmaSeries 3)) = C (4 : ZMod 7) * θ (TauDerivative.red 7 E4) := by
  have h : θ (TauDerivative.red 7 E4) =
      θ (1 + C (2 : ZMod 7) * TauDerivative.red 7 (sigmaSeries 3)) := by
    rw [← TauDerivative.red_E4_seven]
  rw [TauDerivative.theta_add, TauDerivative.theta_one, zero_add, TauDerivative.theta_C_mul] at h
  have h8 : C (4 : ZMod 7) * C 2 = 1 := by
    rw [← map_mul, show (4 : ZMod 7) * 2 = 1 by decide, map_one]
  linear_combination (-(C (4 : ZMod 7))) * h - θ (TauDerivative.red 7 (sigmaSeries 3)) * h8

/-- `∑ σ₁ Xⁿ ≡ 5 + 2q² (mod 7)`, from `P = 1 - 24 ∑ σ₁ Xⁿ` and `P ≡ Q²`. -/
lemma red7_A :
    TauDerivative.red 7 (sigmaSeries 1) = ev (TauDerivative.red 7 E4) [5, 0, 2] := by
  have h := TauDerivative.red_E4_sq_seven
  rw [TauDerivative.E2, map_sub, map_one, TauDerivative.red_zsmul] at h
  have h15 : C (5 : ZMod 7) * C ((24 : ℤ) : ZMod 7) = 1 := by
    rw [← map_mul, show (5 : ZMod 7) * ((24 : ℤ) : ZMod 7) = 1 by decide, map_one]
  have h7 : C (2 : ZMod 7) + C 5 = 0 := by
    rw [← map_add, show (2 : ZMod 7) + 5 = 0 by decide, map_zero]
  simp only [ev_cons, ev_nil, Nat.cast_ofNat, Nat.cast_zero, map_zero]
  linear_combination (C (5 : ZMod 7)) * h - TauDerivative.red 7 (sigmaSeries 1) * h15
    - TauDerivative.red 7 E4 ^ 2 * h7

/-- The coefficients of `x mod 7` as a polynomial in `q`: `4 θq - q θ⁶(5 + 2q²)`. -/
def xl7 : List ℕ := ladd 7 (lsmul 7 4 dq7) (lsmul 7 6 (0 :: (lD 7 dq7)^[6] [5, 0, 2]))

lemma red7_x : TauDerivative.red 7 xSeries = ev (TauDerivative.red 7 E4) xl7 := by
  have h6 : C (6 : ZMod 7) = -1 := by
    rw [show (6 : ZMod 7) = -1 by decide, map_neg, map_one]
  rw [xSeries, map_sub, map_mul, map_mul, TauDerivative.red_E6_seven, one_mul,
    ← TauDerivative.theta_map, ← TauDerivative.theta_map, theta_red7_B,
    theta_red_sigma 7 5 6 rfl (by norm_num), red7_A, theta_iterate_ev theta_q7_ev, theta_q7_ev,
    xl7, ev_ladd, ev_lsmul, ev_lsmul, ev_cons, Nat.cast_zero, map_zero, zero_add]
  simp only [Nat.cast_ofNat]
  linear_combination
    (-(TauDerivative.red 7 E4 * ev (TauDerivative.red 7 E4) ((lD 7 dq7)^[6] [5, 0, 2]))) * h6

/-- **`θ⁴ x ≡ θ x (mod 7)`.** -/
theorem theta_four_red7_x :
    θ^[4] (TauDerivative.red 7 xSeries) = θ (TauDerivative.red 7 xSeries) := by
  have h6 : C (6 : ZMod 7) = -1 := by
    rw [show (6 : ZMod 7) = -1 by decide, map_neg, map_one]
  have hz : ev (TauDerivative.red 7 E4)
      (ladd 7 ((lD 7 dq7)^[4] xl7) (lsmul 7 6 (lD 7 dq7 xl7))) = 0 :=
    ev_eq_zero _ _ (by decide +kernel)
  rw [ev_ladd, ev_lsmul] at hz
  simp only [Nat.cast_ofNat] at hz
  rw [red7_x, theta_iterate_ev theta_q7_ev, theta_ev_D theta_q7_ev]
  linear_combination hz - ev (TauDerivative.red 7 E4) (lD 7 dq7 xl7) * h6

/-- `7 ∣ xₙ` when `n` is a quadratic non-residue modulo 7. -/
theorem seven_dvd_coeff_x (n : ℕ) (hn : n % 7 = 3 ∨ n % 7 = 5 ∨ n % 7 = 6) :
    (7 : ℤ) ∣ coeff n xSeries := by
  have h := congrArg (coeff n) theta_four_red7_x
  rw [coeff_theta_iterate, TauDerivative.coeff_theta, coeff_map] at h
  simp only [eq_intCast] at h
  have hne : (n : ZMod 7) ^ 4 - (n : ZMod 7) ≠ 0 := by
    rw [← ZMod.natCast_mod n 7]
    rcases hn with h' | h' | h' <;> rw [h'] <;> decide
  have hc : ((coeff n xSeries : ℤ) : ZMod 7) = 0 := by
    have h0 : ((n : ZMod 7) ^ 4 - (n : ZMod 7)) * ((coeff n xSeries : ℤ) : ZMod 7) = 0 := by
      linear_combination h
    exact (mul_eq_zero.mp h0).resolve_left hne
  exact_mod_cast (ZMod.intCast_zmod_eq_zero_iff_dvd _ 7).mp hc

/-- **`τ(n) ≡ n σ₉(n) (mod 49)`** when `n` is a quadratic non-residue modulo 7. -/
theorem tau_mod49 (n : ℕ) (hn : n % 7 = 3 ∨ n % 7 = 5 ∨ n % 7 = 6) :
    (49 : ℤ) ∣ tau n - n * ((ArithmeticFunction.sigma 9 n : ℕ) : ℤ) := by
  obtain ⟨z, hz⟩ := seven_dvd_coeff_x n hn
  have h : (49 : ℤ) ∣ 132 * (tau n - n * ((ArithmeticFunction.sigma 9 n : ℕ) : ℤ)) :=
    ⟨25 * z, by rw [tau_sub_sigma_nine, hz]; ring⟩
  exact IsCoprime.dvd_of_dvd_mul_left (⟨-35, 13, by norm_num⟩ : IsCoprime (49 : ℤ) 132) h

/-- Perturbed statement: the congruence modulo 49 fails at `n = 2`, a residue modulo 7. -/
theorem neg_ctrl_49 :
    ¬ (49 : ℤ) ∣ tau 2 - ((2 : ℕ) : ℤ) * ((ArithmeticFunction.sigma 9 2 : ℕ) : ℤ) := by
  rw [tau_two, sigma_nine_two]
  decide

/-- Perturbed statement: on the non-residues the modulus `343` fails at `n = 3`
(`τ(3) - 3 σ₉(3) = 252 - 59052 = -58800 = -49 · 1200`, and `7 ∤ 1200`). -/
theorem neg_ctrl_343 :
    ¬ (343 : ℤ) ∣ tau 3 - ((3 : ℕ) : ℤ) * ((ArithmeticFunction.sigma 9 3 : ℕ) : ℤ) := by
  rw [tau_three, sigma_nine_three]
  decide

end Seven

/-! ## Modulo 125 for `5 ∤ n` -/

section Five

/-- `θp = 2 + 3p²` for `p = P mod 5`. -/
lemma theta_p5 :
    θ (TauDerivative.red 5 TauDerivative.E2) =
      C (2 : ZMod 5) + C 3 * TauDerivative.red 5 TauDerivative.E2 ^ 2 := by
  have h := congrArg (TauDerivative.red 5) ramanujan_E2
  rw [map_add, TauDerivative.red_zsmul, map_mul, TauDerivative.red_E4_five,
    ← TauDerivative.theta_map] at h
  have h36 : C (3 : ZMod 5) * C ((12 : ℤ) : ZMod 5) = 1 := by
    rw [← map_mul, show (3 : ZMod 5) * ((12 : ℤ) : ZMod 5) = 1 by decide, map_one]
  have h5 : C (2 : ZMod 5) + C 3 = 0 := by
    rw [← map_add, show (2 : ZMod 5) + 3 = 0 by decide, map_zero]
  linear_combination (C (3 : ZMod 5)) * h - θ (TauDerivative.red 5 TauDerivative.E2) * h36 - h5

/-- The coefficients of `θp = 2 + 3p²`. -/
def dp5 : List ℕ := [2, 0, 3]

lemma theta_p5_ev :
    θ (TauDerivative.red 5 TauDerivative.E2) = ev (TauDerivative.red 5 TauDerivative.E2) dp5 := by
  rw [theta_p5]
  simp only [dp5, ev_cons, ev_nil, Nat.cast_ofNat, Nat.cast_zero, map_zero]
  ring

/-- `∑ σ₁ Xⁿ ≡ 4 + p (mod 5)`, from `P = 1 - 24 ∑ σ₁ Xⁿ`. -/
lemma red5_A :
    TauDerivative.red 5 (sigmaSeries 1) = ev (TauDerivative.red 5 TauDerivative.E2) [4, 1] := by
  have h : TauDerivative.red 5 TauDerivative.E2 =
      1 - C ((24 : ℤ) : ZMod 5) * TauDerivative.red 5 (sigmaSeries 1) := by
    rw [TauDerivative.E2, map_sub, map_one, TauDerivative.red_zsmul]
  have h96 : C (4 : ZMod 5) * C ((24 : ℤ) : ZMod 5) = 1 := by
    rw [← map_mul, show (4 : ZMod 5) * ((24 : ℤ) : ZMod 5) = 1 by decide, map_one]
  have h5 : C (4 : ZMod 5) = -1 := by
    rw [show (4 : ZMod 5) = -1 by decide, map_neg, map_one]
  simp only [ev_cons, ev_nil, Nat.cast_ofNat, Nat.cast_one, map_one]
  linear_combination (C (4 : ZMod 5)) * h - TauDerivative.red 5 (sigmaSeries 1) * h96
    - TauDerivative.red 5 TauDerivative.E2 * h5

/-- The coefficients of `x + 2 (θ ∑ σ₃ Xⁿ)² mod 5` as a polynomial in `p`:
`p θ⁴(4 + p) - θ(4 + p) + 2 (θ⁴(4 + p))²`. -/
def wl5 : List ℕ :=
  ladd 5 (ladd 5 (0 :: (lD 5 dp5)^[4] [4, 1]) (lsmul 5 4 (lD 5 dp5 [4, 1])))
    (lsmul 5 2 (lmul 5 ((lD 5 dp5)^[4] [4, 1]) ((lD 5 dp5)^[4] [4, 1])))

lemma red5_w :
    TauDerivative.red 5 xSeries + C (2 : ZMod 5) * θ (TauDerivative.red 5 (sigmaSeries 3)) ^ 2 =
      ev (TauDerivative.red 5 TauDerivative.E2) wl5 := by
  have h4 : C (4 : ZMod 5) = -1 := by
    rw [show (4 : ZMod 5) = -1 by decide, map_neg, map_one]
  rw [xSeries, map_sub, map_mul, map_mul, TauDerivative.red_E6_five, TauDerivative.red_E4_five,
    one_mul, ← TauDerivative.theta_map, ← TauDerivative.theta_map,
    TauDerivative.red_sigma_pow_card 5, theta_red_sigma 5 3 4 rfl (by norm_num), red5_A,
    theta_iterate_ev theta_p5_ev, theta_ev_D theta_p5_ev, wl5, ev_ladd, ev_ladd, ev_lsmul,
    ev_lsmul, ev_lmul, ev_cons, Nat.cast_zero, map_zero, zero_add]
  simp only [Nat.cast_ofNat]
  linear_combination
    (-(ev (TauDerivative.red 5 TauDerivative.E2) (lD 5 dp5 [4, 1]))) * h4

/-- **`θ (x + 2 (θ ∑ σ₃ Xⁿ)²) ≡ 0 (mod 5)`.** -/
theorem theta_red5_w :
    θ (TauDerivative.red 5 xSeries +
      C (2 : ZMod 5) * θ (TauDerivative.red 5 (sigmaSeries 3)) ^ 2) = 0 := by
  rw [red5_w, theta_ev_D theta_p5_ev]
  exact ev_eq_zero _ _ (by decide +kernel)

/-- `5 ∣ xₙ + 2 bₙ` when `5 ∤ n`. -/
theorem five_dvd_coeff (n : ℕ) (hn : ¬ 5 ∣ n) :
    (5 : ℤ) ∣ coeff n xSeries + 2 * coeff n (θ (sigmaSeries 3) ^ 2) := by
  have h := congrArg (coeff n) theta_red5_w
  rw [TauDerivative.coeff_theta, map_zero] at h
  have hne : (n : ZMod 5) ≠ 0 := fun h0 => hn ((ZMod.natCast_eq_zero_iff n 5).mp h0)
  have h1 := (mul_eq_zero.mp h).resolve_left hne
  rw [TauDerivative.theta_map, ← map_pow, map_add, coeff_C_mul, coeff_map, coeff_map] at h1
  simp only [eq_intCast] at h1
  have hc : ((coeff n xSeries + 2 * coeff n (θ (sigmaSeries 3) ^ 2) : ℤ) : ZMod 5) = 0 := by
    push_cast; exact h1
  exact_mod_cast (ZMod.intCast_zmod_eq_zero_iff_dvd _ 5).mp hc

/-- **`τ(n) ≡ 5 n² σ₇(n) - 4 n σ₉(n) (mod 125)`** when `5 ∤ n`. -/
theorem tau_mod125 (n : ℕ) (hn : ¬ 5 ∣ n) :
    (125 : ℤ) ∣ tau n - 5 * (n : ℤ) ^ 2 * ((ArithmeticFunction.sigma 7 n : ℕ) : ℤ) +
      4 * n * ((ArithmeticFunction.sigma 9 n : ℕ) : ℤ) := by
  obtain ⟨z, hz⟩ := five_dvd_coeff n hn
  have h7 := tau_eq_sq_sigma_seven n
  have h9 := tau_sub_sigma_nine n
  have h : (125 : ℤ) ∣ 33 * (tau n - 5 * (n : ℤ) ^ 2 * ((ArithmeticFunction.sigma 7 n : ℕ) : ℤ) +
      4 * n * ((ArithmeticFunction.sigma 9 n : ℕ) : ℤ)) :=
    ⟨-7 * z - 710 * coeff n (θ (sigmaSeries 3) ^ 2), by
      linear_combination 165 * h7 - h9 - 175 * hz⟩
  exact IsCoprime.dvd_of_dvd_mul_left (⟨14, -53, by norm_num⟩ : IsCoprime (125 : ℤ) 33) h

/-- Perturbed statement: the modulus `625` fails at `n = 2`
(`τ(2) - 20 σ₇(2) + 8 σ₉(2) = -24 - 2580 + 4104 = 1500`). -/
theorem neg_ctrl_625 :
    ¬ (625 : ℤ) ∣ tau 2 - 5 * ((2 : ℕ) : ℤ) ^ 2 * ((ArithmeticFunction.sigma 7 2 : ℕ) : ℤ) +
      4 * ((2 : ℕ) : ℤ) * ((ArithmeticFunction.sigma 9 2 : ℕ) : ℤ) := by
  rw [tau_two, sigma_seven_two, sigma_nine_two]
  decide

/-- Perturbed statement: the hypothesis `5 ∤ n` of `tau_mod125` cannot be dropped. At `n = 5`,
`τ(5) - 125 σ₇(5) + 20 σ₉(5) = 4830 - 9765750 + 39062520 = 29301600 = 125 · 234412 + 100`. -/
theorem neg_ctrl_125_five :
    ¬ (125 : ℤ) ∣ tau 5 - 5 * ((5 : ℕ) : ℤ) ^ 2 * ((ArithmeticFunction.sigma 7 5 : ℕ) : ℤ) +
      4 * ((5 : ℕ) : ℤ) * ((ArithmeticFunction.sigma 9 5 : ℕ) : ℤ) := by
  rw [tau_five, sigma_seven_five, sigma_nine_five]
  decide

end Five

end DualScale.Niemeier.Congruences

open DualScale.Niemeier.Congruences in
#print axioms e10Identity
open DualScale.Niemeier.Congruences in
#print axioms tauSeries_eq_sigma_seven
open DualScale.Niemeier.Congruences in
#print axioms tau_mod540
open DualScale.Niemeier.Congruences in
#print axioms tau_mod27
open DualScale.Niemeier.Congruences in
#print axioms neg_ctrl_1080
open DualScale.Niemeier.Congruences in
#print axioms neg_ctrl_81
open DualScale.Niemeier.Congruences in
#print axioms tauSeries_sub_theta_sigma_nine
open DualScale.Niemeier.Congruences in
#print axioms tau_mod175
open DualScale.Niemeier.Congruences in
#print axioms tau_mod25
open DualScale.Niemeier.Congruences in
#print axioms tau_mod1050
open DualScale.Niemeier.Congruences in
#print axioms neg_ctrl_2100
open DualScale.Niemeier.Congruences in
#print axioms theta_four_red7_x
open DualScale.Niemeier.Congruences in
#print axioms tau_mod49
open DualScale.Niemeier.Congruences in
#print axioms neg_ctrl_49
open DualScale.Niemeier.Congruences in
#print axioms neg_ctrl_343
open DualScale.Niemeier.Congruences in
#print axioms theta_red5_w
open DualScale.Niemeier.Congruences in
#print axioms tau_mod125
open DualScale.Niemeier.Congruences in
#print axioms neg_ctrl_625
open DualScale.Niemeier.Congruences in
#print axioms neg_ctrl_125_five
