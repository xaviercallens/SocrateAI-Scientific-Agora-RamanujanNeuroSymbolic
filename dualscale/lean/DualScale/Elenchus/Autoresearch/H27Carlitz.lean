import DualScale.Elenchus.Autoresearch.H27

/-!
# H27, the family `d = M`: `Φ_M ∣ L0(X, M)` iff `M ≡ ±2 (mod 5)`

`L0 b M = ∑_k b^(k²) [M-k, k]` is Schur's polynomial (the `q`-Fibonacci number `F_{M+1}(q)`).

## What is proved

* `L0_vanish_self`: `L0(ζ, M) = 0` for `ζ` a primitive `M`-th root of unity, `M ≡ ±2 (mod 5)`.
* `L0_ne_zero_self`: `L0(ζ, M) ≠ 0` for `M ≡ 0, 1, 4 (mod 5)`, `M > 0`.
* `cyclotomic_dvd_L0_self_iff`: for `M > 0`, `Φ_M ∣ L0(X, M)` iff `M ≡ ±2 (mod 5)`.
* `cyclotomic_dvd_L0_of_H27`: the "if" direction of hypothesis H27 for `L0`: `Φ_d ∣ L0(X, M)`
  when `d = M ≡ ±2 (mod 5)`, or when `5 ∣ d` and `d ∣ M + 1`.

## Status: known mathematics

Both divisibility families are in the literature. `cyclotomic_dvd_L0_self_iff` is a lemma of
Carlitz (stated as Lemma 1.1 in J. Cigler, *Some divisibility properties of q-Fibonacci
numbers*, arXiv:1604.07977), with the same proof: at a primitive `M`-th root every Gaussian
binomial `[M, c]` with `0 < c < M` vanishes, so only the terms `c ∈ {0, M}` of the
Schur–Andrews sum survive. The family `5 ∣ d ∣ M + 1` goes back to H. Pan (Discrete Math. 306
(2006)), as reported in Cigler's survey (equation (1.7) there for `d = M + 1`).

## What is NOT proved

The converse of H27 (no cyclotomic factor of `L0(X, M)` other than these) is not proved, for
any `d ≠ M`. It was not found in the sources read. Evidence only: `experiments/h27_round2.py`.

No custom axiom, no unfinished proof.
-/

open DualScale.Elenchus.LostNotebook.RogersRamanujan Polynomial

namespace DualScale.Elenchus.Autoresearch.H27

section Root
variable {K : Type*} [CommRing K] [IsDomain K]

/-- At a primitive `M`-th root, a term of the first Schur–Andrews sum vanishes unless its
Gaussian binomial is `[M, 0]` or `[M, M]`. -/
lemma tt_zero_of (ζ : K) (M : ℕ) (hζ : IsPrimitiveRoot ζ M) (j : ℤ)
    (h0 : (M : ℤ) - 5 * j ≠ 0) (h1 : (M : ℤ) - 5 * j ≠ 1)
    (h2 : (M : ℤ) - 5 * j ≠ 2 * M) (h3 : (M : ℤ) - 5 * j ≠ 2 * M + 1) :
    tt ζ 0 M j = 0 := by
  unfold tt
  have hz : gz ζ M ((((M : ℕ) : ℤ) - ((0 : ℕ) : ℤ) - 5 * j) / 2) = 0 := by
    by_cases g1 : ((((M : ℕ) : ℤ) - ((0 : ℕ) : ℤ) - 5 * j) / 2) < 0
    · exact gz_neg _ _ _ g1
    by_cases g2 : (M : ℤ) < ((((M : ℕ) : ℤ) - ((0 : ℕ) : ℤ) - 5 * j) / 2)
    · exact gz_big _ _ _ g2
    obtain ⟨k, hk⟩ : ∃ k : ℕ, (k : ℤ) = ((((M : ℕ) : ℤ) - ((0 : ℕ) : ℤ) - 5 * j) / 2) :=
      ⟨(((((M : ℕ) : ℤ) - ((0 : ℕ) : ℤ) - 5 * j) / 2)).toNat, by omega⟩
    rw [← hk, gz_natCast]
    have : k ≠ 0 ∧ k ≠ M := by push_cast at hk; omega
    obtain ⟨k', rfl⟩ : ∃ k', k = k' + 1 := ⟨k - 1, by omega⟩
    exact gb_d_zero ζ M hζ k' (by omega)
  rw [hz]; simp

omit [IsDomain K] in
lemma tt_low (ζ : K) (M : ℕ) (j : ℤ) (h : (M : ℤ) - 5 * j = 0 ∨ (M : ℤ) - 5 * j = 1) :
    tt ζ 0 M j = ζ ^ pexp 3 j := by
  unfold tt
  have : (((M : ℕ) : ℤ) - ((0 : ℕ) : ℤ) - 5 * j) / 2 = ((0 : ℕ) : ℤ) := by push_cast; omega
  rw [this, gz_natCast, gb_n_zero, mul_one]

omit [IsDomain K] in
lemma tt_high (ζ : K) (M : ℕ) (j : ℤ)
    (h : (M : ℤ) - 5 * j = 2 * M ∨ (M : ℤ) - 5 * j = 2 * M + 1) :
    tt ζ 0 M j = ζ ^ pexp 3 j := by
  unfold tt
  have : (((M : ℕ) : ℤ) - ((0 : ℕ) : ℤ) - 5 * j) / 2 = ((M : ℕ) : ℤ) := by push_cast; omega
  rw [this, gz_natCast, gb_self, mul_one]

lemma sgn_ne_zero (j : ℤ) : (sgn j : K) ≠ 0 := by
  unfold sgn; split_ifs <;> simp

omit [IsDomain K] in
lemma sgn_neg (j : ℤ) : (sgn (-j) : K) = sgn j := by
  unfold sgn
  simp

/-- `L0(ζ, M) = 0` at a primitive `M`-th root of unity when `M ≡ ±2 (mod 5)`. -/
theorem L0_vanish_self (ζ : K) (M : ℕ) (hM : M % 5 = 2 ∨ M % 5 = 3)
    (hζ : IsPrimitiveRoot ζ M) : L0 ζ M = 0 := by
  rw [L0_eq_Fa]
  unfold Fa FS
  refine Finset.sum_eq_zero fun j _ => ?_
  rw [tt_zero_of ζ M hζ j (by omega) (by omega) (by omega) (by omega)]; simp

/-- `L0(ζ, M) ≠ 0` at a primitive `M`-th root of unity when `M ≡ 0, 1, 4 (mod 5)`. -/
theorem L0_ne_zero_self (ζ : K) (M : ℕ) (hM0 : 0 < M)
    (hM : M % 5 = 0 ∨ M % 5 = 1 ∨ M % 5 = 4) (hζ : IsPrimitiveRoot ζ M) : L0 ζ M ≠ 0 := by
  have hζ0 : ζ ≠ 0 := by
    intro h0
    have := hζ.pow_eq_one
    rw [h0, zero_pow (by omega)] at this
    exact zero_ne_one this
  rw [L0_eq_Fa]
  unfold Fa FS
  rcases hM with hM | hM | hM
  · -- two surviving terms, `j = ± M / 5`
    obtain ⟨e, he⟩ : ∃ e : ℕ, M = 5 * e := ⟨M / 5, by omega⟩
    have he0 : 0 < e := by omega
    have hsum : ∑ j ∈ Finset.Icc (-((M : ℤ) + 2)) ((M : ℤ) + 2), (sgn j : K) * tt ζ 0 M j =
        ∑ j ∈ ({(e : ℤ), -(e : ℤ)} : Finset ℤ), (sgn j : K) * tt ζ 0 M j := by
      symm
      apply Finset.sum_subset
      · intro j hj
        simp only [Finset.mem_insert, Finset.mem_singleton] at hj
        simp only [Finset.mem_Icc]
        omega
      · intro j _ hj
        simp only [Finset.mem_insert, Finset.mem_singleton, not_or] at hj
        rw [tt_zero_of ζ M hζ j (by omega) (by omega) (by omega) (by omega)]; simp
    have hne : (e : ℤ) ≠ -(e : ℤ) := by omega
    rw [hsum, Finset.sum_pair hne, tt_low ζ M e (by omega), tt_high ζ M (-e) (by omega), sgn_neg]
    have hE : pexp 3 (e : ℤ) = pexp 3 (-(e : ℤ)) + e := by
      have h1 := two_pexp 3 (by norm_num) (e : ℤ)
      have h2 := two_pexp 3 (by norm_num) (-(e : ℤ))
      push_cast at h1 h2
      have : 2 * (pexp 3 (e : ℤ) : ℤ) = 2 * ((pexp 3 (-(e : ℤ)) : ℤ) + e) := by
        linear_combination h1 - h2
      omega
    rw [hE, pow_add]
    intro hzero
    have hfac : (sgn (e : ℤ) : K) * ζ ^ pexp 3 (-(e : ℤ)) * (ζ ^ e + 1) = 0 := by
      linear_combination hzero
    rcases mul_eq_zero.mp hfac with h | h
    · exact (mul_ne_zero (sgn_ne_zero _) (pow_ne_zero _ hζ0)) h
    · have h2 : ζ ^ (2 * e) = 1 := by
        rw [mul_comm, pow_mul]
        linear_combination (ζ ^ e - 1) * h
      exact hζ.pow_ne_one_of_pos_of_lt (by omega) (by omega) h2
  · -- one surviving term, `j = (M - 1) / 5`
    obtain ⟨e, he⟩ : ∃ e : ℕ, M = 5 * e + 1 := ⟨M / 5, by omega⟩
    have hsum : ∑ j ∈ Finset.Icc (-((M : ℤ) + 2)) ((M : ℤ) + 2), (sgn j : K) * tt ζ 0 M j =
        (sgn (e : ℤ) : K) * tt ζ 0 M e := by
      apply Finset.sum_eq_single
      · intro j _ hj
        rw [tt_zero_of ζ M hζ j (by omega) (by omega) (by omega) (by omega)]; simp
      · intro hnot
        exact absurd (by simp only [Finset.mem_Icc]; omega) hnot
    rw [hsum, tt_low ζ M e (by omega)]
    exact mul_ne_zero (sgn_ne_zero _) (pow_ne_zero _ hζ0)
  · -- one surviving term, `j = -(M + 1) / 5`
    obtain ⟨e, he⟩ : ∃ e : ℕ, M + 1 = 5 * e := ⟨(M + 1) / 5, by omega⟩
    have hsum : ∑ j ∈ Finset.Icc (-((M : ℤ) + 2)) ((M : ℤ) + 2), (sgn j : K) * tt ζ 0 M j =
        (sgn (-(e : ℤ)) : K) * tt ζ 0 M (-(e : ℤ)) := by
      apply Finset.sum_eq_single
      · intro j _ hj
        rw [tt_zero_of ζ M hζ j (by omega) (by omega) (by omega) (by omega)]; simp
      · intro hnot
        exact absurd (by simp only [Finset.mem_Icc]; omega) hnot
    rw [hsum, tt_high ζ M (-(e : ℤ)) (by omega)]
    exact mul_ne_zero (sgn_ne_zero _) (pow_ne_zero _ hζ0)

end Root

lemma aeval_L0 (ζ : ℂ) (m : ℕ) : aeval ζ (L0 (X : ℤ[X]) m) = L0 ζ m := by
  have := eq_of_rec ζ (fun m => aeval ζ (L0 (X : ℤ[X]) m)) (L0 ζ)
    (fun M => by simp [L0_rec]) (L0_rec ζ) (by simp [L0]) (by simp [L0, Finset.sum_range_succ])
  exact this _

/-- **Carlitz's lemma.** For `M > 0`, the `M`-th cyclotomic polynomial divides Schur's
polynomial `L0(X, M)` if and only if `M ≡ ±2 (mod 5)`. -/
theorem cyclotomic_dvd_L0_self_iff (M : ℕ) (hM : 0 < M) :
    cyclotomic M ℤ ∣ L0 (X : ℤ[X]) M ↔ (M % 5 = 2 ∨ M % 5 = 3) := by
  set ζ : ℂ := Complex.exp (2 * Real.pi * Complex.I / M) with hζdef
  have hζ : IsPrimitiveRoot ζ M := Complex.isPrimitiveRoot_exp M hM.ne'
  constructor
  · intro hdvd
    by_contra hres
    have hne : L0 ζ M ≠ 0 := L0_ne_zero_self ζ M hM (by omega) hζ
    obtain ⟨g, hg⟩ := hdvd
    have h := congrArg (aeval ζ) hg
    rw [map_mul, cyclotomic_eq_minpoly hζ hM, minpoly.aeval, zero_mul, aeval_L0] at h
    exact hne h
  · intro hres
    rw [cyclotomic_eq_minpoly hζ hM]
    exact minpoly.isIntegrallyClosed_dvd (hζ.isIntegral hM)
      (by rw [aeval_L0, L0_vanish_self ζ M hres hζ])

/-- The "if" direction of H27 for `L0`: both families of cyclotomic factors. -/
theorem cyclotomic_dvd_L0_of_H27 (M d : ℕ) (hd : 0 < d)
    (h : (d = M ∧ (M % 5 = 2 ∨ M % 5 = 3)) ∨ (5 ∣ d ∧ d ∣ M + 1)) :
    cyclotomic d ℤ ∣ L0 (X : ℤ[X]) M := by
  rcases h with ⟨rfl, hres⟩ | ⟨h5, k, hk⟩
  · exact (cyclotomic_dvd_L0_self_iff d hd).mpr hres
  · obtain ⟨k', rfl⟩ : ∃ k', k = k' + 1 := ⟨k - 1, by
      rcases k with _ | k
      · simp at hk
      · simp⟩
    have hM : M = k' * d + (d - 1) := by
      rw [mul_add, mul_one, mul_comm] at hk
      omega
    rw [hM]
    exact cyclotomic_dvd_L0 d h5 hd k'

/-- Negative control: `Φ₁ = X - 1` does not divide `L0(X, 1)`, and `Φ₄` does not divide
`L0(X, 4)` (residues `1` and `4` mod 5). -/
theorem neg_ctrl_one : ¬ cyclotomic 1 ℤ ∣ L0 (X : ℤ[X]) 1 := by
  rw [cyclotomic_dvd_L0_self_iff 1 (by norm_num)]; decide

theorem neg_ctrl_four : ¬ cyclotomic 4 ℤ ∣ L0 (X : ℤ[X]) 4 := by
  rw [cyclotomic_dvd_L0_self_iff 4 (by norm_num)]; decide

/-- Positive control: `Φ₂ = X + 1` divides `L0(X, 2) = 1 + X`. -/
theorem pos_ctrl_two : cyclotomic 2 ℤ ∣ L0 (X : ℤ[X]) 2 :=
  (cyclotomic_dvd_L0_self_iff 2 (by norm_num)).mpr (by decide)

end DualScale.Elenchus.Autoresearch.H27
