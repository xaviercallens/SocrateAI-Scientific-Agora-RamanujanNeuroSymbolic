import Mathlib.RingTheory.PowerSeries.PiTopology
import Mathlib.Tactic

/-!
# Lost notebook, manuscript page 49: coefficients of the Rogers-Ramanujan product

Source: Ramanujan's lost notebook, manuscript page 49, entries p049-03 to p049-09
(transcription `docs/elenchus/lost_notebook/pages/p049.md`, ledger
`docs/elenchus/lost_notebook/ledger/p049.json`, Layer-0 check
`docs/elenchus/lost_notebook/checks/p049.py`). The page tabulates, for n = 1..100,

* u_n, the coefficient of x^n in 1/(1 + x/(1 + x^2/(1 + ...))), and
* v_n, the coefficient of x^n in the reciprocal 1 + x/(1 + x^2/(1 + ...)),

and gives u_175, u_1000..u_1004, v_1000, v_1001 in the margin.

## What is formalised

The object of this file is the PRODUCT form (the ledger checks p049-05, -06, -08 use it too):

  U(x) = prod_{k >= 1} (1 - x^(5k-1))(1 - x^(5k-4)) / ((1 - x^(5k-2))(1 - x^(5k-3))),
  V(x) = 1/U(x).

* `rrPartial r N` is the partial product over k = 1..N in `ℤ⟦X⟧` (r = 1 gives U, r = 2 gives V);
  a factor 1/(1 - x^k) is the geometric series `rrGeom k`.
* `coeff_rrPartial_stable`: the coefficient of x^n is the same in every partial product with
  N >= n. So truncating the product at k = N is exact for all degrees <= N.
* `rrCoeff r n` is that common coefficient; `rrU = rrCoeff 1`, `rrV = rrCoeff 2`.
  `tendsto_rrPartial`: the partial products converge to the series with coefficients
  `rrCoeff r` in the product topology of `ℤ⟦X⟧`, i.e. `rrU`, `rrV` are the coefficients of the
  infinite products.
* `rrPartial_mul`, `rrU_rrV_cauchy`: U V = 1.
* `rrTable r N` is a list computation (integer arithmetic only) and `rrTable_getD` proves that
  its entry n is `rrCoeff r n` for all n <= N. The kernel evaluates the lists
  (`decide +kernel`, no `native_decide`).

## What is proved about the page

* `rrU_table`, `rrV_table`: the exact values of u_n and v_n for all n = 0..100.
* `rrU_inked_iff`: the u column as read (ledger p049-03, -05) equals the exact value in every
  row n <= 100 except n = 98. `rrU_98`: u_98 = -58; `rrU_98_ne_inked`: not the inked -59.
* `rrV_inked_iff`: the v column as read (p049-04, -06) equals the exact value in every row
  n <= 100 except n = 94. `rrV_94`: v_94 = -137; `rrV_94_ne_inked`: not the inked -123.
* Overwritten or rewritten cells: `rrU_7`, `rrU_58`, `rrU_59` (values adopted by the
  transcription), `rrV_92`, `rrV_93`, `rrU_96`, `rrU_97` (Ramanujan's rewritten values are the
  exact ones), `rrU_97_ne_struck` (the struck 426 is not u_97).
* `rrU_175`: u_175 = 23000 (p049-07); `rrU_175_ne_28000`: it is not 28000, the other reading
  of the doubtful glyph.

## What is NOT proved

* The Rogers-Ramanujan theorem itself, i.e. that the continued fraction
  1/(1 + x/(1 + x^2/(1 + ...))) of p049-01 equals the product U(x). The page defines u_n and
  v_n by the continued fraction; here they are DEFINED by the product. The ledger checks the
  continued fraction against the table on 60 coefficients only (p049-03, -04).
* The margin values u_1000..u_1004, v_1000, v_1001 (p049-08) and the blank v_1002 (p049-09).
  They are confirmed by exact integer arithmetic in `checks/p049.py`, but the list computation
  of this file is too slow in the kernel at N = 1000 (it was abandoned at N = 400), so there
  is no Lean statement about them here.
* Nothing about the ink: the "inked" lists are the transcription of the ledger. For u_7, u_58
  and u_59 the transcription adopted the computed value for an overwritten glyph, so agreement
  in those three rows is not independent evidence (see pages/p049.md).
-/

open PowerSeries

namespace DualScale.Elenchus.LostNotebook

/-! ## The list computation -/

/-- Multiplication of a truncated series (coefficient list, lowest degree first) by
    `1 - x^k`, truncated to the same length: b_n = a_n - a_(n-k). -/
def mulOneSub (k : ℕ) (l : List ℤ) : List ℤ :=
  List.zipWith (· - ·) l (List.replicate k 0 ++ l)

/-- `m` rounds of the recurrence b_n = a_n + b_(n-k); after `m` rounds the entries of index
    `< (m+1) k` are those of a(x)/(1 - x^k) (`getD_divOneSubAux`). -/
def divOneSubAux (k : ℕ) (l : List ℤ) : ℕ → List ℤ
  | 0 => l
  | m + 1 => List.zipWith (· + ·) l (List.replicate k 0 ++ divOneSubAux k l m)

/-- Division of a truncated series by `1 - x^k`, truncated to the same length. -/
def divOneSub (k : ℕ) (l : List ℤ) : List ℤ := divOneSubAux k l (l.length / k)

/-- Multiplication of a truncated series by the k-th factor of the product:
    `1 - x^k` if k = r or -r mod 5, `1` if 5 divides k, `1/(1 - x^k)` otherwise. -/
def rrStep (r k : ℕ) (l : List ℤ) : List ℤ :=
  if k % 5 = r ∨ k % 5 = 5 - r then mulOneSub k l
  else if k % 5 = 0 then l else divOneSub k l

/-- Coefficients of degree 0..N of the product of the factors k = 1..j. -/
def rrList (r N : ℕ) : ℕ → List ℤ
  | 0 => 1 :: List.replicate N 0
  | j + 1 => rrStep r (j + 1) (rrList r N j)

/-- Coefficients of degree 0..N of the product of the factors k = 1..N; by `rrTable_getD`
    these are the coefficients of the infinite product. -/
def rrTable (r N : ℕ) : List ℤ := rrList r N N

/-! ## The power series -/

noncomputable section

/-- The geometric series 1 + x^k + x^(2k) + ... = 1/(1 - x^k) (see
    `one_sub_X_pow_mul_rrGeom`). -/
def rrGeom (k : ℕ) : ℤ⟦X⟧ := PowerSeries.mk fun n => if k ∣ n then 1 else 0

/-- The k-th factor: `1 - x^k` if k = r or -r mod 5, `1` if 5 divides k, `1/(1 - x^k)`
    otherwise. For r = 1 this is (1 - x^k)^(k/5) with the Legendre symbol, for r = 2 its
    inverse. -/
def rrFactor (r k : ℕ) : ℤ⟦X⟧ :=
  if k % 5 = r ∨ k % 5 = 5 - r then 1 - X ^ k
  else if k % 5 = 0 then 1 else rrGeom k

/-- Partial product over k = 1..N. `rrPartial 1 N` is the partial product of
    U(x) = prod (1 - x^(5k-1))(1 - x^(5k-4))/((1 - x^(5k-2))(1 - x^(5k-3))), and
    `rrPartial 2 N` that of 1/U(x). -/
def rrPartial (r N : ℕ) : ℤ⟦X⟧ := ∏ k ∈ Finset.range N, rrFactor r (k + 1)

/-- The coefficient of x^n in the infinite product: by `coeff_rrPartial_stable` it is the
    coefficient of x^n in every partial product over k = 1..N with N >= n. -/
def rrCoeff (r n : ℕ) : ℤ := coeff n (rrPartial r n)

/-- u_n: coefficient of x^n in U(x) = (x, x^4; x^5)_inf / (x^2, x^3; x^5)_inf. -/
def rrU (n : ℕ) : ℤ := rrCoeff 1 n

/-- v_n: coefficient of x^n in 1/U(x) = (x^2, x^3; x^5)_inf / (x, x^4; x^5)_inf. -/
def rrV (n : ℕ) : ℤ := rrCoeff 2 n

lemma coeff_one_sub_X_pow_mul (k n : ℕ) (f : ℤ⟦X⟧) :
    coeff n ((1 - X ^ k) * f) = coeff n f - if k ≤ n then coeff (n - k) f else 0 := by
  rw [sub_mul, one_mul, map_sub, coeff_X_pow_mul']

/-- `rrGeom k` is the inverse of `1 - x^k`. -/
lemma one_sub_X_pow_mul_rrGeom (k : ℕ) (hk : 1 ≤ k) : (1 - X ^ k) * rrGeom k = 1 := by
  ext n
  rw [coeff_one_sub_X_pow_mul, coeff_one]
  simp only [rrGeom, coeff_mk]
  by_cases hn : n = 0
  · subst hn
    have : ¬ k ≤ 0 := by omega
    simp [this]
  · by_cases hkn : k ≤ n
    · have : k ∣ n - k ↔ k ∣ n := Nat.dvd_sub_iff_left hkn (dvd_refl k)
      simp [hkn, hn, this]
    · have : ¬ k ∣ n := fun h => hkn (Nat.le_of_dvd (Nat.pos_of_ne_zero hn) h)
      simp [hkn, hn, this]

lemma coeff_mul_rrGeom (k n : ℕ) (hk : 1 ≤ k) (f : ℤ⟦X⟧) :
    coeff n (f * rrGeom k)
      = coeff n f + if k ≤ n then coeff (n - k) (f * rrGeom k) else 0 := by
  have h : (1 - X ^ k) * (f * rrGeom k) = f := by
    rw [mul_left_comm, one_sub_X_pow_mul_rrGeom k hk, mul_one]
  have h2 := coeff_one_sub_X_pow_mul k n (f * rrGeom k)
  rw [h] at h2
  rw [h2]; ring

/-- Multiplying by a factor of index k > n does not change the coefficient of x^n. -/
lemma coeff_mul_rrFactor (r k n : ℕ) (hn : n < k) (f : ℤ⟦X⟧) :
    coeff n (f * rrFactor r k) = coeff n f := by
  have hk : ¬ k ≤ n := by omega
  unfold rrFactor
  split_ifs
  · rw [mul_comm, coeff_one_sub_X_pow_mul]; simp [hk]
  · simp
  · rw [coeff_mul_rrGeom k n (by omega)]; simp [hk]

/-- Truncation is exact: for n <= N <= M the partial products over k = 1..N and k = 1..M
    have the same coefficient of x^n. -/
theorem coeff_rrPartial_stable (r n N M : ℕ) (hn : n ≤ N) (hNM : N ≤ M) :
    coeff n (rrPartial r M) = coeff n (rrPartial r N) := by
  induction M, hNM using Nat.le_induction with
  | base => rfl
  | succ M hM ih =>
    rw [rrPartial, Finset.prod_range_succ, ← rrPartial, coeff_mul_rrFactor r _ n (by omega), ih]

/-- For every N >= n, `rrCoeff r n` is the coefficient of x^n in the partial product over
    k = 1..N. -/
theorem coeff_rrPartial (r n N : ℕ) (hn : n ≤ N) : coeff n (rrPartial r N) = rrCoeff r n :=
  coeff_rrPartial_stable r n n N le_rfl hn

open scoped PowerSeries.WithPiTopology in
/-- The partial products converge, in the product topology of `ℤ⟦X⟧` (coefficientwise, `ℤ`
    discrete), to the series with coefficients `rrCoeff r`: these are the coefficients of the
    infinite product. -/
theorem tendsto_rrPartial (r : ℕ) :
    Filter.Tendsto (fun N => rrPartial r N) Filter.atTop (nhds (PowerSeries.mk (rrCoeff r))) := by
  rw [PowerSeries.WithPiTopology.tendsto_iff_coeff_tendsto]
  intro n
  refine tendsto_const_nhds.congr' ?_
  filter_upwards [Filter.eventually_ge_atTop n] with N hN
  rw [coeff_mk, coeff_rrPartial r n N hN]

/-- The two partial products are inverse to each other. -/
theorem rrPartial_mul (N : ℕ) : rrPartial 1 N * rrPartial 2 N = 1 := by
  rw [rrPartial, rrPartial, ← Finset.prod_mul_distrib]
  refine Finset.prod_eq_one fun k _ => ?_
  have h5 : (k + 1) % 5 < 5 := Nat.mod_lt _ (by norm_num)
  unfold rrFactor
  have := one_sub_X_pow_mul_rrGeom (k + 1) (by omega)
  interval_cases h : (k + 1) % 5 <;> simp [this, mul_comm]

/-- U V = 1 on coefficients: sum_{i+j=n} u_i v_j is 1 for n = 0 and 0 for n >= 1. -/
theorem rrU_rrV_cauchy (n : ℕ) :
    ∑ p ∈ Finset.antidiagonal n, rrU p.1 * rrV p.2 = if n = 0 then 1 else 0 := by
  have h := congrArg (coeff n) (rrPartial_mul n)
  rw [coeff_mul, coeff_one] at h
  rw [← h]
  refine Finset.sum_congr rfl fun p hp => ?_
  have hp' := Finset.mem_antidiagonal.mp hp
  rw [coeff_rrPartial 1 p.1 n (by omega), coeff_rrPartial 2 p.2 n (by omega), rrU, rrV]

/-! ## The lists compute the coefficients -/

lemma getD_zipWith (g : ℤ → ℤ → ℤ) (l l' : List ℤ) (n : ℕ) (h : n < l.length)
    (h' : n < l'.length) :
    (List.zipWith g l l').getD n 0 = g (l.getD n 0) (l'.getD n 0) := by
  simp [List.getD_eq_getElem?_getD, List.getElem?_zipWith, List.getElem?_eq_getElem h,
    List.getElem?_eq_getElem h']

lemma getD_shift (k : ℕ) (l : List ℤ) (n : ℕ) :
    (List.replicate k (0 : ℤ) ++ l).getD n 0 = if k ≤ n then l.getD (n - k) 0 else 0 := by
  by_cases h : k ≤ n
  · have : ¬ n < k := by omega
    simp [List.getD_eq_getElem?_getD, List.getElem?_append, h, this]
  · have h' : n < k := by omega
    simp [List.getD_eq_getElem?_getD, List.getElem?_append, h, h']

/-- `l` has length N + 1 and holds the coefficients of degree 0..N of the series `f`. -/
def Holds (N : ℕ) (l : List ℤ) (f : ℤ⟦X⟧) : Prop :=
  l.length = N + 1 ∧ ∀ n, n ≤ N → l.getD n 0 = coeff n f

lemma holds_mulOneSub (N k : ℕ) (l : List ℤ) (f : ℤ⟦X⟧) (h : Holds N l f) :
    Holds N (mulOneSub k l) (f * (1 - X ^ k)) := by
  refine ⟨by simp [mulOneSub, h.1], fun n hn => ?_⟩
  rw [mul_comm, coeff_one_sub_X_pow_mul, mulOneSub,
    getD_zipWith _ _ _ _ (by have := h.1; omega) (by have := h.1; simp; omega), getD_shift,
    h.2 n hn]
  by_cases hk : k ≤ n
  · simp only [hk, ↓reduceIte]
    rw [h.2 (n - k) (by omega)]
  · simp [hk]

lemma length_divOneSubAux (k : ℕ) (l : List ℤ) (m : ℕ) :
    (divOneSubAux k l m).length = l.length := by
  induction m with
  | zero => rfl
  | succ m ih => simp [divOneSubAux, ih]

lemma getD_divOneSubAux (N k : ℕ) (hk : 1 ≤ k) (l : List ℤ) (f : ℤ⟦X⟧) (h : Holds N l f)
    (m n : ℕ) (hn : n ≤ N) (hm : n < (m + 1) * k) :
    (divOneSubAux k l m).getD n 0 = coeff n (f * rrGeom k) := by
  induction m generalizing n with
  | zero =>
    have : ¬ k ≤ n := by omega
    rw [coeff_mul_rrGeom k n hk]
    simp only [divOneSubAux, this, ↓reduceIte, add_zero]
    exact h.2 n hn
  | succ m ih =>
    rw [coeff_mul_rrGeom k n hk, divOneSubAux,
      getD_zipWith _ _ _ _ (by have := h.1; omega)
        (by simp [length_divOneSubAux]; have := h.1; omega), getD_shift, h.2 n hn]
    by_cases hkn : k ≤ n
    · have h3 : n - k < (m + 1) * k := by
        have : (m + 1 + 1) * k = (m + 1) * k + k := by ring
        omega
      simp only [hkn, ↓reduceIte]
      rw [ih (n - k) (by omega) h3]
    · simp [hkn]

lemma holds_divOneSub (N k : ℕ) (hk : 1 ≤ k) (l : List ℤ) (f : ℤ⟦X⟧) (h : Holds N l f) :
    Holds N (divOneSub k l) (f * rrGeom k) := by
  refine ⟨by simp [divOneSub, length_divOneSubAux, h.1], fun n hn => ?_⟩
  refine getD_divOneSubAux N k hk l f h _ n hn ?_
  have := Nat.lt_div_mul_add (a := l.length) (b := k) (by omega)
  have h1 := h.1
  have : (l.length / k + 1) * k = l.length / k * k + k := by ring
  omega

lemma holds_rrList (r N j : ℕ) : Holds N (rrList r N j) (rrPartial r j) := by
  induction j with
  | zero =>
    refine ⟨by simp [rrList], fun n hn => ?_⟩
    cases n with
    | zero => simp [rrList, rrPartial]
    | succ n =>
      have : n < N := by omega
      simp [rrList, rrPartial, coeff_one, List.getD_eq_getElem?_getD, this]
  | succ j ih =>
    rw [rrPartial, Finset.prod_range_succ, ← rrPartial]
    unfold rrList rrStep rrFactor
    split_ifs
    · exact holds_mulOneSub N _ _ _ ih
    · simpa using ih
    · exact holds_divOneSub N _ (by omega) _ _ ih

/-- The list computation is correct: for n <= N, entry n of `rrTable r N` is the coefficient
    of x^n in the infinite product. -/
theorem rrTable_getD (r N n : ℕ) (hn : n ≤ N) : (rrTable r N).getD n 0 = rrCoeff r n := by
  rw [rrTable, (holds_rrList r N N).2 n hn, coeff_rrPartial r n N hn]

end

/-! ## The table of page 49, n = 0..100 -/

/-- The exact values u_0, ..., u_100 (computed; equal to `rrU` by `rrU_table`). -/
def rrUExact : List ℤ := [
    1, -1, 1, 0, -1, 1, -1, 1, 0, -1,
    2, -3, 2, 0, -2, 4, -4, 3, -1, -3,
    6, -7, 5, 0, -5, 9, -10, 7, -1, -7,
    14, -16, 11, -1, -11, 20, -22, 16, -2, -15,
    29, -33, 23, -2, -23, 41, -45, 32, -4, -30,
    57, -64, 45, -4, -43, 78, -86, 60, -7, -57,
    107, -119, 83, -8, -79, 143, -157, 110, -12, -103,
    191, -212, 147, -14, -139, 253, -277, 193, -22, -180,
    332, -366, 254, -25, -238, 432, -473, 328, -35, -305,
    561, -616, 426, -43, -397, 720, -787, 545, -58, -504,
    923]

/-- The exact values v_0, ..., v_100 (computed; equal to `rrV` by `rrV_table`). -/
def rrVExact : List ℤ := [
    1, 1, 0, -1, 0, 1, 1, -1, -2, 0,
    2, 2, -1, -3, -1, 3, 3, -2, -5, -1,
    6, 5, -3, -8, -2, 8, 7, -5, -12, -2,
    13, 12, -7, -18, -4, 18, 16, -11, -26, -5,
    27, 24, -14, -37, -8, 37, 33, -21, -52, -10,
    53, 47, -29, -72, -15, 71, 63, -40, -98, -19,
    99, 88, -53, -133, -27, 131, 115, -73, -178, -35,
    177, 156, -95, -236, -48, 232, 204, -127, -311, -61,
    308, 270, -165, -407, -82, 397, 348, -216, -528, -104,
    519, 455, -277, -682, -137, 664, 580, -359, -875, -172,
    855]

/-- The u column of page 49 as transcribed in the ledger (p049-03, -05), with u_0 = 1
    supplied. Row 98 has the inked -59. -/
def rrUInked : List ℤ := [
    1, -1, 1, 0, -1, 1, -1, 1, 0, -1,
    2, -3, 2, 0, -2, 4, -4, 3, -1, -3,
    6, -7, 5, 0, -5, 9, -10, 7, -1, -7,
    14, -16, 11, -1, -11, 20, -22, 16, -2, -15,
    29, -33, 23, -2, -23, 41, -45, 32, -4, -30,
    57, -64, 45, -4, -43, 78, -86, 60, -7, -57,
    107, -119, 83, -8, -79, 143, -157, 110, -12, -103,
    191, -212, 147, -14, -139, 253, -277, 193, -22, -180,
    332, -366, 254, -25, -238, 432, -473, 328, -35, -305,
    561, -616, 426, -43, -397, 720, -787, 545, -59, -504,
    923]

/-- The v column of page 49 as transcribed in the ledger (p049-04, -06), with v_0 = 1
    supplied. Row 94 has the inked -123. -/
def rrVInked : List ℤ := [
    1, 1, 0, -1, 0, 1, 1, -1, -2, 0,
    2, 2, -1, -3, -1, 3, 3, -2, -5, -1,
    6, 5, -3, -8, -2, 8, 7, -5, -12, -2,
    13, 12, -7, -18, -4, 18, 16, -11, -26, -5,
    27, 24, -14, -37, -8, 37, 33, -21, -52, -10,
    53, 47, -29, -72, -15, 71, 63, -40, -98, -19,
    99, 88, -53, -133, -27, 131, 115, -73, -178, -35,
    177, 156, -95, -236, -48, 232, 204, -127, -311, -61,
    308, 270, -165, -407, -82, 397, 348, -216, -528, -104,
    519, 455, -277, -682, -123, 664, 580, -359, -875, -172,
    855]

set_option maxRecDepth 1000000 in
lemma rrTable_one_100 : rrTable 1 100 = rrUExact := by decide +kernel

set_option maxRecDepth 1000000 in
lemma rrTable_two_100 : rrTable 2 100 = rrVExact := by decide +kernel

/-- The exact values of u_n for all n = 0..100. -/
theorem rrU_table (n : ℕ) (hn : n ≤ 100) : rrU n = rrUExact.getD n 0 := by
  rw [rrU, ← rrTable_getD 1 100 n hn, rrTable_one_100]

/-- The exact values of v_n for all n = 0..100. -/
theorem rrV_table (n : ℕ) (hn : n ≤ 100) : rrV n = rrVExact.getD n 0 := by
  rw [rrV, ← rrTable_getD 2 100 n hn, rrTable_two_100]

/-- The u column of page 49 as read agrees with the exact coefficient in every row
    n = 0..100 except n = 98 (and disagrees there). Rows 7, 58, 59 are overwritten glyphs whose
    reading was adopted from the computation. -/
theorem rrU_inked_iff (n : ℕ) (hn : n ≤ 100) : rrU n = rrUInked.getD n 0 ↔ n ≠ 98 := by
  rw [rrU_table n hn]
  have h : ∀ m ≤ 100, (rrUExact.getD m 0 = rrUInked.getD m 0 ↔ m ≠ 98) := by decide +kernel
  exact h n hn

/-- The v column of page 49 as read agrees with the exact coefficient in every row
    n = 0..100 except n = 94 (and disagrees there). -/
theorem rrV_inked_iff (n : ℕ) (hn : n ≤ 100) : rrV n = rrVInked.getD n 0 ↔ n ≠ 94 := by
  rw [rrV_table n hn]
  have h : ∀ m ≤ 100, (rrVExact.getD m 0 = rrVInked.getD m 0 ↔ m ≠ 94) := by decide +kernel
  exact h n hn

/-! ## The cells flagged in the ledger -/

/-- p049-05: computed value u_98 = -58. -/
theorem rrU_98 : rrU 98 = -58 := by rw [rrU_table 98 (by norm_num)]; rfl

/-- p049-05: u_98 is not the inked value -59. -/
theorem rrU_98_ne_inked : rrU 98 ≠ -59 := by rw [rrU_98]; norm_num

/-- p049-06: computed value v_94 = -137. -/
theorem rrV_94 : rrV 94 = -137 := by rw [rrV_table 94 (by norm_num)]; rfl

/-- p049-06: v_94 is not the inked value -123. -/
theorem rrV_94_ne_inked : rrV 94 ≠ -123 := by rw [rrV_94]; norm_num

/-- p049-03: u_7 = 1 (overwritten glyph, 0 and 1 on top of each other). -/
theorem rrU_7 : rrU 7 = 1 := by rw [rrU_table 7 (by norm_num)]; rfl

/-- p049-03: u_58 = -7 (cell partly under an ink blot). -/
theorem rrU_58 : rrU 58 = -7 := by rw [rrU_table 58 (by norm_num)]; rfl

/-- p049-03: u_59 = -57 (overwritten cell, first read -59). -/
theorem rrU_59 : rrU 59 = -57 := by rw [rrU_table 59 (by norm_num)]; rfl

/-- p049-06: v_92 = -277, Ramanujan's rewritten value. -/
theorem rrV_92 : rrV 92 = -277 := by rw [rrV_table 92 (by norm_num)]; rfl

/-- p049-06: v_93 = -682, Ramanujan's rewritten value. -/
theorem rrV_93 : rrV 93 = -682 := by rw [rrV_table 93 (by norm_num)]; rfl

/-- p049-05: u_96 = -787, Ramanujan's rewritten value. -/
theorem rrU_96 : rrU 96 = -787 := by rw [rrU_table 96 (by norm_num)]; rfl

/-- p049-05: u_97 = 545, Ramanujan's rewritten value. -/
theorem rrU_97 : rrU 97 = 545 := by rw [rrU_table 97 (by norm_num)]; rfl

/-- p049-05: the struck-out value 426 in row 97 is not u_97. -/
theorem rrU_97_ne_struck : rrU 97 ≠ 426 := by rw [rrU_97]; norm_num

set_option maxRecDepth 1000000 in
lemma rrTable_one_175 : (rrTable 1 175).getD 175 0 = 23000 := by decide +kernel

/-- p049-07: computed value u_175 = 23000. -/
theorem rrU_175 : rrU 175 = 23000 := by
  rw [rrU, ← rrTable_getD 1 175 175 le_rfl, rrTable_one_175]

/-- p049-07: u_175 is not 28000, the other reading of the doubtful second digit. -/
theorem rrU_175_ne_28000 : rrU 175 ≠ 28000 := by rw [rrU_175]; norm_num

end DualScale.Elenchus.LostNotebook
