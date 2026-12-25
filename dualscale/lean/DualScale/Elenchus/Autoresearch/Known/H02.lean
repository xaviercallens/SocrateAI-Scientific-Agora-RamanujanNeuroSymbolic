import DualScale.Elenchus.Autoresearch.Known.H05
import DualScale.Elenchus.LostNotebook.RogersRamanujan

/-!
# H02: Rogers-Ramanujan, Goellnitz-Gordon and Andrews-Gordon (k = 3) sum = product identities

Statement tested (`docs/elenchus/autoresearch/hypotheses/H02.md`, status KNOWN: Rogers 1894/1917,
Goellnitz 1967, Gordon 1961/65, Andrews 1974). As formal power series
* RR: `∑ q^(n²+sn)/(q;q)_n = 1/(q^(1+s),q^(4-s);q^5)_inf`, `s = 0,1`;
* GG: `∑ q^(n²+2sn)(-q;q²)_n/(q²;q²)_n = 1/(q,q⁴,q⁷;q⁸)_inf` (`s=0`), `1/(q³,q⁴,q⁵;q⁸)_inf` (`s=1`);
* AG (k=3): `∑_{n1,n2} q^(N1²+N2²+L)/((q)_{n1}(q)_{n2}) = ∏_{n ≢ 0,±i (7)} 1/(1-q^n)`,
  `N1 = n1+n2`, `N2 = n2`, `L = N1+N2` (`i=1`), `N2` (`i=2`), `0` (`i=3`).

Formalisation of known results. Nothing here is new.

## Tier tags
* `RR1_general`, `RR2_general` [GENERAL]: both Rogers-Ramanujan identities, for all coefficients,
  in `ℤ⟦X⟧` with the `q`-adic topology: `HasSum` of the sum side to `RR1prod` / `RR2prod` and
  convergence of the finite products to the same series. Re-export of
  `LostNotebook.RogersRamanujan.rogers_ramanujan_one / two` (Schur-Andrews finite identity +
  Jacobi triple product, fully proved, no hypothesis).
* `GG0_finite`, `GG1_finite` [FINITE, coefficients `q^0..q^150`]: for `m ≤ 150`, the coefficient of
  `q^m` in the truncated sum `∑_{n<13} q^(n²+2sn) (-q;q²)_n/(q²;q²)_n` (a genuine power series
  in `ℤ⟦X⟧`) equals `gCoeff` of the product `1/∏_{k ≡ 1,4,7 (8)}` resp. `k ≡ 3,4,5 (8)`.
  Every omitted term (`n ≥ 13`) has order `≥ n² ≥ 169 > 150` (`coeff_term_eq_zero_GG`), so the
  truncation loses nothing in this range. This is NOT the all-degree theorem.
* `AG1_finite`, `AG2_finite`, `AG3_finite` [FINITE, `q^0..q^100`]: the same for the
  Andrews-Gordon `k = 3` sums (double sum over `n1, n2 < 11`; omitted terms have order `> 100`)
  against the products `∏_{n ≢ 0,±i (7)} 1/(1-q^n)`.
* `GG_control`, `AG_control` [FINITE controls]: the `s = 0` GG sum differs from the `s = 1`
  product, the AG `i = 1` sum differs from the `i = 2` product (list level).
* [NOT FORMALISED] GG and AG for all degrees. Obstacle: a Bailey-chain / Andrews-Gordon
  recurrence proof (Andrews 1974) or Gordon's combinatorial bijection; the RR proof in
  `RogersRamanujan.lean` is specific to modulus 5 and does not generalise without a new
  development. Not attempted here.
* [NOT FORMALISED] the combinatorial (partition-counting) reading.

Axioms: only `propext`, `Classical.choice`, `Quot.sound` (checked in the F1 report).
-/

open PowerSeries

namespace DualScale.Elenchus.Autoresearch.Known.H02

open DualScale.Elenchus.LostNotebook
open DualScale.Elenchus.Autoresearch.Known.H05

section RR
open DualScale.Elenchus.LostNotebook.RogersRamanujan
open scoped PowerSeries.WithPiTopology

/-- [GENERAL] Rogers-Ramanujan identity 1 (re-export). -/
theorem RR1_general :
    HasSum (fun n : ℕ => (X : ℤ⟦X⟧) ^ (n ^ 2) * qInvPoch n) RR1prod ∧
      Filter.Tendsto rr1Partial Filter.atTop (nhds RR1prod) := rogers_ramanujan_one

/-- [GENERAL] Rogers-Ramanujan identity 2 (re-export). -/
theorem RR2_general :
    HasSum (fun n : ℕ => (X : ℤ⟦X⟧) ^ (n ^ 2 + n) * qInvPoch n) RR2prod ∧
      Filter.Tendsto rr2Partial Filter.atTop (nhds RR2prod) := rogers_ramanujan_two
end RR

/-! ## List operations for the sum sides -/

def addL (a b : List ℤ) : List ℤ := List.zipWith (· + ·) a b
def zeroL (N : ℕ) : List ℤ := List.replicate (N + 1) 0
def mulOnePlus (k : ℕ) (l : List ℤ) : List ℤ := List.zipWith (· + ·) l (List.replicate k 0 ++ l)
/-- Multiply by `q^e`, truncating to the length `N+1`. -/
def shiftL (N e : ℕ) (l : List ℤ) : List ℤ := (List.replicate e 0 ++ l).take (N + 1)

def sumOver (N : ℕ) : ℕ → (ℕ → List ℤ) → List ℤ
  | 0, _ => zeroL N
  | M + 1, g => addL (sumOver N M g) (g M)

/-- Successive division by `1 - q^1, ..., 1 - q^n`: multiplies by `1/(q;q)_n`. -/
def divUpTo : ℕ → List ℤ → List ℤ
  | 0, l => l
  | n + 1, l => divOneSub (n + 1) (divUpTo n l)

/-- `(-q;q²)_n / (q²;q²)_n` as a list. -/
def ggTerm (N : ℕ) : ℕ → List ℤ
  | 0 => 1 :: List.replicate N 0
  | n + 1 => divOneSub (2 * n + 2) (mulOnePlus (2 * n + 1) (ggTerm N n))

def ggSumList (N s M : ℕ) : List ℤ :=
  sumOver N M fun n => shiftL N (n ^ 2 + 2 * s * n) (ggTerm N n)

/-- AG term `1/((q)_{n1}(q)_{n2})`, shifted by `N1² + N2² + L`. -/
def agExp (i n1 n2 : ℕ) : ℕ :=
  (n1 + n2) ^ 2 + n2 ^ 2 + (if i = 1 then (n1 + n2) + n2 else if i = 2 then n2 else 0)

def agSumList (N i M : ℕ) : List ℤ :=
  sumOver N M fun n1 => sumOver N M fun n2 =>
    shiftL N (agExp i n1 n2) (divUpTo n1 (divUpTo n2 (1 :: List.replicate N 0)))

/-! ## Power series side and the bridge -/

noncomputable section

def ggTS : ℕ → ℤ⟦X⟧
  | 0 => 1
  | n + 1 => ggTS n * (1 + X ^ (2 * n + 1)) * rrGeom (2 * n + 2)

def invTS : ℕ → ℤ⟦X⟧
  | 0 => 1
  | n + 1 => invTS n * rrGeom (n + 1)

/-- Truncated GG sum `∑_{n<M} q^(n²+2sn) (-q;q²)_n/(q²;q²)_n`. -/
def ggSumS (s M : ℕ) : ℤ⟦X⟧ := ∑ n ∈ Finset.range M, X ^ (n ^ 2 + 2 * s * n) * ggTS n

/-- Truncated AG sum. -/
def agSumS (i M : ℕ) : ℤ⟦X⟧ :=
  ∑ n1 ∈ Finset.range M, ∑ n2 ∈ Finset.range M, X ^ (agExp i n1 n2) * (invTS n1 * invTS n2)

lemma holds_addL (N : ℕ) (a b : List ℤ) (f g : ℤ⟦X⟧) (hf : Holds N a f) (hg : Holds N b g) :
    Holds N (addL a b) (f + g) := by
  refine ⟨by simp [addL, hf.1, hg.1], fun n hn => ?_⟩
  rw [addL, getD_zipWith _ _ _ _ (by have := hf.1; omega) (by have := hg.1; omega),
    hf.2 n hn, hg.2 n hn, map_add]

lemma holds_zeroL (N : ℕ) : Holds N (zeroL N) 0 := by
  refine ⟨by simp [zeroL], fun n hn => ?_⟩
  simp [zeroL, List.getD_eq_getElem?_getD, List.getElem?_replicate, show n < N + 1 by omega]

lemma holds_sumOver (N : ℕ) (g : ℕ → List ℤ) (F : ℕ → ℤ⟦X⟧) (hg : ∀ n, Holds N (g n) (F n))
    (M : ℕ) : Holds N (sumOver N M g) (∑ n ∈ Finset.range M, F n) := by
  induction M with
  | zero => simpa [sumOver] using holds_zeroL N
  | succ M ih => rw [Finset.sum_range_succ]; exact holds_addL N _ _ _ _ ih (hg M)

lemma holds_shiftL (N e : ℕ) (l : List ℤ) (f : ℤ⟦X⟧) (h : Holds N l f) :
    Holds N (shiftL N e l) (X ^ e * f) := by
  have hlen : (List.replicate e (0 : ℤ) ++ l).length = e + (N + 1) := by simp [h.1]
  refine ⟨by simp [shiftL, hlen], fun n hn => ?_⟩
  rw [coeff_X_pow_mul', shiftL]
  have : (List.replicate e (0 : ℤ) ++ l).take (N + 1) |>.getD n 0
      = (List.replicate e (0 : ℤ) ++ l).getD n 0 := by
    simp [List.getD_eq_getElem?_getD, List.getElem?_take, show n < N + 1 by omega]
  rw [this, getD_shift]
  by_cases he : e ≤ n
  · simp only [he, ↓reduceIte]; exact h.2 _ (by omega)
  · simp [he]

lemma holds_mulOnePlus (N k : ℕ) (l : List ℤ) (f : ℤ⟦X⟧) (h : Holds N l f) :
    Holds N (mulOnePlus k l) (f * (1 + X ^ k)) := by
  refine ⟨by simp [mulOnePlus, h.1], fun n hn => ?_⟩
  rw [mulOnePlus, getD_zipWith _ _ _ _ (by have := h.1; omega) (by have := h.1; simp; omega),
    getD_shift, h.2 n hn, mul_add, mul_one, map_add, mul_comm f, coeff_X_pow_mul']
  by_cases hk : k ≤ n
  · simp only [hk, ↓reduceIte]; rw [h.2 (n - k) (by omega)]
  · simp [hk]

lemma holds_ggTerm (N n : ℕ) : Holds N (ggTerm N n) (ggTS n) := by
  induction n with
  | zero =>
    refine ⟨by simp [ggTerm], fun m hm => ?_⟩
    cases m with
    | zero => simp [ggTerm, ggTS]
    | succ m =>
      have : m < N := by omega
      simp [ggTerm, ggTS, coeff_one, List.getD_eq_getElem?_getD, this]
  | succ n ih =>
    rw [ggTS]
    exact holds_divOneSub N _ (by omega) _ _ (holds_mulOnePlus N _ _ _ ih)

lemma holds_divUpTo (N : ℕ) (l : List ℤ) (f : ℤ⟦X⟧) (h : Holds N l f) (n : ℕ) :
    Holds N (divUpTo n l) (f * invTS n) := by
  induction n with
  | zero => simpa [divUpTo, invTS] using h
  | succ n ih =>
    rw [invTS, ← mul_assoc]
    exact holds_divOneSub N _ (by omega) _ _ ih

lemma holds_one (N : ℕ) : Holds N (1 :: List.replicate N 0) 1 := by
  refine ⟨by simp, fun m hm => ?_⟩
  cases m with
  | zero => simp
  | succ m =>
    have : m < N := by omega
    simp [coeff_one, List.getD_eq_getElem?_getD, this]

theorem holds_ggSumList (N s M : ℕ) : Holds N (ggSumList N s M) (ggSumS s M) :=
  holds_sumOver N _ _ (fun n => holds_shiftL N _ _ _ (holds_ggTerm N n)) M

theorem holds_agSumList (N i M : ℕ) : Holds N (agSumList N i M) (agSumS i M) := by
  refine holds_sumOver N _ _ (fun n1 => ?_) M
  refine holds_sumOver N _ _ (fun n2 => ?_) M
  refine holds_shiftL N _ _ _ ?_
  have := holds_divUpTo N _ _ (holds_divUpTo N _ _ (holds_one N) n2) n1
  rw [one_mul, mul_comm] at this
  rw [mul_comm]
  exact this

/-- Each GG term of index `n` has order `≥ n²`. -/
theorem coeff_term_eq_zero_GG (s n m : ℕ) (h : m < n ^ 2) :
    coeff m (X ^ (n ^ 2 + 2 * s * n) * ggTS n) = 0 := by
  rw [coeff_X_pow_mul']
  have : ¬ (n ^ 2 + 2 * s * n ≤ m) := by omega
  simp [this]

end

/-! ## Codes of the products -/

/-- GG `s=0`: `1/(q,q⁴,q⁷;q⁸)`. -/
def codeGG0 (k : ℕ) : ℕ := if k % 8 = 1 ∨ k % 8 = 4 ∨ k % 8 = 7 then 2 else 0
/-- GG `s=1`: `1/(q³,q⁴,q⁵;q⁸)`. -/
def codeGG1 (k : ℕ) : ℕ := if k % 8 = 3 ∨ k % 8 = 4 ∨ k % 8 = 5 then 2 else 0
/-- AG `i`: `∏_{n ≢ 0, ±i (mod 7)} 1/(1-q^n)`. -/
def codeAG (i k : ℕ) : ℕ := if k % 7 = 0 ∨ k % 7 = i ∨ k % 7 = 7 - i then 0 else 2

set_option maxRecDepth 1000000 in
lemma GG0_list : ggSumList 150 0 13 = gTable codeGG0 150 := by decide +kernel
set_option maxRecDepth 1000000 in
lemma GG1_list : ggSumList 150 1 13 = gTable codeGG1 150 := by decide +kernel
set_option maxRecDepth 1000000 in
lemma AG1_list : agSumList 100 1 11 = gTable (codeAG 1) 100 := by decide +kernel
set_option maxRecDepth 1000000 in
lemma AG2_list : agSumList 100 2 11 = gTable (codeAG 2) 100 := by decide +kernel
set_option maxRecDepth 1000000 in
lemma AG3_list : agSumList 100 3 11 = gTable (codeAG 3) 100 := by decide +kernel

private lemma coeff_of_lists (N : ℕ) (S : ℤ⟦X⟧) (L T : List ℤ) (c : ℕ → ℕ) (hS : Holds N L S)
    (hL : L = T) (hT : T = gTable c N) (m : ℕ) (hm : m ≤ N) : coeff m S = gCoeff c m := by
  rw [← hS.2 m hm, hL, hT, gTable_getD c N m hm]

/-- [FINITE, m ≤ 150] Goellnitz-Gordon `s = 0`: coefficient of `q^m` of the sum (terms `n < 13`)
equals that of `1/(q,q⁴,q⁷;q⁸)_inf`. -/
theorem GG0_finite (m : ℕ) (hm : m ≤ 150) : coeff m (ggSumS 0 13) = gCoeff codeGG0 m :=
  coeff_of_lists 150 _ _ _ codeGG0 (holds_ggSumList 150 0 13) GG0_list rfl m hm

/-- [FINITE, m ≤ 150] Goellnitz-Gordon `s = 1`, product `1/(q³,q⁴,q⁵;q⁸)_inf`. -/
theorem GG1_finite (m : ℕ) (hm : m ≤ 150) : coeff m (ggSumS 1 13) = gCoeff codeGG1 m :=
  coeff_of_lists 150 _ _ _ codeGG1 (holds_ggSumList 150 1 13) GG1_list rfl m hm

/-- [FINITE, m ≤ 100] Andrews-Gordon `k=3`, `i=1`. -/
theorem AG1_finite (m : ℕ) (hm : m ≤ 100) : coeff m (agSumS 1 11) = gCoeff (codeAG 1) m :=
  coeff_of_lists 100 _ _ _ (codeAG 1) (holds_agSumList 100 1 11) AG1_list rfl m hm
/-- [FINITE, m ≤ 100] Andrews-Gordon `k=3`, `i=2`. -/
theorem AG2_finite (m : ℕ) (hm : m ≤ 100) : coeff m (agSumS 2 11) = gCoeff (codeAG 2) m :=
  coeff_of_lists 100 _ _ _ (codeAG 2) (holds_agSumList 100 2 11) AG2_list rfl m hm
/-- [FINITE, m ≤ 100] Andrews-Gordon `k=3`, `i=3`. -/
theorem AG3_finite (m : ℕ) (hm : m ≤ 100) : coeff m (agSumS 3 11) = gCoeff (codeAG 3) m :=
  coeff_of_lists 100 _ _ _ (codeAG 3) (holds_agSumList 100 3 11) AG3_list rfl m hm

/-! ## Controls (list level) -/

set_option maxRecDepth 1000000 in
/-- The GG `s=0` sum is not the `s=1` product (degrees `0..150`). -/
theorem GG_control : ggSumList 150 0 13 ≠ gTable codeGG1 150 := by decide +kernel

set_option maxRecDepth 1000000 in
/-- The AG `i=1` sum is not the `i=2` product (degrees `0..100`). -/
theorem AG_control : agSumList 100 1 11 ≠ gTable (codeAG 2) 100 := by decide +kernel

end DualScale.Elenchus.Autoresearch.Known.H02
