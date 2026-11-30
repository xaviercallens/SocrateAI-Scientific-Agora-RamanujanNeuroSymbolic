import Mathlib
import DualScale.Elenchus.LostNotebook.RogersRamanujan

/-!
# H27: cyclotomic factors of the finite Rogers-Ramanujan (Schur) polynomials

Source: docs/elenchus/autoresearch/hypotheses/H27.md, deep/H27.md.
Objects: `L0 b M = sum_k b^(k^2) [M-k,k]` and `L1 b M = sum_{k<M} b^(k^2+k) [M-1-k,k]`
from `DualScale.Elenchus.LostNotebook.RogersRamanujan` (Schur's polynomials; L0 is the
q-Fibonacci polynomial, L1 its companion). Both satisfy `u(M+2) = u(M+1) + b^(M+1) u(M)`.

## What is proved (no sorry, no axiom beyond propext, Classical.choice, Quot.sound)

For every `d > 0` with `5 | d` and every `k : ℕ` (`cyclotomic d ℤ` is the d-th cyclotomic polynomial):

* `cyclotomic_dvd_L1`: `Phi_d | L1(X, k*d)`;
* `cyclotomic_dvd_L0`: `Phi_d | L0(X, k*d + d - 1)`  (that is, `d | M + 1` with `M = (k+1) d - 1`).

This is the "extra family" of H27 (the d with 5 | d), in the direction "divisor => Phi_d divides",
for ALL such d at once. Proof structure:
1. `shift_mul`, `L1_period`, `L0_period`: if the recurrence is evaluated at a root of unity
   `zeta^d = 1`, one vanishing `L1(zeta, d) = 0` (resp. `L0(zeta, d-1) = 0`) propagates to every
   multiple (the coefficients `zeta^(n+1)` are d-periodic; solution space is 2-dimensional).
2. `gb_d_zero`: `[d, k]_zeta = 0` for 0 < k < d (zeta primitive); `gb_pred`:
   `zeta^T(m) [d-1, m] = (-1)^m` (T(m) = m(m+1)/2).
3. `L1_vanish`: with the Schur-Andrews form `L1 = sum_j (-1)^j b^(j(5j+3)/2) [M, floor((M-1-5j)/2)]`
   (proved in the imported file) at `M = d`, every term vanishes because 5 | d.
4. `L0_vanish`: with the first Schur-Andrews form at `M = d-1`, the terms for `-e <= j < e`
   (`d = 5e`) cancel in adjacent pairs `(j, j+1)`, `j + e` even (`pair_zero`); all other terms are 0.
5. `cyclotomic_dvd_*`: evaluation at `exp(2 pi i / d)` and `minpoly ℤ zeta = cyclotomic d ℤ`.

## What is NOT proved
* The converse (these are ALL the cyclotomic factors) and the family `Phi_M | L0(M)` for
  `M = +-2 mod 5` (the arXiv 1604.07977 case, not proved here), and `Phi_{M+1} | L1(M)`.
  Evidence only for those: experiments/h27.py, h27_round2.py.
* No claim of novelty: nothing here is claimed new (the d with 5 | d family follows from
  Schur's formula; whether it is written in the literature was not established).
-/

open DualScale.Elenchus.LostNotebook.RogersRamanujan Polynomial

namespace DualScale.Elenchus.Autoresearch.H27

/-- Triangular numbers `m(m+1)/2`. -/
def tri : ℕ → ℕ
  | 0 => 0
  | m + 1 => tri m + (m + 1)

lemma two_tri (m : ℕ) : 2 * tri m = m * (m + 1) := by
  induction m with
  | zero => rfl
  | succ m ih => simp only [tri]; nlinarith [ih]

section Algebra
variable {R : Type*} [CommRing R]

lemma shift_mul (ζ : R) (d : ℕ) (hd : ζ ^ d = 1) (X Y : ℕ → R)
    (hX : ∀ M, X (M + 2) = X (M + 1) + ζ ^ (M + 1) * X M)
    (hY : ∀ M, Y (M + 2) = Y (M + 1) + ζ ^ (M + 1) * Y M) (c : R)
    (h0 : X d = c * Y 0) (h1 : X (d + 1) = c * Y 1) : ∀ n, X (d + n) = c * Y n := by
  refine eq_of_rec ζ (fun n => X (d + n)) (fun n => c * Y n) ?_ ?_ ?_ ?_
  · intro M
    have := hX (d + M)
    have e : ζ ^ (d + M + 1) = ζ ^ (M + 1) := by
      rw [show d + M + 1 = d + (M + 1) by ring, pow_add, hd, one_mul]
    rw [e] at this
    exact this
  · intro M
    simp only [hY M, mul_add]
    ring
  · simpa using h0
  · simpa using h1

lemma L1_period (ζ : R) (d : ℕ) (hd : ζ ^ d = 1) (h : L1 ζ d = 0) : ∀ k, L1 ζ (k * d) = 0 := by
  have h0 : L1 ζ 0 = 0 := by simp [L1]
  have h1 : L1 ζ 1 = 1 := by simp [L1]
  have hs := shift_mul ζ d hd (L1 ζ) (L1 ζ) (L1_rec ζ) (L1_rec ζ) (L1 ζ (d + 1))
    (by rw [h, h0]; simp) (by rw [h1]; simp)
  intro k
  induction k with
  | zero => simpa using h0
  | succ k ih =>
    have := hs (k * d)
    rw [show (k + 1) * d = d + k * d by ring, this, ih]; simp

lemma L0_period (ζ : R) (n : ℕ) (hd : ζ ^ (n + 1) = 1) (h : L0 ζ n = 0) :
    ∀ k, L0 ζ (k * (n + 1) + n) = 0 := by
  have h0 : L0 ζ 0 = 1 := by simp [L0]
  have h1 : L0 ζ 1 = 1 := by simp [L0, Finset.sum_range_succ]
  have hr := L0_rec ζ n
  rw [h, mul_zero, add_zero] at hr
  have hs := shift_mul ζ (n + 1) hd (L0 ζ) (L0 ζ) (L0_rec ζ) (L0_rec ζ) (L0 ζ (n + 1))
    (by rw [h0]; simp) (by rw [h1, ← hr]; simp)
  intro k
  induction k with
  | zero => simpa using h
  | succ k ih =>
    have := hs (k * (n + 1) + n)
    rw [show (k + 1) * (n + 1) + n = (n + 1) + (k * (n + 1) + n) by ring, this, ih]; simp

lemma gb_ratio (b : R) (n k : ℕ) :
    (1 - b ^ (n - k)) * gb b n k = (1 - b ^ (k + 1)) * gb b n (k + 1) := by
  have h1 := gb_succ_succ b n k
  have h2 := gb_pas2 b n k
  linear_combination h2 - h1

end Algebra

section Root
variable {K : Type*} [CommRing K] [IsDomain K]

lemma gb_d_zero (ζ : K) (d : ℕ) (hζ : IsPrimitiveRoot ζ d) :
    ∀ k, k + 1 < d → gb ζ d (k + 1) = 0 := by
  have step : ∀ k, k + 1 < d → (1 - ζ ^ (d - k)) * gb ζ d k = 0 → gb ζ d (k + 1) = 0 := by
    intro k hk h
    have := gb_ratio ζ d k
    rw [h] at this
    rcases mul_eq_zero.mp this.symm with h' | h'
    · exact absurd (sub_eq_zero.mp h').symm (hζ.pow_ne_one_of_pos_of_lt (by omega) hk)
    · exact h'
  intro k
  induction k with
  | zero => intro hk; exact step 0 hk (by rw [Nat.sub_zero, hζ.pow_eq_one]; simp)
  | succ k ih => intro hk; exact step (k + 1) hk (by rw [ih (by omega)]; simp)

lemma gb_pred (ζ : K) (n : ℕ) (hζ : IsPrimitiveRoot ζ (n + 1)) :
    ∀ m, m ≤ n → ζ ^ tri m * gb ζ n m = (-1) ^ m := by
  intro m
  induction m with
  | zero => intro _; simp [tri, gb_n_zero]
  | succ m ih =>
    intro hm
    have h0 := gb_d_zero ζ (n + 1) hζ m (by omega)
    rw [gb_succ_succ] at h0
    have := ih (by omega)
    have e : ζ ^ tri (m + 1) = ζ ^ tri m * ζ ^ (m + 1) := by rw [tri, pow_add]
    rw [e, pow_succ (-1 : K) m]
    linear_combination (-1 : K) * this + ζ ^ tri m * h0

/-- Vanishing of the second Schur polynomial at a primitive `d`-th root, `5 ∣ d`. -/
theorem L1_vanish (ζ : K) (d e : ℕ) (hd : d = 5 * e) (hζ : IsPrimitiveRoot ζ d) :
    L1 ζ d = 0 := by
  rw [L1_eq_Fa]
  unfold Fa FS
  refine Finset.sum_eq_zero fun j _ => ?_
  unfold tt
  have hz : gz ζ d ((((d : ℕ) : ℤ) - ((1 : ℕ) : ℤ) - 5 * j) / 2) = 0 := by
    by_cases h1 : ((((d : ℕ) : ℤ) - ((1 : ℕ) : ℤ) - 5 * j) / 2) < 0
    · exact gz_neg _ _ _ h1
    by_cases h2 : (d : ℤ) < ((((d : ℕ) : ℤ) - ((1 : ℕ) : ℤ) - 5 * j) / 2)
    · exact gz_big _ _ _ h2
    obtain ⟨k, hk⟩ : ∃ k : ℕ, (k : ℤ) = ((((d : ℕ) : ℤ) - ((1 : ℕ) : ℤ) - 5 * j) / 2) :=
      ⟨(((((d : ℕ) : ℤ) - ((1 : ℕ) : ℤ) - 5 * j) / 2)).toNat, by omega⟩
    rw [← hk, gz_natCast]
    have : k ≠ 0 ∧ k ≠ d := by push_cast at hk; omega
    obtain ⟨k', rfl⟩ : ∃ k', k = k' + 1 := ⟨k - 1, by omega⟩
    exact gb_d_zero ζ d hζ k' (by omega)
  rw [hz]; simp

/-- Adjacent terms of the first Schur-Andrews sum cancel (`d = n + 1 = 5 e`). -/
lemma pair_zero (ζ : K) (n e : ℕ) (hn : n + 1 = 5 * e) (hζ : IsPrimitiveRoot ζ (n + 1))
    (r : ℕ) (hr : r < e) (j : ℤ) (hj : j = (e : ℤ) - 2 * r - 2) :
    sgn j * tt ζ 0 n j + sgn (j + 1) * tt ζ 0 n (j + 1) = 0 := by
  have hn' : (n : ℤ) + 1 = 5 * e := by exact_mod_cast hn
  unfold tt
  have c1 : (((n : ℤ) - ((0 : ℕ) : ℤ) - 5 * j) / 2) = ((5 * r + 4 : ℕ) : ℤ) := by
    push_cast; omega
  have c2 : (((n : ℤ) - ((0 : ℕ) : ℤ) - 5 * (j + 1)) / 2) = ((5 * r + 2 : ℕ) : ℤ) := by
    push_cast; omega
  rw [c1, c2, gz_natCast, gz_natCast, sgn_succ]
  have hA := gb_pred ζ n hζ (5 * r + 4) (by omega)
  have hB := gb_pred ζ n hζ (5 * r + 2) (by omega)
  have hone : ζ ^ (n + 1) = 1 := hζ.pow_eq_one
  have hz : ζ ≠ 0 := by
    intro h0; rw [h0, zero_pow (by omega)] at hone; exact zero_ne_one hone
  have hE : pexp 3 (j + 1) + tri (5 * r + 4) = pexp 3 j + tri (5 * r + 2) + (n + 1) := by
    have h1 := two_pexp 3 (by norm_num) (j + 1)
    have h2 := two_pexp 3 (by norm_num) j
    have h3 := two_tri (5 * r + 4)
    have h4 := two_tri (5 * r + 2)
    have h3' : (2 : ℤ) * (tri (5 * r + 4) : ℤ) = ((5 * r + 4 : ℕ) : ℤ) * ((5 * r + 4 : ℕ) + 1) := by
      exact_mod_cast h3
    have h4' : (2 : ℤ) * (tri (5 * r + 2) : ℤ) = ((5 * r + 2 : ℕ) : ℤ) * ((5 * r + 2 : ℕ) + 1) := by
      exact_mod_cast h4
    push_cast at h3' h4' h1 h2
    have : (2 : ℤ) * ((pexp 3 (j + 1) : ℤ) + tri (5 * r + 4)) =
        2 * ((pexp 3 j : ℤ) + tri (5 * r + 2) + ((n : ℤ) + 1)) := by
      subst hj
      nlinarith [h1, h2, h3', h4', hn']
    omega
  have key : ζ ^ pexp 3 j * gb ζ n (5 * r + 4) = ζ ^ pexp 3 (j + 1) * gb ζ n (5 * r + 2) := by
    have hu : ζ ^ (tri (5 * r + 4) + tri (5 * r + 2)) ≠ 0 := pow_ne_zero _ hz
    apply mul_left_cancel₀ hu
    have l1 : ζ ^ (tri (5 * r + 4) + tri (5 * r + 2)) * (ζ ^ pexp 3 j * gb ζ n (5 * r + 4)) =
        ζ ^ (pexp 3 j + tri (5 * r + 2)) * (ζ ^ tri (5 * r + 4) * gb ζ n (5 * r + 4)) := by
      rw [pow_add, pow_add]; ring
    have l2 : ζ ^ (tri (5 * r + 4) + tri (5 * r + 2)) * (ζ ^ pexp 3 (j + 1) * gb ζ n (5 * r + 2)) =
        ζ ^ (pexp 3 (j + 1) + tri (5 * r + 4)) * (ζ ^ tri (5 * r + 2) * gb ζ n (5 * r + 2)) := by
      rw [pow_add, pow_add]; ring
    rw [l1, l2, hA, hB, hE, pow_add (ζ) _ (n + 1), hone, mul_one,
      show 5 * r + 4 = (5 * r + 2) + 2 by ring, pow_add (-1 : K) (5 * r + 2) 2]
    norm_num
  linear_combination (sgn j : K) * key

/-- **Key vanishing**: `L0(zeta, d - 1) = 0` for `zeta` a primitive `d`-th root, `5 ∣ d`. -/
theorem L0_vanish (ζ : K) (n e : ℕ) (hn : n + 1 = 5 * e) (hζ : IsPrimitiveRoot ζ (n + 1)) :
    L0 ζ n = 0 := by
  have hn' : (n : ℤ) + 1 = 5 * e := by exact_mod_cast hn
  rw [L0_eq_Fa, FS_eq ζ 0 n (by omega) ((n : ℤ) + 2) le_rfl]
  unfold FS
  have hsub : ∑ j ∈ Finset.Icc (-((n : ℤ) + 2)) ((n : ℤ) + 2), sgn j * tt ζ 0 n j =
      ∑ j ∈ Finset.Ico (-(e : ℤ)) e, sgn j * tt ζ 0 n j := by
    symm
    apply Finset.sum_subset
    · intro j hj; simp only [Finset.mem_Ico, Finset.mem_Icc] at hj ⊢; omega
    · intro j hj hj2
      simp only [Finset.mem_Icc, Finset.mem_Ico, not_and_or, not_le, not_lt] at hj hj2
      have : tt ζ 0 n j = 0 := by
        unfold tt
        rcases hj2 with h | h
        · rw [gz_big _ _ _ (by push_cast; omega)]; simp
        · rw [gz_neg _ _ _ (by push_cast; omega)]; simp
      rw [this]; simp
  rw [hsub]
  have pair : ∀ r : ℕ, r < e → ∀ j : ℤ, j = (e : ℤ) - 2 * r - 2 →
      sgn j * tt ζ 0 n j + sgn (j + 1) * tt ζ 0 n (j + 1) = 0 :=
    fun r hr j hj => pair_zero ζ n e hn hζ r hr j hj
  refine Finset.sum_involution (fun j _ => if (j + e) % 2 = 0 then j + 1 else j - 1) ?_ ?_ ?_ ?_
  · intro j hj
    simp only [Finset.mem_Ico] at hj
    by_cases h : (j + e) % 2 = 0
    · obtain ⟨r, hr, hjr⟩ : ∃ r : ℕ, r < e ∧ j = (e : ℤ) - 2 * r - 2 :=
        ⟨((e - j) / 2 - 1).toNat, by omega, by omega⟩
      simp only [h, ite_true]
      exact pair r hr j hjr
    · obtain ⟨r, hr, hjr⟩ : ∃ r : ℕ, r < e ∧ j - 1 = (e : ℤ) - 2 * r - 2 :=
        ⟨((e - j - 1) / 2).toNat, by omega, by omega⟩
      simp only [h, ite_false]
      have := pair r hr (j - 1) hjr
      rw [sub_add_cancel] at this
      rw [add_comm]; exact this
  · intro j _ _
    by_cases h : (j + e) % 2 = 0 <;> simp only [h, ite_true, ite_false] <;> omega
  · intro j hj
    simp only [Finset.mem_Ico] at hj ⊢
    by_cases h : (j + e) % 2 = 0 <;> simp only [h, ite_true, ite_false] <;> omega
  · intro j hj
    simp only [Finset.mem_Ico] at hj
    by_cases h : (j + e) % 2 = 0
    · have : ¬ (j + 1 + e) % 2 = 0 := by omega
      simp only [h, ite_true, this, ite_false]; ring
    · have : (j - 1 + e) % 2 = 0 := by omega
      simp only [h, ite_false, this, ite_true]; ring

/-- The d-th cyclotomic polynomial divides `L1(X, k d)` when `5 ∣ d`. -/
theorem cyclotomic_dvd_L1 (d : ℕ) (hd5 : 5 ∣ d) (hd : 0 < d) (k : ℕ) :
    cyclotomic d ℤ ∣ L1 (X : ℤ[X]) (k * d) := by
  obtain ⟨e, he⟩ := hd5
  set ζ : ℂ := Complex.exp (2 * Real.pi * Complex.I / d) with hζdef
  have hζ : IsPrimitiveRoot ζ d := Complex.isPrimitiveRoot_exp d hd.ne'
  have hev : aeval ζ (L1 (X : ℤ[X]) (k * d)) = L1 ζ (k * d) := by
    have := eq_of_rec ζ (fun n => aeval ζ (L1 (X : ℤ[X]) n)) (L1 ζ)
      (fun M => by simp [L1_rec]) (L1_rec ζ) (by simp [L1]) (by simp [L1])
    exact this _
  have hz : L1 ζ (k * d) = 0 := L1_period ζ d hζ.pow_eq_one (L1_vanish ζ d e he hζ) k
  rw [cyclotomic_eq_minpoly hζ hd]
  exact minpoly.isIntegrallyClosed_dvd (hζ.isIntegral hd) (by rw [hev, hz])

/-- The d-th cyclotomic polynomial divides `L0(X, k d + d - 1)` when `5 ∣ d`. -/
theorem cyclotomic_dvd_L0 (d : ℕ) (hd5 : 5 ∣ d) (hd : 0 < d) (k : ℕ) :
    cyclotomic d ℤ ∣ L0 (X : ℤ[X]) (k * d + (d - 1)) := by
  obtain ⟨e, he⟩ := hd5
  obtain ⟨n, hn⟩ : ∃ n, d = n + 1 := ⟨d - 1, by omega⟩
  subst hn
  set ζ : ℂ := Complex.exp (2 * Real.pi * Complex.I / (n + 1 : ℕ)) with hζdef
  have hζ : IsPrimitiveRoot ζ (n + 1) := Complex.isPrimitiveRoot_exp (n + 1) hd.ne'
  have hev : aeval ζ (L0 (X : ℤ[X]) (k * (n + 1) + (n + 1 - 1))) = L0 ζ (k * (n + 1) + (n + 1 - 1)) := by
    have := eq_of_rec ζ (fun m => aeval ζ (L0 (X : ℤ[X]) m)) (L0 ζ)
      (fun M => by simp [L0_rec]) (L0_rec ζ) (by simp [L0]) (by simp [L0, Finset.sum_range_succ])
    exact this _
  have hz : L0 ζ (k * (n + 1) + (n + 1 - 1)) = 0 := by
    rw [Nat.add_sub_cancel]
    exact L0_period ζ n hζ.pow_eq_one (L0_vanish ζ n e he hζ) k
  rw [cyclotomic_eq_minpoly hζ hd]
  exact minpoly.isIntegrallyClosed_dvd (hζ.isIntegral hd) (by rw [hev, hz])

end Root
end DualScale.Elenchus.Autoresearch.H27
