import Mathlib

open PowerSeries Finset

namespace DualScale.Elenchus.Autoresearch.H45

abbrev PS := PowerSeries ℚ

/-- `P k = 1 / (1 - q^k) = ∑_j q^(k j)`, written as an explicit series. -/
noncomputable def P (k : ℕ) : PS := PowerSeries.mk fun m => if k ∣ m then 1 else 0

lemma one_sub_X_pow_mul_P {k : ℕ} (hk : 0 < k) : (1 - X ^ k) * P k = 1 := by
  ext m
  rw [sub_mul, one_mul, map_sub, coeff_X_pow_mul', coeff_one]
  by_cases hm : m = 0
  · subst hm
    simp [P, coeff_mk, hk.ne']
  · by_cases hkm : k ≤ m
    · have : k ∣ m ↔ k ∣ m - k := by
        constructor
        · intro h; exact Nat.dvd_sub h (dvd_refl k)
        · intro h
          have := Nat.dvd_add h (dvd_refl k)
          rwa [Nat.sub_add_cancel hkm] at this
      simp only [P, coeff_mk, hkm, hm, ↓reduceIte]
      by_cases h : k ∣ m
      · simp [h, this.1 h]
      · simp [h, mt this.2 h]
    · have hnd : ¬ k ∣ m := fun h => hkm (Nat.le_of_dvd (by omega) h)
      simp [P, coeff_mk, hkm, hm, hnd]

/-- Nonnegative coefficients. -/
def NN (φ : PS) : Prop := ∀ m, 0 ≤ coeff m φ

lemma NN_mul {φ ψ : PS} (hφ : NN φ) (hψ : NN ψ) : NN (φ * ψ) := by
  intro m
  rw [coeff_mul]
  exact Finset.sum_nonneg fun p _ => mul_nonneg (hφ _) (hψ _)

lemma NN_one : NN (1 : PS) := by
  intro m; rw [coeff_one]; split_ifs <;> norm_num

lemma NN_add {φ ψ : PS} (hφ : NN φ) (hψ : NN ψ) : NN (φ + ψ) := by
  intro m; rw [map_add]; exact add_nonneg (hφ m) (hψ m)

lemma NN_X_pow (e : ℕ) : NN ((X : PS) ^ e) := by
  intro m; rw [coeff_X_pow]; split_ifs <;> norm_num

lemma NN_P (k : ℕ) : NN (P k) := by
  intro m; simp only [P, coeff_mk]; split_ifs <;> norm_num

/-- `Q lo hi = ∏_{lo ≤ k < hi} 1/(1 - q^k)`: generating function of partitions with parts in `[lo, hi)`. -/
noncomputable def Q (lo hi : ℕ) : PS := ∏ k ∈ Ico lo hi, P k

lemma NN_Q (lo hi : ℕ) : NN (Q lo hi) := by
  unfold Q
  induction (Ico lo hi) using Finset.induction_on with
  | empty => simpa using NN_one
  | insert a s ha ih => rw [Finset.prod_insert ha]; exact NN_mul (NN_P a) ih

/-- The terms of the three seventh-order mock theta functions. -/
noncomputable def T0 (n : ℕ) : PS := X ^ (n * n) * Q (n + 1) (2 * n + 1)      -- q^(n^2)/(q^(n+1);q)_n
noncomputable def T1 (n : ℕ) : PS := X ^ (n * n) * Q n (2 * n)                -- q^(n^2)/(q^n;q)_n
noncomputable def T2 (n : ℕ) : PS := X ^ (n * (n + 1)) * Q (n + 1) (2 * n + 2) -- q^(n(n+1))/(q^(n+1);q)_(n+1)

lemma NN_T0 (n : ℕ) : NN (T0 n) := NN_mul (NN_X_pow _) (NN_Q _ _)
lemma NN_T1 (n : ℕ) : NN (T1 n) := NN_mul (NN_X_pow _) (NN_Q _ _)
lemma NN_T2 (n : ℕ) : NN (T2 n) := NN_mul (NN_X_pow _) (NN_Q _ _)

/-- Coefficient of `q^m` in `F0, F1, F2`.  Terms with `n > m` have order `> m`, so the
truncation of the sum to `n ≤ m` is exact (lemmas `T*_coeff_eq_zero`). -/
noncomputable def a0 (m : ℕ) : ℚ := ∑ n ∈ range (m + 1), coeff m (T0 n)
noncomputable def a1 (m : ℕ) : ℚ := ∑ n ∈ range (m + 1), coeff m (T1 n)
noncomputable def a2 (m : ℕ) : ℚ := ∑ n ∈ range (m + 1), coeff m (T2 n)

lemma coeff_X_pow_mul_eq_zero {e m : ℕ} (φ : PS) (h : m < e) : coeff m ((X : PS) ^ e * φ) = 0 := by
  rw [coeff_X_pow_mul']; simp [show ¬ e ≤ m by omega]

lemma T0_coeff_eq_zero {n m : ℕ} (h : m < n) : coeff m (T0 n) = 0 :=
  coeff_X_pow_mul_eq_zero _ (lt_of_lt_of_le h (Nat.le_mul_self n))
lemma T1_coeff_eq_zero {n m : ℕ} (h : m < n) : coeff m (T1 n) = 0 :=
  coeff_X_pow_mul_eq_zero _ (lt_of_lt_of_le h (Nat.le_mul_self n))
lemma T2_coeff_eq_zero {n m : ℕ} (h : m < n) : coeff m (T2 n) = 0 :=
  coeff_X_pow_mul_eq_zero _ (by nlinarith)

/-- Key identity 1: `1/(1-q^k) = (1 + q^k)/(1 - q^(2k))`. -/
lemma P_double {k : ℕ} (hk : 0 < k) : P k = (1 + X ^ k) * P (2 * k) := by
  have h2 : (1 - (X : PS) ^ (2 * k)) ≠ 0 := by
    intro h
    have := congrArg (coeff 0) h
    simp [coeff_X_pow, hk.ne'] at this
  apply mul_left_cancel₀ h2
  have e1 : (1 - (X : PS) ^ (2 * k)) * P (2 * k) = 1 := one_sub_X_pow_mul_P (by omega)
  have e2 : (1 - (X : PS) ^ k) * P k = 1 := one_sub_X_pow_mul_P hk
  calc (1 - (X : PS) ^ (2 * k)) * P k
      = (1 + X ^ k) * ((1 - X ^ k) * P k) := by ring_nf
    _ = (1 + X ^ k) := by rw [e2, mul_one]
    _ = (1 + X ^ k) * ((1 - X ^ (2 * k)) * P (2 * k)) := by rw [e1, mul_one]
    _ = _ := by ring

/-- Key identity 2 (`T1 = (1 + q^n) T0`, `n ≥ 1`). -/
lemma T1_eq (k : ℕ) : T1 (k + 1) = (1 + X ^ (k + 1)) * T0 (k + 1) := by
  have hA : Q (k + 1) (2 * (k + 1)) = P (k + 1) * Q (k + 1 + 1) (2 * (k + 1)) := by
    unfold Q
    rw [Finset.prod_eq_prod_Ico_succ_bot (by omega : k + 1 < 2 * (k + 1))]
  have hB : Q (k + 1 + 1) (2 * (k + 1) + 1) = Q (k + 1 + 1) (2 * (k + 1)) * P (2 * (k + 1)) := by
    unfold Q
    rw [Finset.prod_Ico_succ_top (by omega : k + 1 + 1 ≤ 2 * (k + 1))]
  unfold T1 T0
  rw [hA, hB, P_double (by omega : 0 < k + 1)]
  ring

/-- Key identity 3 (`T1 (n+1) = q^(n+1) T2 n`). -/
lemma T1_succ_eq (n : ℕ) : T1 (n + 1) = X ^ (n + 1) * T2 n := by
  unfold T1 T2
  rw [show 2 * (n + 1) = 2 * n + 2 by ring, ← mul_assoc, ← pow_add]
  congr 2
  ring

/-- Key identity 4 (`(1 - q^(n+1)) T2 n = q^(n(n+1)) / (q^(n+2);q)_n`). -/
lemma T2_sub_eq (n : ℕ) :
    T2 n - X ^ (n + 1) * T2 n = X ^ (n * (n + 1)) * Q (n + 2) (2 * n + 2) := by
  have hA : Q (n + 1) (2 * n + 2) = P (n + 1) * Q (n + 2) (2 * n + 2) := by
    unfold Q
    rw [Finset.prod_eq_prod_Ico_succ_bot (by omega : n + 1 < 2 * n + 2)]
  have e2 : (1 - (X : PS) ^ (n + 1)) * P (n + 1) = 1 := one_sub_X_pow_mul_P (by omega)
  have : T2 n - X ^ (n + 1) * T2 n = (1 - (X : PS) ^ (n + 1)) * T2 n := by ring
  rw [this]
  unfold T2
  rw [hA]
  calc (1 - (X : PS) ^ (n + 1)) * (X ^ (n * (n + 1)) * (P (n + 1) * Q (n + 2) (2 * n + 2)))
      = X ^ (n * (n + 1)) * (((1 - X ^ (n + 1)) * P (n + 1)) * Q (n + 2) (2 * n + 2)) := by ring
    _ = _ := by rw [e2, one_mul]

lemma coeff_sum_le {f g : ℕ → PS} (s : Finset ℕ) (h : ∀ n ∈ s, ∀ m, coeff m (f n) ≤ coeff m (g n)) (m : ℕ) :
    ∑ n ∈ s, coeff m (f n) ≤ ∑ n ∈ s, coeff m (g n) :=
  Finset.sum_le_sum fun n hn => h n hn m

/-- **Theorem A.** `a0 m ≤ a1 m` for every `m`. -/
theorem a0_le_a1 (m : ℕ) : a0 m ≤ a1 m := by
  unfold a0 a1
  apply coeff_sum_le
  intro n _ m
  cases n with
  | zero => simp [T0, T1, Q]
  | succ k =>
    rw [T1_eq, add_mul, one_mul, map_add]
    have := NN_mul (NN_X_pow (k + 1)) (NN_T0 (k + 1)) m
    linarith

/-- **Theorem B.** `a1 m ≤ a2 m` for every `m`. -/
theorem a1_le_a2 (m : ℕ) : a1 m ≤ a2 m := by
  have hT1 : T1 0 = 1 := by simp [T1, Q]
  have s1 : a1 m = coeff m (1 : PS) + ∑ n ∈ range m, coeff m (X ^ (n + 1) * T2 n) := by
    unfold a1
    rw [Finset.sum_range_succ', hT1, add_comm]
    simp only [T1_succ_eq]
  have s2 : a2 m = ∑ n ∈ range m, coeff m (T2 n) + coeff m (T2 m) := by
    unfold a2; rw [Finset.sum_range_succ]
  have hd : ∑ n ∈ range m, coeff m (X ^ (n + 1) * T2 n) ≤ ∑ n ∈ range m, coeff m (T2 n) := by
    apply Finset.sum_le_sum
    intro n _
    have := NN_mul (NN_X_pow (n * (n + 1))) (NN_Q (n + 2) (2 * n + 2)) m
    have e := congrArg (coeff m) (T2_sub_eq n)
    rw [map_sub] at e
    linarith
  rw [s1, s2]
  by_cases hm : m = 0
  · subst hm
    simp [T2, Q, P, coeff_mk]
  · rw [coeff_one]; simp only [hm, ↓reduceIte]
    have := NN_T2 m m
    linarith

/-- **Corollary.** `a0 m ≤ a1 m ≤ a2 m`. -/
theorem ordering (m : ℕ) : a0 m ≤ a1 m ∧ a1 m ≤ a2 m := ⟨a0_le_a1 m, a1_le_a2 m⟩

/-- **Theorem C.** `a1 m ≥ 1` for every `m` (so `a1, a2 > 0`). -/
theorem a1_pos (m : ℕ) : 1 ≤ a1 m := by
  unfold a1
  by_cases hm : m = 0
  · subst hm
    have h : coeff 0 (T1 0) = 1 := by simp [T1, Q]
    have h2 : coeff 0 (T1 0) ≤ ∑ n ∈ range (0 + 1), coeff 0 (T1 n) :=
      Finset.single_le_sum (f := fun n => coeff 0 (T1 n)) (fun n _ => NN_T1 n 0) (Finset.mem_range.2 (by omega))
    linarith
  · have h : coeff m (T1 1) = 1 := by
      obtain ⟨j, rfl⟩ := Nat.exists_eq_succ_of_ne_zero hm
      have e : T1 1 = X * P 1 := by simp [T1, Q]
      rw [e, Nat.succ_eq_add_one, coeff_succ_X_mul]
      simp [P, coeff_mk]
    have h2 : coeff m (T1 1) ≤ ∑ n ∈ range (m + 1), coeff m (T1 n) :=
      Finset.single_le_sum (f := fun n => coeff m (T1 n)) (fun n _ => NN_T1 n m) (Finset.mem_range.2 (by omega))
    linarith

theorem a2_pos (m : ℕ) : 1 ≤ a2 m := le_trans (a1_pos m) (a1_le_a2 m)

end DualScale.Elenchus.Autoresearch.H45

#print axioms DualScale.Elenchus.Autoresearch.H45.ordering
#print axioms DualScale.Elenchus.Autoresearch.H45.a2_pos
