import DualScale.Elenchus.LostNotebook.RRFractionCoefficients

/-!
# H03: zero sets and sign pattern of the Rogers-Ramanujan continued-fraction coefficients

Statement tested (`docs/elenchus/autoresearch/hypotheses/H03.md`, status KNOWN in the literature:
Andrews; Hirschhorn 1998; Richmond-Szekeres): let `u_n` be the coefficients of
`U(q) = (q,q^4;q^5)_inf / (q^2,q^3;q^5)_inf` (the Rogers-Ramanujan continued fraction
`1/(1+q/(1+q^2/(1+...)))`) and `v_n` those of `1/U`. Then `u_n = 0` iff `n ∈ {3,8,13,23}`,
`v_n = 0` iff `n ∈ {2,4,9}`, for all `n`; moreover the sign of `u_n` (`v_n`) depends only on
`n mod 5` whenever it is nonzero.

This file formalises a known result (and only a finite range of it). Nothing here is new.
`u_n`, `v_n` are `rrU`, `rrV` of `LostNotebook.RRFractionCoefficients` (coefficients of the infinite
product in `ℤ⟦X⟧`, proved there to be the stable coefficients of the partial products;
`rrTable_getD` proves that the kernel-evaluated list table computes them).

## Tier tags
* `u_zero_iff_le` [FINITE, `n ≤ 150`]: `u_n = 0 ↔ n ∈ {3,8,13,23}`.
* `v_zero_iff_le` [FINITE, `n ≤ 150`]: `v_n = 0 ↔ n ∈ {2,4,9}`.
* `u_sign_mod5_le` [FINITE, `n ≤ 150`]: for `u_n ≠ 0`, `u_n > 0` iff `n % 5 ∈ {0,2}`, and
  `u_n < 0` iff `n % 5 ∈ {1,3,4}` (all `n ≥ 0`, including `u_0 = 1`).
* `v_sign_mod5_le` [FINITE, `n ≤ 150`]: for `v_n ≠ 0`, `v_n > 0` iff `n % 5 ∈ {0,1}`, `v_n < 0`
  iff `n % 5 ∈ {2,3,4}`.
* `rrU_mul_rrV` [GENERAL]: `U * V = 1` on coefficients (re-export of `rrU_rrV_cauchy`).
* [NOT FORMALISED] the all-`n` statement (zero set, sign pattern). Obstacle: needs the 5-dissection
  of the Rogers-Ramanujan continued fraction (Hirschhorn, via the quintuple product) or the
  Richmond-Szekeres asymptotics, none of which is in Mathlib. A finite range is never presented as
  the theorem.
* [NOT FORMALISED] that the continued fraction itself equals the product.

Axioms: only `propext`, `Classical.choice`, `Quot.sound` (checked in the F1 report).
-/

namespace DualScale.Elenchus.Autoresearch.Known.H03

open DualScale.Elenchus.LostNotebook

/-- Boolean check of the zero set for `u` over `0..N`, on the list table. -/
def checkU (N : ℕ) : Bool :=
  let t := rrTable 1 N
  (List.range (N + 1)).all fun n =>
    decide (t.getD n 0 = 0 ↔ (n = 3 ∨ n = 8 ∨ n = 13 ∨ n = 23))

def checkV (N : ℕ) : Bool :=
  let t := rrTable 2 N
  (List.range (N + 1)).all fun n =>
    decide (t.getD n 0 = 0 ↔ (n = 2 ∨ n = 4 ∨ n = 9))

/-- Sign pattern of `u`: `+,-,+,-,-` for `n % 5 = 0..4` when nonzero. -/
def signU (n : ℕ) : Bool := n % 5 = 0 ∨ n % 5 = 2
def signV (n : ℕ) : Bool := n % 5 = 0 ∨ n % 5 = 1

def checkUsign (N : ℕ) : Bool :=
  let t := rrTable 1 N
  (List.range (N + 1)).all fun n =>
    let c := t.getD n 0
    decide (c ≠ 0 → (0 < c ↔ signU n = true))

def checkVsign (N : ℕ) : Bool :=
  let t := rrTable 2 N
  (List.range (N + 1)).all fun n =>
    let c := t.getD n 0
    decide (c ≠ 0 → (0 < c ↔ signV n = true))

set_option maxRecDepth 1000000 in
lemma checkU_150 : checkU 150 = true := by decide +kernel
set_option maxRecDepth 1000000 in
lemma checkV_150 : checkV 150 = true := by decide +kernel
set_option maxRecDepth 1000000 in
lemma checkUsign_150 : checkUsign 150 = true := by decide +kernel
set_option maxRecDepth 1000000 in
lemma checkVsign_150 : checkVsign 150 = true := by decide +kernel

/-- [FINITE, n ≤ 150] `u_n = 0` exactly for `n ∈ {3,8,13,23}`. -/
theorem u_zero_iff_le (n : ℕ) (hn : n ≤ 150) :
    rrU n = 0 ↔ (n = 3 ∨ n = 8 ∨ n = 13 ∨ n = 23) := by
  have h := checkU_150
  simp only [checkU, List.all_eq_true, List.mem_range, decide_eq_true_eq] at h
  have := h n (by omega)
  rw [rrTable_getD 1 150 n hn] at this
  exact this

/-- [FINITE, n ≤ 150] `v_n = 0` exactly for `n ∈ {2,4,9}`. -/
theorem v_zero_iff_le (n : ℕ) (hn : n ≤ 150) :
    rrV n = 0 ↔ (n = 2 ∨ n = 4 ∨ n = 9) := by
  have h := checkV_150
  simp only [checkV, List.all_eq_true, List.mem_range, decide_eq_true_eq] at h
  have := h n (by omega)
  rw [rrTable_getD 2 150 n hn] at this
  exact this

/-- [FINITE, n ≤ 150] sign of `u_n` depends only on `n % 5`. -/
theorem u_sign_mod5_le (n : ℕ) (hn : n ≤ 150) (h0 : rrU n ≠ 0) :
    0 < rrU n ↔ (n % 5 = 0 ∨ n % 5 = 2) := by
  have h := checkUsign_150
  simp only [checkUsign, List.all_eq_true, List.mem_range, decide_eq_true_eq] at h
  have := h n (by omega)
  rw [rrTable_getD 1 150 n hn] at this
  have h1 := this h0
  simpa [signU] using h1

/-- [FINITE, n ≤ 150] sign of `v_n` depends only on `n % 5`. -/
theorem v_sign_mod5_le (n : ℕ) (hn : n ≤ 150) (h0 : rrV n ≠ 0) :
    0 < rrV n ↔ (n % 5 = 0 ∨ n % 5 = 1) := by
  have h := checkVsign_150
  simp only [checkVsign, List.all_eq_true, List.mem_range, decide_eq_true_eq] at h
  have := h n (by omega)
  rw [rrTable_getD 2 150 n hn] at this
  have h1 := this h0
  simpa [signV] using h1

/-- [GENERAL] `U * V = 1` coefficientwise (re-export). -/
theorem rrU_mul_rrV (n : ℕ) :
    ∑ p ∈ Finset.antidiagonal n, rrU p.1 * rrV p.2 = if n = 0 then 1 else 0 :=
  rrU_rrV_cauchy n

end DualScale.Elenchus.Autoresearch.Known.H03
