import Mathlib.Tactic

/-!
# H61: the symmetry behind the involution law for the zeros of the Rogers–Ramanujan function

Hypothesis H61 of the autoresearch loop (`docs/elenchus/autoresearch/hypotheses/H61.md`, lost
notebook p. 57): the root `D(u) = 1 - ∑ y_k u^k` of

`G(D, u) = ∑_{j ∈ ℤ} ∑_{k ≥ 0} (-1)^(j+k) D^j u^k x^(e(j,k)) / (x;x)_k`,
`e(j,k) = j(j+1) + k(j+1) + k(k-1)/2`,

satisfies `D(u) · D(-u/D(u)) = 1`. The written proof (`docs/elenchus/autoresearch/deep/H61.md`)
has three steps: (1) the functional equation `G(1/D, -u/D) = -D · G(D, u)`; (2) the root with
constant term 1 is unique (formal implicit function theorem); (3) substitution.

This file formalises step (1) for the finite truncations `-1 - k - M ≤ j ≤ M`, `k < K` (one `M`
for all `k`), in any commutative ring. These windows are stable under `j ↦ -1 - j - k` and their
union is `ℤ × ℕ`; other stable finite sets are not treated.

## What is proved

* `e_symm`: `e(-1 - j - k, k) = e(j, k)`. `e_nonneg`: `e(j, k) ≥ 0`, so `x^(e(j,k))` is a power
  series term.
* `c_symm`: with `E = -D` a unit, `c_k(E) = ∑_{j=-1-k-M}^{M} E^j x^(e(j,k))` satisfies
  `c_k(E) = E^(-1-k) · c_k(1/E)`.
* `Gam_symm`: `Γ(E, t) = ∑_{k<K} t^k p_k c_k(E)` satisfies `Γ(1/E, t/E) = E · Γ(E, t)`, for any
  coefficients `p_k` (in the application `p_k = 1/(x;x)_k`).
* `G_symm`: in the variables of the hypothesis, `G(D, u) = Γ(-D, -u)` satisfies
  `G(1/D, -u/D) = -D · G(D, u)`.
* `c_zero_neg_one`: `∑_{j=-1-M}^{M} (-1)^j x^(j(j+1)) = 0` in any commutative ring (the terms `j`
  and `-1 - j` cancel), so the point `(D, u) = (1, 0)` is on every truncated curve.
* `c_symm_ne_of_shift`: control. The window `-k-M ≤ j ≤ M`, which is not stable, breaks the
  identity (`k = 1`, `M = 1`, `E = 2`, `x = 2` over `ℚ`: the two sides are 35 and 5).

## What is NOT proved

* The passage to the limit `M, K → ∞` (the bilateral double series in `ℤ⟦x⟧⟦u⟧`).
* Steps (2) and (3), hence the law `D(u) · D(-u/D(u)) = 1` itself. It is checked by exact
  computation modulo `(u⁹, x⁸⁰)` only (`experiments/h61.py`).
* The closed forms of `y₁` and `y₃`.

No custom axiom, no unfinished proof. Nothing here is claimed to be new.
-/

namespace DualScale.Elenchus.Autoresearch.H61

/-- The exponent `e(j, k) = j(j+1) + k(j+1) + k(k-1)/2`. -/
def e (j : ℤ) (k : ℕ) : ℤ := j * (j + 1) + k * (j + 1) + (k.choose 2 : ℕ)

/-- **The symmetry of the exponent.** -/
theorem e_symm (j : ℤ) (k : ℕ) : e (-1 - j - k) k = e j k := by
  unfold e
  ring

lemma two_mul_choose_two (k : ℕ) : 2 * k.choose 2 = k * (k - 1) := by
  rw [Nat.choose_two_right]
  exact Nat.mul_div_cancel' (Nat.even_mul_pred_self k).two_dvd

/-- The exponent is never negative. -/
theorem e_nonneg (j : ℤ) (k : ℕ) : 0 ≤ e j k := by
  unfold e
  rcases k with _ | n
  · have h : 0 ≤ j * (j + 1) := by
      rcases le_or_gt 0 j with hj | hj
      · exact mul_nonneg hj (by linarith)
      · exact mul_nonneg_of_nonpos_of_nonpos (by linarith) (by linarith)
    simpa using h
  · have h2 : (2 : ℤ) * ((n + 1).choose 2 : ℕ) = (n + 1) * n := by
      have := two_mul_choose_two (n + 1)
      rw [Nat.add_sub_cancel] at this
      exact_mod_cast this
    have hn : (0 : ℤ) ≤ n := Nat.cast_nonneg n
    push_cast
    nlinarith [sq_nonneg (2 * j + n + 2), mul_nonneg hn hn]

variable {R : Type*} [CommRing R]

/-- `c_k(E) = ∑_{j=-1-k-M}^{M} E^j x^(e(j,k))`, a window symmetric under `j ↦ -1 - j - k`. With
`E = -D` this is the coefficient of `(-u)^k/(x;x)_k` in the truncated series. -/
noncomputable def c (x : R) (E : Rˣ) (k M : ℕ) : R :=
  ∑ j ∈ Finset.Icc (-1 - (k : ℤ) - M) M, ((E ^ j : Rˣ) : R) * x ^ (e j k).toNat

/-- **`c_k(E) = E^(-1-k) c_k(1/E)`.** -/
theorem c_symm (x : R) (E : Rˣ) (k M : ℕ) :
    c x E k M = ((E ^ (-1 - (k : ℤ)) : Rˣ) : R) * c x E⁻¹ k M := by
  unfold c
  rw [Finset.mul_sum]
  refine Finset.sum_nbij' (fun j => -1 - j - k) (fun j => -1 - j - k) ?_ ?_ ?_ ?_ ?_
  · intro j hj
    rw [Finset.mem_Icc] at hj ⊢
    constructor <;> linarith [hj.1, hj.2]
  · intro j hj
    rw [Finset.mem_Icc] at hj ⊢
    constructor <;> linarith [hj.1, hj.2]
  · intro j _
    ring
  · intro j _
    ring
  · intro j _
    have hE : E ^ j = E ^ (-1 - (k : ℤ)) * E⁻¹ ^ (-1 - j - (k : ℤ)) := by
      rw [inv_zpow', ← zpow_add]
      congr 1
      ring
    rw [e_symm, hE, Units.val_mul, mul_assoc]

/-- `Γ(E, t) = ∑_{k<K} t^k p_k c_k(E)`. -/
noncomputable def Gam (x : R) (p : ℕ → R) (E : Rˣ) (t : R) (K M : ℕ) : R :=
  ∑ k ∈ Finset.range K, t ^ k * p k * c x E k M

/-- **`Γ(1/E, t/E) = E · Γ(E, t)`.** -/
theorem Gam_symm (x : R) (p : ℕ → R) (E : Rˣ) (t : R) (K M : ℕ) :
    Gam x p E⁻¹ (t * ((E⁻¹ : Rˣ) : R)) K M = (E : R) * Gam x p E t K M := by
  unfold Gam
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl fun k _ => ?_
  have hpow : E ^ (-1 - (k : ℤ)) = E⁻¹ ^ (k + 1) := by
    rw [show (-1 - (k : ℤ)) = -((k + 1 : ℕ) : ℤ) by push_cast; ring, zpow_neg, zpow_natCast,
      inv_pow]
  have h : (E : R) * ((E⁻¹ : Rˣ) : R) = 1 := E.mul_inv
  rw [c_symm x E k M, hpow, Units.val_pow_eq_pow_val]
  linear_combination
    (-(((E⁻¹ : Rˣ) : R) ^ k * t ^ k * p k * c x E⁻¹ k M)) * h

/-- The truncated series of the hypothesis, `G(D, u) = ∑_{k<K} ∑_j (-1)^(j+k) D^j u^k p_k
x^(e(j,k))`: it is `Γ(-D, -u)`. -/
noncomputable def G (x : R) (p : ℕ → R) (D : Rˣ) (u : R) (K M : ℕ) : R := Gam x p (-D) (-u) K M

/-- **The functional equation `G(1/D, -u/D) = -D · G(D, u)`**, for every truncation
`-1 - k - M ≤ j ≤ M`, `k < K`. -/
theorem G_symm (x : R) (p : ℕ → R) (D : Rˣ) (u : R) (K M : ℕ) :
    G x p D⁻¹ (-u * ((D⁻¹ : Rˣ) : R)) K M = -(D : R) * G x p D u K M := by
  have h := Gam_symm x p (-D) (-u) K M
  have hinv : (-D)⁻¹ = -D⁻¹ := inv_neg
  rw [hinv, Units.val_neg, Units.val_neg] at h
  unfold G
  rw [← h]
  congr 1
  ring

/-- The point `(D, u) = (1, 0)` is on every truncated curve:
`∑_{j=-1-M}^{M} (-1)^j x^(j(j+1)) = 0`, in any commutative ring: the terms `j` and `-1 - j`
cancel. -/
theorem c_zero_neg_one (x : R) (M : ℕ) : c x (-1 : Rˣ) 0 M = 0 := by
  unfold c
  refine Finset.sum_involution (fun j _ => -1 - j) ?_ ?_ ?_ ?_
  · intro j _
    have he : e (-1 - j) 0 = e j 0 := by
      have h := e_symm j 0
      simpa using h
    have hpow : (-1 : Rˣ) ^ (-1 - j) = -((-1 : Rˣ) ^ j) := by
      rw [zpow_sub, zpow_neg_one, inv_neg_one, ← inv_zpow, inv_neg_one, neg_one_mul]
    rw [he, hpow, Units.val_neg]
    ring
  · intro j _ _
    omega
  · intro j hj
    rw [Finset.mem_Icc] at hj ⊢
    obtain ⟨h1, h2⟩ := hj
    constructor <;> omega
  · intro j _
    ring

/-- Control: with the window `-k-M ≤ j ≤ M`, which is not stable under `j ↦ -1 - j - k`, the
identity of `c_symm` is false. For `k = 1`, `M = 1`, `E = 2`, `x = 2` over `ℚ` the exponents
`e(j, 1) = (j+1)²` are `1, 0, 1, 4` on `j = -2, -1, 0, 1`; the left side is
`1/2 + 1/2 + 2 + 32 = 35` and the right side is `(1/4)(8 + 2 + 2 + 8) = 5`. -/
theorem c_symm_ne_of_shift :
    (∑ j ∈ Finset.Icc (-((1 : ℕ) : ℤ) - ((1 : ℕ) : ℤ)) ((1 : ℕ) : ℤ),
        (((Units.mk0 (2 : ℚ) two_ne_zero) ^ j : ℚˣ) : ℚ) * (2 : ℚ) ^ (e j 1).toNat) ≠
      (((Units.mk0 (2 : ℚ) two_ne_zero) ^ (-1 - ((1 : ℕ) : ℤ)) : ℚˣ) : ℚ) *
        ∑ j ∈ Finset.Icc (-((1 : ℕ) : ℤ) - ((1 : ℕ) : ℤ)) ((1 : ℕ) : ℤ),
          (((Units.mk0 (2 : ℚ) two_ne_zero)⁻¹ ^ j : ℚˣ) : ℚ) * (2 : ℚ) ^ (e j 1).toNat := by
  have hI : Finset.Icc (-((1 : ℕ) : ℤ) - ((1 : ℕ) : ℤ)) ((1 : ℕ) : ℤ) = {-2, -1, 0, 1} := by
    decide
  have e1 : (e (-2) 1).toNat = 1 := by decide
  have e2 : (e (-1) 1).toNat = 0 := by decide
  have e3 : (e 0 1).toNat = 1 := by decide
  have e4 : (e 1 1).toNat = 4 := by decide
  rw [hI, Finset.sum_insert (by decide), Finset.sum_insert (by decide),
    Finset.sum_insert (by decide), Finset.sum_singleton, Finset.sum_insert (by decide),
    Finset.sum_insert (by decide), Finset.sum_insert (by decide), Finset.sum_singleton,
    e1, e2, e3, e4]
  simp only [Units.val_zpow_eq_zpow_val, Units.val_inv_eq_inv_val, Units.val_mk0]
  norm_num

end DualScale.Elenchus.Autoresearch.H61
