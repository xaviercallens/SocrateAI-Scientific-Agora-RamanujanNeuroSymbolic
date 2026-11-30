import Mathlib.RingTheory.PowerSeries.Inverse

/-!
# Lost notebook, fifth order mock theta functions: 60 coefficients checked by the kernel

Source: Ramanujan's lost notebook, page 19 (entries `p019-03`, `p019-04`, `p019-05`,
`p019-06`) and the working sheet of page 60 (identification `p060-03-id`), as transcribed in
`docs/elenchus/lost_notebook/pages/p019.md`, `p060.md` and the ledgers `ledger/p019.json`,
`ledger/p060.json`. The Layer-0 (Python, exact integers) checks are `checks/p019.py` and
`checks/p060.py`. The published forms are the mock theta conjectures for f_0, f_1, psi_0,
psi_1, chi_0 (see `docs/elenchus/lost_notebook/IDENTIFICATIONS.md`, section 4).

Notation of the page (page 20 defines phi and psi; they INCLUDE the leading "-1"):

  phi(q) = -1 + sum_{n>=0} q^(5n^2) / ((q;q^5)_(n+1) (q^4;q^5)_n),
  psi(q) = -1 + sum_{n>=0} q^(5n^2) / ((q^2;q^5)_(n+1) (q^3;q^5)_n).

## What is proved

For each of the five entries, both sides are computed as lists of 60 integers (the
coefficients of q^0, ..., q^59) and the kernel checks that the two lists are equal
(`decide +kernel`; no `native_decide`, no axiom beyond the three standard ones):

* `p019_05_mod_q60`:
  sum q^(n^2)/(-q;q)_n = sum_m (-1)^m q^(5m^2) / ((q;q^5)_inf (q^4;q^5)_inf) - 2 phi(q^2);
* `p019_06_mod_q60` (both sides multiplied by q, as in the Layer-0 check):
  q sum q^(n(n+1))/(-q;q)_n = q sum_m (-1)^m q^(5m^2) / ((q^2;q^5)_inf (q^3;q^5)_inf) - 2 psi(q^2);
* `p019_03_mod_q60`:
  sum q^((n+1)(n+2)/2) (-q;q)_n
    = phi(q^2) + q sum_m (-1)^m q^(5m^2+4m) / ((q^2;q^5)_inf (q^3;q^5)_inf);
* `p019_04_mod_q60` (both sides multiplied by q):
  q sum q^(n(n+1)/2) (-q;q)_n
    = psi(q^2) + q sum_m (-1)^m q^(5m^2+2m) / ((q;q^5)_inf (q^4;q^5)_inf);
* `p060_03_id_mod_q60`:
  (q^2,q^3,q^5;q^5)_inf / ((q;q^5)_inf^2 (q^4;q^5)_inf^2) + sum q^(2n+1)/(q^(n+1);q)_(n+1)
    = 1 + 3 phi(q);
* `p019_05_lhs_coeffs_mod_q60`: the 60 coefficients of sum q^(n^2)/(-q;q)_n as literals.

Each of these is an agreement of the first 60 coefficients, NOT a proof of the identity.

Also proved, to tie the computable lists to the mathematics: `getD_shift` (`shift k` is
multiplication by q^k, truncated), `divOneSub_length` and `divOneSub_getD` (the list
`b = divOneSub s k a` satisfies b_i = a_i + s b_(i-k), that is (1 - s q^k) b = a
coefficient by coefficient, for k >= 1).

## What is not proved

* None of the five identities as an identity of power series. The first one is stated in
  full as the candidate `p019_05_candidate : Prop` over `PowerSeries ℤ` (statement only).
* No lemma links the lists below to the power series of the candidate (that link would need
  the multiplicativity of truncation, which is not developed here). The lists are defined
  from scratch in this file; `DualScale.QSeries.MockTheta` has truncated series for the
  left-hand sides (`f0_q_gen` etc.) built on a general product and inverse without
  specification lemmas, and has no right-hand sides, so it is not reused.
* The other fifth order entries of pages 19 to 23 are not treated here.
-/

namespace DualScale.Elenchus.LostNotebook.MockThetaOrder5

/-! ## Truncated series as lists of 60 integers -/

/-- Number of coefficients kept: a series is the list of its coefficients of
    q^0, ..., q^(N-1). -/
def N : ℕ := 60

/-- The truncated series with coefficient function `c`. -/
def ofCoeff (c : ℕ → ℤ) : List ℤ := (List.range N).map c

/-- The series 0. -/
def zero : List ℤ := ofCoeff fun _ => 0

/-- The series 1. -/
def one : List ℤ := ofCoeff fun i => if i = 0 then 1 else 0

/-- Coefficientwise sum. -/
def add (a b : List ℤ) : List ℤ := List.zipWith (· + ·) a b

/-- Coefficientwise difference. -/
def sub (a b : List ℤ) : List ℤ := List.zipWith (· - ·) a b

/-- Multiplication by the integer `c`. -/
def smul (c : ℤ) (a : List ℤ) : List ℤ := a.map (c * ·)

/-- Multiplication by q^k, truncated to the length of `a` (see `getD_shift`). -/
def shift (k : ℕ) (a : List ℤ) : List ℤ := (List.replicate k 0 ++ a).take a.length

/-- The substitution q -> q^2, truncated to the length of `a`. -/
def dilate2 (a : List ℤ) : List ℤ :=
  (List.range a.length).map fun i => if i % 2 = 0 then a.getD (i / 2) 0 else 0

/-- Multiplication by (1 - s q^k), truncated. -/
def mulOneSub (s : ℤ) (k : ℕ) (a : List ℤ) : List ℤ := sub a (smul s (shift k a))

/-- Auxiliary loop for `divOneSub`: `acc` holds the coefficients already computed, last
    one first; the next one is a_i + s b_(i-k), and b_(i-k) is `acc.getD (k - 1) 0`. -/
def divAux (s : ℤ) (k : ℕ) : List ℤ → List ℤ → List ℤ
  | [], acc => acc.reverse
  | a :: as, acc => divAux s k as ((a + s * acc.getD (k - 1) 0) :: acc)

/-- Division by (1 - s q^k), for k >= 1: the list b with b_i = a_i + s b_(i-k)
    (see `divOneSub_getD`). -/
def divOneSub (s : ℤ) (k : ℕ) (a : List ℤ) : List ℤ := divAux s k a []

/-- sum_{n >= 0} q^(e n) t(n), truncated. Only n < N are visited and terms with e n >= N are
    skipped. This is the full sum modulo q^N as soon as e n >= n for all n, which holds for
    every exponent used in this file (n^2, n(n+1), n(n+1)/2, (n+1)(n+2)/2, 5n^2, 2n+1). -/
def sumTo (e : ℕ → ℕ) (t : ℕ → List ℤ) : List ℤ :=
  (List.range N).foldl (fun acc n => if e n < N then add acc (shift (e n) (t n)) else acc) zero

/-! ## Specification lemmas for `shift` and `divOneSub` -/

lemma getD_shift (k : ℕ) (a : List ℤ) (i : ℕ) (hi : i < a.length) :
    (shift k a).getD i 0 = if i < k then 0 else a.getD (i - k) 0 := by
  unfold shift
  simp only [List.getD_eq_getElem?_getD, List.getElem?_take, hi, ite_true]
  split_ifs with h
  · rw [List.getElem?_append_left (by simpa using h)]
    simp [h]
  · rw [List.getElem?_append_right (by simpa using h)]
    simp

lemma divAux_length (s : ℤ) (k : ℕ) (as acc : List ℤ) :
    (divAux s k as acc).length = acc.length + as.length := by
  induction as generalizing acc with
  | nil => simp [divAux]
  | cons a as ih => simp [divAux, ih]; omega

lemma divAux_getD_lt (s : ℤ) (k : ℕ) (as acc : List ℤ) (i : ℕ) (hi : i < acc.length) :
    (divAux s k as acc).getD i 0 = acc.getD (acc.length - 1 - i) 0 := by
  induction as generalizing acc with
  | nil =>
    simp only [divAux, List.getD_eq_getElem?_getD]
    rw [List.getElem?_reverse hi]
  | cons a as ih =>
    have h := ih ((a + s * acc.getD (k - 1) 0) :: acc) (by simp; omega)
    rw [divAux, h]
    have : ((a + s * acc.getD (k - 1) 0) :: acc).length - 1 - i = (acc.length - 1 - i) + 1 := by
      simp; omega
    rw [this, List.getD_cons_succ]

lemma divAux_getD (s : ℤ) (k : ℕ) (hk : 1 ≤ k) (as acc : List ℤ) (j : ℕ) (hj : j < as.length) :
    (divAux s k as acc).getD (acc.length + j) 0
      = as.getD j 0
        + s * (if acc.length + j < k then 0
               else (divAux s k as acc).getD (acc.length + j - k) 0) := by
  induction as generalizing acc j with
  | nil => simp at hj
  | cons a as ih =>
    cases j with
    | zero =>
      rw [divAux, Nat.add_zero, divAux_getD_lt _ _ _ _ _ (by simp)]
      simp only [List.length_cons, Nat.add_sub_cancel, Nat.sub_self, List.getD_cons_zero]
      congr 2
      split_ifs with h
      · simp only [List.getD_eq_getElem?_getD]
        rw [List.getElem?_eq_none (by omega)]
        rfl
      · rw [divAux_getD_lt _ _ _ _ _ (by simp only [List.length_cons]; omega)]
        have : ((a + s * acc.getD (k - 1) 0) :: acc).length - 1 - (acc.length - k)
            = (k - 1) + 1 := by
          simp only [List.length_cons]; omega
        rw [this, List.getD_cons_succ]
    | succ j =>
      have h := ih ((a + s * acc.getD (k - 1) 0) :: acc) j (by simpa using hj)
      have e : ((a + s * acc.getD (k - 1) 0) :: acc).length + j = acc.length + (j + 1) := by
        simp; omega
      rw [e] at h
      rw [divAux, h, List.getD_cons_succ]

/-- `divOneSub` keeps the length. -/
lemma divOneSub_length (s : ℤ) (k : ℕ) (a : List ℤ) : (divOneSub s k a).length = a.length := by
  simp [divOneSub, divAux_length]

/-- `b = divOneSub s k a` is the quotient of `a` by (1 - s q^k): for k >= 1 and every index
    i of the list, b_i = a_i + s b_(i-k) (with b_(i-k) = 0 when i < k). -/
lemma divOneSub_getD (s : ℤ) (k : ℕ) (hk : 1 ≤ k) (a : List ℤ) (i : ℕ) (hi : i < a.length) :
    (divOneSub s k a).getD i 0
      = a.getD i 0 + s * (if i < k then 0 else (divOneSub s k a).getD (i - k) 0) := by
  have h := divAux_getD s k hk a [] i hi
  simpa [divOneSub] using h

/-! ## The series of pages 19, 20 and 60 -/

/-- (-q;q)_n = (1+q)(1+q^2)...(1+q^n), truncated. -/
def negPoch : ℕ → List ℤ
  | 0 => one
  | n + 1 => mulOneSub (-1) (n + 1) (negPoch n)

/-- 1/(-q;q)_n, truncated. -/
def invNegPoch : ℕ → List ℤ
  | 0 => one
  | n + 1 => divOneSub (-1) (n + 1) (invNegPoch n)

/-- 1/(q^(n+1);q)_(n+1) = 1/((1-q^(n+1))(1-q^(n+2))...(1-q^(2n+1))), truncated. -/
def invRisingPoch (n : ℕ) : List ℤ :=
  (List.range (n + 1)).foldl (fun acc j => divOneSub 1 (n + 1 + j) acc) one

/-- Coefficient of q^i in sum_{m in Z} (-1)^m q^(5m^2 + b m). For |b| <= 4 the exponent is
    at least |m|, so for i < N only |m| <= N can contribute; the sum runs over these m. -/
def thetaCoeff (b : ℤ) (i : ℕ) : ℤ :=
  (List.range (2 * N + 1)).foldl (fun acc (j : ℕ) =>
    let m : ℤ := (j : ℤ) - (N : ℤ)
    if 5 * m * m + b * m = (i : ℤ) then acc + (-1) ^ m.natAbs else acc) 0

/-- sum_{m in Z} (-1)^m q^(5m^2 + b m), truncated (used with b = 0, 2, 4). -/
def theta (b : ℤ) : List ℤ := ofCoeff (thetaCoeff b)

/-- `a` divided by (q^r;q^5)_inf (q^(5-r);q^5)_inf, that is by the product of (1 - q^k)
    over k >= 1 with k = r or 5 - r modulo 5 (used with r = 1, 2). Factors with k >= N do
    not change the first N coefficients. -/
def divResidues (r : ℕ) (a : List ℤ) : List ℤ :=
  (List.range N).foldl
    (fun acc k => if k % 5 = r ∨ k % 5 = 5 - r then divOneSub 1 k acc else acc) a

/-- (q^2;q^5)_inf (q^3;q^5)_inf (q^5;q^5)_inf, truncated: the product of (1 - q^k) over
    k >= 1 with k = 0, 2 or 3 modulo 5 (the series 1 - q^2 - q^3 + ... of page 60). -/
def numer235 : List ℤ :=
  (List.range N).foldl
    (fun acc k =>
      if 1 ≤ k ∧ (k % 5 = 0 ∨ k % 5 = 2 ∨ k % 5 = 3) then mulOneSub 1 k acc else acc) one

/-- 1/((q^r;q^5)_(n+1) (q^(5-r);q^5)_n), truncated (used with r = 1, 2). -/
def invPhiDen (r : ℕ) : ℕ → List ℤ
  | 0 => divOneSub 1 r one
  | n + 1 => divOneSub 1 (5 * n + 5 - r) (divOneSub 1 (5 * (n + 1) + r) (invPhiDen r n))

/-- phi(q) of page 20: -1 + sum_{n>=0} q^(5n^2)/((q;q^5)_(n+1) (q^4;q^5)_n), truncated. -/
def phi : List ℤ := sub (sumTo (fun n => 5 * n * n) (invPhiDen 1)) one

/-- psi(q) of page 20: -1 + sum_{n>=0} q^(5n^2)/((q^2;q^5)_(n+1) (q^3;q^5)_n), truncated. -/
def psi : List ℤ := sub (sumTo (fun n => 5 * n * n) (invPhiDen 2)) one

/-! ## Entry p019-05 (f_0, first mock theta conjecture) -/

/-- Left side of `p019-05`: sum_{n>=0} q^(n^2)/(-q;q)_n, truncated. -/
def p019_05_lhs : List ℤ := sumTo (fun n => n * n) invNegPoch

/-- Right side of `p019-05`:
    sum_m (-1)^m q^(5m^2) / ((q;q^5)_inf (q^4;q^5)_inf) - 2 phi(q^2), truncated. -/
def p019_05_rhs : List ℤ := sub (divResidues 1 (theta 0)) (smul 2 (dilate2 phi))

/-- Entry `p019-05`, agreement of the first 60 coefficients (q^0 to q^59) of the two sides,
    checked by the kernel. This is NOT a proof of the identity. -/
theorem p019_05_mod_q60 : p019_05_lhs = p019_05_rhs := by decide +kernel

/-- The first 60 coefficients of sum_{n>=0} q^(n^2)/(-q;q)_n (the values of the Layer-0
    check `checks/p019.py`). A table of 60 coefficients, NOT a proof of any identity. -/
theorem p019_05_lhs_coeffs_mod_q60 :
    p019_05_lhs =
      [1, 1, -1, 1, 0, 0, -1, 1, 0, 1, -2, 1, -1, 2, -2, 2, -1, 1, -3, 2,
       -1, 3, -3, 2, -2, 3, -4, 3, -3, 4, -5, 5, -3, 5, -7, 5, -5, 6, -7, 7,
       -6, 7, -9, 9, -7, 9, -11, 9, -9, 11, -13, 12, -11, 13, -15, 15, -13, 16, -19, 17] := by
  decide +kernel

/-! ## Entry p019-06 (f_1, second mock theta conjecture), multiplied by q -/

/-- q times the left side of `p019-06`: q sum_{n>=0} q^(n(n+1))/(-q;q)_n, truncated. -/
def p019_06_lhs : List ℤ := shift 1 (sumTo (fun n => n * (n + 1)) invNegPoch)

/-- q times the right side of `p019-06`:
    q sum_m (-1)^m q^(5m^2) / ((q^2;q^5)_inf (q^3;q^5)_inf) - 2 psi(q^2), truncated. -/
def p019_06_rhs : List ℤ := sub (shift 1 (divResidues 2 (theta 0))) (smul 2 (dilate2 psi))

/-- Entry `p019-06` with both sides multiplied by q (the page has psi(q^2)/q), agreement of
    the first 60 coefficients (q^0 to q^59), checked by the kernel. This is NOT a proof of
    the identity. -/
theorem p019_06_mod_q60 : p019_06_lhs = p019_06_rhs := by decide +kernel

/-! ## Entry p019-03 (psi_0) -/

/-- Left side of `p019-03`: sum_{n>=0} q^((n+1)(n+2)/2) (-q;q)_n, truncated. -/
def p019_03_lhs : List ℤ := sumTo (fun n => (n + 1) * (n + 2) / 2) negPoch

/-- Right side of `p019-03`:
    phi(q^2) + q sum_m (-1)^m q^(5m^2+4m) / ((q^2;q^5)_inf (q^3;q^5)_inf), truncated. -/
def p019_03_rhs : List ℤ := add (dilate2 phi) (shift 1 (divResidues 2 (theta 4)))

/-- Entry `p019-03`, agreement of the first 60 coefficients (q^0 to q^59) of the two sides,
    checked by the kernel. This is NOT a proof of the identity. -/
theorem p019_03_mod_q60 : p019_03_lhs = p019_03_rhs := by decide +kernel

/-! ## Entry p019-04 (psi_1), multiplied by q -/

/-- q times the left side of `p019-04`: q sum_{n>=0} q^(n(n+1)/2) (-q;q)_n, truncated. -/
def p019_04_lhs : List ℤ := shift 1 (sumTo (fun n => n * (n + 1) / 2) negPoch)

/-- q times the right side of `p019-04`:
    psi(q^2) + q sum_m (-1)^m q^(5m^2+2m) / ((q;q^5)_inf (q^4;q^5)_inf), truncated. -/
def p019_04_rhs : List ℤ := add (dilate2 psi) (shift 1 (divResidues 1 (theta 2)))

/-- Entry `p019-04` with both sides multiplied by q (the page has psi(q^2)/q), agreement of
    the first 60 coefficients (q^0 to q^59), checked by the kernel. This is NOT a proof of
    the identity. -/
theorem p019_04_mod_q60 : p019_04_lhs = p019_04_rhs := by decide +kernel

/-! ## Page 60, identification p060-03-id (chi_0) -/

/-- Left side of `p060-03-id` (line 3 of page 60, in the reading of the ledger):
    (q^2,q^3,q^5;q^5)_inf / ((q;q^5)_inf^2 (q^4;q^5)_inf^2)
      + sum_{n>=0} q^(2n+1)/(q^(n+1);q)_(n+1), truncated. -/
def p060_03_id_lhs : List ℤ :=
  add (divResidues 1 (divResidues 1 numer235)) (sumTo (fun n => 2 * n + 1) invRisingPoch)

/-- Right side of `p060-03-id`: 1 + 3 phi(q), that is
    1 + 3 (q/(1-q) + q^5/((1-q)(1-q^4)(1-q^6)) + ...), truncated. -/
def p060_03_id_rhs : List ℤ := add one (smul 3 phi)

/-- Identification `p060-03-id` (not written as an equation on the page), agreement of the
    first 60 coefficients (q^0 to q^59) of the two sides, checked by the kernel. This is NOT
    a proof of the identity. -/
theorem p060_03_id_mod_q60 : p060_03_id_lhs = p060_03_id_rhs := by decide +kernel

/-! ## The full identity p019-05 as a candidate over `PowerSeries ℤ` (statement only)

Infinite sums and products are written coefficient by coefficient: the coefficient of q^m
only involves the terms n <= m of a sum whose n-th term is divisible by q^n, and the
factors k <= m of a product of factors 1 - q^k. Quotients by a series with constant term 1
use `PowerSeries.invOfUnit _ 1`. To avoid dividing by an infinite product, the candidate is
stated after multiplication by (q;q^5)_inf (q^4;q^5)_inf. -/

open PowerSeries in
/-- f_0(q) = sum_{n>=0} q^(n^2)/(-q;q)_n as a power series. -/
noncomputable def f0Series : PowerSeries ℤ :=
  PowerSeries.mk fun m =>
    ∑ n ∈ Finset.range (m + 1),
      PowerSeries.coeff m
        (X ^ (n ^ 2) * invOfUnit (∏ k ∈ Finset.range n, (1 + X ^ (k + 1))) 1)

open PowerSeries in
/-- phi(q^2), phi as on page 20:
    -1 + sum_{n>=0} q^(10n^2)/((q^2;q^10)_(n+1) (q^8;q^10)_n) as a power series. -/
noncomputable def phiSqSeries : PowerSeries ℤ :=
  -1 + PowerSeries.mk fun m =>
    ∑ n ∈ Finset.range (m + 1),
      PowerSeries.coeff m
        (X ^ (10 * n ^ 2) *
          invOfUnit ((∏ k ∈ Finset.range (n + 1), (1 - X ^ (10 * k + 2))) *
            ∏ k ∈ Finset.range n, (1 - X ^ (10 * k + 8))) 1)

/-- sum_{m in Z} (-1)^m q^(5m^2) as a power series: the coefficient of q^j is the sum of
    (-1)^m over the m = i - j, 0 <= i <= 2j (that is |m| <= j), with 5m^2 = j. -/
noncomputable def theta5Series : PowerSeries ℤ :=
  PowerSeries.mk fun j =>
    ∑ i ∈ Finset.range (2 * j + 1),
      if 5 * ((i : ℤ) - j) ^ 2 = (j : ℤ) then (-1) ^ ((i : ℤ) - j).natAbs else 0

open PowerSeries in
/-- (q;q^5)_inf (q^4;q^5)_inf as a power series. -/
noncomputable def prod14Series : PowerSeries ℤ :=
  PowerSeries.mk fun m =>
    PowerSeries.coeff m
      (∏ k ∈ Finset.range (m + 1), if k % 5 = 1 ∨ k % 5 = 4 then (1 - X ^ k) else 1)

/-- CANDIDATE (not proved here): entry `p019-05` as an identity of power series,
    multiplied through by (q;q^5)_inf (q^4;q^5)_inf:
    f_0(q) (q;q^5)_inf (q^4;q^5)_inf
      = sum_m (-1)^m q^(5m^2) - 2 phi(q^2) (q;q^5)_inf (q^4;q^5)_inf.
    This is the first mock theta conjecture (proved by Hickerson, 1988; see
    IDENTIFICATIONS.md section 4). `p019_05_mod_q60` checks 60 coefficients of the
    list version and is not linked to this statement by a lemma. -/
def p019_05_candidate : Prop :=
  f0Series * prod14Series = theta5Series - 2 * phiSqSeries * prod14Series

end DualScale.Elenchus.LostNotebook.MockThetaOrder5
