import Mathlib.Algebra.Polynomial.Laurent
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

/-!
# Lost notebook, manuscript page 58: the crank coefficients up to q^21

Source: Ramanujan's lost notebook, manuscript page 58 (transcription
docs/elenchus/lost_notebook/pages/p058.md, ledger/p058.json, exact Python check
checks/p058.py), entries p058-01 to p058-18 and p058-18-corr. Page 59 continues the list.

The page is one long expansion `1 + q(a_1 - 1) + q^2 a_2 + ... + q^21 (...)`. With
`a_k = x^k + x^(-k)` (the page never defines a_k; this meaning is inferred) the coefficient
of q^n is the coefficient lambda_n of

    prod_{k >= 1} (1 - q^k) / ((1 - x q^k)(1 - q^k / x))        (crank generating function),

a Laurent polynomial in x that is symmetric under x -> 1/x, and the page writes each
lambda_n, n <= 21, as a product of polynomials in the a_k.

## Representation (read this before the statements)

* A symmetric Laurent polynomial is represented by a list of integers `[c_0, c_1, c_2, ...]`
  meaning `c_0 + c_1 a_1 + c_2 a_2 + ...`. The basis element of index 0 is the constant 1
  (NOT a_0 = 2). Trailing zeros are allowed, so two lists are compared with `eqv`.
* `toL` maps such a list to the genuine Laurent polynomial in Mathlib's `ℤ[T;T⁻¹]`
  (T plays the role of x), with `a k = T^k + T^(-k)`.
* The list operations `add`, `mul` are computable (the kernel evaluates them) and are PROVED
  to be the true operations: `toL_add`, `toL_mul`, `toL_mulA1`, and on the basis `toL_basisMul`
  (`a_mul_a`: a_i a_j = a_(i+j) + a_(j-i) for i <= j, with a_0 = 2). `toL_coeff` shows that
  the list entry of index k is the coefficient of x^k, so the representation is faithful
  (different lists up to trailing zeros give different Laurent polynomials).

## What is proved (no axiom beyond propext, Classical.choice, Quot.sound; no sorry)

* `crank_1` ... `crank_21`: for each n = 1..21, `toL (crankCoeff n)` equals the product written
  on the page, stated in `ℤ[T;T⁻¹]` with the page's own notation. For n = 21 this is the
  CORRECTED line (a_3 restored in the fifth factor, entry p058-18-corr).
* `crank_21_inked_false`: the n = 21 line as inked (fifth factor a_5 + a_4 + a_2 + a_1 + 1,
  entry p058-18) is NOT equal to lambda_21 (the constant terms are 44 and 48).
* `crank_eqv_page`, `crank_21_inked_not_eqv`: the same facts on coefficient lists.
* Cross-checks of the definition of `crankCoeff` for n <= 21 (kernel computations):
  `crank_at_one` (at x = 1 the coefficient is the number of partitions of n) and
  `crank_logDeriv` (the logarithmic-derivative recurrence of the infinite product).

## What is NOT proved

* `crankCoeff n` is DEFINED by a computable recurrence (`crankProd`): the truncation modulo
  q^(n+1) of prod_{k=1}^{n} (1 - q^k)/(1 - a_1 q^k + q^(2k)), built factor by factor. That
  this list equals the coefficient of q^n of the infinite product, as an element of
  `PowerSeries ℤ[T;T⁻¹]`, is not formalised here: the definition is taken as the meaning of
  lambda_n (factors with k > n do not change the coefficient of q^n; this remark is not a
  Lean theorem). The two cross-checks above are evidence for the definition, for n <= 21 only.
* Nothing is proved for n > 21, and no general statement about the factorisation pattern.
* The name "crank" and the link with the partition crank (Andrews-Garvan) are not used.
-/

open LaurentPolynomial

namespace DualScale.Elenchus.LostNotebook.Crank

/-! ## Computable symmetric Laurent polynomials (coefficient lists in the basis 1, a_1, a_2, ...) -/

/-- Sum of two coefficient lists (the shorter one is padded with zeros). -/
def add : List ℤ → List ℤ → List ℤ
  | [], m => m
  | l, [] => l
  | c :: l, d :: m => (c + d) :: add l m

/-- Multiplication of a coefficient list by the integer `c`. -/
def smul (c : ℤ) (l : List ℤ) : List ℤ := l.map (c * ·)

/-- `l - m` on coefficient lists. -/
def sub (l m : List ℤ) : List ℤ := add l (smul (-1) m)

/-- The list of `c` times the basis element of index `k` (`c` for k = 0, `c a_k` for k >= 1). -/
def single (k : ℕ) (c : ℤ) : List ℤ := List.replicate k 0 ++ [c]

/-- Product of the basis elements of indices i and j, as a coefficient list:
    1 * e_j = e_j, and for i, j >= 1: a_i a_j = a_(i+j) + a_|i-j| if i ≠ j, a_i a_i = a_(2i) + 2.
    Proved correct in `toL_basisMul`. -/
def basisMul (i j : ℕ) : List ℤ :=
  if i = 0 then single j 1
  else if j = 0 then single i 1
  else add (single (i + j) 1) (if i = j then [2] else single (max i j - min i j) 1)

/-- `(c e_i) * (d_j e_j + d_(j+1) e_(j+1) + ...)` where `[d_j, d_(j+1), ...]` is the list. -/
def mulTerm (i : ℕ) (c : ℤ) : ℕ → List ℤ → List ℤ
  | _, [] => []
  | j, d :: m => add (smul (c * d) (basisMul i j)) (mulTerm i c (j + 1) m)

/-- `(c_i e_i + c_(i+1) e_(i+1) + ...) * m` where `[c_i, c_(i+1), ...]` is the first list. -/
def mulAux : ℕ → List ℤ → List ℤ → List ℤ
  | _, [], _ => []
  | i, c :: l, m => add (mulTerm i c 0 m) (mulAux (i + 1) l m)

/-- Product of two coefficient lists (bilinear extension of `basisMul`).
    Proved correct in `toL_mul`. -/
def mul (l m : List ℤ) : List ℤ := mulAux 0 l m

/-- Product by `a_1`, in linear time: `a_1 (c_0 + c_1 a_1 + c_2 a_2 + ...)` has coefficients
    `2 c_1, c_0 + c_2, c_1 + c_3, ...` (from a_1 a_k = a_(k+1) + a_(k-1), a_0 = 2).
    Proved correct in `toL_mulA1`. -/
def mulA1 : List ℤ → List ℤ
  | [] => []
  | [c] => [0, c]
  | c₀ :: c₁ :: l => add (0 :: c₀ :: c₁ :: l) ((2 * c₁) :: l)

/-- Equality of coefficient lists up to trailing zeros (decidable, kernel-evaluable). -/
def eqv : List ℤ → List ℤ → Bool
  | [], m => m.all (· == 0)
  | l, [] => l.all (· == 0)
  | c :: l, d :: m => c == d && eqv l m

/-- Product of a list of coefficient lists (empty product = 1). -/
def prodL : List (List ℤ) → List ℤ
  | [] => [1]
  | f :: fs => mul f (prodL fs)

/-! ## Meaning of the lists: genuine Laurent polynomials -/

/-- Ramanujan's `a_k = x^k + x^(-k)` in `ℤ[T;T⁻¹]` (T stands for x). Note `a 0 = 2`. -/
noncomputable def a (k : ℕ) : ℤ[T;T⁻¹] := T (k : ℤ) + T (-(k : ℤ))

/-- The basis used by the lists: 1 for k = 0, `a k` for k >= 1. -/
noncomputable def basis (k : ℕ) : ℤ[T;T⁻¹] := if k = 0 then 1 else a k

/-- `toLAux k [c_k, c_(k+1), ...] = c_k basis k + c_(k+1) basis (k+1) + ...`. -/
noncomputable def toLAux : ℕ → List ℤ → ℤ[T;T⁻¹]
  | _, [] => 0
  | k, c :: l => C c * basis k + toLAux (k + 1) l

/-- The Laurent polynomial `c_0 + c_1 a_1 + c_2 a_2 + ...` of the list `[c_0, c_1, c_2, ...]`. -/
noncomputable def toL (l : List ℤ) : ℤ[T;T⁻¹] := toLAux 0 l

lemma toLAux_add (k : ℕ) (l m : List ℤ) :
    toLAux k (add l m) = toLAux k l + toLAux k m := by
  induction l generalizing k m with
  | nil => simp [add, toLAux]
  | cons c l ih =>
    cases m with
    | nil => simp [add, toLAux]
    | cons d m =>
      simp only [add, toLAux, ih, map_add]
      ring

lemma toLAux_smul (k : ℕ) (c : ℤ) (l : List ℤ) :
    toLAux k (smul c l) = C c * toLAux k l := by
  induction l generalizing k with
  | nil => simp [smul, toLAux]
  | cons d l ih =>
    have h : smul c (d :: l) = (c * d) :: smul c l := rfl
    rw [h, toLAux, toLAux, ih, map_mul]
    ring

lemma toLAux_replicate (k n : ℕ) (l : List ℤ) :
    toLAux k (List.replicate n 0 ++ l) = toLAux (k + n) l := by
  induction n generalizing k with
  | zero => simp
  | succ n ih =>
    rw [List.replicate_succ, List.cons_append, toLAux, ih]
    simp [Nat.add_assoc, Nat.add_comm 1 n]

lemma toLAux_single (j k : ℕ) (c : ℤ) : toLAux j (single k c) = C c * basis (j + k) := by
  simp [single, toLAux_replicate, toLAux]

/-- The rule used on the page: a_i a_j = a_(i+j) + a_(j-i) for i <= j (with a_0 = 2). -/
lemma a_mul_a (i j : ℕ) (h : i ≤ j) : a i * a j = a (i + j) + a (j - i) := by
  simp only [a, Nat.cast_add, Nat.cast_sub h, mul_add, add_mul, ← T_add]
  have e1 : (i : ℤ) + -(j : ℤ) = -((j : ℤ) - i) := by ring
  have e2 : -(i : ℤ) + (j : ℤ) = (j : ℤ) - i := by ring
  have e3 : -(i : ℤ) + -(j : ℤ) = -((i : ℤ) + j) := by ring
  rw [e1, e2, e3]
  ring

lemma a_zero : a 0 = 2 := by
  simp [a]; norm_num

lemma basis_zero : basis 0 = 1 := by simp [basis]

lemma basis_of_ne {k : ℕ} (h : k ≠ 0) : basis k = a k := by simp [basis, h]

lemma basis_succ (k : ℕ) : basis (k + 1) = a (k + 1) := basis_of_ne (Nat.succ_ne_zero k)

/-- The multiplication table `basisMul` of the list representation is the true product of
    basis elements in `ℤ[T;T⁻¹]`. -/
lemma toL_basisMul (i j : ℕ) : toL (basisMul i j) = basis i * basis j := by
  unfold basisMul toL
  by_cases hi : i = 0
  · simp [hi, toLAux_single, basis_zero]
  by_cases hj : j = 0
  · simp [hi, hj, toLAux_single, basis_zero]
  have hij : i + j ≠ 0 := by omega
  simp only [hi, hj, ite_false]
  rw [toLAux_add, toLAux_single, zero_add, basis_of_ne hij, basis_of_ne hi, basis_of_ne hj]
  by_cases e : i = j
  · subst e
    simp only [ite_true, toLAux, basis_zero]
    rw [a_mul_a i i le_rfl, Nat.sub_self, a_zero]
    simp
  · simp only [e, ite_false]
    have hd : max i j - min i j ≠ 0 := by omega
    rw [toLAux_single, zero_add, basis_of_ne hd, map_one, one_mul, one_mul]
    rcases Nat.lt_or_gt_of_ne e with h | h
    · rw [max_eq_right h.le, min_eq_left h.le, a_mul_a i j h.le]
    · rw [max_eq_left h.le, min_eq_right h.le, mul_comm (a i), a_mul_a j i h.le, add_comm j i]

lemma toL_mulTerm (i : ℕ) (c : ℤ) (j : ℕ) (m : List ℤ) :
    toL (mulTerm i c j m) = C c * basis i * toLAux j m := by
  induction m generalizing j with
  | nil => simp [mulTerm, toL, toLAux]
  | cons d m ih =>
    have := ih (j + 1)
    unfold toL at this ⊢
    rw [mulTerm, toLAux_add, toLAux_smul, this, toLAux, map_mul]
    have := toL_basisMul i j
    unfold toL at this
    rw [this]
    ring

lemma toL_mulAux (i : ℕ) (l m : List ℤ) :
    toL (mulAux i l m) = toLAux i l * toL m := by
  induction l generalizing i with
  | nil => simp [mulAux, toL, toLAux]
  | cons c l ih =>
    have h1 := ih (i + 1)
    have h2 := toL_mulTerm i c 0 m
    unfold toL at h1 h2 ⊢
    rw [mulAux, toLAux_add, h1, h2, toLAux]
    ring

/-- The list product is the product of Laurent polynomials. -/
theorem toL_mul (l m : List ℤ) : toL (mul l m) = toL l * toL m := toL_mulAux 0 l m

/-- The list sum is the sum of Laurent polynomials. -/
theorem toL_add (l m : List ℤ) : toL (add l m) = toL l + toL m := toLAux_add 0 l m

lemma a_one_mul_toLAux (k : ℕ) (l : List ℤ) :
    a 1 * toLAux (k + 2) l = toLAux (k + 3) l + toLAux (k + 1) l := by
  induction l generalizing k with
  | nil => simp [toLAux]
  | cons c l ih =>
    have h := a_mul_a 1 (k + 2) (by omega)
    have e1 : 1 + (k + 2) = k + 3 := by omega
    have e2 : k + 2 - 1 = k + 1 := by omega
    rw [e1, e2] at h
    rw [toLAux, toLAux, toLAux, mul_add, ih (k + 1), basis_succ (k + 1), basis_succ (k + 2),
      basis_succ k, mul_left_comm, h]
    ring

/-- `mulA1` is the product by a_1. -/
theorem toL_mulA1 (l : List ℤ) : toL (mulA1 l) = a 1 * toL l := by
  match l with
  | [] => simp [mulA1, toL, toLAux]
  | [c] => simp [mulA1, toL, toLAux, basis_zero, basis_succ, mul_comm]
  | c₀ :: c₁ :: l =>
    have h := a_one_mul_toLAux 0 l
    have h11 : a 1 * a 1 = a 2 + 2 := by
      have := a_mul_a 1 1 le_rfl
      rwa [Nat.sub_self, a_zero] at this
    simp only [zero_add] at h
    unfold toL
    rw [mulA1, toLAux_add]
    simp only [toLAux, zero_add, Nat.reduceAdd, basis_zero, basis_succ, map_zero, zero_mul,
      mul_one, map_mul, map_ofNat]
    have e : a 1 * (C c₀ + (C c₁ * a 1 + toLAux 2 l))
        = C c₀ * a 1 + C c₁ * (a 1 * a 1) + a 1 * toLAux 2 l := by ring
    rw [e, h, h11]
    ring

lemma toLAux_all_zero (k : ℕ) (l : List ℤ) (h : l.all (· == 0) = true) : toLAux k l = 0 := by
  induction l generalizing k with
  | nil => rfl
  | cons c l ih =>
    simp only [List.all_cons, Bool.and_eq_true, beq_iff_eq] at h
    rw [toLAux, h.1, ih _ h.2]; simp

lemma toLAux_eq_of_eqv (k : ℕ) (l m : List ℤ) (h : eqv l m = true) : toLAux k l = toLAux k m := by
  induction l generalizing k m with
  | nil =>
    rw [eqv] at h
    rw [toLAux_all_zero k m h]; rfl
  | cons c l ih =>
    cases m with
    | nil =>
      rw [eqv] at h
      rw [toLAux_all_zero k _ h]; rfl
      · simp
    | cons d m =>
      simp only [eqv, Bool.and_eq_true, beq_iff_eq] at h
      rw [toLAux, toLAux, h.1, ih _ _ h.2]

lemma coeff_C_mul_basis (c : ℤ) (j k : ℕ) :
    (C c * basis j).coeff (k : ℤ) = if j = k then c else 0 := by
  by_cases hj : j = 0
  · subst hj
    rw [basis_zero, mul_one, C_apply]
    simp [eq_comm]
  · rw [basis_of_ne hj, a, mul_add, ← single_eq_C_mul_T, ← single_eq_C_mul_T,
      AddMonoidAlgebra.coeff_add, Finsupp.add_apply, AddMonoidAlgebra.coeff_single,
      AddMonoidAlgebra.coeff_single, Finsupp.single_apply, Finsupp.single_apply]
    have h2 : ¬ (-(j : ℤ) = (k : ℤ)) := by omega
    simp [h2]

lemma toLAux_coeff (j : ℕ) (l : List ℤ) (k : ℕ) :
    (toLAux j l).coeff (k : ℤ) = if j ≤ k then l.getD (k - j) 0 else 0 := by
  induction l generalizing j with
  | nil => simp [toLAux]
  | cons c l ih =>
    rw [toLAux, AddMonoidAlgebra.coeff_add, Finsupp.add_apply, coeff_C_mul_basis, ih]
    rcases Nat.lt_trichotomy j k with h | h | h
    · have e : k - j = (k - (j + 1)) + 1 := by omega
      have h1 : j ≠ k := by omega
      have h2 : j + 1 ≤ k := h
      have h3 : j ≤ k := h.le
      simp only [h1, h2, h3, ite_true, ite_false, zero_add]
      rw [e, List.getD_cons_succ]
    · subst h
      simp
    · have h1 : j ≠ k := by omega
      have h2 : ¬ j + 1 ≤ k := by omega
      have h3 : ¬ j ≤ k := by omega
      simp [h1, h2, h3]

/-- The entry of index k of the list is the coefficient of T^k of its Laurent polynomial
    (so `toL` loses nothing but trailing zeros). -/
theorem toL_coeff (l : List ℤ) (k : ℕ) : (toL l).coeff (k : ℤ) = l.getD k 0 := by
  simp [toL, toLAux_coeff]

/-- Lists equal up to trailing zeros give the same Laurent polynomial. -/
theorem toL_eq_of_eqv {l m : List ℤ} (h : eqv l m = true) : toL l = toL m :=
  toLAux_eq_of_eqv 0 l m h

theorem toL_prodL (fs : List (List ℤ)) : toL (prodL fs) = (fs.map toL).prod := by
  induction fs with
  | nil => simp [prodL, toL, toLAux, basis_zero]
  | cons f fs ih => rw [prodL, toL_mul, ih, List.map_cons, List.prod_cons]

/-! ## The crank coefficients, by a computable recurrence

A truncated power series in q with symmetric Laurent coefficients is a list
`[s_0, s_1, ..., s_N]` of coefficient lists (`s_n` = coefficient of q^n). Since
`(1 - x q^k)(1 - q^k / x) = 1 - a_1 q^k + q^(2k)`, the k-th factor of the crank product is
`(1 - q^k) / (1 - a_1 q^k + q^(2k))`, which stays inside symmetric Laurent polynomials. -/

/-- Multiplication of a truncated series by `1 - q^k`: `s'_n = s_n - s_(n-k)`
    (with `s_m = 0` for m < 0); the length, hence the truncation order, is unchanged. -/
def mulOneSub (k : ℕ) (s : List (List ℤ)) : List (List ℤ) :=
  List.zipWith sub s (List.replicate k [] ++ s)

/-- Division by `1 - a_1 q^k + q^(2k)`, k >= 1: the quotient d satisfies
    `d_n = s_n + a_1 d_(n-k) - d_(n-2k)` (product by a_1: `mulA1`). `acc` holds the coefficients already computed, in
    reverse order (`acc = [d_(n-1), ..., d_0]`), and the result is the reversed quotient. -/
def divRev (k : ℕ) : List (List ℤ) → List (List ℤ) → List (List ℤ)
  | [], acc => acc
  | c :: s, acc =>
    divRev k s (add c (sub (mulA1 (acc.getD (k - 1) [])) (acc.getD (2 * k - 1) [])) :: acc)

/-- Division of a truncated series by `1 - a_1 q^k + q^(2k)` (k >= 1), same truncation order. -/
def divQuad (k : ℕ) (s : List (List ℤ)) : List (List ℤ) := (divRev k s []).reverse

/-- `crankProd N K`: the series prod_{k=1}^{K} (1 - q^k)/(1 - a_1 q^k + q^(2k)) truncated
    modulo q^(N+1), as the list of its coefficients of q^0, ..., q^N. -/
def crankProd (N : ℕ) : ℕ → List (List ℤ)
  | 0 => [1] :: List.replicate N []
  | K + 1 => divQuad (K + 1) (mulOneSub (K + 1) (crankProd N K))

/-- The crank coefficient lambda_n as a coefficient list: the coefficient of q^n of
    prod_{k=1}^{n} (1 - q^k)/((1 - x q^k)(1 - q^k/x)). It is meant to be the coefficient of
    q^n of the infinite product (the factors k > n are 1 + O(q^(n+1))); that link is not
    formalised, see the module docstring and the cross-checks `crank_at_one`,
    `crank_logDeriv`. -/
def crankCoeff (n : ℕ) : List ℤ := (crankProd n n).getD n []

/-! ## The page -/

/-- The factors written on page 58 for the coefficient of q^n, n = 1..21, each factor as a
    coefficient list (`[1, 0, 0, 1]` is `a_3 + 1`, `[0, 0, 1]` is `a_2`, `[-1, 1]` is
    `a_1 - 1`). For n = 21 the fifth factor is the corrected one, with a_3 (p058-18-corr).
    The theorems `crank_1` ... `crank_21` restate every line with the page's notation, so a
    slip in this table would make them fail. Outside 1..21 the value is the empty product. -/
def pageFactors : ℕ → List (List ℤ)
  | 1 => [[-1, 1]]
  | 2 => [[0, 0, 1]]
  | 3 => [[1, 0, 0, 1]]
  | 4 => [[1, 0, 1, 0, 1]]
  | 5 => [[1, 1, 0, 1, 0, 1]]
  | 6 => [[1, 1, 1, 1, 1, 0, 1]]
  | 7 => [[1, 0, 0, 1], [1, 0, 1, 0, 1]]
  | 8 => [[0, 0, 1], [1, 1, 1, 1, 1, 0, 1]]
  | 9 => [[0, 0, 1], [1, 0, 0, 1], [1, 0, 1, 0, 1]]
  | 10 => [[0, 0, 1], [1, 0, 0, 1], [1, 1, 0, 1, 0, 1]]
  | 11 => [[0, 1], [0, 0, 1], [2, 1, 1, 1, 1, 1, 0, 0, 1]]
  | 12 => [[1, 1, 1, 1], [1, 1, 1, 1, 1, 1], [1, -1, 2, -2, 1]]
  | 13 => [[-1, 1], [1, -1, 1], [9, 9, 9, 8, 6, 4, 3, 2, 2, 2, 1]]
  | 14 => [[1, 0, 1], [1, 0, 0, 1], [1, 0, 1, 0, 1], [1, 1, 0, -1, 0, 1]]
  | 15 => [[0, 1], [0, 0, 1], [1, 1, 1, 1, 1, 1], [0, 1, 0, 0, 1, 0, -1, 1]]
  | 16 => [[1, 0, 0, 1], [1, 1, 1, 1], [1, 1, 1, 1, 1, 1], [-3, 3, -2, 2, -2, 1]]
  | 17 => [[1, 0, 1], [1, 0, 0, 1], [1, 1, 1, 1, 1, 1], [-1, 1, 0, 1, 0, 0, -1, 1]]
  | 18 => [[1, 0, 1, 0, 1], [1, 1, 1, 1], [1, 1, 1, 1, 1, 1], [1, 0, -1, 1, 1, -2, 1]]
  | 19 => [[0, 0, 1], [-1, 1], [1, 0, 1, 0, 1], [1, 1, 1, 1], [-1, 0, 1, 2, 1, 0, 0, -1, 0, 1]]
  | 20 => [[1, -1, 1], [1, 0, 0, 1], [1, 1, 1, 1, 1, 1], [3, 2, 2, 1, 1, 0, 1, 0, 0, 0, 1]]
  | 21 => [[0, 1], [0, 0, 1], [1, 0, 0, 1], [1, -1, 1], [1, 1, 1, 1, 1, 1],
      [2, 1, 0, 0, 1, 0, -1, 0, 1]]
  | _ => []

/-- The q^21 line as inked (entry p058-18): the fifth factor is `a_5 + a_4 + a_2 + a_1 + 1`,
    without a_3. -/
def inkedFactors21 : List (List ℤ) :=
  [[0, 1], [0, 0, 1], [1, 0, 0, 1], [1, -1, 1], [1, 1, 1, 0, 1, 1], [2, 1, 0, 0, 1, 0, -1, 0, 1]]

/-- For every n <= 21 the crank coefficient and the product of the page's factors are the
    same coefficient list up to trailing zeros (kernel computation; n = 0 is `1 = 1`,
    n = 21 uses the corrected fifth factor). -/
theorem crank_eqv_page :
    ∀ n : ℕ, n ≤ 21 → eqv (crankCoeff n) (prodL (pageFactors n)) = true := by
  decide +kernel

/-- The q^21 line as inked is not the crank coefficient, on coefficient lists. -/
theorem crank_21_inked_not_eqv : eqv (crankCoeff 21) (prodL inkedFactors21) = false := by
  decide +kernel

/-- For n <= 21, lambda_n is the product of the page's factors, in `ℤ[T;T⁻¹]`. -/
theorem crank_eq_page (n : ℕ) (hn : n ≤ 21) :
    toL (crankCoeff n) = ((pageFactors n).map toL).prod := by
  rw [toL_eq_of_eqv (crank_eqv_page n hn), toL_prodL]

/-- Unfolds a product of explicit coefficient lists into the `a k` notation. -/
local macro "unfold_page" : tactic =>
  `(tactic| simp only [pageFactors, inkedFactors21, List.map_cons, List.map_nil, List.prod_cons,
      List.prod_nil, toL, toLAux, basis_zero, basis_succ, map_zero, map_one, map_neg,
      map_ofNat, zero_mul, one_mul, mul_one, zero_add, add_zero, Nat.reduceAdd])

/-- Proves `toL (crankCoeff n) = (the page's product, written with a k)` for a literal n. -/
local macro "crank_explicit" : tactic =>
  `(tactic| (rw [crank_eq_page _ (by norm_num)]; unfold_page; try ring))

/-! ### The 21 lines of the page, in the page's notation (`a k = x^k + x^(-k)`) -/

/-- Page 58, coefficient of q^1 (entry p058-01). -/
theorem crank_1 :
    toL (crankCoeff 1) =
      a 1 - 1 := by
  crank_explicit

/-- Page 58, coefficient of q^2 (entry p058-01). -/
theorem crank_2 :
    toL (crankCoeff 2) =
      a 2 := by
  crank_explicit

/-- Page 58, coefficient of q^3 (entry p058-01). -/
theorem crank_3 :
    toL (crankCoeff 3) =
      a 3 + 1 := by
  crank_explicit

/-- Page 58, coefficient of q^4 (entry p058-01). -/
theorem crank_4 :
    toL (crankCoeff 4) =
      a 4 + a 2 + 1 := by
  crank_explicit

/-- Page 58, coefficient of q^5 (entry p058-02). -/
theorem crank_5 :
    toL (crankCoeff 5) =
      a 5 + a 3 + a 1 + 1 := by
  crank_explicit

/-- Page 58, coefficient of q^6 (entry p058-03). -/
theorem crank_6 :
    toL (crankCoeff 6) =
      a 6 + a 4 + a 3 + a 2 + a 1 + 1 := by
  crank_explicit

/-- Page 58, coefficient of q^7 (entry p058-04). -/
theorem crank_7 :
    toL (crankCoeff 7) =
      (a 3 + 1) * (a 4 + a 2 + 1) := by
  crank_explicit

/-- Page 58, coefficient of q^8 (entry p058-05). -/
theorem crank_8 :
    toL (crankCoeff 8) =
      a 2 * (a 6 + a 4 + a 3 + a 2 + a 1 + 1) := by
  crank_explicit

/-- Page 58, coefficient of q^9 (entry p058-06). -/
theorem crank_9 :
    toL (crankCoeff 9) =
      a 2 * (a 3 + 1) * (a 4 + a 2 + 1) := by
  crank_explicit

/-- Page 58, coefficient of q^10 (entry p058-07). -/
theorem crank_10 :
    toL (crankCoeff 10) =
      a 2 * (a 3 + 1) * (a 5 + a 3 + a 1 + 1) := by
  crank_explicit

/-- Page 58, coefficient of q^11 (entry p058-08). -/
theorem crank_11 :
    toL (crankCoeff 11) =
      a 1 * a 2 * (a 8 + a 5 + a 4 + a 3 + a 2 + a 1 + 2) := by
  crank_explicit

/-- Page 58, coefficient of q^12 (entry p058-09). -/
theorem crank_12 :
    toL (crankCoeff 12) =
      (a 3 + a 2 + a 1 + 1) * (a 5 + a 4 + a 3 + a 2 + a 1 + 1) *
        (a 4 - 2 * a 3 + 2 * a 2 - a 1 + 1) := by
  crank_explicit

/-- Page 58, coefficient of q^13 (entry p058-10). -/
theorem crank_13 :
    toL (crankCoeff 13) =
      (a 1 - 1) * (a 2 - a 1 + 1) *
        (a 10 + 2 * a 9 + 2 * a 8 + 2 * a 7 + 3 * a 6 + 4 * a 5 + 6 * a 4 + 8 * a 3 + 9 * a 2 + 9 * a 1 + 9) := by
  crank_explicit

/-- Page 58, coefficient of q^14 (entry p058-11). -/
theorem crank_14 :
    toL (crankCoeff 14) =
      (a 2 + 1) * (a 3 + 1) * (a 4 + a 2 + 1) * (a 5 - a 3 + a 1 + 1) := by
  crank_explicit

/-- Page 58, coefficient of q^15 (entry p058-12). -/
theorem crank_15 :
    toL (crankCoeff 15) =
      a 1 * a 2 * (a 5 + a 4 + a 3 + a 2 + a 1 + 1) * (a 7 - a 6 + a 4 + a 1) := by
  crank_explicit

/-- Page 58, coefficient of q^16 (entry p058-13). -/
theorem crank_16 :
    toL (crankCoeff 16) =
      (a 3 + 1) * (a 3 + a 2 + a 1 + 1) * (a 5 + a 4 + a 3 + a 2 + a 1 + 1) *
        (a 5 - 2 * a 4 + 2 * a 3 - 2 * a 2 + 3 * a 1 - 3) := by
  crank_explicit

/-- Page 58, coefficient of q^17 (entry p058-14). -/
theorem crank_17 :
    toL (crankCoeff 17) =
      (a 2 + 1) * (a 3 + 1) * (a 5 + a 4 + a 3 + a 2 + a 1 + 1) * (a 7 - a 6 + a 3 + a 1 - 1) := by
  crank_explicit

/-- Page 58, coefficient of q^18 (entry p058-15). -/
theorem crank_18 :
    toL (crankCoeff 18) =
      (a 4 + a 2 + 1) * (a 3 + a 2 + a 1 + 1) * (a 5 + a 4 + a 3 + a 2 + a 1 + 1) *
        (a 6 - 2 * a 5 + a 4 + a 3 - a 2 + 1) := by
  crank_explicit

/-- Page 58, coefficient of q^19 (entry p058-16). -/
theorem crank_19 :
    toL (crankCoeff 19) =
      a 2 * (a 1 - 1) * (a 4 + a 2 + 1) * (a 3 + a 2 + a 1 + 1) *
        (a 9 - a 7 + a 4 + 2 * a 3 + a 2 - 1) := by
  crank_explicit

/-- Page 58, coefficient of q^20 (entry p058-17). -/
theorem crank_20 :
    toL (crankCoeff 20) =
      (a 2 - a 1 + 1) * (a 3 + 1) * (a 5 + a 4 + a 3 + a 2 + a 1 + 1) *
        (a 10 + a 6 + a 4 + a 3 + 2 * a 2 + 2 * a 1 + 3) := by
  crank_explicit

/-- Page 58, coefficient of q^21 (entry p058-18-corr) (a_3 restored in the fifth factor; see `crank_21_inked_false`). -/
theorem crank_21 :
    toL (crankCoeff 21) =
      a 1 * a 2 * (a 3 + 1) * (a 2 - a 1 + 1) * (a 5 + a 4 + a 3 + a 2 + a 1 + 1) *
        (a 8 - a 6 + a 4 + a 1 + 2) := by
  crank_explicit

/-! ### The q^21 line as inked is false -/

/-- Page 58, coefficient of q^21 AS       a 1 * a 2 * (a 3 + 1) * (a 2 - a 1 + 1) * (a 5 + a 4 + a 2 + a 1 + 1) *
        (a 8 - a 6 + a 4 + a 1 + 2)ED (entry p058-18, fifth factor without a_3): the
    written product is not lambda_21. The constant terms (coefficients of x^0) are 44 for the
    inked product and 48 for lambda_21. -/
theorem crank_21_inked_false :
    toL (crankCoeff 21) ≠
      a 1 * a 2 * (a 3 + 1) * (a 2 - a 1 + 1) * (a 5 + a 4 + a 2 + a 1 + 1) *
        (a 8 - a 6 + a 4 + a 1 + 2) := by
  have hR : toL (prodL inkedFactors21) =
      a 1 * a 2 * (a 3 + 1) * (a 2 - a 1 + 1) * (a 5 + a 4 + a 2 + a 1 + 1) *
        (a 8 - a 6 + a 4 + a 1 + 2) := by
    rw [toL_prodL]; unfold_page; ring
  rw [← hR]
  intro h
  have h0 := toL_coeff (crankCoeff 21) 0
  rw [h, toL_coeff] at h0
  exact absurd h0 (by decide +kernel)

/-! ## Cross-checks of the definition of `crankCoeff` (n <= 21, kernel computations) -/

/-- Value at x = 1 of a coefficient list: every a_k becomes 2. -/
def evalOne : List ℤ → ℤ
  | [] => 0
  | c :: l => c + 2 * l.sum

/-- `partsLe k n`: the number of partitions of n into parts of size at most k
    (recursion on k: choose the number j of parts equal to k + 1). -/
def partsLe : ℕ → ℕ → ℕ
  | 0, n => if n = 0 then 1 else 0
  | k + 1, n => ((List.range (n / (k + 1) + 1)).map fun j => partsLe k (n - j * (k + 1))).sum

/-- Cross-check 1. At x = 1 the crank product is prod 1/(1 - q^k), so lambda_n(1) must be the
    number p(n) of partitions of n (here `partsLe n n`). Checked for n <= 21. -/
theorem crank_at_one : ∀ n : ℕ, n ≤ 21 → evalOne (crankCoeff n) = (partsLe n n : ℤ) := by
  decide +kernel

/-- `s_j = sum_{m | j} (j / m) (a_m - 1)`, the coefficient of q^j of `q F'(q) / F(q)` for the
    infinite crank product F (logarithmic derivative, term by term; this derivation is a
    remark, not a Lean theorem). -/
def logDerivCoeff (j : ℕ) : List ℤ :=
  (List.range j).foldr
    (fun i acc => if j % (i + 1) = 0 then
        add (smul ((j / (i + 1) : ℕ) : ℤ) (sub (single (i + 1) 1) [1])) acc else acc) []

/-- `sum_{j=1}^{n} s_j lambda_(n-j)`. -/
def logDerivSum (n : ℕ) : List ℤ :=
  (List.range n).foldr
    (fun i acc => add (mul (logDerivCoeff (i + 1)) (crankCoeff (n - (i + 1)))) acc) []

/-- Cross-check 2. The recurrence `n lambda_n = sum_{j=1}^{n} s_j lambda_(n-j)` which, with
    lambda_0 = 1, characterises the coefficients of the infinite crank product, holds for
    `crankCoeff` for all n <= 21 (on coefficient lists, up to trailing zeros). -/
theorem crank_logDeriv :
    ∀ n : ℕ, n ≤ 21 → eqv (smul (n : ℤ) (crankCoeff n)) (logDerivSum n) = true := by
  decide +kernel

end DualScale.Elenchus.LostNotebook.Crank
