import Mathlib.Tactic
import Mathlib.RingTheory.PowerSeries.Substitution
import Mathlib.RingTheory.PowerSeries.Inverse
import DualScale.Elenchus.Autoresearch.H61

/-!
# H61, infinite sums: functional equation, uniqueness of the root, involution law

## Plan (written before the first compilation)

* **Ring.** Two levels.
  1. Abstract: any commutative ring `B` with two elements `x`, `u` and the ideal `I = (x, u)`,
     under two explicit hypotheses: `1 + a` is a unit for every `a ∈ I`, and `⋂ I^N = 0`.
  2. Concrete: `B = S⟦x⟧⟦u⟧ = PowerSeries (PowerSeries S)` for any commutative ring `S`, with
     `x = C X` and `u = X`, where both hypotheses are proved.
* **The sum over all integers `j`.** No topology and no `tsum`. `H61.lean` has the finite
  truncations `G x p D v K M` (`-1 - k - M ≤ j ≤ M`, `k < K`). Here "the bilateral double series
  `G(D, v)` has the value `L`" is the statement `TendsTo x u p D v L`: for every `N` there is `M₀`
  with `G x p D v K M - L ∈ I^N` for all `K, M ≥ M₀`. "`D` is a root" is `IsRoot`: the same with
  `L = 0`. Modulo `I^N` each truncation is a finite sum, so every proof is finite algebra.
* **Mathlib entry points.** `Ideal.span`, `Ideal.mem_span_pair`, `Ideal.mem_span_singleton_mul`,
  `Ideal.map_pow`, `Submodule.mul_induction_on`; `PowerSeries.isUnit_iff_constantCoeff`,
  `PowerSeries.X_dvd_iff`, `PowerSeries.coeff_succ_X_mul`; `PowerSeries.substAlgHom`,
  `PowerSeries.subst_X`, `PowerSeries.subst_C` for the substitution `u ↦ -u/D(u)`;
  `PowerSeries.invOfUnit` for `1/(x;x)_k`.
* **Uniqueness without a contraction.** For two units `D`, `D'` in `1 + I` and `v ∈ I`,
  `G(D, v) - G(D', v) = (D - D') · (1 + h)` with `h ∈ I`, on every truncation: each term has the
  factor `D^j - D'^j`, a multiple of `D - D'`, and all terms but `(j, k) = (-1, 0)` carry a
  factor in `I`. Then `1 + h` is a unit, so `D - D' ∈ I^N` for every `N`.
* **Involution.** A ring endomorphism `σ` with `σ x = x`, `σ u = -u/D`, `σ p_k = p_k` maps
  truncations to truncations and `I^N` into `I^N`; so `σ D` is a root for `v = -u/D`; `1/D` is
  a root for the same `v` by the functional equation; uniqueness gives `σ D = 1/D`.

* **Added after the first clean compilation** (same ring, same definitions): the value of the
  sum as an element of the ring (`Gsum`, read coefficient by coefficient on a truncation), and
  the existence of the root by the iteration `D ↦ D - G(D, v)`, which gains one power of
  `(x, u)` at each step because `G(D, v) - G(D', v) ≡ D - D'` modulo `(D - D') · (x, u)`.

## What is proved (see each statement below)

Abstract ring `B`, ideal `I = (x, u)`, arbitrary coefficients `p_k` with `p 0 = 1`:

* `tendsTo_symm`, `isRoot_symm`: the functional equation `G(1/D, -v/D) = -D · G(D, v)` for the
  values of the infinite sums (in the sense of `TendsTo`).
* `G_cauchy`: for `v ∈ I`, two truncations with `K, M ≥ N` differ by an element of `I^N`.
  `tendsTo_unique`: the value is unique when `⋂ I^N = 0`.
* `root_unique`: at most one root `D ∈ 1 + I` for a given `v ∈ I`, when `1 + I` consists of
  units and `⋂ I^N = 0`.
* `involution_of_endo`: `D · σ(D) = 1` for a root `D ∈ 1 + I` with `v = u` and an endomorphism
  `σ` with `σ x = x`, `σ u = -u/D`, `σ p_k = p_k` (conditional on the root).
* `isRoot_one_zero`: `(D, v) = (1, 0)` is a root, so the notion of root is not empty.

The ring `S⟦x⟧⟦u⟧ = PowerSeries (PowerSeries S)`, `S` any commutative ring, `x = C X`, `u = X`,
coefficients `p_k = C (q k)` with `q 0 = 1`:

* `eq_zero_of_forall_mem_pow`, `isUnit_one_add_of_mem`: the two hypotheses of the abstract part.
* `Gsum q D v`, `tendsTo_Gsum`: the bilateral double series as an element of the ring, and the
  convergence of the truncations of `H61.lean` to it, for `v = O(u)`.
* `Gsum_symm`: **the functional equation as an equation**,
  `Gsum q D⁻¹ (-v * D⁻¹) = -D * Gsum q D v` for every unit `D` and every `v = O(u)`.
* `existsUnique_root`: **existence and uniqueness of the root**: for every `v = O(u)` there is
  exactly one unit `D = 1 + O(u)` with `Gsum q D v = 0`. (Uniqueness holds in the larger set
  `1 + (x, u)`: `root_unique_powerSeries`, `constantCoeff_root`.)
* `involution_Gsum`: a root `D = 1 + O(u)` for `v = u` satisfies `D * D.subst (-X * D⁻¹) = 1`.
  Here `D.subst a` is `PowerSeries.subst` over the coefficient ring `S⟦x⟧`: it replaces `u` by
  `a` and leaves `x` alone; `a = -u/D` has constant term 0, so the substitution is defined.
* `H61_full`: the three statements together, without any hypothesis on a root.
* `H61_rogersRamanujan`: the case `q k = 1/(x;x)_k` (`qpochInv`, with
  `qpoch_mul_qpochInv : (∏_{i<k} (1 - x^(i+1))) * qpochInv k = 1`), which is the series of the
  hypothesis after Euler's expansion.

## What is NOT proved

* Euler's expansion: that `Gsum qpochInv D v` equals
  `∑_j (-D)^j x^(j(j+1)) (v x^(j+1); x)_∞`, the form of `hypotheses/H61.md`. The file starts
  from the double series of `deep/H61.md`, section 1.
* The consequences for the coefficients (`y₂ = 0`, `y₄ = y₁ y₃`, …), the closed forms of `y₁`
  and `y₃`, and the link with the zeros of the Rogers–Ramanujan function (section 6 of
  `deep/H61.md`).
* Anything analytic: `x` and `u` are formal variables.
* That the law is new: no such claim is made.

The proofs of uniqueness and existence are not the contraction of `deep/H61.md`, section 4: they
use the factorisation `G(D, v) - G(D', v) = (D - D') · (1 + h)`, `h ∈ (x, u)`.

No custom axiom, no unfinished proof, no `native_decide`. The last section prints the axioms of
every theorem of the file. Nothing here is claimed to be new.
-/

namespace DualScale.Elenchus.Autoresearch.H61Full

open DualScale.Elenchus.Autoresearch.H61

section Abstract

variable {B : Type*} [CommRing B]

/-- The ideal `(x, u)`. -/
abbrev Iad (x u : B) : Ideal B := Ideal.span {x, u}

/-- "The bilateral double series `G(D, v)` has the value `L`": the stable truncations of
`H61.lean` converge to `L` for the `(x, u)`-adic topology. -/
def TendsTo (x u : B) (p : ℕ → B) (D : Bˣ) (v L : B) : Prop :=
  ∀ N : ℕ, ∃ M₀ : ℕ, ∀ K M : ℕ, M₀ ≤ K → M₀ ≤ M → G x p D v K M - L ∈ Iad x u ^ N

/-- "`G(D, v) = 0`" for the infinite sums. -/
def IsRoot (x u : B) (p : ℕ → B) (D : Bˣ) (v : B) : Prop :=
  ∀ N : ℕ, ∃ M₀ : ℕ, ∀ K M : ℕ, M₀ ≤ K → M₀ ≤ M → G x p D v K M ∈ Iad x u ^ N

theorem isRoot_iff_tendsTo_zero (x u : B) (p : ℕ → B) (D : Bˣ) (v : B) :
    IsRoot x u p D v ↔ TendsTo x u p D v 0 := by
  unfold IsRoot TendsTo
  simp only [sub_zero]

/-- **Functional equation for the infinite sums**: if `G(D, v)` has the value `L`, then
`G(1/D, -v/D)` has the value `-D · L`. -/
theorem tendsTo_symm {x u : B} {p : ℕ → B} {D : Bˣ} {v L : B} (h : TendsTo x u p D v L) :
    TendsTo x u p D⁻¹ (-v * ((D⁻¹ : Bˣ) : B)) (-(D : B) * L) := by
  intro N
  obtain ⟨M₀, h0⟩ := h N
  refine ⟨M₀, fun K M hK hM => ?_⟩
  rw [G_symm, ← mul_sub]
  exact Ideal.mul_mem_left _ _ (h0 K M hK hM)

/-- If `D` is a root for `v`, then `1/D` is a root for `-v/D`. -/
theorem isRoot_symm {x u : B} {p : ℕ → B} {D : Bˣ} {v : B} (h : IsRoot x u p D v) :
    IsRoot x u p D⁻¹ (-v * ((D⁻¹ : Bˣ) : B)) := by
  intro N
  obtain ⟨M₀, h0⟩ := h N
  refine ⟨M₀, fun K M hK hM => ?_⟩
  rw [G_symm]
  exact Ideal.mul_mem_left _ _ (h0 K M hK hM)

/-- The value of the infinite sum is unique when `⋂ I^N = 0`. -/
theorem tendsTo_unique {x u : B} {p : ℕ → B} {D : Bˣ} {v L L' : B}
    (hsep : ∀ b : B, (∀ N : ℕ, b ∈ Iad x u ^ N) → b = 0)
    (h : TendsTo x u p D v L) (h' : TendsTo x u p D v L') : L = L' := by
  apply sub_eq_zero.mp
  apply hsep
  intro N
  obtain ⟨M₀, h0⟩ := h N
  obtain ⟨M₁, h1⟩ := h' N
  have h2 := sub_mem (h1 (max M₀ M₁) (max M₀ M₁) (le_max_right _ _) (le_max_right _ _))
    (h0 (max M₀ M₁) (max M₀ M₁) (le_max_left _ _) (le_max_left _ _))
  convert h2 using 1
  ring

/-! ### The Cauchy property of the truncations -/

theorem e_ge_of_lt (N : ℕ) (j : ℤ) (k : ℕ) (h : (N : ℤ) < j) : (N : ℤ) ≤ e j k := by
  unfold e
  have hk : (0 : ℤ) ≤ (k : ℤ) := Nat.cast_nonneg k
  have hc : (0 : ℤ) ≤ ((k.choose 2 : ℕ) : ℤ) := Nat.cast_nonneg _
  have hN : (0 : ℤ) ≤ (N : ℤ) := Nat.cast_nonneg N
  nlinarith [mul_nonneg hk (by linarith : (0 : ℤ) ≤ j + 1),
    mul_nonneg (by linarith : (0 : ℤ) ≤ j) (by linarith : (0 : ℤ) ≤ j)]

theorem e_ge_of_outside (N : ℕ) (j : ℤ) (k : ℕ) (h : j < -1 - (k : ℤ) - N ∨ (N : ℤ) < j) :
    (N : ℤ) ≤ e j k := by
  rcases h with h | h
  · rw [← e_symm]
    exact e_ge_of_lt N _ k (by linarith)
  · exact e_ge_of_lt N j k h

theorem c_window_mem (x u : B) (E : Bˣ) (k N M : ℕ) (hM : N ≤ M) :
    c x E k M - c x E k N ∈ Iad x u ^ N := by
  have hx : x ∈ Iad x u := Ideal.subset_span (by simp)
  have hsub : Finset.Icc (-1 - (k : ℤ) - N) N ⊆ Finset.Icc (-1 - (k : ℤ) - M) M :=
    Finset.Icc_subset_Icc (by omega) (by omega)
  unfold c
  rw [← Finset.sum_sdiff hsub, add_sub_cancel_right]
  refine Ideal.sum_mem _ fun j hj => ?_
  rw [Finset.mem_sdiff, Finset.mem_Icc, Finset.mem_Icc] at hj
  have hout : j < -1 - (k : ℤ) - N ∨ (N : ℤ) < j := by omega
  have he := e_ge_of_outside N j k hout
  have hn : N ≤ (e j k).toNat := by omega
  exact Ideal.mul_mem_left _ _ (Ideal.pow_le_pow_right hn (Ideal.pow_mem_pow hx _))

theorem Gam_cauchy (x u : B) (p : ℕ → B) (E : Bˣ) (t : B) (ht : t ∈ Iad x u) (N K M : ℕ)
    (hK : N ≤ K) (hM : N ≤ M) : Gam x p E t K M - Gam x p E t N N ∈ Iad x u ^ N := by
  unfold Gam
  have hsub : Finset.range N ⊆ Finset.range K := Finset.range_mono hK
  rw [← Finset.sum_sdiff hsub, add_sub_assoc, ← Finset.sum_sub_distrib]
  refine add_mem (Ideal.sum_mem _ fun k hk => ?_) (Ideal.sum_mem _ fun k _ => ?_)
  · rw [Finset.mem_sdiff, Finset.mem_range, Finset.mem_range] at hk
    exact Ideal.mul_mem_right _ _ (Ideal.mul_mem_right _ _
      (Ideal.pow_le_pow_right (by omega) (Ideal.pow_mem_pow ht k)))
  · rw [← mul_sub]
    exact Ideal.mul_mem_left _ _ (c_window_mem x u E k N M hM)

/-- **Cauchy property**: for `v ∈ (x, u)`, two truncations with `K, M ≥ N` agree modulo
`(x, u)^N`. -/
theorem G_cauchy (x u : B) (p : ℕ → B) (D : Bˣ) (v : B) (hv : v ∈ Iad x u) (N K M : ℕ)
    (hK : N ≤ K) (hM : N ≤ M) : G x p D v K M - G x p D v N N ∈ Iad x u ^ N :=
  Gam_cauchy x u p (-D) (-v) (neg_mem hv) N K M hK hM

/-- The point `(D, v) = (1, 0)` is on every truncated curve with `K ≥ 1`. -/
theorem G_one_zero (x : B) (p : ℕ → B) (K M : ℕ) (hK : 1 ≤ K) : G x p 1 0 K M = 0 := by
  unfold G Gam
  rw [Finset.sum_eq_single 0]
  · rw [c_zero_neg_one, mul_zero]
  · intro k _ hk
    rw [neg_zero, zero_pow hk, zero_mul, zero_mul]
  · intro h
    exact absurd (Finset.mem_range.mpr (by omega)) h

/-- `D = 1` is a root for `v = 0`: the notion of root is not empty. -/
theorem isRoot_one_zero (x u : B) (p : ℕ → B) : IsRoot x u p 1 0 := by
  intro N
  refine ⟨1, fun K M hK _ => ?_⟩
  rw [G_one_zero x p K M hK]
  exact zero_mem _

/-! ### Uniqueness of the root -/

theorem zpow_sub_zpow_mem (E E' : Bˣ) (j : ℤ) :
    ((E ^ j : Bˣ) : B) - ((E' ^ j : Bˣ) : B) ∈ Ideal.span {(E : B) - (E' : B)} := by
  have hnat : ∀ n : ℕ, (E : B) ^ n - (E' : B) ^ n ∈ Ideal.span {(E : B) - (E' : B)} := by
    intro n
    induction n with
    | zero => simp
    | succ n ih =>
      have h : (E : B) ^ (n + 1) - (E' : B) ^ (n + 1) =
          (E : B) * ((E : B) ^ n - (E' : B) ^ n) + (E' : B) ^ n * ((E : B) - (E' : B)) := by
        ring
      rw [h]
      exact add_mem (Ideal.mul_mem_left _ _ ih)
        (Ideal.mul_mem_left _ _ (Ideal.mem_span_singleton_self _))
  have hnat' : ∀ n : ℕ,
      ((E ^ n : Bˣ) : B) - ((E' ^ n : Bˣ) : B) ∈ Ideal.span {(E : B) - (E' : B)} := by
    intro n
    rw [Units.val_pow_eq_pow_val, Units.val_pow_eq_pow_val]
    exact hnat n
  obtain ⟨n, rfl | rfl⟩ := Int.eq_nat_or_neg j
  · rw [zpow_natCast, zpow_natCast]
    exact hnat' n
  · rw [zpow_neg, zpow_neg, zpow_natCast, zpow_natCast]
    have ha := (E ^ n).mul_inv
    have hb := (E' ^ n).mul_inv
    have key : (((E ^ n)⁻¹ : Bˣ) : B) - (((E' ^ n)⁻¹ : Bˣ) : B) =
        -(((E ^ n : Bˣ) : B) - ((E' ^ n : Bˣ) : B)) *
          ((((E ^ n)⁻¹ : Bˣ) : B) * (((E' ^ n)⁻¹ : Bˣ) : B)) := by
      linear_combination (((E' ^ n)⁻¹ : Bˣ) : B) * ha - (((E ^ n)⁻¹ : Bˣ) : B) * hb
    rw [key]
    exact Ideal.mul_mem_right _ _ (neg_mem (hnat' n))

theorem e_zero_pos (j : ℤ) (h0 : j ≠ 0) (h1 : j ≠ -1) : 0 < e j 0 := by
  have he : e j 0 = j * (j + 1) := by simp [e]
  rw [he]
  have h : j ≤ -2 ∨ 1 ≤ j := by omega
  rcases h with h | h <;> nlinarith

theorem c_sub_mem (x : B) (E E' : Bˣ) (k M : ℕ) :
    c x E k M - c x E' k M ∈ Ideal.span {(E : B) - (E' : B)} := by
  unfold c
  rw [← Finset.sum_sub_distrib]
  refine Ideal.sum_mem _ fun j _ => ?_
  have h : ((E ^ j : Bˣ) : B) * x ^ (e j k).toNat - ((E' ^ j : Bˣ) : B) * x ^ (e j k).toNat =
      (((E ^ j : Bˣ) : B) - ((E' ^ j : Bˣ) : B)) * x ^ (e j k).toNat := by ring
  rw [h]
  exact Ideal.mul_mem_right _ _ (zpow_sub_zpow_mem E E' j)

theorem c_zero_sub_mem (x u : B) (E E' : Bˣ) (hE : (E : B) + 1 ∈ Iad x u)
    (hE' : (E' : B) + 1 ∈ Iad x u) (M : ℕ) :
    c x E 0 M - c x E' 0 M + ((E : B) - (E' : B)) ∈
      Ideal.span {(E : B) - (E' : B)} * Iad x u := by
  have hx : x ∈ Iad x u := Ideal.subset_span (by simp)
  have hm : (-1 : ℤ) ∈ Finset.Icc (-1 - ((0 : ℕ) : ℤ) - (M : ℤ)) (M : ℤ) :=
    Finset.mem_Icc.mpr ⟨by omega, by omega⟩
  have hsum : c x E 0 M - c x E' 0 M + ((E : B) - (E' : B)) =
      ∑ j ∈ Finset.Icc (-1 - ((0 : ℕ) : ℤ) - (M : ℤ)) (M : ℤ),
        (((E ^ j : Bˣ) : B) * x ^ (e j 0).toNat - ((E' ^ j : Bˣ) : B) * x ^ (e j 0).toNat
          + if j = -1 then ((E : B) - (E' : B)) else 0) := by
    unfold c
    rw [Finset.sum_add_distrib, Finset.sum_sub_distrib, Finset.sum_ite_eq']
    simp only [hm, ite_true]
  rw [hsum]
  refine Ideal.sum_mem _ fun j _ => ?_
  by_cases h1 : j = -1
  · subst h1
    have he : (e (-1) 0).toNat = 0 := by decide
    have ha := E.mul_inv
    have hb := E'.mul_inv
    have k1 : ((E⁻¹ : Bˣ) : B) - ((E'⁻¹ : Bˣ) : B) + ((E : B) - (E' : B)) =
        ((E : B) - (E' : B)) * (1 - ((E⁻¹ : Bˣ) : B) * ((E'⁻¹ : Bˣ) : B)) := by
      linear_combination ((E'⁻¹ : Bˣ) : B) * ha - ((E⁻¹ : Bˣ) : B) * hb
    have k2 : 1 - ((E⁻¹ : Bˣ) : B) * ((E'⁻¹ : Bˣ) : B) =
        ((E⁻¹ : Bˣ) : B) * ((E'⁻¹ : Bˣ) : B) *
          (((E : B) + 1) * ((E' : B) + 1) - ((E : B) + 1) - ((E' : B) + 1)) := by
      linear_combination (-((E' : B) * ((E'⁻¹ : Bˣ) : B))) * ha - hb
    have hi : (if (-1 : ℤ) = -1 then ((E : B) - (E' : B)) else 0) = (E : B) - (E' : B) := by
      simp
    rw [hi, he, pow_zero, mul_one, mul_one, zpow_neg_one, zpow_neg_one, k1, k2]
    exact Ideal.mul_mem_mul (Ideal.mem_span_singleton_self _)
      (Ideal.mul_mem_left _ _ (sub_mem (sub_mem (Ideal.mul_mem_left _ _ hE') hE) hE'))
  · by_cases h0 : j = 0
    · subst h0
      have hi : (if (0 : ℤ) = -1 then ((E : B) - (E' : B)) else 0) = 0 := by simp
      rw [hi, add_zero, zpow_zero, zpow_zero, sub_self]
      exact zero_mem _
    · have hi : (if j = -1 then ((E : B) - (E' : B)) else 0) = 0 := by simp [h1]
      rw [hi, add_zero]
      have hpos := e_zero_pos j h0 h1
      have h : ((E ^ j : Bˣ) : B) * x ^ (e j 0).toNat - ((E' ^ j : Bˣ) : B) * x ^ (e j 0).toNat =
          (((E ^ j : Bˣ) : B) - ((E' ^ j : Bˣ) : B)) * x ^ (e j 0).toNat := by ring
      rw [h]
      exact Ideal.mul_mem_mul (zpow_sub_zpow_mem E E' j)
        (Ideal.pow_mem_of_mem _ hx _ (by omega))

/-- On every truncation with `K ≥ 1`, for `t ∈ I` and `E, E' ∈ -1 + I`:
`Γ(E, t) - Γ(E', t) = -(E - E') · (1 + h)` with `h ∈ I`. -/
theorem Gam_sub_mem (x u : B) (p : ℕ → B) (hp : p 0 = 1) (E E' : Bˣ) (t : B)
    (ht : t ∈ Iad x u) (hE : (E : B) + 1 ∈ Iad x u) (hE' : (E' : B) + 1 ∈ Iad x u)
    (K M : ℕ) :
    Gam x p E t (K + 1) M - Gam x p E' t (K + 1) M + ((E : B) - (E' : B)) ∈
      Ideal.span {(E : B) - (E' : B)} * Iad x u := by
  have hsplit : ∀ F : Bˣ, Gam x p F t (K + 1) M =
      (∑ k ∈ Finset.range K, t ^ (k + 1) * p (k + 1) * c x F (k + 1) M) + c x F 0 M := by
    intro F
    unfold Gam
    rw [Finset.sum_range_succ', pow_zero, hp, one_mul, one_mul]
  have h1 : (∑ k ∈ Finset.range K, t ^ (k + 1) * p (k + 1) * c x E (k + 1) M) -
      (∑ k ∈ Finset.range K, t ^ (k + 1) * p (k + 1) * c x E' (k + 1) M) ∈
      Ideal.span {(E : B) - (E' : B)} * Iad x u := by
    rw [← Finset.sum_sub_distrib]
    refine Ideal.sum_mem _ fun k _ => ?_
    have h : t ^ (k + 1) * p (k + 1) * c x E (k + 1) M -
        t ^ (k + 1) * p (k + 1) * c x E' (k + 1) M =
        (c x E (k + 1) M - c x E' (k + 1) M) * (t * (t ^ k * p (k + 1))) := by ring
    rw [h]
    exact Ideal.mul_mem_mul (c_sub_mem x E E' (k + 1) M) (Ideal.mul_mem_right _ _ ht)
  have h2 := c_zero_sub_mem x u E E' hE hE' M
  have h3 := add_mem h1 h2
  rw [hsplit E, hsplit E']
  convert h3 using 1
  ring

/-- **Uniqueness of the root.** In a commutative ring where `1 + a` is a unit for `a ∈ (x, u)`
and `⋂ (x, u)^N = 0`, and for coefficients with `p 0 = 1`: for a given `v ∈ (x, u)` there is at
most one unit `D ∈ 1 + (x, u)` with `G(D, v) = 0` (infinite sums, in the sense of `IsRoot`). -/
theorem root_unique (x u : B) (p : ℕ → B) (hp : p 0 = 1)
    (hunit : ∀ a ∈ Iad x u, IsUnit (1 + a))
    (hsep : ∀ b : B, (∀ N : ℕ, b ∈ Iad x u ^ N) → b = 0)
    (D D' : Bˣ) (v : B) (hv : v ∈ Iad x u)
    (hD : (D : B) - 1 ∈ Iad x u) (hD' : (D' : B) - 1 ∈ Iad x u)
    (h : IsRoot x u p D v) (h' : IsRoot x u p D' v) : D = D' := by
  apply Units.ext
  apply sub_eq_zero.mp
  apply hsep
  intro N
  obtain ⟨M₀, h0⟩ := h N
  obtain ⟨M₁, h1⟩ := h' N
  have hE : ((-D : Bˣ) : B) + 1 ∈ Iad x u := by
    have h2 : ((-D : Bˣ) : B) + 1 = -((D : B) - 1) := by rw [Units.val_neg]; ring
    rw [h2]
    exact neg_mem hD
  have hE' : ((-D' : Bˣ) : B) + 1 ∈ Iad x u := by
    have h2 : ((-D' : Bˣ) : B) + 1 = -((D' : B) - 1) := by rw [Units.val_neg]; ring
    rw [h2]
    exact neg_mem hD'
  have hmem := Gam_sub_mem x u p hp (-D) (-D') (-v) (neg_mem hv) hE hE' (max M₀ M₁) (max M₀ M₁)
  obtain ⟨q, hq, hqe⟩ := Ideal.mem_span_singleton_mul.mp hmem
  have hg : Gam x p (-D) (-v) (max M₀ M₁ + 1) (max M₀ M₁) -
      Gam x p (-D') (-v) (max M₀ M₁ + 1) (max M₀ M₁) ∈ Iad x u ^ N :=
    sub_mem (h0 _ _ (Nat.le_succ_of_le (le_max_left _ _)) (le_max_left _ _))
      (h1 _ _ (Nat.le_succ_of_le (le_max_right _ _)) (le_max_right _ _))
  obtain ⟨w, hw⟩ := hunit (-q) (neg_mem hq)
  have hk : ((D : B) - (D' : B)) * (w : B) =
      Gam x p (-D) (-v) (max M₀ M₁ + 1) (max M₀ M₁) -
        Gam x p (-D') (-v) (max M₀ M₁ + 1) (max M₀ M₁) := by
    rw [Units.val_neg, Units.val_neg] at hqe
    rw [hw]
    linear_combination hqe
  have hd : (D : B) - (D' : B) = ((D : B) - (D' : B)) * (w : B) * ((w⁻¹ : Bˣ) : B) := by
    rw [mul_assoc, w.mul_inv, mul_one]
  rw [hd, hk]
  exact Ideal.mul_mem_right _ _ hg

/-! ### Transport by a ring endomorphism, and the involution -/

theorem map_c (σ : B →+* B) (x : B) (E : Bˣ) (k M : ℕ) :
    σ (c x E k M) = c (σ x) (Units.map (σ : B →* B) E) k M := by
  unfold c
  rw [map_sum]
  refine Finset.sum_congr rfl fun j _ => ?_
  have h1 : ((Units.map (σ : B →* B) E ^ j : Bˣ) : B) = σ ((E ^ j : Bˣ) : B) := by
    have h2 := Units.coe_map (σ : B →* B) (E ^ j)
    rw [map_zpow] at h2
    exact h2
  rw [map_mul, map_pow, h1]

theorem map_Gam (σ : B →+* B) (x : B) (p : ℕ → B) (E : Bˣ) (t : B) (K M : ℕ) :
    σ (Gam x p E t K M) =
      Gam (σ x) (fun k => σ (p k)) (Units.map (σ : B →* B) E) (σ t) K M := by
  unfold Gam
  rw [map_sum]
  refine Finset.sum_congr rfl fun k _ => ?_
  rw [map_mul, map_mul, map_pow, map_c]

theorem map_G (σ : B →+* B) (x : B) (p : ℕ → B) (D : Bˣ) (v : B) (K M : ℕ) :
    σ (G x p D v K M) =
      G (σ x) (fun k => σ (p k)) (Units.map (σ : B →* B) D) (σ v) K M := by
  have hneg : Units.map (σ : B →* B) (-D) = -Units.map (σ : B →* B) D :=
    Units.ext (by simp)
  unfold G
  rw [map_Gam, hneg, map_neg]

/-- **The involution law, abstract form** (conditional on a root `D`). Let `D ∈ 1 + (x, u)` be
a unit with `G(D, u) = 0` (infinite sums), and let `σ` be a ring endomorphism with `σ x = x`,
`σ u = -u/D` and `σ (p k) = p k` (the substitution `u ↦ -u/D(u)`). Then `D · σ(D) = 1`. -/
theorem involution_of_endo (x u : B) (p : ℕ → B) (hp : p 0 = 1)
    (hunit : ∀ a ∈ Iad x u, IsUnit (1 + a))
    (hsep : ∀ b : B, (∀ N : ℕ, b ∈ Iad x u ^ N) → b = 0)
    (D : Bˣ) (hD : (D : B) - 1 ∈ Iad x u) (hroot : IsRoot x u p D u)
    (σ : B →+* B) (hσx : σ x = x) (hσu : σ u = -u * ((D⁻¹ : Bˣ) : B))
    (hσp : ∀ k, σ (p k) = p k) : (D : B) * σ (D : B) = 1 := by
  have hu : u ∈ Iad x u := Ideal.subset_span (by simp)
  have hx : x ∈ Iad x u := Ideal.subset_span (by simp)
  have hv : -u * ((D⁻¹ : Bˣ) : B) ∈ Iad x u := Ideal.mul_mem_right _ _ (neg_mem hu)
  have hmap : Ideal.map σ (Iad x u) ≤ Iad x u := by
    rw [Ideal.map_span]
    apply Ideal.span_le.mpr
    rintro _ ⟨y, hy, rfl⟩
    rcases hy with h | h
    · rw [h, hσx]
      exact hx
    · rw [Set.mem_singleton_iff] at h
      rw [h, hσu]
      exact hv
  have hpow : ∀ N : ℕ, ∀ a ∈ Iad x u ^ N, σ a ∈ Iad x u ^ N := by
    intro N a ha
    have h1 : σ a ∈ Ideal.map σ (Iad x u ^ N) := Ideal.mem_map_of_mem σ ha
    rw [Ideal.map_pow] at h1
    exact Ideal.pow_right_mono hmap N h1
  have hroot2 : IsRoot x u p (Units.map (σ : B →* B) D) (-u * ((D⁻¹ : Bˣ) : B)) := by
    intro N
    obtain ⟨M₀, h0⟩ := hroot N
    refine ⟨M₀, fun K M hK hM => ?_⟩
    have h1 := hpow N _ (h0 K M hK hM)
    have hp' : (fun k => σ (p k)) = p := funext hσp
    rw [map_G, hσx, hσu, hp'] at h1
    exact h1
  have hroot3 : IsRoot x u p D⁻¹ (-u * ((D⁻¹ : Bˣ) : B)) := isRoot_symm hroot
  have hD2 : ((Units.map (σ : B →* B) D : Bˣ) : B) - 1 ∈ Iad x u := by
    have h1 : σ ((D : B) - 1) ∈ Ideal.map σ (Iad x u) := Ideal.mem_map_of_mem σ hD
    have h2 := hmap h1
    rw [map_sub, map_one] at h2
    exact h2
  have hD3 : ((D⁻¹ : Bˣ) : B) - 1 ∈ Iad x u := by
    have h1 : ((D⁻¹ : Bˣ) : B) - 1 = -((D⁻¹ : Bˣ) : B) * ((D : B) - 1) := by
      have h2 := D.inv_mul
      linear_combination h2
    rw [h1]
    exact Ideal.mul_mem_left _ _ hD
  have heq := root_unique x u p hp hunit hsep _ _ _ hv hD2 hD3 hroot2 hroot3
  have h4 : σ (D : B) = ((D⁻¹ : Bˣ) : B) := congrArg (fun z : Bˣ => (z : B)) heq
  rw [h4]
  exact D.mul_inv

/-! ### Lemmas for the existence of the root -/

theorem neg_unit_add_one_mem (J : Ideal B) (D : Bˣ) (hD : (D : B) - 1 ∈ J) :
    ((-D : Bˣ) : B) + 1 ∈ J := by
  have h2 : ((-D : Bˣ) : B) + 1 = -((D : B) - 1) := by rw [Units.val_neg]; ring
  rw [h2]
  exact neg_mem hD

theorem Gam_sub_mem_span (x : B) (p : ℕ → B) (E E' : Bˣ) (t : B) (K M : ℕ) :
    Gam x p E t K M - Gam x p E' t K M ∈ Ideal.span {(E : B) - (E' : B)} := by
  unfold Gam
  rw [← Finset.sum_sub_distrib]
  refine Ideal.sum_mem _ fun k _ => ?_
  rw [← mul_sub]
  exact Ideal.mul_mem_left _ _ (c_sub_mem x E E' k M)

/-- If `D - D'` is in an ideal `J`, so is `G(D, v) - G(D', v)` on every truncation. -/
theorem G_sub_mem_of_sub_mem (x : B) (p : ℕ → B) (D D' : Bˣ) (v : B) (K M : ℕ) (J : Ideal B)
    (h : (D : B) - (D' : B) ∈ J) : G x p D v K M - G x p D' v K M ∈ J := by
  have h1 := Gam_sub_mem_span x p (-D) (-D') (-v) K M
  have h2 : Ideal.span {((-D : Bˣ) : B) - ((-D' : Bˣ) : B)} ≤ J := by
    rw [Ideal.span_singleton_le_iff_mem, Units.val_neg, Units.val_neg]
    have h3 : -(D : B) - -(D' : B) = -((D : B) - (D' : B)) := by ring
    rw [h3]
    exact neg_mem h
  exact h2 h1

/-- For `D, D' ∈ 1 + I`, `v ∈ I` and `D - D' ∈ I^n`:
`G(D, v) - G(D', v) ≡ D - D'` modulo `I^(n+1)`, on every truncation with `K ≥ 1`. -/
theorem G_sub_sub_mem (x u : B) (p : ℕ → B) (hp : p 0 = 1) (D D' : Bˣ) (v : B)
    (hv : v ∈ Iad x u) (hD : (D : B) - 1 ∈ Iad x u) (hD' : (D' : B) - 1 ∈ Iad x u)
    (K M n : ℕ) (h : (D : B) - (D' : B) ∈ Iad x u ^ n) :
    G x p D v (K + 1) M - G x p D' v (K + 1) M - ((D : B) - (D' : B)) ∈ Iad x u ^ (n + 1) := by
  have h1 := Gam_sub_mem x u p hp (-D) (-D') (-v) (neg_mem hv)
    (neg_unit_add_one_mem _ D hD) (neg_unit_add_one_mem _ D' hD') K M
  have h2 : Ideal.span {((-D : Bˣ) : B) - ((-D' : Bˣ) : B)} * Iad x u ≤ Iad x u ^ (n + 1) := by
    rw [pow_succ]
    refine Ideal.mul_mono ?_ le_rfl
    rw [Ideal.span_singleton_le_iff_mem, Units.val_neg, Units.val_neg]
    have h3 : -(D : B) - -(D' : B) = -((D : B) - (D' : B)) := by ring
    rw [h3]
    exact neg_mem h
  have h4 := h2 h1
  rw [Units.val_neg, Units.val_neg] at h4
  unfold G
  convert h4 using 1
  ring

/-- `G(1, v) ∈ I` for `v ∈ I`, on every truncation. -/
theorem G_one_mem (x u : B) (p : ℕ → B) (v : B) (hv : v ∈ Iad x u) (K M : ℕ) :
    G x p 1 v K M ∈ Iad x u := by
  unfold G Gam
  refine Ideal.sum_mem _ fun k _ => ?_
  rcases Nat.eq_zero_or_pos k with rfl | hk
  · rw [c_zero_neg_one, mul_zero]
    exact zero_mem _
  · exact Ideal.mul_mem_right _ _ (Ideal.mul_mem_right _ _
      (Ideal.pow_mem_of_mem _ (neg_mem hv) k hk))

theorem map_Iad_le (x u : B) (σ : B →+* B) (hσx : σ x ∈ Iad x u) (hσu : σ u ∈ Iad x u) :
    Ideal.map σ (Iad x u) ≤ Iad x u := by
  rw [Ideal.map_span]
  apply Ideal.span_le.mpr
  rintro _ ⟨y, hy, rfl⟩
  rcases hy with h | h
  · rw [h]
    exact hσx
  · rw [Set.mem_singleton_iff] at h
    rw [h]
    exact hσu

/-- A ring endomorphism with `σ x = x`, `σ u ∈ (x, u)`, `σ p_k = p_k` maps roots to roots. -/
theorem isRoot_map (x u : B) (p : ℕ → B) (D : Bˣ) (v : B) (σ : B →+* B) (hσx : σ x = x)
    (hσu : σ u ∈ Iad x u) (hσp : ∀ k, σ (p k) = p k) (h : IsRoot x u p D v) :
    IsRoot x u p (Units.map (σ : B →* B) D) (σ v) := by
  have hx : x ∈ Iad x u := Ideal.subset_span (by simp)
  have hmap := map_Iad_le x u σ (by rw [hσx]; exact hx) hσu
  intro N
  obtain ⟨M₀, h0⟩ := h N
  refine ⟨M₀, fun K M hK hM => ?_⟩
  have h1 : σ (G x p D v K M) ∈ Ideal.map σ (Iad x u ^ N) :=
    Ideal.mem_map_of_mem σ (h0 K M hK hM)
  rw [Ideal.map_pow] at h1
  have h2 := Ideal.pow_right_mono hmap N h1
  have hp' : (fun k => σ (p k)) = p := funext hσp
  rw [map_G, hσx, hp'] at h2
  exact h2

theorem map_unit_sub_one_mem (x u : B) (D : Bˣ) (σ : B →+* B) (hσx : σ x ∈ Iad x u)
    (hσu : σ u ∈ Iad x u) (hD : (D : B) - 1 ∈ Iad x u) :
    ((Units.map (σ : B →* B) D : Bˣ) : B) - 1 ∈ Iad x u := by
  have h1 : σ ((D : B) - 1) ∈ Ideal.map σ (Iad x u) := Ideal.mem_map_of_mem σ hD
  have h2 := map_Iad_le x u σ hσx hσu h1
  rw [map_sub, map_one] at h2
  exact h2

end Abstract

/-! ### The ring `S⟦x⟧⟦u⟧` -/

section Concrete

open PowerSeries

variable {S : Type*} [CommRing S]

/-- An element of `(x, u)^N` has no coefficient of total degree `< N`. -/
theorem coeff_coeff_of_mem_pow (N : ℕ) : ∀ b : PowerSeries (PowerSeries S),
    b ∈ Iad (C (X : PowerSeries S)) (X : PowerSeries (PowerSeries S)) ^ N →
    ∀ n m : ℕ, n + m < N → coeff m (coeff n b) = 0 := by
  induction N with
  | zero =>
    intro b _ n m h
    omega
  | succ N ih =>
    intro b hb
    rw [pow_succ'] at hb
    refine Submodule.mul_induction_on hb ?_ ?_
    · intro r hr s hs n m hnm
      obtain ⟨α, β, rfl⟩ := Ideal.mem_span_pair.mp hr
      have h1 : (α * C (X : PowerSeries S) + β * X) * s =
          C (X : PowerSeries S) * (α * s) + X * (β * s) := by ring
      have hα := ih (α * s) (Ideal.mul_mem_left _ _ hs)
      have hβ := ih (β * s) (Ideal.mul_mem_left _ _ hs)
      have e1 : coeff m ((X : PowerSeries S) * coeff n (α * s)) = 0 := by
        cases m with
        | zero => exact coeff_zero_X_mul _
        | succ m =>
          rw [coeff_succ_X_mul]
          exact hα n m (by omega)
      have e2 : coeff m (coeff n ((X : PowerSeries (PowerSeries S)) * (β * s))) = 0 := by
        cases n with
        | zero => rw [coeff_zero_X_mul, map_zero]
        | succ n =>
          rw [coeff_succ_X_mul]
          exact hβ n m (by omega)
      rw [h1, map_add, map_add, coeff_C_mul, e1, e2, add_zero]
    · intro a b ha hb n m hnm
      rw [map_add, map_add, ha n m hnm, hb n m hnm, add_zero]

/-- `⋂ (x, u)^N = 0` in `S⟦x⟧⟦u⟧`. -/
theorem eq_zero_of_forall_mem_pow (b : PowerSeries (PowerSeries S))
    (h : ∀ N : ℕ, b ∈ Iad (C (X : PowerSeries S)) (X : PowerSeries (PowerSeries S)) ^ N) :
    b = 0 := by
  ext n m
  rw [coeff_coeff_of_mem_pow (n + m + 1) b (h _) n m (by omega)]
  simp

/-- `1 + a` is a unit of `S⟦x⟧⟦u⟧` for `a ∈ (x, u)`. -/
theorem isUnit_one_add_of_mem (a : PowerSeries (PowerSeries S))
    (ha : a ∈ Iad (C (X : PowerSeries S)) (X : PowerSeries (PowerSeries S))) :
    IsUnit (1 + a) := by
  obtain ⟨α, β, rfl⟩ := Ideal.mem_span_pair.mp ha
  rw [isUnit_iff_constantCoeff, isUnit_iff_constantCoeff]
  simp

theorem mem_Iad_of_constantCoeff (b : PowerSeries (PowerSeries S))
    (hb : constantCoeff b = 0) :
    b ∈ Iad (C (X : PowerSeries S)) (X : PowerSeries (PowerSeries S)) := by
  obtain ⟨d, rfl⟩ := X_dvd_iff.mpr hb
  exact Ideal.mul_mem_right _ _ (Ideal.subset_span (by simp))

/-- Converse of `coeff_coeff_of_mem_pow`: a series without coefficient of total degree `< N` is
in `(x, u)^N`. -/
theorem mem_pow_of_coeff_coeff (N : ℕ) : ∀ b : PowerSeries (PowerSeries S),
    (∀ n m : ℕ, n + m < N → coeff m (coeff n b) = 0) →
    b ∈ Iad (C (X : PowerSeries S)) (X : PowerSeries (PowerSeries S)) ^ N := by
  induction N with
  | zero =>
    intro b _
    rw [pow_zero, Ideal.one_eq_top]
    exact Submodule.mem_top
  | succ N ih =>
    intro b hb
    have hx : C (X : PowerSeries S) ∈
        Iad (C (X : PowerSeries S)) (X : PowerSeries (PowerSeries S)) :=
      Ideal.subset_span (by simp)
    have hu : (X : PowerSeries (PowerSeries S)) ∈
        Iad (C (X : PowerSeries S)) (X : PowerSeries (PowerSeries S)) :=
      Ideal.subset_span (by simp)
    rw [eq_X_mul_shift_add_const b]
    refine add_mem ?_ ?_
    · rw [pow_succ']
      refine Ideal.mul_mem_mul hu (ih _ fun n m hnm => ?_)
      rw [coeff_mk]
      exact hb (n + 1) m (by omega)
    · have hdvd : (X : PowerSeries S) ^ (N + 1) ∣ constantCoeff b := by
        rw [X_pow_dvd_iff]
        intro m hm
        have h0 := hb 0 m (by omega)
        rwa [coeff_zero_eq_constantCoeff_apply] at h0
      obtain ⟨d, hd⟩ := hdvd
      rw [hd, map_mul, map_pow]
      exact Ideal.mul_mem_right _ _ (Ideal.pow_mem_pow hx _)

/-- **The value of the bilateral double series** `G(D, v)` in `S⟦x⟧⟦u⟧`, with coefficients
`p_k = C (q k)`: the coefficient of `x^m u^n` is read on the truncation `K = M = n + m + 1`. For
`v = O(u)` it is the limit of the truncations (`tendsTo_Gsum`). -/
noncomputable def Gsum (q : ℕ → PowerSeries S) (D : (PowerSeries (PowerSeries S))ˣ)
    (v : PowerSeries (PowerSeries S)) : PowerSeries (PowerSeries S) :=
  PowerSeries.mk fun n => PowerSeries.mk fun m =>
    coeff m (coeff n (G (C (X : PowerSeries S)) (fun k => C (q k)) D v (n + m + 1) (n + m + 1)))

/-- For `v = O(u)` and `K, M ≥ N`, the truncation agrees with `Gsum q D v` modulo `(x, u)^N`. -/
theorem G_sub_Gsum_mem (q : ℕ → PowerSeries S) (D : (PowerSeries (PowerSeries S))ˣ)
    (v : PowerSeries (PowerSeries S)) (hv : constantCoeff v = 0) (N K M : ℕ) (hK : N ≤ K)
    (hM : N ≤ M) :
    G (C (X : PowerSeries S)) (fun k => C (q k)) D v K M - Gsum q D v ∈
      Iad (C (X : PowerSeries S)) (X : PowerSeries (PowerSeries S)) ^ N := by
  refine mem_pow_of_coeff_coeff N _ fun n m hnm => ?_
  have h := coeff_coeff_of_mem_pow (n + m + 1) _
    (G_cauchy (C (X : PowerSeries S)) X (fun k => C (q k)) D v (mem_Iad_of_constantCoeff v hv)
      (n + m + 1) K M (by omega) (by omega)) n m (by omega)
  rw [map_sub, map_sub] at h
  unfold Gsum
  rw [map_sub, map_sub, coeff_mk, coeff_mk]
  exact h

/-- **Convergence**: for `v = O(u)` the truncations of `H61.lean` tend to `Gsum q D v`. -/
theorem tendsTo_Gsum (q : ℕ → PowerSeries S) (D : (PowerSeries (PowerSeries S))ˣ)
    (v : PowerSeries (PowerSeries S)) (hv : constantCoeff v = 0) :
    TendsTo (C (X : PowerSeries S)) X (fun k => C (q k)) D v (Gsum q D v) := by
  intro N
  exact ⟨N, fun K M hK hM => G_sub_Gsum_mem q D v hv N K M hK hM⟩

/-- **The functional equation for the infinite sums, as an equation in `S⟦x⟧⟦u⟧`**:
`G(1/D, -v/D) = -D · G(D, v)` for every unit `D` and every `v = O(u)`. -/
theorem Gsum_symm (q : ℕ → PowerSeries S) (D : (PowerSeries (PowerSeries S))ˣ)
    (v : PowerSeries (PowerSeries S)) (hv : constantCoeff v = 0) :
    Gsum q D⁻¹ (-v * ((D⁻¹ : (PowerSeries (PowerSeries S))ˣ) : PowerSeries (PowerSeries S))) =
      -(D : PowerSeries (PowerSeries S)) * Gsum q D v :=
  tendsTo_unique eq_zero_of_forall_mem_pow
    (tendsTo_Gsum q D⁻¹ _ (by rw [map_mul, map_neg, hv, neg_zero, zero_mul]))
    (tendsTo_symm (tendsTo_Gsum q D v hv))

/-- For `v = O(u)`, `IsRoot` is the equation `Gsum q D v = 0`. -/
theorem isRoot_iff_Gsum_eq_zero (q : ℕ → PowerSeries S) (D : (PowerSeries (PowerSeries S))ˣ)
    (v : PowerSeries (PowerSeries S)) (hv : constantCoeff v = 0) :
    IsRoot (C (X : PowerSeries S)) X (fun k => C (q k)) D v ↔ Gsum q D v = 0 := by
  rw [isRoot_iff_tendsTo_zero]
  constructor
  · intro h
    exact tendsTo_unique eq_zero_of_forall_mem_pow (tendsTo_Gsum q D v hv) h
  · intro h
    rw [← h]
    exact tendsTo_Gsum q D v hv

/-- `(D, v) = (1, 0)` is a zero of the series: `G(1, 0) = 0`. -/
theorem Gsum_one_zero (q : ℕ → PowerSeries S) : Gsum q 1 0 = 0 :=
  (isRoot_iff_Gsum_eq_zero q 1 0 (map_zero _)).mp (isRoot_one_zero _ _ _)

/-- **Uniqueness of the root in `S⟦x⟧⟦u⟧`**: for `v = O(u)` and coefficients `p_k = C (q k)`
with `q 0 = 1`, there is at most one unit `D = 1 + O(u)` with `G(D, v) = 0`. -/
theorem root_unique_powerSeries (q : ℕ → PowerSeries S) (hq : q 0 = 1)
    (D D' : (PowerSeries (PowerSeries S))ˣ) (v : PowerSeries (PowerSeries S))
    (hv : constantCoeff v = 0)
    (hD : constantCoeff (D : PowerSeries (PowerSeries S)) = 1)
    (hD' : constantCoeff (D' : PowerSeries (PowerSeries S)) = 1)
    (h : IsRoot (C (X : PowerSeries S)) X (fun k => C (q k)) D v)
    (h' : IsRoot (C (X : PowerSeries S)) X (fun k => C (q k)) D' v) : D = D' := by
  refine root_unique (C (X : PowerSeries S)) X (fun k => C (q k)) (by simp [hq])
    isUnit_one_add_of_mem eq_zero_of_forall_mem_pow D D' v (mem_Iad_of_constantCoeff v hv)
    (mem_Iad_of_constantCoeff _ ?_) (mem_Iad_of_constantCoeff _ ?_) h h'
  · rw [map_sub, hD, map_one, sub_self]
  · rw [map_sub, hD', map_one, sub_self]

/-- The substitution `f(u) ↦ f(a)` as a ring endomorphism of `S⟦x⟧⟦u⟧`. -/
noncomputable def substEndo {a : PowerSeries (PowerSeries S)} (ha : HasSubst a) :
    PowerSeries (PowerSeries S) →+* PowerSeries (PowerSeries S) where
  toFun f := f.subst a
  map_one' := by
    have h := map_one (substAlgHom (R := PowerSeries S) ha)
    rwa [coe_substAlgHom] at h
  map_mul' := subst_mul ha
  map_zero' := by
    have h := map_zero (substAlgHom (R := PowerSeries S) ha)
    rwa [coe_substAlgHom] at h
  map_add' := subst_add ha

theorem substEndo_apply {a : PowerSeries (PowerSeries S)} (ha : HasSubst a)
    (f : PowerSeries (PowerSeries S)) : substEndo ha f = f.subst a := rfl

theorem substEndo_C {a : PowerSeries (PowerSeries S)} (ha : HasSubst a) (r : PowerSeries S) :
    substEndo ha (C r) = C r := by
  rw [substEndo_apply]
  exact subst_C r

theorem substEndo_X {a : PowerSeries (PowerSeries S)} (ha : HasSubst a) :
    substEndo ha X = a := by
  rw [substEndo_apply]
  exact subst_X ha

/-- **The involution law in `S⟦x⟧⟦u⟧`** (conditional on a root `D`): if the unit
`D = 1 + O(u)` satisfies `G(D, u) = 0` (infinite sums, coefficients `p_k = C (q k)` with
`q 0 = 1`), then `D(u) · D(-u/D(u)) = 1`. -/
theorem involution_powerSeries (q : ℕ → PowerSeries S) (hq : q 0 = 1)
    (D : (PowerSeries (PowerSeries S))ˣ)
    (hD : constantCoeff (D : PowerSeries (PowerSeries S)) = 1)
    (hroot : IsRoot (C (X : PowerSeries S)) X (fun k => C (q k)) D X) :
    (D : PowerSeries (PowerSeries S)) *
      (D : PowerSeries (PowerSeries S)).subst
        (-X * ((D⁻¹ : (PowerSeries (PowerSeries S))ˣ) : PowerSeries (PowerSeries S))) = 1 := by
  have ha : HasSubst
      (-X * ((D⁻¹ : (PowerSeries (PowerSeries S))ˣ) : PowerSeries (PowerSeries S))) :=
    HasSubst.of_constantCoeff_zero' (by simp)
  have hD1 : (D : PowerSeries (PowerSeries S)) - 1 ∈
      Iad (C (X : PowerSeries S)) (X : PowerSeries (PowerSeries S)) :=
    mem_Iad_of_constantCoeff _ (by rw [map_sub, hD, map_one, sub_self])
  have hp : (fun k => (C (q k) : PowerSeries (PowerSeries S))) 0 = 1 := by
    show (C (q 0) : PowerSeries (PowerSeries S)) = 1
    rw [hq, map_one]
  have key := involution_of_endo (C (X : PowerSeries S)) X (fun k => C (q k)) hp
    isUnit_one_add_of_mem eq_zero_of_forall_mem_pow D hD1 hroot (substEndo ha)
    (substEndo_C ha _) (substEndo_X ha) (fun k => substEndo_C ha _)
  rw [substEndo_apply] at key
  exact key

/-- `1/(x;x)_k` in `S⟦x⟧`. -/
noncomputable def qpochInv (k : ℕ) : PowerSeries S :=
  invOfUnit (∏ i ∈ Finset.range k, (1 - (X : PowerSeries S) ^ (i + 1))) 1

theorem qpoch_mul_qpochInv (k : ℕ) :
    (∏ i ∈ Finset.range k, (1 - (X : PowerSeries S) ^ (i + 1))) * qpochInv k = 1 :=
  mul_invOfUnit _ 1 (by simp [map_prod])

theorem qpochInv_zero : qpochInv (S := S) 0 = 1 := by
  have h := qpoch_mul_qpochInv (S := S) 0
  simpa using h

/-- **Uniqueness of the root, equation form**: for `v = O(u)` and `q 0 = 1`, at most one unit
`D = 1 + O(u)` of `S⟦x⟧⟦u⟧` satisfies `Gsum q D v = 0`. -/
theorem root_unique_Gsum (q : ℕ → PowerSeries S) (hq : q 0 = 1)
    (D D' : (PowerSeries (PowerSeries S))ˣ) (v : PowerSeries (PowerSeries S))
    (hv : constantCoeff v = 0)
    (hD : constantCoeff (D : PowerSeries (PowerSeries S)) = 1)
    (hD' : constantCoeff (D' : PowerSeries (PowerSeries S)) = 1)
    (h : Gsum q D v = 0) (h' : Gsum q D' v = 0) : D = D' :=
  root_unique_powerSeries q hq D D' v hv hD hD'
    ((isRoot_iff_Gsum_eq_zero q D v hv).mpr h) ((isRoot_iff_Gsum_eq_zero q D' v hv).mpr h')

/-- **The involution law, equation form** (conditional on a root `D`): if the unit
`D = 1 + O(u)` of `S⟦x⟧⟦u⟧` satisfies `Gsum q D u = 0`, with `q 0 = 1`, then
`D(u) · D(-u/D(u)) = 1`. -/
theorem involution_Gsum (q : ℕ → PowerSeries S) (hq : q 0 = 1)
    (D : (PowerSeries (PowerSeries S))ˣ)
    (hD : constantCoeff (D : PowerSeries (PowerSeries S)) = 1)
    (h : Gsum q D X = 0) :
    (D : PowerSeries (PowerSeries S)) *
      (D : PowerSeries (PowerSeries S)).subst
        (-X * ((D⁻¹ : (PowerSeries (PowerSeries S))ˣ) : PowerSeries (PowerSeries S))) = 1 :=
  involution_powerSeries q hq D hD ((isRoot_iff_Gsum_eq_zero q D X constantCoeff_X).mpr h)

/-- **The involution law for the series of H61** (conditional on a root `D`): with
`p_k = 1/(x;x)_k`, if the unit `D = 1 + O(u)` of `S⟦x⟧⟦u⟧` is a zero of the bilateral double
series, `Gsum qpochInv D u = 0`, then `D(u) · D(-u/D(u)) = 1`. -/
theorem involution_rogersRamanujan (D : (PowerSeries (PowerSeries S))ˣ)
    (hD : constantCoeff (D : PowerSeries (PowerSeries S)) = 1)
    (h : Gsum qpochInv D X = 0) :
    (D : PowerSeries (PowerSeries S)) *
      (D : PowerSeries (PowerSeries S)).subst
        (-X * ((D⁻¹ : (PowerSeries (PowerSeries S))ˣ) : PowerSeries (PowerSeries S))) = 1 :=
  involution_Gsum qpochInv qpochInv_zero D hD h

/-- **Uniqueness for the series of H61**: at most one unit `D = 1 + O(u)` is a zero of the
bilateral double series with `p_k = 1/(x;x)_k` and `v = u`. -/
theorem root_unique_rogersRamanujan (D D' : (PowerSeries (PowerSeries S))ˣ)
    (hD : constantCoeff (D : PowerSeries (PowerSeries S)) = 1)
    (hD' : constantCoeff (D' : PowerSeries (PowerSeries S)) = 1)
    (h : Gsum qpochInv D X = 0) (h' : Gsum qpochInv D' X = 0) : D = D' :=
  root_unique_Gsum qpochInv qpochInv_zero D D' X constantCoeff_X hD hD' h h'

/-! ### Existence of the root: successive approximation `D ↦ D - G(D, v)` -/

local notation "𝔅" => PowerSeries (PowerSeries S)

local notation "𝔍" => Iad (C (X : PowerSeries S)) (X : PowerSeries (PowerSeries S))

theorem p_zero (q : ℕ → PowerSeries S) (hq : q 0 = 1) : (fun k => (C (q k) : 𝔅)) 0 = 1 := by
  show (C (q 0) : 𝔅) = 1
  rw [hq, map_one]

open Classical in
/-- The unit with a given value (the unit `1` for a non-unit). -/
noncomputable def toUnit (b : 𝔅) : 𝔅ˣ := if h : IsUnit b then h.unit else 1

theorem toUnit_val (b : 𝔅) (hb : b - 1 ∈ 𝔍) : ((toUnit b : 𝔅ˣ) : 𝔅) = b := by
  have h : IsUnit b := by
    have h0 := isUnit_one_add_of_mem (b - 1) hb
    have h1 : 1 + (b - 1) = b := by ring
    rw [h1] at h0
    exact h0
  simp [toUnit, h]

theorem toUnit_one : toUnit (1 : 𝔅) = 1 :=
  Units.ext (by rw [toUnit_val 1 (by rw [sub_self]; exact zero_mem _), Units.val_one])

/-- The approximations `D₀ = 1`, `D_{n+1} = D_n - G(D_n, v)`. -/
noncomputable def rootSeq (q : ℕ → PowerSeries S) (v : 𝔅) : ℕ → 𝔅
  | 0 => 1
  | n + 1 => rootSeq q v n - Gsum q (toUnit (rootSeq q v n)) v

theorem rootSeq_spec (q : ℕ → PowerSeries S) (hq : q 0 = 1) (v : 𝔅) (hv : constantCoeff v = 0)
    (n : ℕ) : rootSeq q v n - 1 ∈ 𝔍 ∧ Gsum q (toUnit (rootSeq q v n)) v ∈ 𝔍 ^ (n + 1) := by
  induction n with
  | zero =>
    have h0 : rootSeq q v 0 = 1 := rfl
    rw [h0, toUnit_one, sub_self, zero_add, pow_one]
    refine ⟨zero_mem _, ?_⟩
    have h1 := G_sub_Gsum_mem q 1 v hv 1 1 1 le_rfl le_rfl
    rw [pow_one] at h1
    have h2 := G_one_mem (C (X : PowerSeries S)) X (fun k => C (q k)) v
      (mem_Iad_of_constantCoeff v hv) 1 1
    have h3 := sub_mem h2 h1
    rw [sub_sub_cancel] at h3
    exact h3
  | succ n ih =>
    obtain ⟨h1, h2⟩ := ih
    have hd' : rootSeq q v (n + 1) =
        rootSeq q v n - Gsum q (toUnit (rootSeq q v n)) v := rfl
    have hI : Gsum q (toUnit (rootSeq q v n)) v ∈ 𝔍 := Ideal.pow_le_self (Nat.succ_ne_zero n) h2
    have h1' : rootSeq q v (n + 1) - 1 ∈ 𝔍 := by
      have h3 : rootSeq q v (n + 1) - 1 =
          (rootSeq q v n - 1) - Gsum q (toUnit (rootSeq q v n)) v := by rw [hd']; ring
      rw [h3]
      exact sub_mem h1 hI
    refine ⟨h1', ?_⟩
    have hU := toUnit_val _ h1
    have hU' := toUnit_val _ h1'
    have hdiff : ((toUnit (rootSeq q v n) : 𝔅ˣ) : 𝔅) - ((toUnit (rootSeq q v (n + 1)) : 𝔅ˣ) : 𝔅) =
        Gsum q (toUnit (rootSeq q v n)) v := by
      rw [hU, hU', hd']
      ring
    have hmem : ((toUnit (rootSeq q v n) : 𝔅ˣ) : 𝔅) - ((toUnit (rootSeq q v (n + 1)) : 𝔅ˣ) : 𝔅) ∈
        𝔍 ^ (n + 1) := by
      rw [hdiff]
      exact h2
    have a1 := G_sub_Gsum_mem q (toUnit (rootSeq q v (n + 1))) v hv (n + 1 + 1) (n + 1 + 1 + 1)
      (n + 1 + 1) (Nat.le_succ _) le_rfl
    have a3 := G_sub_Gsum_mem q (toUnit (rootSeq q v n)) v hv (n + 1 + 1) (n + 1 + 1 + 1)
      (n + 1 + 1) (Nat.le_succ _) le_rfl
    have a2 := G_sub_sub_mem (C (X : PowerSeries S)) X (fun k => C (q k)) (p_zero q hq)
      (toUnit (rootSeq q v n)) (toUnit (rootSeq q v (n + 1))) v (mem_Iad_of_constantCoeff v hv)
      (by rw [hU]; exact h1) (by rw [hU']; exact h1') (n + 1 + 1) (n + 1 + 1) (n + 1) hmem
    have h4 := sub_mem (sub_mem a3 a1) a2
    convert h4 using 1
    linear_combination (-1 : 𝔅) * hdiff

theorem rootSeq_cauchy (q : ℕ → PowerSeries S) (hq : q 0 = 1) (v : 𝔅) (hv : constantCoeff v = 0)
    (j i : ℕ) : rootSeq q v (j + i) - rootSeq q v j ∈ 𝔍 ^ (j + 1) := by
  induction i with
  | zero =>
    rw [add_zero, sub_self]
    exact zero_mem _
  | succ i ih =>
    have hd' : rootSeq q v (j + (i + 1)) =
        rootSeq q v (j + i) - Gsum q (toUnit (rootSeq q v (j + i))) v := rfl
    have h3 : rootSeq q v (j + (i + 1)) - rootSeq q v j =
        (rootSeq q v (j + i) - rootSeq q v j) - Gsum q (toUnit (rootSeq q v (j + i))) v := by
      rw [hd']
      ring
    rw [h3]
    exact sub_mem ih (Ideal.pow_le_pow_right (by omega) (rootSeq_spec q hq v hv (j + i)).2)

/-- The limit of the approximations: the coefficient of `x^m u^n` is read on `D_{n+m}`. -/
noncomputable def rootLim (q : ℕ → PowerSeries S) (v : 𝔅) : 𝔅 :=
  PowerSeries.mk fun n => PowerSeries.mk fun m => coeff m (coeff n (rootSeq q v (n + m)))

theorem rootLim_sub_mem (q : ℕ → PowerSeries S) (hq : q 0 = 1) (v : 𝔅)
    (hv : constantCoeff v = 0) (j : ℕ) : rootLim q v - rootSeq q v j ∈ 𝔍 ^ (j + 1) := by
  refine mem_pow_of_coeff_coeff _ _ fun n m hnm => ?_
  unfold rootLim
  rw [map_sub, map_sub, coeff_mk, coeff_mk, sub_eq_zero]
  obtain ⟨i, rfl⟩ := Nat.exists_eq_add_of_le (show n + m ≤ j by omega)
  have h := coeff_coeff_of_mem_pow _ _ (rootSeq_cauchy q hq v hv (n + m) i) n m (by omega)
  rw [map_sub, map_sub, sub_eq_zero] at h
  exact h.symm

/-- **Existence of the root**: for `v = O(u)` and `q 0 = 1` there is a unit `D ∈ 1 + (x, u)` of
`S⟦x⟧⟦u⟧` with `Gsum q D v = 0`. -/
theorem exists_root (q : ℕ → PowerSeries S) (hq : q 0 = 1) (v : 𝔅) (hv : constantCoeff v = 0) :
    ∃ D : 𝔅ˣ, (D : 𝔅) - 1 ∈ 𝔍 ∧ Gsum q D v = 0 := by
  have hL1 : rootLim q v - 1 ∈ 𝔍 := by
    have h := rootLim_sub_mem q hq v hv 0
    rw [zero_add, pow_one] at h
    exact h
  have hU := toUnit_val _ hL1
  refine ⟨toUnit (rootLim q v), by rw [hU]; exact hL1, ?_⟩
  apply eq_zero_of_forall_mem_pow
  intro N
  refine Ideal.pow_le_pow_right (Nat.le_succ N) ?_
  obtain ⟨hs1, hs2⟩ := rootSeq_spec q hq v hv N
  have hUN := toUnit_val _ hs1
  have hd : ((toUnit (rootLim q v) : 𝔅ˣ) : 𝔅) - ((toUnit (rootSeq q v N) : 𝔅ˣ) : 𝔅) ∈
      𝔍 ^ (N + 1) := by
    rw [hU, hUN]
    exact rootLim_sub_mem q hq v hv N
  have a1 := G_sub_Gsum_mem q (toUnit (rootLim q v)) v hv (N + 1) (N + 1) (N + 1) le_rfl le_rfl
  have a2 := G_sub_Gsum_mem q (toUnit (rootSeq q v N)) v hv (N + 1) (N + 1) (N + 1) le_rfl le_rfl
  have a3 := G_sub_mem_of_sub_mem (C (X : PowerSeries S)) (fun k => C (q k))
    (toUnit (rootLim q v)) (toUnit (rootSeq q v N)) v (N + 1) (N + 1) _ hd
  have h4 := add_mem (add_mem (sub_mem a3 a1) a2) hs2
  convert h4 using 1
  ring

/-- The endomorphism `u ↦ 0` of `S⟦x⟧⟦u⟧`. -/
noncomputable def constEndo : 𝔅 →+* 𝔅 := (C : PowerSeries S →+* 𝔅).comp constantCoeff

theorem constEndo_apply (f : 𝔅) : constEndo f = C (constantCoeff f) := rfl

/-- A root `D ∈ 1 + (x, u)` for some `v = O(u)` is `1 + O(u)`. -/
theorem constantCoeff_root (q : ℕ → PowerSeries S) (hq : q 0 = 1) (D : 𝔅ˣ) (v : 𝔅)
    (hv : constantCoeff v = 0) (hD : (D : 𝔅) - 1 ∈ 𝔍) (h : Gsum q D v = 0) :
    constantCoeff (D : 𝔅) = 1 := by
  have hx : (C (X : PowerSeries S) : 𝔅) ∈ 𝔍 := Ideal.subset_span (by simp)
  have hσx : constEndo (C (X : PowerSeries S) : 𝔅) = C X := by
    rw [constEndo_apply, constantCoeff_C]
  have hσu : constEndo (X : 𝔅) ∈ 𝔍 := by
    rw [constEndo_apply, constantCoeff_X, map_zero]
    exact zero_mem _
  have hσp : ∀ k, constEndo ((fun k => (C (q k) : 𝔅)) k) = (fun k => (C (q k) : 𝔅)) k := by
    intro k
    show constEndo (C (q k) : 𝔅) = C (q k)
    rw [constEndo_apply, constantCoeff_C]
  have hroot := isRoot_map (C (X : PowerSeries S)) X (fun k => C (q k)) D v constEndo hσx hσu
    hσp ((isRoot_iff_Gsum_eq_zero q D v hv).mpr h)
  have hσv : constEndo v = 0 := by rw [constEndo_apply, hv, map_zero]
  rw [hσv] at hroot
  have hD2 := map_unit_sub_one_mem (C (X : PowerSeries S)) X D constEndo
    (by rw [hσx]; exact hx) hσu hD
  have h1 : ((1 : 𝔅ˣ) : 𝔅) - 1 ∈ 𝔍 := by
    rw [Units.val_one, sub_self]
    exact zero_mem _
  have heq := root_unique (C (X : PowerSeries S)) X (fun k => C (q k)) (p_zero q hq)
    isUnit_one_add_of_mem eq_zero_of_forall_mem_pow _ _ 0 (zero_mem _) hD2 h1 hroot
    (isRoot_one_zero _ _ _)
  have h2 : constEndo (D : 𝔅) = 1 := congrArg (fun z : 𝔅ˣ => (z : 𝔅)) heq
  rw [constEndo_apply] at h2
  have h3 := congrArg constantCoeff h2
  rw [constantCoeff_C, map_one] at h3
  exact h3

/-- **Existence and uniqueness of the root** (Proposition 3 of the written proof): for every
`v = O(u)` and coefficients with `q 0 = 1` there is exactly one unit `D = 1 + O(u)` of
`S⟦x⟧⟦u⟧` with `G(D, v) = 0`. -/
theorem existsUnique_root (q : ℕ → PowerSeries S) (hq : q 0 = 1) (v : 𝔅)
    (hv : constantCoeff v = 0) :
    ∃! D : 𝔅ˣ, constantCoeff (D : 𝔅) = 1 ∧ Gsum q D v = 0 := by
  obtain ⟨D, hD, hG⟩ := exists_root q hq v hv
  have hc := constantCoeff_root q hq D v hv hD hG
  exact ⟨D, ⟨hc, hG⟩, fun D' h' => root_unique_Gsum q hq D' D v hv h'.1 hc h'.2 hG⟩

/-- **H61, full statement for formal power series, general coefficients.** For coefficients
`p_k = C (q k)` with `q 0 = 1`: there is a unit `D = 1 + O(u)` of `S⟦x⟧⟦u⟧` with `G(D, u) = 0`;
it is the only one; and it satisfies `D(u) · D(-u/D(u)) = 1`. -/
theorem H61_full (q : ℕ → PowerSeries S) (hq : q 0 = 1) :
    ∃ D : 𝔅ˣ, constantCoeff (D : 𝔅) = 1 ∧ Gsum q D X = 0 ∧
      (∀ D' : 𝔅ˣ, constantCoeff (D' : 𝔅) = 1 → Gsum q D' X = 0 → D' = D) ∧
      (D : 𝔅) * (D : 𝔅).subst (-X * ((D⁻¹ : 𝔅ˣ) : 𝔅)) = 1 := by
  obtain ⟨D, hD, hG⟩ := exists_root q hq X constantCoeff_X
  have hc := constantCoeff_root q hq D X constantCoeff_X hD hG
  exact ⟨D, hc, hG, fun D' hc' hG' => root_unique_Gsum q hq D' D X constantCoeff_X hc' hc hG' hG,
    involution_Gsum q hq D hc hG⟩

/-- **H61 for the series of the hypothesis** (`p_k = 1/(x;x)_k`): the bilateral double series
`G(D, u) = ∑_{k ≥ 0} ∑_{j ∈ ℤ} (-1)^(j+k) D^j u^k x^(e(j,k)) / (x;x)_k` has exactly one zero
`D(u) = 1 + O(u)` in `S⟦x⟧⟦u⟧`, and `D(u) · D(-u/D(u)) = 1`. -/
theorem H61_rogersRamanujan :
    ∃ D : 𝔅ˣ, constantCoeff (D : 𝔅) = 1 ∧ Gsum qpochInv D X = 0 ∧
      (∀ D' : 𝔅ˣ, constantCoeff (D' : 𝔅) = 1 → Gsum qpochInv D' X = 0 → D' = D) ∧
      (D : 𝔅) * (D : 𝔅).subst (-X * ((D⁻¹ : 𝔅ˣ) : 𝔅)) = 1 :=
  H61_full qpochInv qpochInv_zero

end Concrete

end DualScale.Elenchus.Autoresearch.H61Full

section AxiomCheck
open DualScale.Elenchus.Autoresearch.H61Full
#print axioms isRoot_iff_tendsTo_zero
#print axioms tendsTo_symm
#print axioms isRoot_symm
#print axioms tendsTo_unique
#print axioms e_ge_of_lt
#print axioms e_ge_of_outside
#print axioms c_window_mem
#print axioms Gam_cauchy
#print axioms G_cauchy
#print axioms G_one_zero
#print axioms isRoot_one_zero
#print axioms zpow_sub_zpow_mem
#print axioms e_zero_pos
#print axioms c_sub_mem
#print axioms c_zero_sub_mem
#print axioms Gam_sub_mem
#print axioms root_unique
#print axioms map_c
#print axioms map_Gam
#print axioms map_G
#print axioms involution_of_endo
#print axioms coeff_coeff_of_mem_pow
#print axioms eq_zero_of_forall_mem_pow
#print axioms isUnit_one_add_of_mem
#print axioms mem_Iad_of_constantCoeff
#print axioms mem_pow_of_coeff_coeff
#print axioms tendsTo_Gsum
#print axioms Gsum_symm
#print axioms isRoot_iff_Gsum_eq_zero
#print axioms Gsum_one_zero
#print axioms root_unique_powerSeries
#print axioms substEndo_apply
#print axioms substEndo_C
#print axioms substEndo_X
#print axioms involution_powerSeries
#print axioms qpoch_mul_qpochInv
#print axioms qpochInv_zero
#print axioms root_unique_Gsum
#print axioms involution_Gsum
#print axioms involution_rogersRamanujan
#print axioms root_unique_rogersRamanujan
#print axioms neg_unit_add_one_mem
#print axioms Gam_sub_mem_span
#print axioms G_sub_mem_of_sub_mem
#print axioms G_sub_sub_mem
#print axioms G_one_mem
#print axioms map_Iad_le
#print axioms isRoot_map
#print axioms map_unit_sub_one_mem
#print axioms G_sub_Gsum_mem
#print axioms p_zero
#print axioms toUnit_val
#print axioms toUnit_one
#print axioms rootSeq_spec
#print axioms rootSeq_cauchy
#print axioms rootLim_sub_mem
#print axioms exists_root
#print axioms constEndo_apply
#print axioms constantCoeff_root
#print axioms existsUnique_root
#print axioms H61_full
#print axioms H61_rogersRamanujan
end AxiomCheck
