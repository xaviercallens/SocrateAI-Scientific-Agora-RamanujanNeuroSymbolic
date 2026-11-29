-- DualScale/QSeries/MockTheta.lean — Task 1.8: Exact Mock Theta Functions
-- ============================================================================
-- Exact truncated integer q-series generators for Ramanujan's Mock Theta
-- Functions (3rd, 5th, 6th, and 7th order) via `DualScale.QSeries` primitives.
-- Matches `src/math_engine/exact_qseries.py` with zero floating-point rounding
-- and zero stub approximations.
--
-- References:
--   Ramanujan's Last Letter to Hardy (1920)
--   Andrews & Berndt, "Ramanujan's Lost Notebook, Part I" (2005), Chapter 1
--   Watson (1936), "The Final Problem: An Account of the Mock Theta Functions"
--   Andrews & Hickerson (1991), "Ramanujan's 'lost' notebook VII: The sixth order mock theta functions"

import Mathlib.Data.Int.Basic
import DualScale.QSeries.Basic

namespace DualScale.QSeries.MockTheta

open DualScale.QSeries

/-! ## Exact q-Pochhammer & Truncation Helpers -/

/-- Exact truncated binomial factor `(1 - signA * q^p) mod q^len`, where
    `signA = 1` gives `(1 - q^p)` and `signA = -1` gives `(1 + q^p)`. -/
def qBinom (signA : ℤ) (p len : ℕ) : TruncQSeries :=
  if p == 0 then
    scale (1 - signA) (one len)
  else if p ≥ len then
    one len
  else
    add (one len) (qShift p (scale (-signA) (one 1)))

/-- Exact truncated q-Pochhammer product
    `∏_{k=0}^{nTerms-1} (1 - signA * q^{start + k * step}) mod q^len`.
    Pass `signA = 1` for `(q^start; q^step)_{nTerms}` and
    `signA = -1` for `(-q^start; q^step)_{nTerms}`. -/
def qPoch (signA : ℤ) (step start nTerms len : ℕ) : TruncQSeries :=
  (List.range nTerms).foldl (fun acc k =>
    let p := start + k * step
    if p ≥ len then acc
    else mul acc (qBinom signA p len) len) (one len)

/-- Multiply a truncated series by `q^shift` and truncate to length `len`. -/
def shiftTrunc (shift : ℕ) (f : TruncQSeries) (len : ℕ) : TruncQSeries :=
  if shift ≥ len then zero len
  else (qShift shift f).take len

/-- Add two truncated series and truncate to length `len`. -/
def addTrunc (f g : TruncQSeries) (len : ℕ) : TruncQSeries :=
  (add f g).take len

/-! ## 3rd-Order Mock Theta Functions (OEIS A000025, A053250–A053255)

Ramanujan listed four 3rd-order mock theta functions in his 1920 Last Letter:
`f(q)`, `φ(q)`, `ψ(q)`, `χ(q)`.
Watson (1936) added three more from the Lost Notebook:
`ω(q)`, `ν(q)`, `ρ(q)`.
Total = 7 third-order functions.
-/

/-- `f(q) = ∑_{n=0}^∞ q^{n^2} / (-q; q)_n^2` (OEIS A000025). -/
def f_q_gen (len : ℕ) : TruncQSeries :=
  (List.range len).foldl (fun acc n =>
    let sh := n * n
    if sh < len then
      let m := len - sh
      addTrunc acc (shiftTrunc sh (inv (pow (qPoch (-1) 1 1 n m) 2 m) m) len) len
    else acc) (zero len)

/-- `φ(q) = ∑_{n=0}^∞ q^{n^2} / (-q^2; q^2)_n` (OEIS A053250). -/
def phi_q_gen (len : ℕ) : TruncQSeries :=
  (List.range len).foldl (fun acc n =>
    let sh := n * n
    if sh < len then
      let m := len - sh
      addTrunc acc (shiftTrunc sh (inv (qPoch (-1) 2 2 n m) m) len) len
    else acc) (zero len)

/-- `ψ(q) = ∑_{n=1}^∞ q^{n^2} / (q; q^2)_n` (OEIS A053251; constant term `q^0` is `0`). -/
def psi_q_gen (len : ℕ) : TruncQSeries :=
  (List.range len).foldl (fun acc n =>
    let sh := n * n
    if n ≥ 1 && sh < len then
      let m := len - sh
      addTrunc acc (shiftTrunc sh (inv (qPoch 1 2 1 n m) m) len) len
    else acc) (zero len)

/-- `χ(q) = ∑_{n=0}^∞ q^{n^2} (-q; q)_n / (-q^3; q^3)_n` (OEIS A053252). -/
def chi_q_gen (len : ℕ) : TruncQSeries :=
  (List.range len).foldl (fun acc n =>
    let sh := n * n
    if sh < len then
      let m := len - sh
      let term := mul (qPoch (-1) 1 1 n m) (inv (qPoch (-1) 3 3 n m) m) m
      addTrunc acc (shiftTrunc sh term len) len
    else acc) (zero len)

/-- `ω(q) = ∑_{n=0}^∞ q^{2n^2 + 2n} / (q; q^2)_{n+1}^2` (OEIS A053253). -/
def omega_q_gen (len : ℕ) : TruncQSeries :=
  (List.range len).foldl (fun acc n =>
    let sh := 2 * n * n + 2 * n
    if sh < len then
      let m := len - sh
      addTrunc acc (shiftTrunc sh (inv (pow (qPoch 1 2 1 (n + 1) m) 2 m) m) len) len
    else acc) (zero len)

/-- `ν(q) = ∑_{n=0}^∞ q^{n^2 + n} / (-q; q^2)_{n+1}` (OEIS A053254). -/
def nu_q_gen (len : ℕ) : TruncQSeries :=
  (List.range len).foldl (fun acc n =>
    let sh := n * n + n
    if sh < len then
      let m := len - sh
      addTrunc acc (shiftTrunc sh (inv (qPoch (-1) 2 1 (n + 1) m) m) len) len
    else acc) (zero len)

/-- `ρ(q) = ∑_{n=0}^∞ q^{2n(n+1)} / ∏_{k=0}^n (1 + q^{2k+1} + q^{4k+2})` (OEIS A053255). -/
def rho_q_gen (len : ℕ) : TruncQSeries :=
  (List.range len).foldl (fun acc n =>
    let sh := 2 * n * (n + 1)
    if sh < len then
      let m := len - sh
      let den := (List.range (n + 1)).foldl (fun dacc k =>
        let p1 := 2 * k + 1
        let p2 := 4 * k + 2
        let f1 := if p1 < m then addTrunc (one m) (shiftTrunc p1 (one 1) m) m else one m
        let f2 := if p2 < m then addTrunc f1 (shiftTrunc p2 (one 1) m) m else f1
        mul dacc f2 m) (one m)
      addTrunc acc (shiftTrunc sh (inv den m) len) len
    else acc) (zero len)

/-! ## 5th-Order Mock Theta Functions (OEIS A053256–A053260, A053262) -/

/-- `f_0(q) = ∑_{n=0}^∞ q^{n^2} / (-q; q)_n` (OEIS A053256). -/
def f0_q_gen (len : ℕ) : TruncQSeries :=
  (List.range len).foldl (fun acc n =>
    let sh := n * n
    if sh < len then
      let m := len - sh
      addTrunc acc (shiftTrunc sh (inv (qPoch (-1) 1 1 n m) m) len) len
    else acc) (zero len)

/-- `φ_0(q) = ∑_{n=0}^∞ q^{n^2} (-q; q^2)_n` (OEIS A053257). -/
def phi0_q_gen (len : ℕ) : TruncQSeries :=
  (List.range len).foldl (fun acc n =>
    let sh := n * n
    if sh < len then
      let m := len - sh
      addTrunc acc (shiftTrunc sh (qPoch (-1) 2 1 n m) len) len
    else acc) (zero len)

/-- `F_0(q) = ∑_{n=0}^∞ q^{2n^2} / (q; q^2)_n` (OEIS A053258). -/
def F0_q_gen (len : ℕ) : TruncQSeries :=
  (List.range len).foldl (fun acc n =>
    let sh := 2 * n * n
    if sh < len then
      let m := len - sh
      addTrunc acc (shiftTrunc sh (inv (qPoch 1 2 1 n m) m) len) len
    else acc) (zero len)

/-- `ψ_0(q) = ∑_{n=0}^∞ q^{(n+1)(n+2)/2} (-q; q)_n` (OEIS A053259). -/
def psi0_q_gen (len : ℕ) : TruncQSeries :=
  (List.range len).foldl (fun acc n =>
    let sh := (n + 1) * (n + 2) / 2
    if sh < len then
      let m := len - sh
      addTrunc acc (shiftTrunc sh (qPoch (-1) 1 1 n m) len) len
    else acc) (zero len)

/-- `χ_0(q) = ∑_{n=0}^∞ q^n / (q^{n+1}; q)_n = 2 F_0(q) - φ_0(-q)` (OEIS A053260). -/
def chi0_q_gen (len : ℕ) : TruncQSeries :=
  (List.range len).foldl (fun acc n =>
    let sh := n
    if sh < len then
      let m := len - sh
      addTrunc acc (shiftTrunc sh (inv (qPoch 1 1 (n + 1) n m) m) len) len
    else acc) (zero len)

/-- `f_1(q) = ∑_{n=0}^∞ q^{n^2 + n} / (-q; q)_n` (OEIS A053262). -/
def f1_q_gen (len : ℕ) : TruncQSeries :=
  (List.range len).foldl (fun acc n =>
    let sh := n * n + n
    if sh < len then
      let m := len - sh
      addTrunc acc (shiftTrunc sh (inv (qPoch (-1) 1 1 n m) m) len) len
    else acc) (zero len)

/-! ## 6th-Order Lost Notebook Mock Theta Functions (OEIS A053268–A053271) -/

/-- `φ_6(q) = ∑_{n=0}^∞ (-1)^n q^{n^2} (q; q^2)_n / (-q; q)_{2n}` (OEIS A053268). -/
def phi6_q_gen (len : ℕ) : TruncQSeries :=
  (List.range len).foldl (fun acc n =>
    let sh := n * n
    if sh < len then
      let m := len - sh
      let term := mul (qPoch 1 2 1 n m) (inv (qPoch (-1) 1 1 (2 * n) m) m) m
      let signed := if n % 2 == 1 then neg term else term
      addTrunc acc (shiftTrunc sh signed len) len
    else acc) (zero len)

/-- `ψ_6(q) = ∑_{n=0}^∞ (-1)^n q^{(n+1)^2} (q; q^2)_n / (-q; q)_{2n+1}` (OEIS A053269). -/
def psi6_q_gen (len : ℕ) : TruncQSeries :=
  (List.range len).foldl (fun acc n =>
    let sh := (n + 1) * (n + 1)
    if sh < len then
      let m := len - sh
      let term := mul (qPoch 1 2 1 n m) (inv (qPoch (-1) 1 1 (2 * n + 1) m) m) m
      let signed := if n % 2 == 1 then neg term else term
      addTrunc acc (shiftTrunc sh signed len) len
    else acc) (zero len)

/-- `ρ_6(q) = ∑_{n=0}^∞ q^{n(n+1)/2} (-q; q)_n / (q; q^2)_{n+1}` (OEIS A053270). -/
def rho6_q_gen (len : ℕ) : TruncQSeries :=
  (List.range len).foldl (fun acc n =>
    let sh := n * (n + 1) / 2
    if sh < len then
      let m := len - sh
      let term := mul (qPoch (-1) 1 1 n m) (inv (qPoch 1 2 1 (n + 1) m) m) m
      addTrunc acc (shiftTrunc sh term len) len
    else acc) (zero len)

/-- `σ_6(q) = ∑_{n=0}^∞ q^{(n+1)(n+2)/2} (-q; q)_n / (q; q^2)_{n+1}` (OEIS A053271). -/
def sigma6_q_gen (len : ℕ) : TruncQSeries :=
  (List.range len).foldl (fun acc n =>
    let sh := (n + 1) * (n + 2) / 2
    if sh < len then
      let m := len - sh
      let term := mul (qPoch (-1) 1 1 n m) (inv (qPoch 1 2 1 (n + 1) m) m) m
      addTrunc acc (shiftTrunc sh term len) len
    else acc) (zero len)

/-! ## 7th-Order Mock Theta Functions (OEIS A053275–A053277) -/

/-- `F_0^{(7)}(q) = ∑_{n=0}^∞ q^{n^2} / (q^{n+1}; q)_n` (OEIS A053275). -/
def F0_7_q_gen (len : ℕ) : TruncQSeries :=
  (List.range len).foldl (fun acc n =>
    let sh := n * n
    if sh < len then
      let m := len - sh
      addTrunc acc (shiftTrunc sh (inv (qPoch 1 1 (n + 1) n m) m) len) len
    else acc) (zero len)

/-- `F_1^{(7)}(q) = ∑_{n=1}^∞ q^{n^2} / (q^n; q)_n` (OEIS A053276). -/
def F1_7_q_gen (len : ℕ) : TruncQSeries :=
  (List.range len).foldl (fun acc n =>
    let sh := n * n
    if n ≥ 1 && sh < len then
      let m := len - sh
      addTrunc acc (shiftTrunc sh (inv (qPoch 1 1 n n m) m) len) len
    else acc) (zero len)

/-- `F_2^{(7)}(q) = ∑_{n=0}^∞ q^{n^2 + n} / (q^{n+1}; q)_{n+1}` (OEIS A053277). -/
def F2_7_q_gen (len : ℕ) : TruncQSeries :=
  (List.range len).foldl (fun acc n =>
    let sh := n * n + n
    if sh < len then
      let m := len - sh
      addTrunc acc (shiftTrunc sh (inv (qPoch 1 1 (n + 1) (n + 1) m) m) len) len
    else acc) (zero len)

/-! ## Length-16 Exported Series -/

/-- 3rd-order `f(q)` truncated to length 16 (OEIS A000025). -/
def f_q : TruncQSeries := f_q_gen 16
/-- 3rd-order `φ(q)` truncated to length 16 (OEIS A053250). -/
def phi_q : TruncQSeries := phi_q_gen 16
/-- 3rd-order `ψ(q)` truncated to length 16 (OEIS A053251). -/
def psi_q : TruncQSeries := psi_q_gen 16
/-- 3rd-order `χ(q)` truncated to length 16 (OEIS A053252). -/
def chi_q : TruncQSeries := chi_q_gen 16
/-- 3rd-order `ω(q)` truncated to length 16 (OEIS A053253). -/
def omega_q : TruncQSeries := omega_q_gen 16
/-- 3rd-order `ν(q)` truncated to length 16 (OEIS A053254). -/
def nu_q : TruncQSeries := nu_q_gen 16
/-- 3rd-order `ρ(q)` truncated to length 16 (OEIS A053255). -/
def rho_q : TruncQSeries := rho_q_gen 16

/-- 5th-order `f_0(q)` truncated to length 16 (OEIS A053256). -/
def f0_q : TruncQSeries := f0_q_gen 16
/-- 5th-order `φ_0(q)` truncated to length 16 (OEIS A053257). -/
def phi0_q : TruncQSeries := phi0_q_gen 16
/-- 5th-order `F_0(q)` truncated to length 16 (OEIS A053258). -/
def F0_q : TruncQSeries := F0_q_gen 16
/-- 5th-order `ψ_0(q)` truncated to length 16 (OEIS A053259). -/
def psi0_q : TruncQSeries := psi0_q_gen 16
/-- 5th-order `χ_0(q)` truncated to length 16 (OEIS A053260). -/
def chi0_q : TruncQSeries := chi0_q_gen 16
/-- 5th-order `f_1(q)` truncated to length 16 (OEIS A053262). -/
def f1_q : TruncQSeries := f1_q_gen 16

/-- 6th-order `φ_6(q)` truncated to length 16 (OEIS A053268). -/
def phi6_q : TruncQSeries := phi6_q_gen 16
/-- 6th-order `ψ_6(q)` truncated to length 16 (OEIS A053269). -/
def psi6_q : TruncQSeries := psi6_q_gen 16
/-- 6th-order `ρ_6(q)` truncated to length 16 (OEIS A053270). -/
def rho6_q : TruncQSeries := rho6_q_gen 16
/-- 6th-order `σ_6(q)` truncated to length 16 (OEIS A053271). -/
def sigma6_q : TruncQSeries := sigma6_q_gen 16

/-- 7th-order `F_0^{(7)}(q)` truncated to length 16 (OEIS A053275). -/
def F0_7_q : TruncQSeries := F0_7_q_gen 16
/-- 7th-order `F_1^{(7)}(q)` truncated to length 16 (OEIS A053276). -/
def F1_7_q : TruncQSeries := F1_7_q_gen 16
/-- 7th-order `F_2^{(7)}(q)` truncated to length 16 (OEIS A053277). -/
def F2_7_q : TruncQSeries := F2_7_q_gen 16

/-! ## Kernel-Decided Exact Coefficient Theorems (Tier A) -/

/-- Exact first 10 coefficients of 3rd-order `f(q)` (OEIS A000025). -/
theorem f_q_leading :
    f_q.take 10 = [1, 1, -2, 3, -3, 3, -5, 7, -6, 6] := by decide

/-- Exact first 10 coefficients of 3rd-order `φ(q)` (OEIS A053250). -/
theorem phi_q_leading :
    phi_q.take 10 = [1, 1, 0, -1, 1, 1, -1, -1, 0, 2] := by decide

/-- 3rd-order `ψ(q)` has constant term 0 (since the sum starts at `n = 1`). -/
theorem psi_q_const_zero :
    coeff psi_q 0 = 0 := by decide

/-- Exact first 10 coefficients of 3rd-order `ψ(q)` (OEIS A053251). -/
theorem psi_q_leading :
    psi_q.take 10 = [0, 1, 1, 1, 2, 2, 2, 3, 3, 4] := by decide

/-- Exact first 10 coefficients of 5th-order `f_0(q)` (OEIS A053256). -/
theorem f0_q_leading :
    f0_q.take 10 = [1, 1, -1, 1, 0, 0, -1, 1, 0, 1] := by decide

/-- Exact first 10 coefficients of 5th-order `F_0(q)` (OEIS A053258). -/
theorem F0_q_leading :
    F0_q.take 10 = [1, 0, 1, 1, 1, 1, 1, 1, 2, 2] := by decide

/-- Exact first 10 coefficients of 5th-order `χ_0(q)` (OEIS A053260). -/
theorem chi0_q_leading :
    chi0_q.take 10 = [1, 1, 1, 2, 1, 3, 2, 3, 3, 5] := by decide

/-- Exact first 10 coefficients of 7th-order `F_0^{(7)}(q)` (OEIS A053275). -/
theorem F0_7_q_leading :
    F0_7_q.take 10 = [1, 1, 0, 1, 1, 1, 0, 2, 1, 2] := by decide

end DualScale.QSeries.MockTheta
