/-
# The coefficient of `d₁^(2n-3) d₃` in `d₂ₙ` is a Genocchi number (open item O3)

Written 2026-12-27 by an AI agent; compiled, not reviewed by a human. No novelty claim: the linearisation of a
functional equation around a known solution, and the generating function `2t / (eᵗ + 1)` of the Genocchi numbers,
are standard.

`OddDetermination.lean` gives polynomials `E n` with integer coefficients in variables `x₀, x₁, …` such that every
solution `D = 1 + d₁ u + d₂ u² + …` of the law `D(u) · D(-u / D(u)) = 1` (over a commutative ring where `2` is
not a zero divisor) has `d₂ₙ = E n (d₁, d₃, d₅, …)`, the variable `xₘ` standing for `d₂ₘ₊₁`. The document
`docs/elenchus/autoresearch/programme/PRINCIPLES.md` lists as open (O3) the part of `E n` that is linear in `d₃`:
the coefficient of `x₀^(2n-3) x₁` should be the Genocchi number `G₂ₙ₋₂`. By `E_low` these coefficients are
`-1, 1, -3` for `n = 2, 3, 4`.

The Genocchi numbers are defined here through Mathlib's Bernoulli numbers (`bernoulli 1 = -1/2`):
`G n = 2 (1 - 2ⁿ) Bₙ`, so `G₀ = 0, G₁ = 1, G₂ = -1, G₄ = 1, G₆ = -3, G₈ = 17, G₁₀ = -155`, and `Gₙ = 0` for odd
`n ≥ 3`.

What the kernel checks:
  * `genocchiSeries_mul`: `Σ Gₙ tⁿ / n! · (eᵗ + 1) = 2t`, the usual definition `2t / (eᵗ + 1) = Σ Gₙ tⁿ / n!`;
    `genocchi_rec`: `Σ_{k ≤ n} C(n, k) G_k + Gₙ = 2 [n = 1]`; `genocchi_unique`: this recursion determines the
    sequence; `genocchi_values`: the values for `n ≤ 10`; `genocchi_odd`: `Gₙ = 0` for odd `n ≥ 3`;
  * `delta_star` (the linearised law): over every commutative `ℚ`-algebra `B` and for every `a ∈ B`, the series
    `δ = u³ + Σ_{n ≥ 2} G₂ₙ₋₂ a^(2n-3) u^(2n)` satisfies `δ(u) + (1 + a u) δ(-u / (1 + a u)) = 0`;
  * `law_Dd`: over the dual numbers `ℚ[a][ε]` (`ε² = 0`), `D = 1 + a u + ε δ` satisfies the law; its odd
    coefficients are `d₁ = a`, `d₃ = ε`, `d₂ₘ₊₁ = 0` for `m ≥ 2` (`evalA_X`), and `d₂ₙ = ε G₂ₙ₋₂ a^(2n-3)`;
  * `coeff_evalA`: for an integer polynomial `p`, the image of `p` under `x₀ ↦ a, x₁ ↦ ε, xₘ ↦ 0 (m ≥ 2)` is
    `Σ_k c(k, 0) aᵏ + ε Σ_k c(k, 1) aᵏ`, where `c(k, j)` is the coefficient of `x₀ᵏ x₁ʲ` in `p`;
  * `E_coeff_linear`: so, for `n ≥ 1`, the coefficient of `x₀ᵏ x₁` in `E n` is `G₂ₙ₋₂` if `k = 2n - 3` and `0`
    otherwise; `genocchi_coeff` (O3): for every `n ≥ 2`, the coefficient of `x₀^(2n-3) x₁` in `E n` is `G₂ₙ₋₂`;
  * `E_coeff_x0_pow`: the coefficient of `x₀ᵏ` alone in `E n` is `0` for `n ≥ 1` (a second proof of
    `OddDeterminationChecks.E_coeff_pure_power`, from the `ε`-free part of the same computation);
  * controls: `genocchi_coeff_two_check` reads the coefficient for `n = 2` off `E_low` (a computation that does
    not go through this file) and finds `-1 = G₂`; `genocchi_coeff_mutant` and `bernoulli_mutant` show that the
    statement fails with `G₂ + 1` or with the Bernoulli number `B₂` in place of `G₂`.

Method (the written proof of O3, checked step by step). (1) Over `A = ℚ[a][ε]`, put `D₀ = 1 + a u`,
`W₀ = 1 / D₀`, `D = D₀ + ε δ` with `δ` over `ℚ[a]`. Then `1 / D = W₀ - ε δ W₀²`, and, because `ε` kills the
difference between `-u / D` and `-u / D₀`, `D(u) · D(-u / D(u)) = 1 + ε (δ(u) + D₀(u) δ(-u / D₀(u)))`. The
identity `ε x = ε π(x)`, with `π` the ring endomorphism of `A` that kills `ε`, does this step without any
estimate. (2) The coefficient of `uⁿ` of `D₀ δ(-u / D₀)` is a finite sum (`coeff_T`), computed from the
coefficients `C(d + m, d) (-a)ᵐ` of `W₀^(d+1)` (`coeff_W0_pow`). For `n = m + 2` the linearised law becomes
`a^(m-1) (G_m + (-1)ᵐ Σ_{k ≤ m} C(m, k) G_k) = 0`, which is the Genocchi recursion for even `m` and
`G_m = [m = 1]` for odd `m` (`genocchi_star`). (3) `even_coeff_eq_map` applied to `D` and to the evaluation
above gives `d₂ₙ = evalA (E n)`; comparing the `ε a^(2n-3)` parts gives the coefficient.

The written proof handed over with the task is correct as far as it goes; this file follows it, with one change
of route in step 2: the identity `(**)` is checked coefficient by coefficient for general `a` instead of being
derived from the functional equation `γ(u/(1-u))/(1-u) + γ(u) = 2u` and a rescaling.

What is NOT proved here: a closed formula for the other coefficients of `E n` (those of `x₀ᵏ x₁²`, `x₀ᵏ x₂`, …).
-/
import Mathlib.Tactic
import Mathlib.NumberTheory.Bernoulli
import Mathlib.RingTheory.PowerSeries.Exp
import Mathlib.RingTheory.PowerSeries.WellKnown
import Mathlib.Algebra.TrivSqZeroExt.Basic
import DualScale.Elenchus.Autoresearch.OddDetermination
import DualScale.Elenchus.Autoresearch.OddDeterminationChecks

namespace DualScale.Elenchus.Autoresearch.GenocchiCoefficient

open PowerSeries Finset
open DualScale.Elenchus.Autoresearch.SymmetricInvolution
open DualScale.Elenchus.Autoresearch.OddDetermination

/-! ## The Genocchi numbers -/


/-- **The Genocchi numbers** `Gₙ = 2 (1 - 2ⁿ) Bₙ`, with Mathlib's Bernoulli numbers (`B₁ = -1/2`). -/
noncomputable def genocchi (n : ℕ) : ℚ := 2 * (1 - 2 ^ n) * bernoulli n

/-- Their exponential generating function `Σ Gₙ tⁿ / n!`. -/
noncomputable def genocchiSeries : ℚ⟦X⟧ := mk fun n => genocchi n / n.factorial

/-- `Σ Gₙ tⁿ / n! = 2 (B(t) - B(2t))`, with `B(t) = Σ Bₙ tⁿ / n! = t / (eᵗ - 1)`. -/
theorem genocchiSeries_eq :
    genocchiSeries = C 2 * (bernoulliPowerSeries ℚ - rescale (2 : ℚ) (bernoulliPowerSeries ℚ)) := by
  ext n
  simp only [genocchiSeries, bernoulliPowerSeries, coeff_mk, coeff_C_mul, map_sub, coeff_rescale,
    genocchi, Algebra.algebraMap_self, RingHom.id_apply]
  ring

/-- **The generating function**: `(Σ Gₙ tⁿ / n!) · (eᵗ + 1) = 2t`, that is `Σ Gₙ tⁿ / n! = 2t / (eᵗ + 1)`. -/
theorem genocchiSeries_mul :
    genocchiSeries * (exp ℚ + 1) = C 2 * X := by
  have hB := bernoulliPowerSeries_mul_exp_sub_one ℚ
  have hB2 : rescale (2 : ℚ) (bernoulliPowerSeries ℚ) * (exp ℚ ^ 2 - 1) = C 2 * X := by
    have h := congrArg (rescale (2 : ℚ)) hB
    rw [map_mul, map_sub, map_one, rescale_X] at h
    rw [exp_pow_eq_rescale_exp]
    exact_mod_cast h
  have hne : (exp ℚ - 1 : ℚ⟦X⟧) ≠ 0 := by
    intro h
    have h1 := congrArg (coeff 1) h
    simp at h1
  have key : (genocchiSeries * (exp ℚ + 1) - C 2 * X) * (exp ℚ - 1) = 0 := by
    rw [genocchiSeries_eq]
    have hC : (C (2 : ℚ) : ℚ⟦X⟧) = 2 := map_ofNat C 2
    linear_combination (C 2 * (exp ℚ + 1)) * hB - C 2 * hB2 - C 2 * X * hC
  rcases mul_eq_zero.mp key with h | h
  · exact sub_eq_zero.mp h
  · exact absurd h hne

/-- **The recursion** `Σ_{k ≤ n} C(n, k) G_k + Gₙ = 2 [n = 1]`. -/
theorem genocchi_rec (n : ℕ) :
    ∑ k ∈ range (n + 1), (n.choose k : ℚ) * genocchi k + genocchi n = if n = 1 then 2 else 0 := by
  have h := congrArg (coeff n) genocchiSeries_mul
  rw [coeff_C_mul, coeff_X] at h
  rw [mul_add, mul_one, map_add, coeff_mul, Nat.sum_antidiagonal_eq_sum_range_succ_mk] at h
  simp only [genocchiSeries, coeff_mk, coeff_exp, Algebra.algebraMap_self, RingHom.id_apply] at h
  have hf : (n.factorial : ℚ) ≠ 0 := by exact_mod_cast Nat.factorial_ne_zero n
  have h2 := congrArg (fun y => y * (n.factorial : ℚ)) h
  simp only [add_mul, sum_mul] at h2
  rw [div_mul_cancel₀ _ hf] at h2
  convert h2 using 2
  · refine sum_congr rfl fun k hk => ?_
    have hk' : k ≤ n := Nat.lt_succ_iff.mp (mem_range.mp hk)
    rw [Nat.cast_choose ℚ hk']
    have : (k.factorial : ℚ) ≠ 0 := by exact_mod_cast Nat.factorial_ne_zero k
    have : ((n - k).factorial : ℚ) ≠ 0 := by exact_mod_cast Nat.factorial_ne_zero (n - k)
    field_simp
  · split_ifs with h1 <;> simp [h1]

/-- `Gₙ = 0` for odd `n ≥ 3`. -/
theorem genocchi_odd {n : ℕ} (h_odd : Odd n) (hlt : 1 < n) : genocchi n = 0 := by
  rw [genocchi, bernoulli_eq_zero_of_odd h_odd hlt, mul_zero]

/-- `G₀ = 0`. -/
theorem genocchi_zero : genocchi 0 = 0 := by simp [genocchi]
/-- `G₁ = 1`. -/
theorem genocchi_one : genocchi 1 = 1 := by norm_num [genocchi]

/-- **The first values**: `0, 1, -1, 0, 1, 0, -3, 0, 17, 0, -155`, the standard sequence. -/
theorem genocchi_values :
    genocchi 0 = 0 ∧ genocchi 1 = 1 ∧ genocchi 2 = -1 ∧ genocchi 3 = 0 ∧ genocchi 4 = 1 ∧
      genocchi 5 = 0 ∧ genocchi 6 = -3 ∧ genocchi 7 = 0 ∧ genocchi 8 = 17 ∧ genocchi 9 = 0 ∧
      genocchi 10 = -155 := by
  have g0 := genocchi_zero
  have g1 := genocchi_one
  have g3 := genocchi_odd (n := 3) (by decide) (by norm_num)
  have g5 := genocchi_odd (n := 5) (by decide) (by norm_num)
  have g7 := genocchi_odd (n := 7) (by decide) (by norm_num)
  have g9 := genocchi_odd (n := 9) (by decide) (by norm_num)
  have g2 : genocchi 2 = -1 := by
    have h := genocchi_rec 2
    simp [sum_range_succ, g0, g1, Nat.choose] at h
    linarith
  have g4 : genocchi 4 = 1 := by
    have h := genocchi_rec 4
    simp [sum_range_succ, g0, g1, g2, g3, Nat.choose] at h
    linarith
  have g6 : genocchi 6 = -3 := by
    have h := genocchi_rec 6
    simp [sum_range_succ, g0, g1, g2, g3, g4, g5, Nat.choose] at h
    linarith
  have g8 : genocchi 8 = 17 := by
    have h := genocchi_rec 8
    simp [sum_range_succ, g0, g1, g2, g3, g4, g5, g6, g7, Nat.choose] at h
    linarith
  have g10 : genocchi 10 = -155 := by
    have h := genocchi_rec 10
    simp [sum_range_succ, g0, g1, g2, g3, g4, g5, g6, g7, g8, g9, Nat.choose] at h
    linarith
  exact ⟨g0, g1, g2, g3, g4, g5, g6, g7, g8, g9, g10⟩

/-- The form of the recursion used below: `G_m + (-1)ᵐ Σ_{k ≤ m} C(m, k) G_k = 0` for every `m`. -/
theorem genocchi_star (m : ℕ) :
    genocchi m + (-1) ^ m * ∑ k ∈ range (m + 1), (m.choose k : ℚ) * genocchi k = 0 := by
  have h := genocchi_rec m
  rcases Nat.even_or_odd m with he | ho
  · have hm1 : m ≠ 1 := by rintro rfl; exact (Nat.not_even_one he)
    rw [ite_eq_right hm1] at h
    rw [he.neg_one_pow]
    linarith
  · rw [ho.neg_one_pow]
    by_cases hm1 : m = 1
    · subst hm1
      rw [ite_eq_left rfl, genocchi_one] at h
      rw [genocchi_one]
      linarith
    · have hlt : 1 < m := by
        rcases ho with ⟨r, rfl⟩
        omega
      rw [ite_eq_right hm1, genocchi_odd ho hlt] at h
      rw [genocchi_odd ho hlt]
      linarith

/-! ## The linearised law over a `ℚ`-algebra -/

section Linear

variable {B : Type*} [CommRing B] [Algebra ℚ B]

/-- `1 / (1 + a X)`. -/
noncomputable def W0 (a : B) : B⟦X⟧ := mk fun n => (-a) ^ n

omit [Algebra ℚ B] in
/-- `(1 + a X) W₀ = 1`. -/
theorem W0_mul (a : B) : (1 + C a * X) * W0 a = 1 := by
  ext n
  rw [add_mul, one_mul, mul_assoc, map_add, coeff_C_mul]
  cases n with
  | zero => simp [W0]
  | succ n =>
    rw [coeff_succ_X_mul]
    simp only [W0, coeff_mk, coeff_one, pow_succ]
    rw [ite_eq_right (Nat.succ_ne_zero n)]
    ring

omit [Algebra ℚ B] in
/-- The coefficients of `W₀^(d+1) = (1 + a X)^-(d+1)`: `C(d + m, d) (-a)ᵐ`. -/
theorem coeff_W0_pow (a : B) (d m : ℕ) :
    coeff m (W0 a ^ (d + 1)) = ((d + m).choose d : B) * (-a) ^ m := by
  have hP := mk_add_choose_mul_one_sub_pow_eq_one (S := B) (d := d)
  have h := congrArg (rescale (-a)) hP
  rw [map_mul, map_pow, map_sub, map_one, rescale_X] at h
  have e : (1 - C (-a) * X : B⟦X⟧) = 1 + C a * X := by rw [map_neg]; ring
  rw [e] at h
  have hW : W0 a ^ (d + 1) = rescale (-a) (mk fun n ↦ ((d + n).choose d : B)) := by
    have hW1 := W0_mul a
    calc W0 a ^ (d + 1) = W0 a ^ (d + 1) *
          (rescale (-a) (mk fun n ↦ ((d + n).choose d : B)) * (1 + C a * X) ^ (d + 1)) := by
            rw [h, mul_one]
      _ = rescale (-a) (mk fun n ↦ ((d + n).choose d : B)) * ((1 + C a * X) * W0 a) ^ (d + 1) := by
            rw [mul_pow]
            ring
      _ = _ := by rw [hW1, one_pow, mul_one]
  rw [hW, coeff_rescale, coeff_mk, mul_comm]

omit [Algebra ℚ B] in
/-- `-X / (1 + a X)` can be substituted. -/
theorem hasSubst_phi0 (a : B) : HasSubst (-X * W0 a) :=
  HasSubst.of_constantCoeff_zero' (by simp)

omit [Algebra ℚ B] in
/-- The coefficient of degree `n` of `(1 + a X) f(-X / (1 + a X))` is a finite sum. -/
theorem coeff_T (a : B) (f : B⟦X⟧) (n : ℕ) :
    coeff n ((1 + C a * X) * f.subst (-X * W0 a))
      = ∑ j ∈ range (n + 1), coeff j f * coeff n ((1 + C a * X) * (-X * W0 a) ^ j) := by
  have hs := hasSubst_phi0 a
  set p : B⟦X⟧ := ∑ j ∈ range (n + 1), C (coeff j f) * X ^ j with hp
  have hdvd : X ^ (n + 1) ∣ f - p := by
    rw [X_pow_dvd_iff]
    intro m hm
    rw [map_sub, hp, map_sum]
    simp only [coeff_C_mul_X_pow, Finset.sum_ite_eq, mem_range, hm, ite_true,
      sub_self]
  have hXφ : X ∣ (-X * W0 a : B⟦X⟧) := ⟨-W0 a, by ring⟩
  have h1 : X ^ (n + 1) ∣ (1 + C a * X) * (f.subst (-X * W0 a) - p.subst (-X * W0 a)) := by
    obtain ⟨g, hg⟩ := hdvd
    rw [← substHom_apply hs, ← substHom_apply hs, ← map_sub, hg, map_mul, map_pow, substHom_X]
    exact dvd_mul_of_dvd_right (dvd_mul_of_dvd_left (pow_dvd_pow_of_dvd hXφ _) _) _
  have h2 := X_pow_dvd_iff.mp h1 n (Nat.lt_succ_self n)
  rw [mul_sub, map_sub, sub_eq_zero] at h2
  rw [h2, ← substHom_apply hs, hp]
  simp only [map_sum, map_mul, substHom_C, map_pow, substHom_X, mul_sum]
  refine sum_congr rfl fun j _ => ?_
  have hc : ∀ (c : B) (g : B⟦X⟧), (1 + C a * X) * (C c * g) = C c * ((1 + C a * X) * g) :=
    fun c g => by ring
  rw [hc, coeff_C_mul]

omit [Algebra ℚ B] in
/-- The coefficient of degree `m + 2` of `(1 + a X) (-X / (1 + a X))^(k+2)` is `(-1)ᵏ C(m, k) (-a)^(m-k)`. -/
theorem coeff_T_mon (a : B) (m k : ℕ) (hk : k ≤ m) :
    coeff (m + 2) ((1 + C a * X) * (-X * W0 a) ^ (k + 2))
      = (-1) ^ k * (m.choose k : B) * (-a) ^ (m - k) := by
  have e : (1 + C a * X) * (-X * W0 a) ^ (k + 2)
      = C ((-1) ^ k) * (X ^ (k + 2) * W0 a ^ (k + 1)) := by
    have h := W0_mul a
    rw [map_pow, map_neg, map_one]
    linear_combination ((-1) ^ k * X ^ (k + 2) * W0 a ^ (k + 1)) * h
  rw [e, coeff_C_mul, coeff_X_pow_mul', ite_eq_left (show k + 2 ≤ m + 2 by omega), coeff_W0_pow]
  have e2 : m + 2 - (k + 2) = m - k := by omega
  have e3 : k + (m - k) = m := by omega
  rw [e2, e3, mul_assoc]

/-- The linear part: `δ = X³ + Σ_{n ≥ 2} G_{2n-2} a^{2n-3} X^{2n}`, written with all coefficients:
the coefficient of degree `j ≥ 2` is `G_{j-2} a^{j-3}`. -/
noncomputable def delta (a : B) : B⟦X⟧ :=
  mk fun n => if n < 2 then 0 else algebraMap ℚ B (genocchi (n - 2)) * a ^ (n - 3)

/-- The coefficient of degree `k + 2` of `δ` is `G_k a^(k-1)`. -/
theorem coeff_delta_add_two (a : B) (k : ℕ) :
    coeff (k + 2) (delta a) = algebraMap ℚ B (genocchi k) * a ^ (k - 1) := by
  simp only [delta, coeff_mk]
  rw [ite_eq_right (show ¬ (k + 2 < 2) by omega), show k + 2 - 2 = k by omega,
    show k + 2 - 3 = k - 1 by omega]

/-- One term of the coefficient of `(1 + a X) δ(-X / (1 + a X))`: all of them carry `a^(m-1)`. -/
theorem term_eq (a : B) (m k : ℕ) (hk : k ≤ m) :
    algebraMap ℚ B (genocchi k) * a ^ (k - 1) * ((-1) ^ k * (m.choose k : B) * (-a) ^ (m - k))
      = algebraMap ℚ B ((-1) ^ m * ((m.choose k : ℚ) * genocchi k)) * a ^ (m - 1) := by
  rcases Nat.eq_zero_or_pos k with rfl | hpos
  · simp [genocchi_zero]
  · obtain ⟨k', rfl⟩ : ∃ k', k = k' + 1 := ⟨k - 1, by omega⟩
    obtain ⟨r, rfl⟩ : ∃ r, m = k' + 1 + r := ⟨m - (k' + 1), by omega⟩
    have e1 : k' + 1 - 1 = k' := by omega
    have e2 : k' + 1 + r - (k' + 1) = r := by omega
    have e3 : k' + 1 + r - 1 = k' + r := by omega
    rw [e1, e2, e3]
    simp only [map_mul, map_pow, map_neg, map_one, map_natCast, neg_pow (a := a)]
    ring

/-- **The linearised law (`**`)**: `δ(X) + (1 + a X) δ(-X / (1 + a X)) = 0`. -/
theorem delta_star (a : B) :
    delta a + (1 + C a * X) * (delta a).subst (-X * W0 a) = 0 := by
  ext n
  rw [map_add, coeff_T, map_zero]
  rcases n with _ | _ | m
  · simp [delta]
  · simp [delta, sum_range_succ]
  · have h0 : coeff 0 (delta a) = 0 := by simp [delta]
    have h1 : coeff 1 (delta a) = 0 := by simp [delta]
    rw [sum_range_succ', sum_range_succ']
    simp only [zero_add, h0, h1, zero_mul, add_zero]
    have hs : ∑ k ∈ range (m + 1), coeff (k + 1 + 1) (delta a)
          * coeff (m + 2) ((1 + C a * X) * (-X * W0 a) ^ (k + 1 + 1))
        = algebraMap ℚ B ((-1) ^ m * ∑ k ∈ range (m + 1), (m.choose k : ℚ) * genocchi k)
          * a ^ (m - 1) := by
      rw [mul_sum, map_sum, sum_mul]
      refine sum_congr rfl fun k hk => ?_
      have hk' : k ≤ m := Nat.lt_succ_iff.mp (mem_range.mp hk)
      rw [show k + 1 + 1 = k + 2 from rfl, coeff_delta_add_two, coeff_T_mon a m k hk',
        term_eq a m k hk']
    have e : m + 1 + 1 = m + 2 := rfl
    rw [e, hs, coeff_delta_add_two, ← add_mul, ← map_add, genocchi_star, map_zero, zero_mul]

end Linear

/-! ## The dual numbers over `ℚ[a]` -/

local notation "𝒫" => Polynomial ℚ
local notation "𝒜" => TrivSqZeroExt 𝒫 𝒫

/-- The inclusion `ℚ[a] → ℚ[a][ε]`. -/
noncomputable def ι : 𝒫 →+* 𝒜 := TrivSqZeroExt.inlHom 𝒫 𝒫

/-- The ring endomorphism of `ℚ[a][ε]` that kills `ε`. -/
noncomputable def π : 𝒜 →+* 𝒜 := ι.comp (TrivSqZeroExt.fstHom 𝒫 𝒫 𝒫).toRingHom

/-- `ε`, with `ε² = 0`. -/
noncomputable def ε : 𝒜 := TrivSqZeroExt.inr 1

/-- `ε x = ε π(x)`: multiplying by `ε` forgets the `ε`-part. -/
theorem eps_mul (x : 𝒜) : ε * x = ε * π x := by
  ext <;> simp [ε, π, ι]

/-- `ε² = 0`. -/
theorem eps_sq : ε * ε = 0 := by
  ext <;> simp [ε]

/-- `π` fixes `ℚ[a]`. -/
theorem π_ι (b : 𝒫) : π (ι b) = ι b := by
  simp [π, ι]

/-- `π ε = 0`. -/
theorem π_eps : π ε = 0 := by
  simp [π, ι, ε]

/-- The `ε`-part of `ε b` is `b`. -/
theorem snd_eps_mul (b : 𝒫) : (ε * ι b).snd = b := by
  simp [ε, ι]

/-- In `ℚ[a][ε]`, `2` is not a zero divisor. -/
theorem two_torsion (r : 𝒜) (h : 2 * r = 0) : r = 0 := by
  rw [two_mul] at h
  have hf := congrArg TrivSqZeroExt.fst h
  have hs := congrArg TrivSqZeroExt.snd h
  simp only [TrivSqZeroExt.fst_add, TrivSqZeroExt.snd_add, TrivSqZeroExt.fst_zero,
    TrivSqZeroExt.snd_zero] at hf hs
  refine TrivSqZeroExt.ext ?_ ?_
  · simpa using add_self_eq_zero.mp hf
  · simpa using add_self_eq_zero.mp hs

/-- `ε f = ε π(f)` for power series. -/
theorem series_eps_mul (f : 𝒜⟦X⟧) : C ε * f = C ε * map π f := by
  refine PowerSeries.ext fun n => ?_
  simp only [coeff_C_mul, coeff_map]
  exact eps_mul _

/-- The variable `a` of `ℚ[a]`. -/
noncomputable def aa : 𝒫 := Polynomial.X

/-- `D = 1 + a X + ε δ`. -/
noncomputable def Dd : 𝒜⟦X⟧ := 1 + C (ι aa) * X + C ε * map ι (delta aa)

/-- Its inverse `W₀ - ε δ W₀²`. -/
noncomputable def Wd : 𝒜⟦X⟧ :=
  map ι (W0 aa) - C ε * map ι (delta aa) * map ι (W0 aa) ^ 2

/-- `(1 + a X) W₀ = 1` over `ℚ[a][ε]`. -/
theorem W0_mul_map : (1 + C (ι aa) * X) * map ι (W0 aa) = 1 := by
  have h := congrArg (map ι) (W0_mul aa)
  rwa [map_mul, map_add, map_one, map_mul, map_C, map_X] at h

/-- `ε² = 0` in the power series. -/
theorem Ceps_sq : C ε * C ε = (0 : 𝒜⟦X⟧) := by
  rw [← map_mul, eps_sq, map_zero]

/-- `(D₀ + ε δ)(W₀ - ε δ W₀²) = 1`. -/
theorem Dd_mul_Wd : Dd * Wd = 1 := by
  have h1 := W0_mul_map
  have h2 := Ceps_sq
  unfold Dd Wd
  linear_combination (1 - C ε * map ι (delta aa) * map ι (W0 aa)) * h1
    - map ι (delta aa) ^ 2 * map ι (W0 aa) ^ 2 * h2

/-- Killing `ε` in `1 / D` gives `W₀`. -/
theorem map_pi_Wd : map π Wd = map ι (W0 aa) := by
  have hW : map π (map ι (W0 aa)) = map ι (W0 aa) := by
    refine PowerSeries.ext fun n => ?_
    simp only [coeff_map]
    exact π_ι _
  unfold Wd
  rw [map_sub, map_mul, map_mul, map_pow, map_C, π_eps, map_zero, zero_mul, zero_mul, sub_zero, hW]

/-- **The solution `1 + a u + ε δ`.** It satisfies the law `D(u) · D(-u / D(u)) = 1` over `ℚ[a][ε]`. -/
theorem law_Dd : Law (unitOf Dd_mul_Wd) := by
  show Dd * Dd.subst (-X * Wd) = 1
  have hs : HasSubst (-X * Wd) := HasSubst.of_constantCoeff_zero' (by simp)
  have hδ : map π (map ι (delta aa)) = map ι (delta aa) := by
    refine PowerSeries.ext fun n => ?_
    simp only [coeff_map]
    exact π_ι _
  have hφ : map π (-X * Wd) = -X * map ι (W0 aa) := by
    rw [map_mul, map_neg, map_X, map_pi_Wd]
  have hS : C ε * (map ι (delta aa)).subst (-X * Wd)
      = C ε * map ι ((delta aa).subst (-X * W0 aa)) := by
    have e1 : map π ((map ι (delta aa)).subst (-X * Wd))
        = (map π (map ι (delta aa))).subst (map π (-X * Wd)) := PowerSeries.map_subst hs _
    have e2 : map ι ((delta aa).subst (-X * W0 aa))
        = (map ι (delta aa)).subst (map ι (-X * W0 aa)) := PowerSeries.map_subst (hasSubst_phi0 aa) _
    have e3 : map ι (-X * W0 aa) = -X * map ι (W0 aa) := by rw [map_mul, map_neg, map_X]
    rw [series_eps_mul, e1, hδ, hφ, e2, e3]
  have h3 := congrArg (map ι) (delta_star aa)
  rw [map_add, map_mul, map_add, map_one, map_mul, map_C, map_X, map_zero] at h3
  have hsub : Dd.subst (-X * Wd) = 1 + C (ι aa) * (-X * Wd)
      + C ε * map ι ((delta aa).subst (-X * W0 aa)) := by
    rw [← hS, ← substHom_apply hs, ← substHom_apply hs]
    unfold Dd
    rw [map_add, map_add, map_one, map_mul, map_mul, substHom_C, substHom_C, substHom_X]
  rw [hsub]
  have h1 := W0_mul_map
  have h2 := Ceps_sq
  unfold Dd Wd
  linear_combination
    (-(C (ι aa)) * X + C (ι aa) * X * C ε * map ι (delta aa) * map ι (W0 aa)) * h1 + C ε * h3
    + (C (ι aa) * X * map ι (delta aa) ^ 2 * map ι (W0 aa) ^ 2
      + map ι (delta aa) * map ι ((delta aa).subst (-X * W0 aa))) * h2

/-- `D = 1 + O(u)`. -/
theorem constantCoeff_Dd : constantCoeff (unitOf Dd_mul_Wd : 𝒜⟦X⟧) = 1 := by
  show constantCoeff Dd = 1
  have h : constantCoeff (map ι (delta aa)) = 0 := by
    rw [← coeff_zero_eq_constantCoeff_apply, coeff_map]
    simp [delta]
  unfold Dd
  simp [h]

/-- From degree 2 on, the coefficients of `D` are `ε` times those of `δ`. -/
theorem coeff_Dd (j : ℕ) (hj : 2 ≤ j) : coeff j Dd = ε * ι (coeff j (delta aa)) := by
  unfold Dd
  rw [map_add, map_add, coeff_one, ite_eq_right (show ¬ (j = 0) by omega), coeff_C_mul, coeff_X,
    ite_eq_right (show ¬ (j = 1) by omega), mul_zero, coeff_C_mul, coeff_map]
  simp

/-- The evaluation `x₀ ↦ a`, `x₁ ↦ ε`, `xₘ ↦ 0` for `m ≥ 2`. -/
noncomputable def evalA : MvPolynomial ℕ ℤ →+* 𝒜 :=
  MvPolynomial.eval₂Hom (Int.castRingHom 𝒜) fun m => if m = 0 then ι aa else if m = 1 then ε else 0

/-- The odd coefficients of `D` are `d₁ = a`, `d₃ = ε`, `d₂ₘ₊₁ = 0` for `m ≥ 2`. -/
theorem evalA_X (m : ℕ) : evalA (MvPolynomial.X m) = coeff (2 * m + 1) Dd := by
  rw [evalA, MvPolynomial.eval₂Hom_X']
  match m with
  | 0 =>
    unfold Dd
    simp [delta]
  | 1 =>
    rw [ite_eq_right (show ¬ (1 = 0) by omega), ite_eq_left rfl, coeff_Dd (2 * 1 + 1) (by omega)]
    have h : coeff (2 * 1 + 1) (delta aa) = 1 := by
      simp only [delta, coeff_mk]
      rw [ite_eq_right (show ¬ (2 * 1 + 1 < 2) by omega)]
      norm_num [genocchi_one]
    rw [h, map_one, mul_one]
  | m + 2 =>
    rw [ite_eq_right (show ¬ (m + 2 = 0) by omega), ite_eq_right (show ¬ (m + 2 = 1) by omega),
      coeff_Dd (2 * (m + 2) + 1) (by omega)]
    have h : coeff (2 * (m + 2) + 1) (delta aa) = 0 := by
      simp only [delta, coeff_mk]
      rw [ite_eq_right (show ¬ (2 * (m + 2) + 1 < 2) by omega), show 2 * (m + 2) + 1 - 2 = 2 * m + 3 by omega,
        genocchi_odd ⟨m + 1, by omega⟩ (by omega), map_zero, zero_mul]
    rw [h, map_zero, mul_zero]

/-- Reading off coefficients: the `ε`-part of `evalA p` is `Σ_k c(k, 1) aᵏ` and its `ε`-free part is
`Σ_k c(k, 0) aᵏ`, where `c(k, j)` is the coefficient of `x₀ᵏ x₁ʲ` in `p`. -/
theorem coeff_evalA (p : MvPolynomial ℕ ℤ) : ∀ k : ℕ,
    (evalA p).snd.coeff k
        = ((MvPolynomial.coeff (Finsupp.single 0 k + Finsupp.single 1 1) p : ℤ) : ℚ) ∧
      (evalA p).fst.coeff k = ((MvPolynomial.coeff (Finsupp.single 0 k) p : ℤ) : ℚ) := by
  induction p using MvPolynomial.induction_on with
  | C c =>
    intro k
    rw [evalA, MvPolynomial.eval₂Hom_C, eq_intCast, TrivSqZeroExt.snd_intCast,
      TrivSqZeroExt.fst_intCast, ← map_intCast (Polynomial.C (R := ℚ)), Polynomial.coeff_C,
      MvPolynomial.coeff_C, MvPolynomial.coeff_C]
    have h1 : (0 : ℕ →₀ ℕ) ≠ Finsupp.single 0 k + Finsupp.single 1 1 := by
      intro h
      have := congrArg (fun f : ℕ →₀ ℕ => f 1) h
      simp at this
    refine ⟨by simp [ite_eq_right h1], ?_⟩
    by_cases hk : k = 0
    · subst hk
      simp
    · have h2 : (0 : ℕ →₀ ℕ) ≠ Finsupp.single 0 k := by
        intro h
        have := congrArg (fun f : ℕ →₀ ℕ => f 0) h
        simp only [Finsupp.coe_zero, Pi.zero_apply, Finsupp.single_eq_same] at this
        omega
      simp [hk, h2]
  | add p q hp hq =>
    intro k
    obtain ⟨hp1, hp2⟩ := hp k
    obtain ⟨hq1, hq2⟩ := hq k
    refine ⟨?_, ?_⟩ <;> simp only [map_add, TrivSqZeroExt.snd_add, TrivSqZeroExt.fst_add,
      Polynomial.coeff_add, MvPolynomial.coeff_add, Int.cast_add, hp1, hp2, hq1, hq2]
  | mul_X p i hp =>
    intro k
    rw [map_mul, evalA, MvPolynomial.eval₂Hom_X', ← evalA]
    match i with
    | 0 =>
      rw [ite_eq_left rfl]
      have hf : (evalA p * ι aa).fst = (evalA p).fst * Polynomial.X := by
        simp [ι, aa]
      have hs : (evalA p * ι aa).snd = (evalA p).snd * Polynomial.X := by
        simp [ι, aa, mul_comm]
      rw [hf, hs]
      rcases k with _ | k
      · have n1 : (0 : ℕ) ∉ (Finsupp.single 0 0 + Finsupp.single 1 1).support := by simp
        have n2 : (0 : ℕ) ∉ (Finsupp.single 0 0 : ℕ →₀ ℕ).support := by simp
        rw [Polynomial.coeff_mul_X_zero, Polynomial.coeff_mul_X_zero, MvPolynomial.coeff_mul_X',
          MvPolynomial.coeff_mul_X', ite_eq_right n1, ite_eq_right n2]
        simp
      · rw [Polynomial.coeff_mul_X, Polynomial.coeff_mul_X]
        have e1 : Finsupp.single 0 (k + 1) + Finsupp.single 1 1
            = (Finsupp.single 0 k + Finsupp.single 1 1) + Finsupp.single 0 1 := by
          rw [add_right_comm, ← Finsupp.single_add]
        have e2 : Finsupp.single 0 (k + 1) = Finsupp.single 0 k + Finsupp.single 0 1 := by
          rw [← Finsupp.single_add]
        rw [e1, e2, MvPolynomial.coeff_mul_X, MvPolynomial.coeff_mul_X]
        exact hp k
    | 1 =>
      rw [ite_eq_right (show ¬ (1 = 0) by omega), ite_eq_left rfl]
      have hf : (evalA p * ε).fst = 0 := by simp [ε]
      have hs : (evalA p * ε).snd = (evalA p).fst := by simp [ε]
      have n1 : (1 : ℕ) ∉ (Finsupp.single 0 k : ℕ →₀ ℕ).support := by simp
      rw [hf, hs, MvPolynomial.coeff_mul_X, MvPolynomial.coeff_mul_X', ite_eq_right n1]
      exact ⟨(hp k).2, by simp⟩
    | i + 2 =>
      have n1 : (i + 2 : ℕ) ∉ (Finsupp.single 0 k + Finsupp.single 1 1).support := by
        simp
      have n2 : (i + 2 : ℕ) ∉ (Finsupp.single 0 k : ℕ →₀ ℕ).support := by
        simp
      rw [ite_eq_right (show ¬ (i + 2 = 0) by omega), ite_eq_right (show ¬ (i + 2 = 1) by omega), mul_zero,
        MvPolynomial.coeff_mul_X', MvPolynomial.coeff_mul_X', ite_eq_right n1, ite_eq_right n2]
      simp

/-- **The part of `E n` linear in `x₁`.** For `n ≥ 1` the coefficient of `x₀ᵏ x₁` in `E n` is `G₂ₙ₋₂` for
`k = 2n - 3` and `0` otherwise. -/
theorem E_coeff_linear (n : ℕ) (hn : 1 ≤ n) (k : ℕ) :
    ((MvPolynomial.coeff (Finsupp.single 0 k + Finsupp.single 1 1) (E n) : ℤ) : ℚ)
      = if k = 2 * n - 3 then genocchi (2 * n - 2) else 0 := by
  have h := even_coeff_eq_map two_torsion (unitOf Dd_mul_Wd) constantCoeff_Dd law_Dd evalA evalA_X n
  rw [unitOf_val, coeff_Dd (2 * n) (by omega)] at h
  have h2 := congrArg (fun x : 𝒜 => x.snd.coeff k) h
  simp only [snd_eps_mul] at h2
  rw [← (coeff_evalA (E n) k).1, ← h2]
  simp only [delta, coeff_mk]
  rw [ite_eq_right (show ¬ (2 * n < 2) by omega), Polynomial.algebraMap_eq, aa, Polynomial.coeff_C_mul_X_pow]

/-- **Open item O3.** For every `n ≥ 2`, the coefficient of `x₀^(2n-3) x₁` (that is, of `d₁^(2n-3) d₃`) in the
polynomial `E n` that gives `d₂ₙ` is the Genocchi number `G₂ₙ₋₂`. -/
theorem genocchi_coeff (n : ℕ) (hn : 2 ≤ n) :
    ((MvPolynomial.coeff (Finsupp.single 0 (2 * n - 3) + Finsupp.single 1 1) (E n) : ℤ) : ℚ)
      = genocchi (2 * n - 2) := by
  rw [E_coeff_linear n (by omega), ite_eq_left rfl]


/-- **The recursion determines the sequence**: a sequence with `Σ_{k ≤ n} C(n, k) g_k + gₙ = 2 [n = 1]` for every
`n` is the Genocchi sequence. -/
theorem genocchi_unique (g : ℕ → ℚ)
    (hg : ∀ n, ∑ k ∈ range (n + 1), (n.choose k : ℚ) * g k + g n = if n = 1 then 2 else 0) (n : ℕ) :
    g n = genocchi n := by
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    have h1 := hg n
    have h2 := genocchi_rec n
    rw [sum_range_succ, Nat.choose_self, Nat.cast_one, one_mul] at h1 h2
    have hs : ∑ k ∈ range n, (n.choose k : ℚ) * g k = ∑ k ∈ range n, (n.choose k : ℚ) * genocchi k :=
      sum_congr rfl fun k hk => by rw [ih k (mem_range.mp hk)]
    linarith

/-- The `ε`-free part of `ε b` is `0`. -/
theorem fst_eps_mul (b : 𝒫) : (ε * ι b).fst = 0 := by
  simp [ε, ι]

/-- **No pure power of `x₀`**, again: for `n ≥ 1` the coefficient of `x₀ᵏ` in `E n` is `0`. -/
theorem E_coeff_x0_pow (n : ℕ) (hn : 1 ≤ n) (k : ℕ) :
    MvPolynomial.coeff (Finsupp.single 0 k) (E n) = 0 := by
  have h := even_coeff_eq_map two_torsion (unitOf Dd_mul_Wd) constantCoeff_Dd law_Dd evalA evalA_X n
  rw [unitOf_val, coeff_Dd (2 * n) (by omega)] at h
  have h2 := congrArg (fun x : 𝒜 => x.fst.coeff k) h
  simp only [fst_eps_mul] at h2
  have h3 := (coeff_evalA (E n) k).2
  rw [← h2, Polynomial.coeff_zero] at h3
  exact_mod_cast h3.symm

/-- In particular the coefficient of `x₀^(2n)` in `E n` is `0`. -/
theorem E_coeff_x0_pow_two_mul (n : ℕ) (hn : 1 ≤ n) :
    MvPolynomial.coeff (Finsupp.single 0 (2 * n)) (E n) = 0 :=
  E_coeff_x0_pow n hn (2 * n)

/-! ## Controls -/

/-- **An independent reading for `n = 2`.** `E_low` (from `H61Coefficients.coeff_tower`) gives
`E 2 = -(x₀ x₁)`, whose coefficient of `x₀ x₁` is `-1 = G₂`. -/
theorem genocchi_coeff_two_check :
    MvPolynomial.coeff (Finsupp.single 0 1 + Finsupp.single 1 1) (E 2) = -1 ∧ genocchi 2 = -1 := by
  refine ⟨?_, genocchi_values.2.2.1⟩
  rw [OddDeterminationChecks.E_low.2.1, MvPolynomial.coeff_neg, MvPolynomial.coeff_mul_X]
  simp

/-- **A mutant killed by the theorem**: for `n = 2` the coefficient is not `G₂ + 1`. -/
theorem genocchi_coeff_mutant :
    ((MvPolynomial.coeff (Finsupp.single 0 (2 * 2 - 3) + Finsupp.single 1 1) (E 2) : ℤ) : ℚ)
      ≠ genocchi (2 * 2 - 2) + 1 := by
  rw [genocchi_coeff 2 le_rfl]
  intro h
  linarith

/-- **Another mutant**: the Bernoulli number `B₂ = 1/6` in place of `G₂` fails for `n = 2`. -/
theorem bernoulli_mutant :
    ((MvPolynomial.coeff (Finsupp.single 0 (2 * 2 - 3) + Finsupp.single 1 1) (E 2) : ℤ) : ℚ)
      ≠ bernoulli (2 * 2 - 2) := by
  rw [genocchi_coeff 2 le_rfl, show 2 * 2 - 2 = 2 from rfl, genocchi_values.2.2.1, bernoulli_two]
  norm_num

end DualScale.Elenchus.Autoresearch.GenocchiCoefficient

section AxiomCheck
open DualScale.Elenchus.Autoresearch.GenocchiCoefficient
#print axioms genocchiSeries_eq
#print axioms genocchiSeries_mul
#print axioms genocchi_rec
#print axioms genocchi_odd
#print axioms genocchi_zero
#print axioms genocchi_one
#print axioms genocchi_values
#print axioms genocchi_star
#print axioms W0_mul
#print axioms coeff_W0_pow
#print axioms hasSubst_phi0
#print axioms coeff_T
#print axioms coeff_T_mon
#print axioms coeff_delta_add_two
#print axioms term_eq
#print axioms delta_star
#print axioms eps_mul
#print axioms eps_sq
#print axioms π_ι
#print axioms π_eps
#print axioms snd_eps_mul
#print axioms two_torsion
#print axioms series_eps_mul
#print axioms W0_mul_map
#print axioms Ceps_sq
#print axioms Dd_mul_Wd
#print axioms map_pi_Wd
#print axioms law_Dd
#print axioms constantCoeff_Dd
#print axioms coeff_Dd
#print axioms evalA_X
#print axioms coeff_evalA
#print axioms E_coeff_linear
#print axioms genocchi_coeff
#print axioms genocchi_unique
#print axioms fst_eps_mul
#print axioms E_coeff_x0_pow
#print axioms E_coeff_x0_pow_two_mul
#print axioms genocchi_coeff_two_check
#print axioms genocchi_coeff_mutant
#print axioms bernoulli_mutant
end AxiomCheck
