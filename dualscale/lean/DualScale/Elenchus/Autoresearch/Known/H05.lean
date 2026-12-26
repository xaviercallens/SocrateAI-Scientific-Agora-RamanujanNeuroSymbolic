import DualScale.Elenchus.LostNotebook.RRFractionCoefficients

/-!
# H05: the Goellnitz-Gordon continued-fraction ratio vanishes on `4n+3` (resp. `4n+2`)

Statement tested (`docs/elenchus/autoresearch/hypotheses/H05.md`, status KNOWN for the vanishing on
the progression: Andrews-Bressoud / Alladi-Gordon; the isolated zero at `n = 4` and the "iff"
were not located in a source by the repository's literature pass): let
`A = (q^3,q^5;q^8)_inf / (q,q^7;q^8)_inf` and `B = 1/A`. The coefficient of `q^n` in `A` is `0`
iff `n ≡ 3 (mod 4)` or `n = 4`; the coefficient of `q^n` in `B` is `0` iff `n ≡ 2 (mod 4)`.

Formalisation of a known result (finite range only). Nothing here is new.

## What is built
A generic list-table machinery for products `∏_k (1-q^k)^{ε_k}`, `ε_k ∈ {-1,0,+1}` (a code
`c k ∈ {0,1,2}`: `1` = numerator factor `1 - q^k`, `2` = denominator factor, `1/(1-q^k)` as the
geometric series `rrGeom k`), reusing the verified list operations of
`LostNotebook.RRFractionCoefficients` (`mulOneSub`, `divOneSub`, `Holds`):
* `gCoeff c n` : coefficient of `q^n` in the infinite product (stable partial products,
  `coeff_gPartial_stable`); `tendsto_gPartial`: the partial products converge in the product
  topology to the series with these coefficients.
* `gTable_getD` : the kernel-evaluated list table computes `gCoeff` for all `n ≤ N`.
* `codeA`, `codeB` : the codes of `A` and `B`; `gPartial_mul` : `A * B = 1` (partial products).

## Tier tags
* `gPartial_mul_AB` [GENERAL]: `A_N * B_N = 1` for every `N`.
* `A_zero_iff_le` [FINITE, `n ≤ 150`]: `A_n = 0 ↔ n % 4 = 3 ∨ n = 4`.
* `B_zero_iff_le` [FINITE, `n ≤ 150`]: `B_n = 0 ↔ n % 4 = 2`.
* `A_sign_le`, `B_sign_le` [FINITE, `10 ≤ n ≤ 150`]: sign by residue mod 8 (A: `+,+,+,0,-,-,-,0`
  for `n % 8 = 0..7`; B: `+,-,0,+,-,+,0,-`).
* [NOT FORMALISED] the all-`n` statement. Obstacle: needs the 2-dissection of the
  Goellnitz-Gordon fraction (Ramanujan's `1ψ1`, or theta-function identities); not in Mathlib.
* [NOT FORMALISED] `G/H = A` with `G`, `H` the Goellnitz-Gordon sums (the finite sum-side
  statements are in `Known/H02.lean`, `[FINITE]`).
-/

open PowerSeries

namespace DualScale.Elenchus.Autoresearch.Known.H05

open DualScale.Elenchus.LostNotebook

/-! ## Generic product tables -/

/-- One factor, on lists. -/
def gStep (c : ℕ → ℕ) (k : ℕ) (l : List ℤ) : List ℤ :=
  if c k = 1 then mulOneSub k l else if c k = 2 then divOneSub k l else l

def gList (c : ℕ → ℕ) (N : ℕ) : ℕ → List ℤ
  | 0 => 1 :: List.replicate N 0
  | j + 1 => gStep c (j + 1) (gList c N j)

/-- Coefficients of degree `0..N` of the product of the factors `k = 1..N`. -/
def gTable (c : ℕ → ℕ) (N : ℕ) : List ℤ := gList c N N

noncomputable section

def gFactor (c : ℕ → ℕ) (k : ℕ) : ℤ⟦X⟧ :=
  if c k = 1 then 1 - X ^ k else if c k = 2 then rrGeom k else 1

def gPartial (c : ℕ → ℕ) (N : ℕ) : ℤ⟦X⟧ := ∏ k ∈ Finset.range N, gFactor c (k + 1)

/-- Coefficient of `q^n` in the infinite product. -/
def gCoeff (c : ℕ → ℕ) (n : ℕ) : ℤ := coeff n (gPartial c n)

lemma coeff_mul_gFactor (c : ℕ → ℕ) (k n : ℕ) (hn : n < k) (f : ℤ⟦X⟧) :
    coeff n (f * gFactor c k) = coeff n f := by
  have hk : ¬ k ≤ n := by omega
  unfold gFactor
  split_ifs
  · rw [mul_comm, coeff_one_sub_X_pow_mul]; simp [hk]
  · rw [coeff_mul_rrGeom k n (by omega)]; simp [hk]
  · simp

theorem coeff_gPartial_stable (c : ℕ → ℕ) (n N M : ℕ) (hn : n ≤ N) (hNM : N ≤ M) :
    coeff n (gPartial c M) = coeff n (gPartial c N) := by
  induction M, hNM using Nat.le_induction with
  | base => rfl
  | succ M hM ih =>
    rw [gPartial, Finset.prod_range_succ, ← gPartial, coeff_mul_gFactor c _ n (by omega), ih]

theorem coeff_gPartial (c : ℕ → ℕ) (n N : ℕ) (hn : n ≤ N) :
    coeff n (gPartial c N) = gCoeff c n :=
  coeff_gPartial_stable c n n N le_rfl hn

open scoped PowerSeries.WithPiTopology in
theorem tendsto_gPartial (c : ℕ → ℕ) :
    Filter.Tendsto (fun N => gPartial c N) Filter.atTop (nhds (PowerSeries.mk (gCoeff c))) := by
  rw [PowerSeries.WithPiTopology.tendsto_iff_coeff_tendsto]
  intro n
  refine tendsto_const_nhds.congr' ?_
  filter_upwards [Filter.eventually_ge_atTop n] with N hN
  rw [coeff_mk, coeff_gPartial c n N hN]

lemma holds_gList (c : ℕ → ℕ) (N j : ℕ) : Holds N (gList c N j) (gPartial c j) := by
  induction j with
  | zero =>
    refine ⟨by simp [gList], fun n hn => ?_⟩
    cases n with
    | zero => simp [gList, gPartial]
    | succ n =>
      have : n < N := by omega
      simp [gList, gPartial, coeff_one, List.getD_eq_getElem?_getD, this]
  | succ j ih =>
    rw [gPartial, Finset.prod_range_succ, ← gPartial]
    unfold gList gStep gFactor
    split_ifs
    · exact holds_mulOneSub N _ _ _ ih
    · exact holds_divOneSub N _ (by omega) _ _ ih
    · simpa using ih

/-- The list computation is correct: entry `n ≤ N` of `gTable c N` is `gCoeff c n`. -/
theorem gTable_getD (c : ℕ → ℕ) (N n : ℕ) (hn : n ≤ N) :
    (gTable c N).getD n 0 = gCoeff c n := by
  rw [gTable, (holds_gList c N N).2 n hn, coeff_gPartial c n N hn]

/-! ## The two products of H05 -/

/-- Code of `A = (q^3,q^5;q^8)/(q,q^7;q^8)`: numerator at `k ≡ 3,5`, denominator at `k ≡ 1,7`. -/
def codeA (k : ℕ) : ℕ :=
  if k % 8 = 3 ∨ k % 8 = 5 then 1 else if k % 8 = 1 ∨ k % 8 = 7 then 2 else 0

/-- Code of `B = 1/A`. -/
def codeB (k : ℕ) : ℕ :=
  if k % 8 = 3 ∨ k % 8 = 5 then 2 else if k % 8 = 1 ∨ k % 8 = 7 then 1 else 0

/-- `A_n`: coefficient of `q^n` in `(q^3,q^5;q^8)_inf/(q,q^7;q^8)_inf`. -/
def Acoef (n : ℕ) : ℤ := gCoeff codeA n
/-- `B_n`: coefficient of `q^n` in `(q,q^7;q^8)_inf/(q^3,q^5;q^8)_inf`. -/
def Bcoef (n : ℕ) : ℤ := gCoeff codeB n

/-- [GENERAL] `A * B = 1` for every partial product. -/
theorem gPartial_mul_AB (N : ℕ) : gPartial codeA N * gPartial codeB N = 1 := by
  rw [gPartial, gPartial, ← Finset.prod_mul_distrib]
  refine Finset.prod_eq_one fun k _ => ?_
  have := one_sub_X_pow_mul_rrGeom (k + 1) (by omega)
  have h8 : (k + 1) % 8 < 8 := Nat.mod_lt _ (by norm_num)
  unfold gFactor codeA codeB
  interval_cases h : (k + 1) % 8 <;> simp [this, mul_comm]

end

/-! ## Finite certificates -/

def checkA (N : ℕ) : Bool :=
  let t := gTable codeA N
  (List.range (N + 1)).all fun n =>
    decide (t.getD n 0 = 0 ↔ (n % 4 = 3 ∨ n = 4))

def checkB (N : ℕ) : Bool :=
  let t := gTable codeB N
  (List.range (N + 1)).all fun n =>
    decide (t.getD n 0 = 0 ↔ n % 4 = 2)

/-- A: `+,+,+,0,-,-,-,0` for `n % 8 = 0..7`, for `n ≥ 10`. -/
def checkAsign (N : ℕ) : Bool :=
  let t := gTable codeA N
  (List.range (N + 1)).all fun n =>
    let c := t.getD n 0
    decide (10 ≤ n → ((n % 8 = 0 ∨ n % 8 = 1 ∨ n % 8 = 2) → 0 < c) ∧
      ((n % 8 = 4 ∨ n % 8 = 5 ∨ n % 8 = 6) → c < 0))

/-- B: `+,-,0,+,-,+,0,-` for `n % 8 = 0..7`, for `n ≥ 10`. -/
def checkBsign (N : ℕ) : Bool :=
  let t := gTable codeB N
  (List.range (N + 1)).all fun n =>
    let c := t.getD n 0
    decide (10 ≤ n → ((n % 8 = 0 ∨ n % 8 = 3 ∨ n % 8 = 5) → 0 < c) ∧
      ((n % 8 = 1 ∨ n % 8 = 4 ∨ n % 8 = 7) → c < 0))

set_option maxRecDepth 1000000 in
lemma checkA_150 : checkA 150 = true := by decide +kernel
set_option maxRecDepth 1000000 in
lemma checkB_150 : checkB 150 = true := by decide +kernel
set_option maxRecDepth 1000000 in
lemma checkAsign_150 : checkAsign 150 = true := by decide +kernel
set_option maxRecDepth 1000000 in
lemma checkBsign_150 : checkBsign 150 = true := by decide +kernel

/-- [FINITE, n ≤ 150] `A_n = 0` iff `n ≡ 3 (mod 4)` or `n = 4`. -/
theorem A_zero_iff_le (n : ℕ) (hn : n ≤ 150) : Acoef n = 0 ↔ (n % 4 = 3 ∨ n = 4) := by
  have h := checkA_150
  simp only [checkA, List.all_eq_true, List.mem_range, decide_eq_true_eq] at h
  have := h n (by omega)
  rw [gTable_getD codeA 150 n hn] at this
  exact this

/-- [FINITE, n ≤ 150] `B_n = 0` iff `n ≡ 2 (mod 4)`. -/
theorem B_zero_iff_le (n : ℕ) (hn : n ≤ 150) : Bcoef n = 0 ↔ n % 4 = 2 := by
  have h := checkB_150
  simp only [checkB, List.all_eq_true, List.mem_range, decide_eq_true_eq] at h
  have := h n (by omega)
  rw [gTable_getD codeB 150 n hn] at this
  exact this

/-- [FINITE, 10 ≤ n ≤ 150] sign pattern of `A_n` by residue mod 8. -/
theorem A_sign_le (n : ℕ) (hn : n ≤ 150) (h10 : 10 ≤ n) :
    ((n % 8 = 0 ∨ n % 8 = 1 ∨ n % 8 = 2) → 0 < Acoef n) ∧
      ((n % 8 = 4 ∨ n % 8 = 5 ∨ n % 8 = 6) → Acoef n < 0) := by
  have h := checkAsign_150
  simp only [checkAsign, List.all_eq_true, List.mem_range, decide_eq_true_eq] at h
  have := h n (by omega) h10
  rw [gTable_getD codeA 150 n hn] at this
  exact this

/-- [FINITE, 10 ≤ n ≤ 150] sign pattern of `B_n` by residue mod 8. -/
theorem B_sign_le (n : ℕ) (hn : n ≤ 150) (h10 : 10 ≤ n) :
    ((n % 8 = 0 ∨ n % 8 = 3 ∨ n % 8 = 5) → 0 < Bcoef n) ∧
      ((n % 8 = 1 ∨ n % 8 = 4 ∨ n % 8 = 7) → Bcoef n < 0) := by
  have h := checkBsign_150
  simp only [checkBsign, List.all_eq_true, List.mem_range, decide_eq_true_eq] at h
  have := h n (by omega) h10
  rw [gTable_getD codeB 150 n hn] at this
  exact this

end DualScale.Elenchus.Autoresearch.Known.H05
