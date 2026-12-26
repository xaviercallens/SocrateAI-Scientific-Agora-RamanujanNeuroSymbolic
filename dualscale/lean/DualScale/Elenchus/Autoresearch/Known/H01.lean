import DualScale.Elenchus.Autoresearch.RamanujanCongruences

/-!
# H01: Ramanujan-Watson-Atkin congruences for prime powers (calibration)

Statement tested (`docs/elenchus/autoresearch/hypotheses/H01.md`, status KNOWN: Ramanujan 1919,
Watson 1938, Atkin 1967): for a prime `l ∈ {5,7,11}` and `k ≥ 1`, with `d_k ∈ [0,l^k)` such that
`24 d_k ≡ 1 (mod l^k)`:
`p(5^k n + d_k) ≡ 0 (mod 5^k)`, `p(7^k n + d_k) ≡ 0 (mod 7^(⌊k/2⌋+1))`,
`p(11^k n + d_k) ≡ 0 (mod 11^k)` (`k ≤ 2` tested). Here `p n = Fintype.card (Nat.Partition n)`.

Formalisation of known results; nothing here is new.

## Tier tags
* `ramanujan_mod5_general`, `ramanujan_mod7_general` [GENERAL]: `5 ∣ p(5n+4)`, `7 ∣ p(7n+5)` for
  all `n` (the `k = 1` cases for `l = 5, 7`), re-exported from `Autoresearch.RamanujanCongruences`
  (Jacobi's cube identity route, no residual hypothesis).
* `partTable_getD` [GENERAL, bridge]: the kernel-evaluated list table `partTable N` computes
  `p(n)` (`Nat.Partition` cardinality) for every `n ≤ N`; proved from Mathlib's
  `Nat.Partition.hasProd_powerSeriesMk_card_restricted` (Euler's product), via the stable
  coefficients of the partial products of `∏ 1/(1-q^k)`.
* `mod25_finite`, `mod49_finite`, `mod125_finite`, `mod11_finite`, `mod121_finite`
  [FINITE, indices `≤ 300`]: `25 ∣ p(25n+24)`, `49 ∣ p(49n+47)`, `125 ∣ p(125n+99)`,
  `11 ∣ p(11n+6)`, `121 ∣ p(121n+116)` for every `n` with the argument `≤ 300`.
  These are kernel checks (`decide +kernel`) of a finite range. They are NOT the general
  theorems for `k ≥ 2` or `l = 11`.
* `not_dvd_25_at_4`, `not_dvd_49_at_12`, `not_dvd_121_at_6`, `not_dvd_343_at_243`
  [FINITE controls / sharpness, exact]: `¬ 25 ∣ p(4)`, `¬ 49 ∣ p(12)`, `¬ 121 ∣ p(6)`,
  `¬ 343 ∣ p(243)` (the last is the `7^3 n + d_3` case, `d_3 = 243`: Ramanujan's modulus `7^3`
  is wrong, the correct one is `7^2`).
* [NOT FORMALISED] the general theorem for `k ≥ 2` (Watson, Atkin) and for `l = 11` at all `k`.
  Obstacle: needs Ramanujan's `U_l`-operator / modular-equation machinery for `η`-quotients on
  `Γ_0(l^k)` (or Atkin's `Γ_0(11)` modular functions); not in Mathlib.

Axioms: only `propext`, `Classical.choice`, `Quot.sound` (checked in the F1 report).
-/

open PowerSeries
open DualScale.Elenchus.LostNotebook

namespace DualScale.Elenchus.Autoresearch.Known.H01

/-- `p n`, the number of partitions of `n`. -/
abbrev p (n : ℕ) : ℕ := Fintype.card (Nat.Partition n)

/-- [GENERAL] Ramanujan: `5 ∣ p(5n+4)`. -/
theorem ramanujan_mod5_general (n : ℕ) : 5 ∣ p (5 * n + 4) :=
  RamanujanCongruences.ramanujan_mod5 n

/-- [GENERAL] Ramanujan: `7 ∣ p(7n+5)`. -/
theorem ramanujan_mod7_general (n : ℕ) : 7 ∣ p (7 * n + 5) :=
  RamanujanCongruences.ramanujan_mod7 n

/-! ## List table for `p(n)` -/

def pList (N : ℕ) : ℕ → List ℤ
  | 0 => 1 :: List.replicate N 0
  | j + 1 => divOneSub (j + 1) (pList N j)

/-- `p(0..N)` as integers, computed by dividing by `1 - q^k`, `k = 1..N`. -/
def partTable (N : ℕ) : List ℤ := pList N N

noncomputable section

lemma tsum_geom_eq (k : ℕ) (hk : 1 ≤ k) :
    ∑' j : ℕ, (X : ℤ⟦X⟧) ^ (k * j) = rrGeom k := by
  have hc : constantCoeff ((X : ℤ⟦X⟧) ^ k) = 0 := by simp; omega
  have h1 := PowerSeries.WithPiTopology.tsum_pow_mul_one_sub_of_constantCoeff_eq_zero hc
  have h2 := one_sub_X_pow_mul_rrGeom k hk
  have hne : (1 - (X : ℤ⟦X⟧) ^ k) ≠ 0 := by
    intro h
    have := congrArg (coeff 0) h
    simp at this
    omega
  have h3 : (∑' j : ℕ, (X : ℤ⟦X⟧) ^ (k * j)) * (1 - X ^ k) = rrGeom k * (1 - X ^ k) := by
    rw [mul_comm (rrGeom k), h2]
    simpa [pow_mul] using h1
  exact mul_right_cancel₀ hne h3

def partProd (N : ℕ) : ℤ⟦X⟧ := ∏ k ∈ Finset.range N, rrGeom (k + 1)

lemma coeff_partProd_stable (n N M : ℕ) (hn : n ≤ N) (hNM : N ≤ M) :
    coeff n (partProd M) = coeff n (partProd N) := by
  induction M, hNM using Nat.le_induction with
  | base => rfl
  | succ M hM ih =>
    rw [partProd, Finset.prod_range_succ, ← partProd,
      coeff_mul_rrGeom (M + 1) n (by omega)]
    have : ¬ M + 1 ≤ n := by omega
    simp [this, ih]

open scoped PowerSeries.WithPiTopology in
theorem coeff_partProd (n N : ℕ) (hn : n ≤ N) :
    coeff n (partProd N) = (p n : ℤ) := by
  have h2 := Nat.Partition.hasProd_powerSeriesMk_card_restricted ℤ (fun _ => True)
  have hf : (fun i : ℕ => (if True then ∑' j : ℕ, (X : ℤ⟦X⟧) ^ ((i + 1) * j) else 1))
      = fun i => rrGeom (i + 1) := by
    funext i; simpa using tsum_geom_eq (i + 1) (by omega)
  rw [hf] at h2
  have h3 := h2.tendsto_prod_nat
  rw [PowerSeries.WithPiTopology.tendsto_iff_coeff_tendsto] at h3
  have h4 := h3 n
  have h5 : Filter.Tendsto (fun M => coeff n (partProd M)) Filter.atTop
      (nhds (coeff n (partProd N))) := by
    refine tendsto_const_nhds.congr' ?_
    filter_upwards [Filter.eventually_ge_atTop N] with M hM
    exact (coeff_partProd_stable n N M hn hM).symm
  have := tendsto_nhds_unique h5 h4
  rw [this]
  simp [Nat.Partition.restricted]

lemma holds_pList (N j : ℕ) : Holds N (pList N j) (partProd j) := by
  induction j with
  | zero =>
    refine ⟨by simp [pList], fun n hn => ?_⟩
    cases n with
    | zero => simp [pList, partProd]
    | succ n =>
      have : n < N := by omega
      simp [pList, partProd, coeff_one, List.getD_eq_getElem?_getD, this]
  | succ j ih =>
    rw [partProd, Finset.prod_range_succ, ← partProd]
    exact holds_divOneSub N _ (by omega) _ _ ih

end

/-- [GENERAL, bridge] the list table computes `p(n)` for all `n ≤ N`. -/
theorem partTable_getD (N n : ℕ) (hn : n ≤ N) : (partTable N).getD n 0 = (p n : ℤ) := by
  rw [partTable, (holds_pList N N).2 n hn, coeff_partProd n N hn]

/-! ## Finite certificates -/

/-- All `n` with `m*n + d ≤ N` satisfy `M ∣ table[m n + d]`. -/
def checkMod (N m d M : ℕ) : Bool :=
  let t := partTable N
  (List.range ((N - d) / m + 1)).all fun n => decide (t.getD (m * n + d) 0 % (M : ℤ) = 0)

theorem checkMod_sound (N m d M : ℕ) (h : checkMod N m d M = true) (n : ℕ) (hn : m * n + d ≤ N) :
    (M : ℤ) ∣ (p (m * n + d) : ℤ) := by
  simp only [checkMod, List.all_eq_true, List.mem_range, decide_eq_true_eq] at h
  have hm : 0 < m ∨ m = 0 := by omega
  rcases hm with hm | hm
  · have h1 : n < (N - d) / m + 1 := by
      have : n ≤ (N - d) / m := (Nat.le_div_iff_mul_le hm).mpr (by omega)
      omega
    have := h n h1
    rw [partTable_getD N _ hn] at this
    exact Int.dvd_of_emod_eq_zero this
  · subst hm
    simp at hn ⊢
    have h1 : n < (N - d) / 0 + 1 := by simp
    have := h n h1
    simp at this
    rw [partTable_getD N d (by omega)] at this
    exact Int.dvd_of_emod_eq_zero this

set_option maxRecDepth 1000000 in
lemma check25 : checkMod 300 25 24 25 = true := by decide +kernel
set_option maxRecDepth 1000000 in
lemma check49 : checkMod 300 49 47 49 = true := by decide +kernel
set_option maxRecDepth 1000000 in
lemma check125 : checkMod 300 125 99 125 = true := by decide +kernel
set_option maxRecDepth 1000000 in
lemma check11 : checkMod 300 11 6 11 = true := by decide +kernel
set_option maxRecDepth 1000000 in
lemma check121 : checkMod 300 121 116 121 = true := by decide +kernel

/-- [FINITE, arguments ≤ 300] `25 ∣ p(25n+24)`. -/
theorem mod25_finite (n : ℕ) (hn : 25 * n + 24 ≤ 300) : (25 : ℤ) ∣ (p (25 * n + 24) : ℤ) :=
  checkMod_sound 300 25 24 25 check25 n hn
/-- [FINITE, arguments ≤ 300] `49 ∣ p(49n+47)`. -/
theorem mod49_finite (n : ℕ) (hn : 49 * n + 47 ≤ 300) : (49 : ℤ) ∣ (p (49 * n + 47) : ℤ) :=
  checkMod_sound 300 49 47 49 check49 n hn
/-- [FINITE, arguments ≤ 300] `125 ∣ p(125n+99)`. -/
theorem mod125_finite (n : ℕ) (hn : 125 * n + 99 ≤ 300) : (125 : ℤ) ∣ (p (125 * n + 99) : ℤ) :=
  checkMod_sound 300 125 99 125 check125 n hn
/-- [FINITE, arguments ≤ 300] `11 ∣ p(11n+6)`. -/
theorem mod11_finite (n : ℕ) (hn : 11 * n + 6 ≤ 300) : (11 : ℤ) ∣ (p (11 * n + 6) : ℤ) :=
  checkMod_sound 300 11 6 11 check11 n hn
/-- [FINITE, arguments ≤ 300] `121 ∣ p(121n+116)`. -/
theorem mod121_finite (n : ℕ) (hn : 121 * n + 116 ≤ 300) :
    (121 : ℤ) ∣ (p (121 * n + 116) : ℤ) :=
  checkMod_sound 300 121 116 121 check121 n hn

/-! ## Controls and sharpness (exact values) -/

set_option maxRecDepth 1000000 in
lemma table_controls : ((partTable 300).getD 4 0 % 25 ≠ 0) ∧ ((partTable 300).getD 12 0 % 49 ≠ 0)
    ∧ ((partTable 300).getD 6 0 % 121 ≠ 0) ∧ ((partTable 300).getD 243 0 % 343 ≠ 0) := by
  decide +kernel

/-- `p(4) = 5` is not divisible by 25 (the congruence mod 5 does not lift to 25 at `k = 1`). -/
theorem not_dvd_25_at_4 : ¬ (25 : ℤ) ∣ (p 4 : ℤ) := by
  intro h
  have := table_controls.1
  rw [partTable_getD 300 4 (by norm_num)] at this
  exact this (Int.emod_eq_zero_of_dvd h)
theorem not_dvd_49_at_12 : ¬ (49 : ℤ) ∣ (p 12 : ℤ) := by
  intro h
  have := table_controls.2.1
  rw [partTable_getD 300 12 (by norm_num)] at this
  exact this (Int.emod_eq_zero_of_dvd h)
theorem not_dvd_121_at_6 : ¬ (121 : ℤ) ∣ (p 6 : ℤ) := by
  intro h
  have := table_controls.2.2.1
  rw [partTable_getD 300 6 (by norm_num)] at this
  exact this (Int.emod_eq_zero_of_dvd h)
/-- `343 = 7^3` does NOT divide `p(7^3 n + d_3)` at `n = 0`, `d_3 = 243`. -/
theorem not_dvd_343_at_243 : ¬ (343 : ℤ) ∣ (p 243 : ℤ) := by
  intro h
  have := table_controls.2.2.2
  rw [partTable_getD 300 243 (by norm_num)] at this
  exact this (Int.emod_eq_zero_of_dvd h)

end DualScale.Elenchus.Autoresearch.Known.H01
