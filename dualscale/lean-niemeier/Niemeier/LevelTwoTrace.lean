/-
Hypothesis H62 of the autoresearch loop: the coefficients of `1/φ^k`, for
`φ = 2 E₂(x²) - E₂(x)`, at `n` and at `2n`, and the coefficients of `G_k/E₆^k`.
-/
import Niemeier.Congruences
import Mathlib.RingTheory.PowerSeries.Expand

/-!
# H62: the level-2 relations and the trace identities, for every `n` and every `k`

Frozen statement: `docs/elenchus/autoresearch/hypotheses/H62.md` (lost notebook pp. 106, 117,
118). With `Q = E4`, `R = E6` and `φ = 1 + 24 ∑_{k odd} k x^k/(1 - x^k)`, the hypothesis says, for
every `n ≥ 0`:

* (i) `3 [xⁿ](Q/R) + [xⁿ](1/φ) = 4 [x²ⁿ](1/φ)`;
* (ii) `9 [xⁿ](Q²/R²) = [xⁿ](1/φ²) + 8 [x²ⁿ](1/φ²)`;
* (iii) for `k = 3, 4, 5, 6`, `(-1)^k [xⁿ] φ^(-k) + 2^(k+1) [x²ⁿ] φ^(-k) = [xⁿ](G_k/R^k)` with
  `G_k` a polynomial in `Q`, `R` of weight `4k`.

The experiment checked `n ≤ 200`. Here everything is over `ℤ⟦X⟧`, with the series
`TauDerivative.E2`, `E4`, `E6` of `../lean` and no analysis.

## What is proved

* `phi`: `φ = 2 E₂(x²) - E₂(x)`; `coeff_phi`: its coefficient of `xⁿ`, `n ≥ 1`, is 24 times the
  sum of the odd divisors of `n`, which is the series of the statement.
* `level_two_relations`: three relations between `φ`, `E4`, `E6` and `E4(x²)`, `E6(x²)`:
  `E6 = 4 φ³ - 3 E4 φ`, `4 E4(x²) = 5 φ² - E4`, `2 E6(x²) = 3 E4(x²) φ - φ³`.
  Proof: Ramanujan's differential equations for `E₂, E4, E6` (`ram_P`, `ram_Q`, `ram_R` of
  `Niemeier/Congruences.lean`) show that the three differences `A, B, C` satisfy a linear
  system `12 θ(A, B, C) = M (A, B, C)` (`ode_A`, `ode_B`, `ode_C`); `ode_unique` shows that a
  solution with `A₀ = 0` and `B₂ = 0` is zero. The value `B₂ = 0` has to be checked apart,
  because `12 n - 24` vanishes at `n = 2`.
* `trace_identity`: `E6^k · T_k = G_k` for **every** `k`, where
  `T_k = (-1)^k φ^(-k) + 2^(k+1) U(φ^(-k))`, `U(∑ aₙ xⁿ) = ∑ a₂ₙ xⁿ`, and
  `G_0 = 3`, `G_1 = 3 E4`, `G_2 = 9 E4²`, `G_(k+3) = 3 E4 G_(k+2) - 4 E6² G_k`.
  Proof: `-1/φ(x²)`, `2/φ(x)`, `2/φ(-x)` are three distinct roots of
  `E6(x²) z³ - 3 E4(x²) z² + 4 = 0` in the domain `ℤ⟦X⟧` (by the relations above), so their sum is
  `3 E4(x²)/E6(x²)` and their second symmetric function is 0 (`vieta_cubic`); `T_k(x²)` is
  the sum of their `k`-th powers.
* `trace_coeff`: the same for coefficients: for every `k` and `n`,
  `(-1)^k [xⁿ] φ^(-k) + 2^(k+1) [x²ⁿ] φ^(-k) = [xⁿ](G_k · E6^(-k))`.
* `h62_i`, `h62_ii`: (i) and (ii) for every `n`. `G_three`, …, `G_six`: the four polynomials
  found by the experiment, `27 Q³ - 12 R²`, `81 Q⁴ - 48 Q R²`, `243 Q⁵ - 180 Q² R²`,
  `729 Q⁶ - 648 Q³ R² + 48 R⁴`; with `trace_coeff` this is (iii) for every `n`.
* `neg_ctrl_i`: control. (i) with 4 replaced by 2 is false (at `n = 0`).

## What is NOT proved

* That `phi`, `E4`, `E6` are the `q`-expansions of modular forms of level 2 and 1: not needed,
  not stated. The explanation by the trace from `Γ₀(2)` to level 1 is in
  `docs/elenchus/autoresearch/deep/H62.md`; it is not formalised.
* Whether the identities are in the literature: not checked by a human. No novelty claim.

No custom axiom, no unfinished proof.
-/

open PowerSeries

namespace DualScale.Niemeier.LevelTwo

open DualScale.Elenchus.Autoresearch
open DualScale.Elenchus.Autoresearch.Tau691
open DualScale.Niemeier.Ramanujan
open DualScale.Niemeier.Congruences

local notation "θ" => TauDerivative.theta
local notation "E₂" => TauDerivative.E2

/-! ## The substitution `x ↦ x²` and the operator `U` -/

/-- `f(x) ↦ f(x²)`. -/
noncomputable def V : ℤ⟦X⟧ →+* ℤ⟦X⟧ :=
  ((expand 2 two_ne_zero : ℤ⟦X⟧ →ₐ[ℤ] ℤ⟦X⟧) : ℤ⟦X⟧ →+* ℤ⟦X⟧)

lemma V_apply (f : ℤ⟦X⟧) : V f = expand 2 two_ne_zero f := rfl

lemma coeff_V_two_mul (f : ℤ⟦X⟧) (m : ℕ) : coeff (2 * m) (V f) = coeff m f := by
  rw [V_apply]
  exact coeff_expand_mul 2 two_ne_zero f m

lemma coeff_V_odd (f : ℤ⟦X⟧) (m : ℕ) : coeff (2 * m + 1) (V f) = 0 := by
  rw [V_apply]
  exact coeff_expand_of_not_dvd 2 two_ne_zero f (by omega)

lemma coeff_zero_V (f : ℤ⟦X⟧) : coeff 0 (V f) = coeff 0 f := coeff_V_two_mul f 0

lemma coeff_one_V (f : ℤ⟦X⟧) : coeff 1 (V f) = 0 := coeff_V_odd f 0

lemma coeff_two_V (f : ℤ⟦X⟧) : coeff 2 (V f) = coeff 1 f := coeff_V_two_mul f 1

lemma V_C (a : ℤ) : V (C a) = C a := by
  rw [V_apply]
  exact expand_C 2 two_ne_zero a

lemma V_injective : Function.Injective V := by
  intro f g h
  ext m
  rw [← coeff_V_two_mul f m, ← coeff_V_two_mul g m, h]

/-- `θ(f(x²)) = 2 (θf)(x²)`. -/
lemma theta_V (f : ℤ⟦X⟧) : θ (V f) = 2 * V (θ f) := by
  rw [two_mul]
  ext n
  obtain ⟨m, rfl | rfl⟩ := Nat.even_or_odd' n
  · rw [TauDerivative.coeff_theta, map_add, coeff_V_two_mul, coeff_V_two_mul,
      TauDerivative.coeff_theta]
    push_cast
    ring
  · rw [TauDerivative.coeff_theta, map_add, coeff_V_odd, coeff_V_odd]
    simp

/-- A series in `x²` is even. -/
lemma rescale_V (f : ℤ⟦X⟧) : rescale (-1 : ℤ) (V f) = V f := by
  ext n
  obtain ⟨m, rfl | rfl⟩ := Nat.even_or_odd' n
  · rw [coeff_rescale, pow_mul, neg_one_sq, one_pow, one_mul]
  · rw [coeff_rescale, coeff_V_odd, mul_zero]

/-- `U(∑ aₙ xⁿ) = ∑ a₂ₙ xⁿ`. -/
noncomputable def U (f : ℤ⟦X⟧) : ℤ⟦X⟧ := PowerSeries.mk fun n => coeff (2 * n) f

/-- `2 (U g)(x²) = g(x) + g(-x)`. -/
lemma V_U_add (g : ℤ⟦X⟧) : V (U g) + V (U g) = g + rescale (-1 : ℤ) g := by
  ext n
  obtain ⟨m, rfl | rfl⟩ := Nat.even_or_odd' n
  · rw [map_add, map_add, coeff_V_two_mul, U, coeff_mk, coeff_rescale, pow_mul, neg_one_sq,
      one_pow, one_mul]
  · rw [map_add, map_add, coeff_V_odd, coeff_rescale, pow_succ, pow_mul, neg_one_sq, one_pow]
    ring

/-! ## Coefficients of small index -/

lemma coeff_zero_mul' (f g : ℤ⟦X⟧) : coeff 0 (f * g) = coeff 0 f * coeff 0 g := by
  rw [coeff_mul, Finset.Nat.antidiagonal_zero, Finset.sum_singleton]

lemma coeff_one_mul' (f g : ℤ⟦X⟧) :
    coeff 1 (f * g) = coeff 0 f * coeff 1 g + coeff 1 f * coeff 0 g := by
  rw [coeff_mul, show (Finset.HasAntidiagonal.antidiagonal 1 : Finset (ℕ × ℕ)) = {(0, 1), (1, 0)} by decide,
    Finset.sum_pair (by decide)]

lemma coeff_two_mul' (f g : ℤ⟦X⟧) :
    coeff 2 (f * g) = coeff 0 f * coeff 2 g + coeff 1 f * coeff 1 g + coeff 2 f * coeff 0 g := by
  rw [coeff_mul, show (Finset.HasAntidiagonal.antidiagonal 2 : Finset (ℕ × ℕ)) =
      {(0, 2), (1, 1), (2, 0)} by decide,
    Finset.sum_insert (by decide), Finset.sum_pair (by decide)]
  ring

lemma coeff_E2 (n : ℕ) :
    coeff n E₂ = (if n = 0 then 1 else 0) - 24 * ((ArithmeticFunction.sigma 1 n : ℕ) : ℤ) := by
  rw [TauDerivative.E2, map_sub, coeff_zsmul', coeff_sigmaSeries, coeff_one, smul_eq_mul]

lemma coeff_E4 (n : ℕ) :
    coeff n E4 = (if n = 0 then 1 else 0) + 240 * ((ArithmeticFunction.sigma 3 n : ℕ) : ℤ) := by
  rw [E4, map_add, coeff_zsmul', coeff_sigmaSeries, coeff_one, smul_eq_mul]

lemma coeff_E6 (n : ℕ) :
    coeff n E6 = (if n = 0 then 1 else 0) - 504 * ((ArithmeticFunction.sigma 5 n : ℕ) : ℤ) := by
  rw [E6, map_sub, coeff_zsmul', coeff_sigmaSeries, coeff_one, smul_eq_mul]

lemma E2_c0 : coeff 0 E₂ = 1 := by rw [coeff_E2]; simp
lemma E2_c1 : coeff 1 E₂ = -24 := by rw [coeff_E2, ArithmeticFunction.sigma_one]; norm_num
lemma E2_c2 : coeff 2 E₂ = -72 := by
  rw [coeff_E2, ArithmeticFunction.sigma_apply, Nat.prime_two.divisors,
    Finset.sum_pair (by decide)]
  norm_num
lemma E4_c0 : coeff 0 E4 = 1 := by rw [coeff_E4]; simp
lemma E4_c1 : coeff 1 E4 = 240 := by rw [coeff_E4, ArithmeticFunction.sigma_one]; norm_num
lemma E6_c0 : coeff 0 E6 = 1 := by rw [coeff_E6]; simp
lemma E6_c1 : coeff 1 E6 = -504 := by rw [coeff_E6, ArithmeticFunction.sigma_one]; norm_num

/-! ## The series `φ` -/

/-- `φ = 2 E₂(x²) - E₂(x)`. -/
noncomputable def phi : ℤ⟦X⟧ := 2 * V E₂ - E₂

lemma phi_c0 : coeff 0 phi = 1 := by
  rw [phi, map_sub, coeff_ofNat_mul, coeff_zero_V, E2_c0]; norm_num

lemma phi_c1 : coeff 1 phi = 24 := by
  rw [phi, map_sub, coeff_ofNat_mul, coeff_one_V, E2_c1]; norm_num

lemma phi_c2 : coeff 2 phi = 24 := by
  rw [phi, map_sub, coeff_ofNat_mul, coeff_two_V, E2_c1, E2_c2]; norm_num

lemma phi_add_E2 : phi + E₂ = 2 * V E₂ := by rw [phi]; ring

/-- The even divisors of `2m` are the doubles of the divisors of `m`. -/
lemma sum_divisors_two_mul (m : ℕ) (hm : m ≠ 0) :
    ∑ d ∈ (2 * m).divisors, (d : ℤ) =
      ∑ d ∈ (2 * m).divisors.filter (fun d => Odd d), (d : ℤ) + 2 * ∑ e ∈ m.divisors, (e : ℤ) := by
  rw [← Finset.sum_filter_add_sum_filter_not (2 * m).divisors (fun d => Odd d)]
  congr 1
  rw [Finset.mul_sum]
  refine Finset.sum_nbij' (fun d => d / 2) (fun e => 2 * e) ?_ ?_ ?_ ?_ ?_
  · intro d hd
    rw [Finset.mem_filter, Nat.mem_divisors] at hd
    obtain ⟨⟨hdvd, -⟩, hodd⟩ := hd
    obtain ⟨e, rfl⟩ : 2 ∣ d := even_iff_two_dvd.mp (Nat.not_odd_iff_even.mp hodd)
    rw [Nat.mul_div_cancel_left _ (by norm_num), Nat.mem_divisors]
    exact ⟨Nat.dvd_of_mul_dvd_mul_left (by norm_num) hdvd, hm⟩
  · intro e he
    rw [Nat.mem_divisors] at he
    rw [Finset.mem_filter, Nat.mem_divisors]
    exact ⟨⟨Nat.mul_dvd_mul_left 2 he.1, by omega⟩, by simp⟩
  · intro d hd
    rw [Finset.mem_filter] at hd
    obtain ⟨e, rfl⟩ : 2 ∣ d := even_iff_two_dvd.mp (Nat.not_odd_iff_even.mp hd.2)
    simp
  · intro e _
    simp
  · intro d hd
    rw [Finset.mem_filter] at hd
    obtain ⟨e, rfl⟩ : 2 ∣ d := even_iff_two_dvd.mp (Nat.not_odd_iff_even.mp hd.2)
    simp

/-- **`φ = 1 + 24 ∑_{k odd} k x^k/(1 - x^k)`:** for `n ≥ 1` the coefficient of `xⁿ` in `φ` is 24
times the sum of the odd divisors of `n`. -/
theorem coeff_phi (n : ℕ) (hn : n ≠ 0) :
    coeff n phi = 24 * ∑ d ∈ n.divisors.filter (fun d => Odd d), (d : ℤ) := by
  obtain ⟨m, rfl | rfl⟩ := Nat.even_or_odd' n
  · have hm : m ≠ 0 := by
      rintro rfl
      exact hn rfl
    rw [phi, map_sub, coeff_ofNat_mul, coeff_V_two_mul, coeff_E2, coeff_E2,
      ArithmeticFunction.sigma_one_apply, ArithmeticFunction.sigma_one_apply]
    simp only [hm, hn, ↓reduceIte]
    have key := sum_divisors_two_mul m hm
    push_cast
    linarith
  · have hall : (2 * m + 1).divisors.filter (fun d => Odd d) = (2 * m + 1).divisors := by
      apply Finset.filter_true_of_mem
      intro d hd
      exact Odd.of_dvd_nat ⟨m, rfl⟩ (Nat.dvd_of_mem_divisors hd)
    rw [phi, map_sub, coeff_ofNat_mul, coeff_V_odd, coeff_E2,
      ArithmeticFunction.sigma_one_apply, hall]
    simp only [hn, ↓reduceIte]
    push_cast
    ring

/-! ## Ramanujan's differential equations at `x²` -/

lemma ram_P_two : (6 : ℤ⟦X⟧) * θ (V E₂) = V E₂ ^ 2 - V E4 := by
  have h := congrArg V ram_P
  simp only [map_mul, map_sub, map_pow, map_ofNat] at h
  rw [theta_V]
  linear_combination h

lemma ram_Q_two : (3 : ℤ⟦X⟧) * θ (V E4) = (phi + E₂) * V E4 - 2 * V E6 := by
  have h := congrArg V ram_Q
  simp only [map_mul, map_sub, map_ofNat] at h
  rw [theta_V, phi_add_E2]
  linear_combination 2 * h

lemma ram_R_two : (2 : ℤ⟦X⟧) * θ (V E6) = (phi + E₂) * V E6 - 2 * V E4 ^ 2 := by
  have h := congrArg V ram_R
  simp only [map_mul, map_sub, map_pow, map_ofNat] at h
  rw [theta_V, phi_add_E2]
  linear_combination 2 * h

lemma theta_phi : (12 : ℤ⟦X⟧) * θ phi = phi ^ 2 + 2 * phi * E₂ - 4 * V E4 + E4 := by
  have h : θ phi = 2 * θ (V E₂) - θ E₂ := by
    rw [phi, TauDerivative.theta_sub, theta_ofNat_mul]
  rw [h, phi]
  linear_combination 4 * ram_P_two - ram_P

/-! ## The three relations -/

/-- `A = 4 φ³ - 3 E4 φ - E6`. -/
noncomputable def relA : ℤ⟦X⟧ := 4 * phi ^ 3 - 3 * (E4 * phi) - E6

/-- `B = φ³ - 3 E4(x²) φ + 2 E6(x²)`. -/
noncomputable def relB : ℤ⟦X⟧ := phi ^ 3 - 3 * (V E4 * phi) + 2 * V E6

/-- `C = 5 φ² - E4 - 4 E4(x²)`. -/
noncomputable def relC : ℤ⟦X⟧ := 5 * phi ^ 2 - E4 - 4 * V E4

lemma ode_A : (12 : ℤ⟦X⟧) * θ relA =
    (6 * E₂ - 12 * phi) * relA + (12 * phi ^ 2 - 3 * E4) * relC := by
  have h : θ relA = 4 * (3 * phi ^ 2 * θ phi) - 3 * (θ E4 * phi + E4 * θ phi) - θ E6 := by
    rw [relA, TauDerivative.theta_sub, TauDerivative.theta_sub, theta_ofNat_mul, theta_ofNat_mul,
      TauDerivative.theta_cube, TauDerivative.theta_mul]
  rw [h, relA, relC]
  linear_combination (12 * phi ^ 2 - 3 * E4) * theta_phi - 12 * phi * ram_Q - 6 * ram_R

lemma ode_B : (12 : ℤ⟦X⟧) * θ relB =
    (6 * E₂ + 18 * phi) * relB + (-3 * phi ^ 2 + 3 * V E4) * relC := by
  have h : θ relB =
      3 * phi ^ 2 * θ phi - 3 * (θ (V E4) * phi + V E4 * θ phi) + 2 * θ (V E6) := by
    rw [relB, TauDerivative.theta_add, TauDerivative.theta_sub, theta_ofNat_mul, theta_ofNat_mul,
      TauDerivative.theta_cube, TauDerivative.theta_mul]
  rw [h, relB, relC]
  linear_combination (3 * phi ^ 2 - 3 * V E4) * theta_phi - 12 * phi * ram_Q_two + 12 * ram_R_two

lemma ode_C : (12 : ℤ⟦X⟧) * θ relC =
    -4 * relA + 16 * relB + (4 * E₂ + 2 * phi) * relC := by
  have h : θ relC = 5 * (2 * phi * θ phi) - θ E4 - 4 * θ (V E4) := by
    rw [relC, TauDerivative.theta_sub, TauDerivative.theta_sub, theta_ofNat_mul, theta_ofNat_mul,
      TauDerivative.theta_sq]
  rw [h, relA, relB, relC]
  linear_combination 10 * phi * theta_phi - 4 * ram_Q - 16 * ram_Q_two

/-- If the coefficients of `f` of index below `n` vanish, the coefficient of index `n` of `u f`
is `u₀ fₙ`. -/
lemma coeff_mul_of_lower_zero (u f : ℤ⟦X⟧) (n : ℕ) (h : ∀ j < n, coeff j f = 0) :
    coeff n (u * f) = coeff 0 u * coeff n f := by
  rw [coeff_mul, Finset.sum_eq_single (0, n)]
  · rintro ⟨i, j⟩ hij hne
    have hsum : i + j = n := Finset.HasAntidiagonal.mem_antidiagonal.mp hij
    have hj : j < n := by
      rcases Nat.eq_zero_or_pos i with hi | hi
      · exfalso
        apply hne
        subst hi
        rw [zero_add] at hsum
        rw [hsum]
      · omega
    show coeff i u * coeff j f = 0
    rw [h j hj, mul_zero]
  · intro h'
    exact absurd (Finset.HasAntidiagonal.mem_antidiagonal.mpr (zero_add n)) h'

/-- **Uniqueness for the linear system.** A solution of
`12 θa = u₁ a + u₂ c`, `12 θb = v₁ b + v₂ c`, `12 θc = -4 a + 16 b + w c`, with constant terms
`-6, 9, 24, 0, 6` for `u₁, u₂, v₁, v₂, w`, with `a₀ = 0` and `b₂ = 0`, is zero. The two
conditions cannot be dropped: the matrix of constant terms has the eigenvalues `0` (twice) and
`24 = 12 · 2`. -/
theorem ode_unique (a b c u₁ u₂ v₁ v₂ w : ℤ⟦X⟧)
    (hu₁ : coeff 0 u₁ = -6) (hu₂ : coeff 0 u₂ = 9) (hv₁ : coeff 0 v₁ = 24)
    (hv₂ : coeff 0 v₂ = 0) (hw : coeff 0 w = 6)
    (ha : (12 : ℤ⟦X⟧) * θ a = u₁ * a + u₂ * c)
    (hb : (12 : ℤ⟦X⟧) * θ b = v₁ * b + v₂ * c)
    (hc : (12 : ℤ⟦X⟧) * θ c = -4 * a + 16 * b + w * c)
    (a0 : coeff 0 a = 0) (b2 : coeff 2 b = 0) :
    a = 0 ∧ b = 0 ∧ c = 0 := by
  have key : ∀ n : ℕ, coeff n a = 0 ∧ coeff n b = 0 ∧ coeff n c = 0 := by
    intro n
    induction n using Nat.strong_induction_on with
    | _ n ih =>
      have la : ∀ j < n, coeff j a = 0 := fun j hj => (ih j hj).1
      have lb : ∀ j < n, coeff j b = 0 := fun j hj => (ih j hj).2.1
      have lc : ∀ j < n, coeff j c = 0 := fun j hj => (ih j hj).2.2
      have h1 := congrArg (coeff n) ha
      have h2 := congrArg (coeff n) hb
      have h3 := congrArg (coeff n) hc
      rw [coeff_ofNat_mul, TauDerivative.coeff_theta, map_add, coeff_mul_of_lower_zero _ _ _ la,
        coeff_mul_of_lower_zero _ _ _ lc, hu₁, hu₂] at h1
      rw [coeff_ofNat_mul, TauDerivative.coeff_theta, map_add, coeff_mul_of_lower_zero _ _ _ lb,
        coeff_mul_of_lower_zero _ _ _ lc, hv₁, hv₂] at h2
      rw [coeff_ofNat_mul, TauDerivative.coeff_theta, map_add, map_add, neg_mul, map_neg,
        coeff_ofNat_mul, coeff_ofNat_mul, coeff_mul_of_lower_zero _ _ _ lc, hw] at h3
      have hbn : coeff n b = 0 := by
        by_cases hn2 : n = 2
        · rw [hn2]
          exact b2
        · have h : (12 * (n : ℤ) - 24) * coeff n b = 0 := by linear_combination h2
          rcases mul_eq_zero.mp h with h' | h'
          · exfalso
            apply hn2
            have : (n : ℤ) = 2 := by linarith
            exact_mod_cast this
          · exact h'
      have han : coeff n a = 0 := by
        by_cases hn0 : n = 0
        · rw [hn0]
          exact a0
        · have h : 144 * (n : ℤ) ^ 2 * coeff n a = 0 := by
            rw [hbn] at h3
            linear_combination (12 * (n : ℤ) - 6) * h1 + 9 * h3
          rcases mul_eq_zero.mp h with h' | h'
          · exfalso
            apply hn0
            have h0 : (n : ℤ) ^ 2 = 0 := by linarith
            exact_mod_cast pow_eq_zero_iff (two_ne_zero) |>.mp h0
          · exact h'
      have hcn : coeff n c = 0 := by
        rw [han] at h1
        linarith
      exact ⟨han, hbn, hcn⟩
  refine ⟨?_, ?_, ?_⟩
  · ext n
    rw [(key n).1, map_zero]
  · ext n
    rw [(key n).2.1, map_zero]
  · ext n
    rw [(key n).2.2, map_zero]

lemma relA_c0 : coeff 0 relA = 0 := by
  simp only [relA, map_sub, coeff_ofNat_mul, pow_succ, pow_zero, one_mul, coeff_zero_mul',
    phi_c0, E4_c0, E6_c0]
  norm_num

/-- The coefficient of `x²` in `B`: `1800 - 792 - 1008 = 0`. -/
lemma relB_c2 : coeff 2 relB = 0 := by
  simp only [relB, map_sub, map_add, coeff_ofNat_mul, pow_succ, pow_zero, one_mul,
    coeff_two_mul', coeff_one_mul', coeff_zero_mul', coeff_zero_V, coeff_one_V, coeff_two_V,
    phi_c0, phi_c1, phi_c2, E4_c0, E4_c1, E6_c1]
  norm_num

theorem relations : relA = 0 ∧ relB = 0 ∧ relC = 0 := by
  refine ode_unique relA relB relC _ _ _ _ _ ?_ ?_ ?_ ?_ ?_ ode_A ode_B ode_C relA_c0 relB_c2
  · simp only [map_sub, coeff_ofNat_mul, phi_c0, E2_c0]
    norm_num
  · simp only [map_sub, coeff_ofNat_mul, pow_succ, pow_zero, one_mul, coeff_zero_mul', phi_c0,
      E4_c0]
    norm_num
  · simp only [map_add, coeff_ofNat_mul, phi_c0, E2_c0]
    norm_num
  · simp only [map_add, neg_mul, map_neg, coeff_ofNat_mul, pow_succ, pow_zero, one_mul,
      coeff_zero_mul', coeff_zero_V, phi_c0, E4_c0]
    norm_num
  · simp only [map_add, coeff_ofNat_mul, phi_c0, E2_c0]
    norm_num

/-- **The three level-2 relations**, in `ℤ⟦X⟧`:
`E6 = 4 φ³ - 3 E4 φ`, `4 E4(x²) = 5 φ² - E4`, `2 E6(x²) = 3 E4(x²) φ - φ³`. -/
theorem level_two_relations :
    E6 = 4 * phi ^ 3 - 3 * (E4 * phi) ∧ 4 * V E4 = 5 * phi ^ 2 - E4 ∧
      2 * V E6 = 3 * (V E4 * phi) - phi ^ 3 := by
  obtain ⟨hA, hB, hC⟩ := relations
  rw [relA] at hA
  rw [relB] at hB
  rw [relC] at hC
  exact ⟨by linear_combination -hA, by linear_combination -hC, by linear_combination hB⟩

/-! ## Three roots of a cubic -/

/-- Three distinct roots of `r z³ - 3 q z² + 4 = 0` in a domain, `r ≠ 0`: their sum is `3q/r`
and their second symmetric function is 0. -/
theorem vieta_cubic {D : Type*} [CommRing D] [IsDomain D] {r q z₁ z₂ z₃ : D}
    (h₁ : r * z₁ ^ 3 - 3 * q * z₁ ^ 2 + 4 = 0) (h₂ : r * z₂ ^ 3 - 3 * q * z₂ ^ 2 + 4 = 0)
    (h₃ : r * z₃ ^ 3 - 3 * q * z₃ ^ 2 + 4 = 0)
    (h12 : z₁ ≠ z₂) (h13 : z₁ ≠ z₃) (h23 : z₂ ≠ z₃) (hr : r ≠ 0) :
    r * (z₁ + z₂ + z₃) = 3 * q ∧ z₁ * z₂ + z₁ * z₃ + z₂ * z₃ = 0 := by
  have e12 : r * (z₁ ^ 2 + z₁ * z₂ + z₂ ^ 2) - 3 * q * (z₁ + z₂) = 0 := by
    have h : (z₁ - z₂) * (r * (z₁ ^ 2 + z₁ * z₂ + z₂ ^ 2) - 3 * q * (z₁ + z₂)) = 0 := by
      linear_combination h₁ - h₂
    exact (mul_eq_zero.mp h).resolve_left (sub_ne_zero.mpr h12)
  have e13 : r * (z₁ ^ 2 + z₁ * z₃ + z₃ ^ 2) - 3 * q * (z₁ + z₃) = 0 := by
    have h : (z₁ - z₃) * (r * (z₁ ^ 2 + z₁ * z₃ + z₃ ^ 2) - 3 * q * (z₁ + z₃)) = 0 := by
      linear_combination h₁ - h₃
    exact (mul_eq_zero.mp h).resolve_left (sub_ne_zero.mpr h13)
  have s1 : r * (z₁ + z₂ + z₃) - 3 * q = 0 := by
    have h : (z₂ - z₃) * (r * (z₁ + z₂ + z₃) - 3 * q) = 0 := by
      linear_combination e12 - e13
    exact (mul_eq_zero.mp h).resolve_left (sub_ne_zero.mpr h23)
  have s2 : r * (z₁ * z₂ + z₁ * z₃ + z₂ * z₃) = 0 := by
    linear_combination -e12 + (z₁ + z₂) * s1
  exact ⟨by linear_combination s1, (mul_eq_zero.mp s2).resolve_left hr⟩

/-- `1/φ`. -/
noncomputable def invPhi : ℤ⟦X⟧ := invOfUnit phi 1

/-- `1/E6`. -/
noncomputable def invE6 : ℤ⟦X⟧ := invOfUnit E6 1

lemma phi_mul_invPhi : phi * invPhi = 1 :=
  mul_invOfUnit phi 1 (by rw [Units.val_one, ← coeff_zero_eq_constantCoeff_apply, phi_c0])

lemma E6_mul_invE6 : E6 * invE6 = 1 :=
  mul_invOfUnit E6 1 (by rw [Units.val_one, ← coeff_zero_eq_constantCoeff_apply, E6_c0])

lemma invPhi_c0 : coeff 0 invPhi = 1 := by
  rw [coeff_zero_eq_constantCoeff_apply, invPhi, constantCoeff_invOfUnit]
  simp

lemma invE6_c0 : coeff 0 invE6 = 1 := by
  rw [coeff_zero_eq_constantCoeff_apply, invE6, constantCoeff_invOfUnit]
  simp

lemma invPhi_c1 : coeff 1 invPhi = -24 := by
  have h := congrArg (coeff 1) phi_mul_invPhi
  rw [coeff_one_mul', phi_c0, phi_c1, invPhi_c0, coeff_one] at h
  norm_num at h
  linarith

/-- `1/φ` is a root of `E6 z³ + 3 E4 z² - 4`. -/
lemma root_x : E6 * invPhi ^ 3 + 3 * E4 * invPhi ^ 2 - 4 = 0 := by
  have hA := relations.1
  rw [relA] at hA
  linear_combination (-(invPhi ^ 3)) * hA +
    (4 * ((phi * invPhi) ^ 2 + phi * invPhi + 1) - 3 * E4 * invPhi ^ 2) * phi_mul_invPhi

/-- First root: `-1/φ(x²)`. -/
lemma root₁ : V E6 * (-(V invPhi)) ^ 3 - 3 * V E4 * (-(V invPhi)) ^ 2 + 4 = 0 := by
  have h := congrArg V root_x
  simp only [map_sub, map_add, map_mul, map_pow, map_ofNat, map_zero] at h
  linear_combination -h

/-- Second root: `2/φ(x)`. -/
lemma root₂ : V E6 * (2 * invPhi) ^ 3 - 3 * V E4 * (2 * invPhi) ^ 2 + 4 = 0 := by
  have hB := relations.2.1
  rw [relB] at hB
  linear_combination 4 * invPhi ^ 3 * hB +
    (12 * V E4 * invPhi ^ 2 - 4 * ((phi * invPhi) ^ 2 + phi * invPhi + 1)) * phi_mul_invPhi

/-- Third root: `2/φ(-x)`. -/
lemma root₃ : V E6 * (2 * rescale (-1 : ℤ) invPhi) ^ 3 -
    3 * V E4 * (2 * rescale (-1 : ℤ) invPhi) ^ 2 + 4 = 0 := by
  have h := congrArg (rescale (-1 : ℤ)) root₂
  simp only [map_sub, map_add, map_mul, map_pow, map_ofNat, map_zero, rescale_V] at h
  linear_combination h

lemma roots_vieta :
    V E6 * (-(V invPhi) + 2 * invPhi + 2 * rescale (-1 : ℤ) invPhi) = 3 * V E4 ∧
      -(V invPhi) * (2 * invPhi) + -(V invPhi) * (2 * rescale (-1 : ℤ) invPhi) +
        2 * invPhi * (2 * rescale (-1 : ℤ) invPhi) = 0 := by
  refine vieta_cubic root₁ root₂ root₃ ?_ ?_ ?_ ?_
  · intro h
    have h0 := congrArg (coeff 0) h
    rw [map_neg, coeff_zero_V, coeff_ofNat_mul, invPhi_c0] at h0
    norm_num at h0
  · intro h
    have h0 := congrArg (coeff 0) h
    rw [map_neg, coeff_zero_V, coeff_ofNat_mul, coeff_rescale, invPhi_c0] at h0
    norm_num at h0
  · intro h
    have h1 := congrArg (coeff 1) h
    rw [coeff_ofNat_mul, coeff_ofNat_mul, coeff_rescale, invPhi_c1] at h1
    norm_num at h1
  · intro h
    have h0 := congrArg (coeff 0) h
    rw [coeff_zero_V, E6_c0, map_zero] at h0
    exact one_ne_zero h0

/-! ## The trace combination -/

/-- `T_k = (-1)^k φ^(-k) + 2^(k+1) U(φ^(-k))`. -/
noncomputable def Tr (k : ℕ) : ℤ⟦X⟧ :=
  C ((-1) ^ k) * invPhi ^ k + C (2 ^ (k + 1)) * U (invPhi ^ k)

lemma coeff_Tr (k n : ℕ) :
    coeff n (Tr k) =
      (-1) ^ k * coeff n (invPhi ^ k) + 2 ^ (k + 1) * coeff (2 * n) (invPhi ^ k) := by
  rw [Tr, map_add, coeff_C_mul, coeff_C_mul, U, coeff_mk]

/-- `T_k(x²)` is the sum of the `k`-th powers of the three roots. -/
lemma V_Tr (k : ℕ) :
    V (Tr k) =
      (-(V invPhi)) ^ k + (2 * invPhi) ^ k + (2 * rescale (-1 : ℤ) invPhi) ^ k := by
  have h := V_U_add (invPhi ^ k)
  rw [map_pow] at h
  have hV1 : V (C ((-1 : ℤ) ^ k)) = (-1) ^ k := by
    rw [V_C]
    simp
  have hV2 : V (C ((2 : ℤ) ^ (k + 1))) = 2 ^ k * 2 := by
    rw [V_C]
    simp [pow_succ]
  have e1 : (-(V invPhi)) ^ k = (-1) ^ k * V invPhi ^ k := neg_pow _ _
  rw [Tr, map_add, map_mul, map_mul, hV1, hV2, map_pow, e1, mul_pow, mul_pow]
  linear_combination (2 : ℤ⟦X⟧) ^ k * h

lemma Tr_zero : Tr 0 = 3 := by
  apply V_injective
  rw [V_Tr]
  simp only [pow_zero, map_ofNat]
  norm_num

lemma Tr_one : E6 * Tr 1 = 3 * E4 := by
  apply V_injective
  simp only [map_mul, map_ofNat, V_Tr, pow_one]
  linear_combination roots_vieta.1

lemma Tr_two : E6 ^ 2 * Tr 2 = 9 * E4 ^ 2 := by
  apply V_injective
  simp only [map_mul, map_pow, map_ofNat, V_Tr]
  linear_combination
    (V E6 * (-(V invPhi) + 2 * invPhi + 2 * rescale (-1 : ℤ) invPhi) + 3 * V E4) *
        roots_vieta.1 - 2 * V E6 ^ 2 * roots_vieta.2

lemma Tr_rec (k : ℕ) : E6 * Tr (k + 3) = 3 * E4 * Tr (k + 2) - 4 * Tr k := by
  apply V_injective
  simp only [map_mul, map_sub, map_ofNat, V_Tr]
  linear_combination (-(V invPhi)) ^ k * root₁ + (2 * invPhi) ^ k * root₂ +
    (2 * rescale (-1 : ℤ) invPhi) ^ k * root₃

/-- `G_0 = 3`, `G_1 = 3 E4`, `G_2 = 9 E4²`, `G_(k+3) = 3 E4 G_(k+2) - 4 E6² G_k`. -/
noncomputable def G : ℕ → ℤ⟦X⟧
  | 0 => 3
  | 1 => 3 * E4
  | 2 => 9 * E4 ^ 2
  | (k + 3) => 3 * E4 * G (k + 2) - 4 * E6 ^ 2 * G k

lemma G_zero : G 0 = 3 := by rw [G]
lemma G_one : G 1 = 3 * E4 := by rw [G]
lemma G_two : G 2 = 9 * E4 ^ 2 := by rw [G]
lemma G_succ (k : ℕ) : G (k + 3) = 3 * E4 * G (k + 2) - 4 * E6 ^ 2 * G k := by rw [G]

theorem G_three : G 3 = 27 * E4 ^ 3 - 12 * E6 ^ 2 := by
  rw [G_succ 0, G_two, G_zero]; ring

theorem G_four : G 4 = 81 * E4 ^ 4 - 48 * (E4 * E6 ^ 2) := by
  rw [G_succ 1, G_three, G_one]; ring

theorem G_five : G 5 = 243 * E4 ^ 5 - 180 * (E4 ^ 2 * E6 ^ 2) := by
  rw [G_succ 2, G_four, G_two]; ring

theorem G_six : G 6 = 729 * E4 ^ 6 - 648 * (E4 ^ 3 * E6 ^ 2) + 48 * E6 ^ 4 := by
  rw [G_succ 3, G_five, G_three]; ring

/-- **H62, every `k`:** `E6^k · ((-1)^k φ^(-k) + 2^(k+1) U(φ^(-k))) = G_k`. -/
theorem trace_identity : ∀ k : ℕ, E6 ^ k * Tr k = G k
  | 0 => by rw [pow_zero, one_mul, Tr_zero, G_zero]
  | 1 => by rw [pow_one, G_one, Tr_one]
  | 2 => by rw [G_two, Tr_two]
  | (k + 3) => by
    have h0 := trace_identity k
    have h2 := trace_identity (k + 2)
    rw [G_succ, ← h0, ← h2]
    linear_combination E6 ^ (k + 2) * Tr_rec k

/-- **H62 for coefficients, every `k` and `n`:**
`(-1)^k [xⁿ] φ^(-k) + 2^(k+1) [x²ⁿ] φ^(-k) = [xⁿ](G_k · E6^(-k))`. -/
theorem trace_coeff (k n : ℕ) :
    (-1) ^ k * coeff n (invPhi ^ k) + 2 ^ (k + 1) * coeff (2 * n) (invPhi ^ k) =
      coeff n (G k * invE6 ^ k) := by
  have h : Tr k = G k * invE6 ^ k := by
    rw [← trace_identity k]
    calc Tr k = Tr k * (E6 * invE6) ^ k := by rw [E6_mul_invE6, one_pow, mul_one]
      _ = E6 ^ k * Tr k * invE6 ^ k := by ring
  rw [← h, coeff_Tr]

/-- **H62 (i), every `n`:** `3 [xⁿ](Q/R) + [xⁿ](1/φ) = 4 [x²ⁿ](1/φ)`. -/
theorem h62_i (n : ℕ) :
    3 * coeff n (E4 * invE6) + coeff n invPhi = 4 * coeff (2 * n) invPhi := by
  have h := trace_coeff 1 n
  rw [G_one, pow_one, pow_one, mul_assoc, coeff_ofNat_mul] at h
  norm_num at h
  linarith

/-- **H62 (ii), every `n`:** `9 [xⁿ](Q²/R²) = [xⁿ](1/φ²) + 8 [x²ⁿ](1/φ²)`. -/
theorem h62_ii (n : ℕ) :
    9 * coeff n (E4 ^ 2 * invE6 ^ 2) = coeff n (invPhi ^ 2) + 8 * coeff (2 * n) (invPhi ^ 2) := by
  have h := trace_coeff 2 n
  rw [G_two, mul_assoc, coeff_ofNat_mul] at h
  norm_num at h
  linarith

/-- Control: (i) with 4 replaced by 2 is false. -/
theorem neg_ctrl_i :
    ¬ ∀ n : ℕ, 3 * coeff n (E4 * invE6) + coeff n invPhi = 2 * coeff (2 * n) invPhi := by
  intro h
  have h0 := h 0
  rw [coeff_zero_mul', E4_c0, invE6_c0, invPhi_c0] at h0
  norm_num at h0

end DualScale.Niemeier.LevelTwo

open DualScale.Niemeier.LevelTwo in
#print axioms coeff_phi
open DualScale.Niemeier.LevelTwo in
#print axioms theta_V
open DualScale.Niemeier.LevelTwo in
#print axioms ode_A
open DualScale.Niemeier.LevelTwo in
#print axioms ode_B
open DualScale.Niemeier.LevelTwo in
#print axioms ode_C
open DualScale.Niemeier.LevelTwo in
#print axioms ode_unique
open DualScale.Niemeier.LevelTwo in
#print axioms relations
open DualScale.Niemeier.LevelTwo in
#print axioms level_two_relations
open DualScale.Niemeier.LevelTwo in
#print axioms vieta_cubic
open DualScale.Niemeier.LevelTwo in
#print axioms roots_vieta
open DualScale.Niemeier.LevelTwo in
#print axioms trace_identity
open DualScale.Niemeier.LevelTwo in
#print axioms trace_coeff
open DualScale.Niemeier.LevelTwo in
#print axioms h62_i
open DualScale.Niemeier.LevelTwo in
#print axioms h62_ii
open DualScale.Niemeier.LevelTwo in
#print axioms G_three
open DualScale.Niemeier.LevelTwo in
#print axioms G_four
open DualScale.Niemeier.LevelTwo in
#print axioms G_five
open DualScale.Niemeier.LevelTwo in
#print axioms G_six
open DualScale.Niemeier.LevelTwo in
#print axioms neg_ctrl_i
