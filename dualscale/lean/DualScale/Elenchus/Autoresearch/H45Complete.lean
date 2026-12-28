/-
Hypothesis H45 of the register, completed: where the coefficients of the three seventh order mock theta
functions are equal, and where they vanish.

Written by an AI (Claude Code), 27 December 2026. No human review. The mathematics is elementary (a count of
partitions with parts in an interval, and three numerical semigroups); no novelty claim. The literature that was
searched, and what was not opened, is in `docs/elenchus/autoresearch/hypothesis_h45/README.md`.

The objects are those of `H45.lean`, unchanged: with `(a; q)_n = (1 - a)(1 - a q) ... (1 - a q^(n-1))`,

  F0 = ∑_{n ≥ 0} q^(n²) / (q^(n+1); q)_n,   F1 = ∑_{n ≥ 0} q^(n²) / (q^n; q)_n,
  F2 = ∑_{n ≥ 0} q^(n² + n) / (q^(n+1); q)_(n+1),

and `a0 m`, `a1 m`, `a2 m` are the coefficients of `q^m`. Convention: the sum for `F1` starts at `n = 0` here, with
the term 1. The usual definition starts at `n = 1`; the two differ by the constant term only (`a1_eq_sum_succ`,
`a1_zero`). So every statement below at `m ≥ 1` is a statement on the usual `F1`, and the statements at `m = 0`
depend on the convention: with the usual one, `a1 0 = 0 < a0 0 = a2 0 = 1`.

`H45.lean` proves `a0 m ≤ a1 m ≤ a2 m` and `1 ≤ a1 m` for every `m`. This file adds:

* `a1_sub_a0`, `a2_sub_a1`: the two differences are the coefficients of
  `∑_{n ≥ 1} q^(n² + n) / (q^(n+1); q)_n` and of `∑_{n ≥ 1} q^(n² + n) / (q^(n+2); q)_n`;
* `a0_eq_zero_iff`: `a0 m = 0` exactly for `m = 2` and `m = 6`;
* `a0_eq_a1_iff`: `a0 m = a1 m` exactly for `m` in `{0, 1, 3, 5, 7, 11}`;
* `a1_eq_a2_iff`: `a1 m = a2 m` exactly for `m` in `{0, 1, 3, 4, 7, 9, 13}`;
* `h45_complete`: the whole statement of the hypothesis;
* three values to compare with a table: `a0 2 = 0`, `a1 2 = 1`, `a2 2 = 2`.

How the proofs go. Each term of the three sums is `q^e` times a product of series `1/(1 - q^k)` with `k` in an
interval, so its coefficient of `q^m` is not zero exactly when `m - e` is a sum of numbers of the interval. One
term gives a lower bound 1 (the coefficients are non-negative); for the finitely many exceptions every term is
shown to vanish. The intervals that matter are `{2}`, `{3}`, `{3, 4}`, `{4, 5}` and `{5, 6, 7}`.

Not here: any combinatorial model of the coefficients, the asymptotic behaviour, the mock theta property.
-/
import DualScale.Elenchus.Autoresearch.H45

open PowerSeries Finset

namespace DualScale.Elenchus.Autoresearch.H45

/-! ### The series `1/(1 - q^k)` and their products -/

lemma coeff_P (k m : ℕ) : coeff m (P k) = if k ∣ m then 1 else 0 := by
  simp [P, coeff_mk]

lemma coeff_P_of_dvd {k m : ℕ} (h : k ∣ m) : coeff m (P k) = 1 := by
  simp [coeff_P, h]

lemma coeff_P_mul (k j : ℕ) : coeff (k * j) (P k) = 1 := coeff_P_of_dvd (Dvd.intro j rfl)

lemma dvd_of_coeff_P_ne_zero {k m : ℕ} (h : coeff m (P k) ≠ 0) : k ∣ m := by
  by_contra hk
  exact h (by simp [coeff_P, hk])

/-- The coefficient of `q^d` in `q^n φ`, for `n ≤ d`. -/
lemma coeff_X_pow_mul_of_le (φ : PS) {n d : ℕ} (h : n ≤ d) : coeff d (X ^ n * φ) = coeff (d - n) φ := by
  simp [coeff_X_pow_mul', h]

lemma Q_self (n : ℕ) : Q n n = 1 := by simp [Q]

lemma Q_succ {lo hi : ℕ} (h : lo ≤ hi) : Q lo (hi + 1) = Q lo hi * P hi := by
  unfold Q
  exact Finset.prod_Ico_succ_top h _

lemma Q_one (lo : ℕ) : Q lo (lo + 1) = P lo := by
  rw [Q_succ (le_refl lo), Q_self, one_mul]

lemma Q_two (lo : ℕ) : Q lo (lo + 2) = P lo * P (lo + 1) := by
  rw [show lo + 2 = lo + 1 + 1 from rfl, Q_succ (Nat.le_succ lo), Q_one]

lemma Q_three (lo : ℕ) : Q lo (lo + 3) = P lo * P (lo + 1) * P (lo + 2) := by
  rw [show lo + 3 = lo + 2 + 1 from rfl, Q_succ (by omega), Q_two]

/-- In a product of two series with non-negative coefficients, a product of two coefficients is a lower bound
for the coefficient at the sum of the two indices. -/
lemma le_coeff_mul {φ ψ : PS} (hφ : NN φ) (hψ : NN ψ) (i j : ℕ) :
    coeff i φ * coeff j ψ ≤ coeff (i + j) (φ * ψ) := by
  rw [coeff_mul]
  have hmem : (i, j) ∈ Finset.HasAntidiagonal.antidiagonal (i + j) :=
    Finset.HasAntidiagonal.mem_antidiagonal.2 rfl
  exact Finset.single_le_sum (f := fun p : ℕ × ℕ => coeff p.1 φ * coeff p.2 ψ)
    (fun p _ => mul_nonneg (hφ _) (hψ _)) hmem

/-- A number `a x + b y` is the weight of at least one partition with parts `a` and `b`. -/
lemma one_le_coeff_P_mul_P (a b x y : ℕ) : 1 ≤ coeff (a * x + b * y) (P a * P b) := by
  have h := le_coeff_mul (NN_P a) (NN_P b) (a * x) (b * y)
  rw [coeff_P_mul, coeff_P_mul, one_mul] at h
  exact h

lemma one_le_coeff_P_mul_P_mul_P (a b c x y z : ℕ) :
    1 ≤ coeff (a * x + b * y + c * z) (P a * P b * P c) := by
  have h1 := one_le_coeff_P_mul_P a b x y
  have h2 := le_coeff_mul (NN_mul (NN_P a) (NN_P b)) (NN_P c) (a * x + b * y) (c * z)
  rw [coeff_P_mul, mul_one] at h2
  exact h1.trans h2

/-- A non-zero coefficient of `φ / (1 - q^b)` comes from a non-zero coefficient of `φ` and a multiple of `b`. -/
lemma exists_of_coeff_mul_P_ne_zero {φ : PS} {b e : ℕ} (h : coeff e (φ * P b) ≠ 0) :
    ∃ i y, e = i + b * y ∧ coeff i φ ≠ 0 := by
  rw [coeff_mul] at h
  obtain ⟨p, hp, hne⟩ := Finset.exists_ne_zero_of_sum_ne_zero h
  have h1 : coeff p.1 φ ≠ 0 := left_ne_zero_of_mul hne
  have h2 : coeff p.2 (P b) ≠ 0 := right_ne_zero_of_mul hne
  obtain ⟨y, hy⟩ := dvd_of_coeff_P_ne_zero h2
  exact ⟨p.1, y, by rw [← hy]; exact (Finset.HasAntidiagonal.mem_antidiagonal.1 hp).symm, h1⟩

/-! ### The terms of the two differences -/

/-- The `n`-th term of `F1 - F0`: `q^(n² + n) / (q^(n+1); q)_n`. -/
noncomputable def D1 (n : ℕ) : PS := X ^ (n * n + n) * Q (n + 1) (2 * n + 1)

/-- The `n`-th term of `F2 - F1`: `q^(n² + n) / (q^(n+2); q)_n`. -/
noncomputable def D2 (n : ℕ) : PS := X ^ (n * (n + 1)) * Q (n + 2) (2 * n + 2)

lemma NN_D1 (n : ℕ) : NN (D1 n) := NN_mul (NN_X_pow _) (NN_Q _ _)
lemma NN_D2 (n : ℕ) : NN (D2 n) := NN_mul (NN_X_pow _) (NN_Q _ _)

lemma X_pow_mul_T0 (n : ℕ) : X ^ n * T0 n = D1 n := by
  unfold T0 D1
  rw [← mul_assoc, ← pow_add, Nat.add_comm n (n * n)]

/-- **The first difference.** `a1 m - a0 m` is the coefficient of `q^m` in
`∑_{n ≥ 1} q^(n² + n) / (q^(n+1); q)_n` (the terms with `n > m` do not contribute). -/
theorem a1_sub_a0 (m : ℕ) : a1 m - a0 m = ∑ k ∈ range m, coeff m (D1 (k + 1)) := by
  have h0 : coeff m (T1 0) = coeff m (T0 0) := by simp [T0, T1, Q]
  unfold a0 a1
  rw [Finset.sum_range_succ' (fun n => coeff m (T1 n)), Finset.sum_range_succ' (fun n => coeff m (T0 n)), h0,
    add_sub_add_right_eq_sub, ← Finset.sum_sub_distrib]
  refine Finset.sum_congr rfl fun k _ => ?_
  rw [← X_pow_mul_T0, T1_eq, add_mul, one_mul, map_add]
  ring

/-- **The second difference.** For `m ≥ 1`, written `m = j + 1`: `a2 m - a1 m` is the coefficient of `q^m` in
`∑_{n ≥ 1} q^(n² + n) / (q^(n+2); q)_n`. -/
theorem a2_sub_a1 (j : ℕ) : a2 (j + 1) - a1 (j + 1) = ∑ k ∈ range j, coeff (j + 1) (D2 (k + 1)) := by
  have hT1 : coeff (j + 1) (T1 0) = 0 := by simp [T1, Q]
  have hT2 : coeff (j + 1) (T2 (j + 1)) = 0 := coeff_X_pow_mul_eq_zero _ (by nlinarith)
  have hD0 : coeff (j + 1) (D2 0) = 0 := by simp [D2, Q]
  have s1 : a1 (j + 1) = ∑ n ∈ range (j + 1), coeff (j + 1) (X ^ (n + 1) * T2 n) := by
    unfold a1
    rw [Finset.sum_range_succ' (fun n => coeff (j + 1) (T1 n)), hT1, add_zero]
    simp only [T1_succ_eq]
  have s2 : a2 (j + 1) = ∑ n ∈ range (j + 1), coeff (j + 1) (T2 n) := by
    unfold a2
    rw [Finset.sum_range_succ (fun n => coeff (j + 1) (T2 n)), hT2, add_zero]
  have s3 : ∀ n, coeff (j + 1) (T2 n) - coeff (j + 1) (X ^ (n + 1) * T2 n) = coeff (j + 1) (D2 n) := by
    intro n
    rw [← map_sub]
    exact congrArg (coeff (j + 1)) (T2_sub_eq n)
  rw [s2, s1, ← Finset.sum_sub_distrib]
  simp only [s3]
  rw [Finset.sum_range_succ' (fun n => coeff (j + 1) (D2 n)), hD0, add_zero]

/-! ### The terms that matter, written out -/

lemma T0_zero : T0 0 = 1 := by simp [T0, Q]

lemma T0_one : T0 1 = X ^ 1 * P 2 := by
  show X ^ 1 * Q 2 3 = X ^ 1 * P 2
  rw [show Q 2 3 = P 2 from Q_one 2]

lemma T0_two : T0 2 = X ^ 4 * (P 3 * P 4) := by
  show X ^ 4 * Q 3 5 = X ^ 4 * (P 3 * P 4)
  rw [show Q 3 5 = P 3 * P 4 from Q_two 3]

lemma D1_one : D1 1 = X ^ 2 * P 2 := by
  show X ^ 2 * Q 2 3 = X ^ 2 * P 2
  rw [show Q 2 3 = P 2 from Q_one 2]

lemma D1_two : D1 2 = X ^ 6 * (P 3 * P 4) := by
  show X ^ 6 * Q 3 5 = X ^ 6 * (P 3 * P 4)
  rw [show Q 3 5 = P 3 * P 4 from Q_two 3]

lemma D2_one : D2 1 = X ^ 2 * P 3 := by
  show X ^ 2 * Q 3 4 = X ^ 2 * P 3
  rw [show Q 3 4 = P 3 from Q_one 3]

lemma D2_two : D2 2 = X ^ 6 * (P 4 * P 5) := by
  show X ^ 6 * Q 4 6 = X ^ 6 * (P 4 * P 5)
  rw [show Q 4 6 = P 4 * P 5 from Q_two 4]

lemma D2_three : D2 3 = X ^ 12 * (P 5 * P 6 * P 7) := by
  show X ^ 12 * Q 5 8 = X ^ 12 * (P 5 * P 6 * P 7)
  rw [show Q 5 8 = P 5 * P 6 * P 7 from Q_three 5]

/-! ### Where a term can contribute -/

/-- A term of `F0` with a non-zero coefficient of `q^m`: what `n` and `m` can be. -/
lemma T0_coeff_ne_zero {m n : ℕ} (h : coeff m (T0 n) ≠ 0) :
    (n = 0 ∧ m = 0) ∨ (n = 1 ∧ 1 ≤ m ∧ 2 ∣ m - 1) ∨ (n = 2 ∧ ∃ x y, m = 4 + 3 * x + 4 * y) ∨
      (3 ≤ n ∧ 9 ≤ m) := by
  rcases n with _ | _ | _ | n
  · left
    refine ⟨rfl, ?_⟩
    by_contra hm
    exact h (by simp [T0_zero, coeff_one, hm])
  · right; left
    rw [T0_one, coeff_X_pow_mul'] at h
    split_ifs at h with h1
    · exact ⟨rfl, h1, dvd_of_coeff_P_ne_zero h⟩
    · exact absurd rfl h
  · right; right; left
    rw [T0_two, coeff_X_pow_mul'] at h
    split_ifs at h with h4
    · obtain ⟨i, y, hiy, hi⟩ := exists_of_coeff_mul_P_ne_zero h
      obtain ⟨x, rfl⟩ := dvd_of_coeff_P_ne_zero hi
      exact ⟨rfl, x, y, by omega⟩
    · exact absurd rfl h
  · right; right; right
    refine ⟨by omega, ?_⟩
    by_contra hlt
    have hexp : m < (n + 1 + 1 + 1) * (n + 1 + 1 + 1) := by
      have h9 : 3 * 3 ≤ (n + 1 + 1 + 1) * (n + 1 + 1 + 1) := Nat.mul_le_mul (by omega) (by omega)
      omega
    exact h (coeff_X_pow_mul_eq_zero _ hexp)

/-- A term of `F1 - F0` with a non-zero coefficient of `q^m`. -/
lemma D1_coeff_ne_zero {m n : ℕ} (h : coeff m (D1 (n + 1)) ≠ 0) :
    (n = 0 ∧ 2 ≤ m ∧ 2 ∣ m - 2) ∨ (n = 1 ∧ ∃ x y, m = 6 + 3 * x + 4 * y) ∨ (2 ≤ n ∧ 12 ≤ m) := by
  rcases n with _ | _ | n
  · left
    rw [D1_one, coeff_X_pow_mul'] at h
    split_ifs at h with h2
    · exact ⟨rfl, h2, dvd_of_coeff_P_ne_zero h⟩
    · exact absurd rfl h
  · right; left
    rw [D1_two, coeff_X_pow_mul'] at h
    split_ifs at h with h6
    · obtain ⟨i, y, hiy, hi⟩ := exists_of_coeff_mul_P_ne_zero h
      obtain ⟨x, rfl⟩ := dvd_of_coeff_P_ne_zero hi
      exact ⟨rfl, x, y, by omega⟩
    · exact absurd rfl h
  · right; right
    refine ⟨by omega, ?_⟩
    by_contra hlt
    have hexp : m < (n + 1 + 1 + 1) * (n + 1 + 1 + 1) + (n + 1 + 1 + 1) := by
      have h9 : 3 * 3 ≤ (n + 1 + 1 + 1) * (n + 1 + 1 + 1) := Nat.mul_le_mul (by omega) (by omega)
      omega
    exact h (coeff_X_pow_mul_eq_zero _ hexp)

/-- A term of `F2 - F1` with a non-zero coefficient of `q^m`. -/
lemma D2_coeff_ne_zero {m n : ℕ} (h : coeff m (D2 (n + 1)) ≠ 0) :
    (n = 0 ∧ 2 ≤ m ∧ 3 ∣ m - 2) ∨ (n = 1 ∧ ∃ x y, m = 6 + 4 * x + 5 * y) ∨
      (n = 2 ∧ ∃ x y z, m = 12 + 5 * x + 6 * y + 7 * z) ∨ (3 ≤ n ∧ 20 ≤ m) := by
  rcases n with _ | _ | _ | n
  · left
    rw [D2_one, coeff_X_pow_mul'] at h
    split_ifs at h with h2
    · exact ⟨rfl, h2, dvd_of_coeff_P_ne_zero h⟩
    · exact absurd rfl h
  · right; left
    rw [D2_two, coeff_X_pow_mul'] at h
    split_ifs at h with h6
    · obtain ⟨i, y, hiy, hi⟩ := exists_of_coeff_mul_P_ne_zero h
      obtain ⟨x, rfl⟩ := dvd_of_coeff_P_ne_zero hi
      exact ⟨rfl, x, y, by omega⟩
    · exact absurd rfl h
  · right; right; left
    rw [D2_three, coeff_X_pow_mul'] at h
    split_ifs at h with h12
    · obtain ⟨i, z, hiz, hi⟩ := exists_of_coeff_mul_P_ne_zero h
      obtain ⟨i', y, hiy, hi'⟩ := exists_of_coeff_mul_P_ne_zero hi
      obtain ⟨x, rfl⟩ := dvd_of_coeff_P_ne_zero hi'
      exact ⟨rfl, x, y, z, by omega⟩
    · exact absurd rfl h
  · right; right; right
    refine ⟨by omega, ?_⟩
    by_contra hlt
    have hexp : m < (n + 1 + 1 + 1 + 1) * (n + 1 + 1 + 1 + 1 + 1) := by
      have h20 : 4 * 5 ≤ (n + 1 + 1 + 1 + 1) * (n + 1 + 1 + 1 + 1 + 1) :=
        Nat.mul_le_mul (by omega) (by omega)
      omega
    exact h (coeff_X_pow_mul_eq_zero _ hexp)

/-! ### The zeros of `a0` -/

/-- **`a0 m ≥ 1` outside `m = 2` and `m = 6`.** -/
theorem one_le_a0 {m : ℕ} (h2 : m ≠ 2) (h6 : m ≠ 6) : 1 ≤ a0 m := by
  have hnn : ∀ n ∈ range (m + 1), 0 ≤ coeff m (T0 n) := fun n _ => NN_T0 n m
  unfold a0
  rcases Nat.eq_zero_or_pos m with rfl | hpos
  · have hterm : coeff 0 (T0 0) = 1 := by rw [T0_zero, coeff_zero_one]
    exact hterm.symm.le.trans (Finset.single_le_sum hnn (Finset.mem_range.2 (by omega)))
  rcases Nat.even_or_odd m with ⟨c, hc⟩ | ⟨c, hc⟩
  · -- even, at least 4 and not 6: the term n = 2
    have h4 : 4 ≤ m := by omega
    obtain ⟨x, y, hxy⟩ : ∃ x y, m - 4 = 3 * x + 4 * y := by
      by_cases h0 : (m - 4) % 4 = 0
      · exact ⟨0, (m - 4) / 4, by omega⟩
      · exact ⟨2, (m - 4 - 6) / 4, by omega⟩
    have hterm : 1 ≤ coeff m (T0 2) := by
      rw [T0_two, coeff_X_pow_mul_of_le _ h4, hxy]
      exact one_le_coeff_P_mul_P 3 4 x y
    exact hterm.trans (Finset.single_le_sum hnn (Finset.mem_range.2 (by omega)))
  · -- odd: the term n = 1
    have h1 : 1 ≤ m := by omega
    have hd : 2 ∣ m - 1 := by omega
    have hterm : coeff m (T0 1) = 1 := by
      rw [T0_one, coeff_X_pow_mul_of_le _ h1, coeff_P_of_dvd hd]
    exact hterm.symm.le.trans (Finset.single_le_sum hnn (Finset.mem_range.2 (by omega)))

/-- **The zeros of `a0`.** The coefficient of `q^m` in `F0` vanishes exactly for `m = 2` and `m = 6`. -/
theorem a0_eq_zero_iff (m : ℕ) : a0 m = 0 ↔ m = 2 ∨ m = 6 := by
  constructor
  · intro h
    by_contra hne
    have h1 := one_le_a0 (m := m) (fun h2 => hne (Or.inl h2)) (fun h6 => hne (Or.inr h6))
    linarith
  · intro h
    unfold a0
    refine Finset.sum_eq_zero fun n _ => ?_
    by_contra hc
    rcases T0_coeff_ne_zero hc with ⟨_, h0⟩ | ⟨_, h1, hd⟩ | ⟨_, x, y, hxy⟩ | ⟨_, h9⟩ <;> omega

/-! ### Where `a0 = a1` -/

/-- **`a0 m < a1 m` outside six values**, in the form `1 ≤ a1 m - a0 m`. -/
theorem one_le_a1_sub_a0 {m : ℕ} (h : ¬ (m = 0 ∨ m = 1 ∨ m = 3 ∨ m = 5 ∨ m = 7 ∨ m = 11)) :
    1 ≤ a1 m - a0 m := by
  rw [a1_sub_a0]
  have hnn : ∀ k ∈ range m, 0 ≤ coeff m (D1 (k + 1)) := fun k _ => NN_D1 _ m
  rcases Nat.even_or_odd m with ⟨c, hc⟩ | ⟨c, hc⟩
  · -- even and at least 2: the term n = 1
    have h2 : 2 ≤ m := by omega
    have hd : 2 ∣ m - 2 := by omega
    have hterm : coeff m (D1 (0 + 1)) = 1 := by
      rw [D1_one, coeff_X_pow_mul_of_le _ h2, coeff_P_of_dvd hd]
    exact hterm.symm.le.trans (Finset.single_le_sum hnn (Finset.mem_range.2 (by omega)))
  · -- odd, 9 or at least 13: the term n = 2
    have h6 : 6 ≤ m := by omega
    obtain ⟨x, y, hxy⟩ : ∃ x y, m - 6 = 3 * x + 4 * y := by
      by_cases h3 : (m - 6) % 4 = 3
      · exact ⟨1, (m - 6 - 3) / 4, by omega⟩
      · exact ⟨3, (m - 6 - 9) / 4, by omega⟩
    have hterm : 1 ≤ coeff m (D1 (1 + 1)) := by
      rw [D1_two, coeff_X_pow_mul_of_le _ h6, hxy]
      exact one_le_coeff_P_mul_P 3 4 x y
    exact hterm.trans (Finset.single_le_sum hnn (Finset.mem_range.2 (by omega)))

/-- **Where `a0 = a1`.** The coefficients of `q^m` in `F0` and `F1` are equal exactly for `m` in
`{0, 1, 3, 5, 7, 11}` (for `m = 0` with the convention of this file; see the header). -/
theorem a0_eq_a1_iff (m : ℕ) : a0 m = a1 m ↔ m = 0 ∨ m = 1 ∨ m = 3 ∨ m = 5 ∨ m = 7 ∨ m = 11 := by
  constructor
  · intro h
    by_contra hne
    have h1 := one_le_a1_sub_a0 hne
    linarith
  · intro h
    have hz : a1 m - a0 m = 0 := by
      rw [a1_sub_a0]
      refine Finset.sum_eq_zero fun k _ => ?_
      by_contra hc
      rcases D1_coeff_ne_zero hc with ⟨_, h2, hd⟩ | ⟨_, x, y, hxy⟩ | ⟨_, h12⟩ <;> omega
    linarith

/-! ### Where `a1 = a2` -/

theorem a1_zero : a1 0 = 1 := by simp [a1, T1, Q]

theorem a2_zero : a2 0 = 1 := by
  have h : T2 0 = P 1 := by
    show X ^ 0 * Q 1 2 = P 1
    rw [show Q 1 2 = P 1 from Q_one 1, pow_zero, one_mul]
  unfold a2
  rw [Finset.sum_range_one, h]
  exact coeff_P_of_dvd (one_dvd 0)

/-- For `m ≥ 1` the term `n = 0` of the sum for `F1` does not contribute: `a1 m` is the coefficient of `q^m`
in the usual `F1 = ∑_{n ≥ 1} q^(n²) / (q^n; q)_n`. -/
theorem a1_eq_sum_succ {m : ℕ} (hm : m ≠ 0) : a1 m = ∑ n ∈ range m, coeff m (T1 (n + 1)) := by
  have h0 : coeff m (T1 0) = 0 := by simp [T1, Q, coeff_one, hm]
  unfold a1
  rw [Finset.sum_range_succ' (fun n => coeff m (T1 n)), h0, add_zero]

/-- **`a1 m < a2 m` outside seven values**, in the form `1 ≤ a2 m - a1 m`. -/
theorem one_le_a2_sub_a1 {m : ℕ} (h : ¬ (m = 0 ∨ m = 1 ∨ m = 3 ∨ m = 4 ∨ m = 7 ∨ m = 9 ∨ m = 13)) :
    1 ≤ a2 m - a1 m := by
  obtain ⟨j, rfl⟩ : ∃ j, m = j + 1 := ⟨m - 1, by omega⟩
  rw [a2_sub_a1]
  have hnn : ∀ k ∈ range j, 0 ≤ coeff (j + 1) (D2 (k + 1)) := fun k _ => NN_D2 _ _
  by_cases h3 : (j + 1) % 3 = 2
  · -- 2 modulo 3: the term n = 1
    have h2 : 2 ≤ j + 1 := by omega
    have hd : 3 ∣ j + 1 - 2 := by omega
    have hterm : coeff (j + 1) (D2 (0 + 1)) = 1 := by
      rw [D2_one, coeff_X_pow_mul_of_le _ h2, coeff_P_of_dvd hd]
    exact hterm.symm.le.trans (Finset.single_le_sum hnn (Finset.mem_range.2 (by omega)))
  by_cases h12 : j + 1 = 12
  · -- 12: the term n = 3
    have h12' : 12 ≤ j + 1 := by omega
    have hidx : j + 1 - 12 = 5 * 0 + 6 * 0 + 7 * 0 := by omega
    have hterm : 1 ≤ coeff (j + 1) (D2 (2 + 1)) := by
      rw [D2_three, coeff_X_pow_mul_of_le _ h12', hidx]
      exact one_le_coeff_P_mul_P_mul_P 5 6 7 0 0 0
    exact hterm.trans (Finset.single_le_sum hnn (Finset.mem_range.2 (by omega)))
  · -- 6, 10, 15, 16 or at least 18, and not 2 modulo 3: the term n = 2
    have h6 : 6 ≤ j + 1 := by omega
    obtain ⟨x, y, hxy⟩ : ∃ x y, j + 1 - 6 = 4 * x + 5 * y :=
      ⟨(j + 1 - 6 - 5 * ((j + 1 - 6) % 4)) / 4, (j + 1 - 6) % 4, by omega⟩
    have hterm : 1 ≤ coeff (j + 1) (D2 (1 + 1)) := by
      rw [D2_two, coeff_X_pow_mul_of_le _ h6, hxy]
      exact one_le_coeff_P_mul_P 4 5 x y
    exact hterm.trans (Finset.single_le_sum hnn (Finset.mem_range.2 (by omega)))

/-- **Where `a1 = a2`.** The coefficients of `q^m` in `F1` and `F2` are equal exactly for `m` in
`{0, 1, 3, 4, 7, 9, 13}` (for `m = 0` with the convention of this file; see the header). -/
theorem a1_eq_a2_iff (m : ℕ) :
    a1 m = a2 m ↔ m = 0 ∨ m = 1 ∨ m = 3 ∨ m = 4 ∨ m = 7 ∨ m = 9 ∨ m = 13 := by
  constructor
  · intro h
    by_contra hne
    have h1 := one_le_a2_sub_a1 hne
    linarith
  · intro h
    rcases Nat.eq_zero_or_pos m with rfl | hpos
    · rw [a1_zero, a2_zero]
    obtain ⟨j, rfl⟩ : ∃ j, m = j + 1 := ⟨m - 1, by omega⟩
    have hz : a2 (j + 1) - a1 (j + 1) = 0 := by
      rw [a2_sub_a1]
      refine Finset.sum_eq_zero fun k _ => ?_
      by_contra hc
      rcases D2_coeff_ne_zero hc with ⟨_, h2, hd⟩ | ⟨_, x, y, hxy⟩ | ⟨_, x, y, z, hxyz⟩ | ⟨_, h20⟩ <;> omega
    linarith

/-! ### The whole hypothesis, and three values -/

/-- **Hypothesis H45, complete.** For every `m`: the three coefficients are ordered; the first two are equal
exactly for `m` in `{0, 1, 3, 5, 7, 11}`; the last two exactly for `m` in `{0, 1, 3, 4, 7, 9, 13}`; `a0 m`
vanishes exactly for `m = 2` and `m = 6`; `a1 m` and `a2 m` are at least 1. -/
theorem h45_complete (m : ℕ) :
    (a0 m ≤ a1 m ∧ a1 m ≤ a2 m) ∧
    (a0 m = a1 m ↔ m = 0 ∨ m = 1 ∨ m = 3 ∨ m = 5 ∨ m = 7 ∨ m = 11) ∧
    (a1 m = a2 m ↔ m = 0 ∨ m = 1 ∨ m = 3 ∨ m = 4 ∨ m = 7 ∨ m = 9 ∨ m = 13) ∧
    (a0 m = 0 ↔ m = 2 ∨ m = 6) ∧ 1 ≤ a1 m ∧ 1 ≤ a2 m :=
  ⟨ordering m, a0_eq_a1_iff m, a1_eq_a2_iff m, a0_eq_zero_iff m, a1_pos m, a2_pos m⟩

/-- Three values, to compare with a table of the three sequences at `m = 2`: 0, 1, 2. -/
theorem a0_two : a0 2 = 0 := (a0_eq_zero_iff 2).2 (Or.inl rfl)

theorem a1_two : a1 2 = 1 := by
  have h := a1_sub_a0 2
  rw [a0_two, sub_zero, Finset.sum_range_succ, Finset.sum_range_one] at h
  simp [h, D1_one, D1_two, coeff_X_pow_mul', coeff_P]

theorem a2_two : a2 2 = 2 := by
  have h := a2_sub_a1 1
  rw [Finset.sum_range_one] at h
  have hterm : coeff (1 + 1) (D2 (0 + 1)) = 1 := by
    simp [D2_one, coeff_X_pow_mul', coeff_P]
  rw [hterm] at h
  have h1 : a1 (1 + 1) = 1 := a1_two
  rw [h1] at h
  have h2 : a2 (1 + 1) = 2 := by linarith
  exact h2

end DualScale.Elenchus.Autoresearch.H45

#print axioms DualScale.Elenchus.Autoresearch.H45.h45_complete
#print axioms DualScale.Elenchus.Autoresearch.H45.a1_sub_a0
#print axioms DualScale.Elenchus.Autoresearch.H45.a2_sub_a1
#print axioms DualScale.Elenchus.Autoresearch.H45.a2_two
