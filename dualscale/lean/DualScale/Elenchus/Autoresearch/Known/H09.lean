import Mathlib.Tactic

/-!
# H09: periodic sign laws for the third-order mock theta functions `φ`, `χ` (and `ρ`, `ν`)

Statement tested (from `docs/elenchus/autoresearch/hypotheses/H09.md`). Let `c(n)` be the coefficient
of `q^n`. (i) `φ(q) = ∑ q^{n²}/(-q²;q²)_n`: `c(n) ≥ 0` for `n ≡ 0,1 (mod 4)`, `c(n) ≤ 0` for
`n ≡ 2,3 (mod 4)`, and `c(n) = 0` exactly for `n ∈ {2,8,10,26}`. (ii) `χ(q) = ∑ q^{n²}/∏_{k≤n}(1-q^k+q^{2k})`:
`c(n) ≥ 0` for `n ≡ 0,1,2 (mod 6)`, `≤ 0` for `n ≡ 3,4,5`, zeros exactly the 21 values
`{3,4,5,8,9,11,16,17,18,20,21,23,27,32,35,41,44,47,68,71,80}` (below the tested range). (iii) `ρ`: signs
`(+,-,-)` mod 3, zeros exactly `{2,4,8,11,20}`. (iv) `ν`: sign `(-1)^n`, never zero.
Status: `ρ` is a theorem of Ghosh Dastidar (2026); the `φ`, `χ` laws are published CONJECTURES (same
source); our Python check went to `n < 12000`. This file formalises a finite slice only.

## Tier tags

* `phi_sign_law_finite`, `chi_sign_law_finite`, `rho_sign_law_finite`, `nu_sign_law_finite`:
  **[FINITE]**, range `0 ≤ n < 400`. The Boolean `signLaw a pat zs` is `true` iff for every `n < |a|`,
  `a n = 0` or `sign (a n) = pat (n mod |pat|)`, AND the set of `n < |a|` with `a n = 0` equals `zs`
  (listed zeros all `< 400`). Series are computed from the defining sums by exact integer list
  arithmetic, kernel-checked with `decide +kernel` (no axiom, not `native_decide`). Finite agreement
  is evidence, not a proof; the all-`n` statements are open/conjectural (`φ`, `χ`) or need circle
  method asymptotics (`ρ`, `ν`).
* `control_*`: **[FINITE]** perturbed laws (shifted pattern, wrong period, dropped/extra zero,
  `χ` with the `φ` pattern, `ν` all positive) are REFUTED on the same range (`signLaw ... = false`).
* General statements for all `n`: **[NOT FORMALISED]**. Obstacle: Rademacher-type exact formulas /
  circle method asymptotics (Bringmann-Ono, Andersen-Anderson) are not in Mathlib.
-/

namespace DualScale.Elenchus.Autoresearch.Known.H09

abbrev Ser := List ℤ

def zerosS (M : ℕ) : Ser := List.replicate M 0
def oneS (M : ℕ) : Ser := 1 :: List.replicate (M - 1) 0
def addS (a b : Ser) : Ser := List.zipWith (· + ·) a b
def shiftS (M : ℕ) (a : Ser) (k : ℕ) : Ser := (List.replicate k 0 ++ a).take M
def scalS (c : ℤ) (a : Ser) : Ser := a.map (c * ·)

/-- `a · (1 + s q^m)`. -/
def mulBin (a : Ser) (m : ℕ) (s : ℤ) : Ser := addS a (scalS s (List.replicate m 0 ++ a))

def divGo (m : ℕ) (s : ℤ) : ℕ → Ser → Ser → Ser
  | 0, _, _ => []
  | f + 1, prev, rest =>
    match rest with
    | [] => []
    | _ =>
      let cur := List.zipWith (fun x y => x - s * y) (rest.take m) prev
      cur ++ divGo m s f cur (rest.drop m)

/-- `a / (1 + s q^m)`, `m ≥ 1`: `b_i = a_i - s b_{i-m}`. -/
def divBin (a : Ser) (m : ℕ) (s : ℤ) : Ser := divGo m s a.length (List.replicate m 0) a

def divTriGo (m : ℕ) (c1 c2 : ℤ) : ℕ → Ser → Ser → Ser → Ser
  | 0, _, _, _ => []
  | f + 1, p1, p2, rest =>
    match rest with
    | [] => []
    | _ =>
      let cur := List.zipWith (fun x yz => x - c1 * yz.1 - c2 * yz.2) (rest.take m) (List.zip p1 p2)
      cur ++ divTriGo m c1 c2 f cur p1 (rest.drop m)

/-- `a / (1 + c1 q^m + c2 q^{2m})`: `b_i = a_i - c1 b_{i-m} - c2 b_{i-2m}`. -/
def divTri (a : Ser) (m : ℕ) (c1 c2 : ℤ) : Ser :=
  divTriGo m c1 c2 a.length (List.replicate m 0) (List.replicate m 0) a

def sumS (M : ℕ) (l : List Ser) : Ser := l.foldl addS (zerosS M)

/-- the `n` with `e(n) < M`. -/
def idx (M : ℕ) (e : ℕ → ℕ) : List ℕ := (List.range M).filter fun n => e n < M

/-- `φ(q) = ∑ q^{n²}/(-q²;q²)_n`. -/
def phiS (M : ℕ) : Ser :=
  sumS M ((idx M fun n => n * n).map fun n =>
    (List.range n).foldl (fun a k => divBin a (2 * (k + 1)) 1) (shiftS M (oneS M) (n * n)))

/-- `χ(q) = ∑ q^{n²}/∏_{k≤n}(1-q^k+q^{2k})`. -/
def chiS (M : ℕ) : Ser :=
  sumS M ((idx M fun n => n * n).map fun n =>
    (List.range n).foldl (fun a k => divTri a (k + 1) (-1) 1) (shiftS M (oneS M) (n * n)))

/-- `ρ(q) = ∑ q^{2n(n+1)} (q;q²)_{n+1}/(q³;q⁶)_{n+1}`. -/
def rhoS (M : ℕ) : Ser :=
  sumS M ((idx M fun n => 2 * n * (n + 1)).map fun n =>
    (List.range (n + 1)).foldl (fun a k => divBin (mulBin a (2 * k + 1) (-1)) (6 * k + 3) (-1))
      (shiftS M (oneS M) (2 * n * (n + 1))))

/-- `ν(q) = ∑ q^{n(n+1)}/(-q;q²)_{n+1}`. -/
def nuS (M : ℕ) : Ser :=
  sumS M ((idx M fun n => n * (n + 1)).map fun n =>
    (List.range (n + 1)).foldl (fun a k => divBin a (2 * k + 1) 1) (shiftS M (oneS M) (n * (n + 1))))

/-- `true` iff for all `n < |a|`: `a n = 0` or `sign (a n) = pat (n mod |pat|)`; and the zero set
of `a` (in `[0,|a|)`) is exactly `zs`. -/
def signLaw (a : Ser) (pat : List ℤ) (zs : List ℕ) : Bool :=
  (List.range a.length).all (fun n =>
    let c := a.getD n 0
    let p := pat.getD (n % pat.length) 0
    c == 0 || (decide (0 < c) && p == 1) || (decide (c < 0) && p == -1))
  && ((List.range a.length).filter fun n => a.getD n 0 == 0) == zs

def chiZeros : List ℕ := [3, 4, 5, 8, 9, 11, 16, 17, 18, 20, 21, 23, 27, 32, 35, 41, 44, 47, 68, 71, 80]

/-- **[FINITE]** sanity of the definition: `φ = 1 + q - q³ + q⁴ + q⁵ - q⁶ - q⁷ + 2q⁹ - 2q¹¹ + …`. -/
theorem phi_coeffs_12 : phiS 12 = [1, 1, 0, -1, 1, 1, -1, -1, 0, 2, 0, -2] := by decide +kernel

/-- **[FINITE]** (i) `φ`: sign law mod 4 and zero set `{2,8,10,26}`, `n < 400`. -/
theorem phi_sign_law_finite : signLaw (phiS 400) [1, 1, -1, -1] [2, 8, 10, 26] = true := by
  decide +kernel

/-- **[FINITE]** (ii) `χ`: sign law mod 6 and the 21 zeros, `n < 400`. -/
theorem chi_sign_law_finite : signLaw (chiS 400) [1, 1, 1, -1, -1, -1] chiZeros = true := by
  decide +kernel

/-- **[FINITE]** (iii) `ρ` (calibration; a theorem for all `n` by Ghosh Dastidar, NOT proved here):
signs `(+,-,-)` mod 3, zeros `{2,4,8,11,20}`, `n < 400`. -/
theorem rho_sign_law_finite : signLaw (rhoS 400) [1, -1, -1] [2, 4, 8, 11, 20] = true := by
  decide +kernel

/-- **[FINITE]** (iv) `ν`: sign `(-1)^n`, never zero, `n < 400`. -/
theorem nu_sign_law_finite : signLaw (nuS 400) [1, -1] [] = true := by decide +kernel

/-- **[FINITE]** control: shifted `φ` pattern is refuted. -/
theorem control_phi_shift : signLaw (phiS 400) [1, -1, -1, 1] [2, 8, 10, 26] = false := by decide +kernel
/-- **[FINITE]** control: period 3 for `φ` is refuted. -/
theorem control_phi_period3 : signLaw (phiS 400) [1, 1, -1] [2, 8, 10, 26] = false := by decide +kernel
/-- **[FINITE]** control: an extra claimed zero (`n = 3`) for `φ` is refuted. -/
theorem control_phi_extra_zero : signLaw (phiS 400) [1, 1, -1, -1] [2, 3, 8, 10, 26] = false := by
  decide +kernel
/-- **[FINITE]** control: dropping the zero `26` for `φ` is refuted. -/
theorem control_phi_drop_zero : signLaw (phiS 400) [1, 1, -1, -1] [2, 8, 10] = false := by decide +kernel
/-- **[FINITE]** control: `χ` with the `φ` pattern is refuted. -/
theorem control_chi_phi_pattern : signLaw (chiS 400) [1, 1, -1, -1] chiZeros = false := by decide +kernel
/-- **[FINITE]** control: `χ` with the zero `80` dropped is refuted. -/
theorem control_chi_drop_zero : signLaw (chiS 400) [1, 1, 1, -1, -1, -1] (chiZeros.take 20) = false := by
  decide +kernel
/-- **[FINITE]** control: `ν` all positive is refuted. -/
theorem control_nu_positive : signLaw (nuS 400) [1] [] = false := by decide +kernel
/-- **[FINITE]** control: `ρ` with pattern `(+,+,-)` is refuted. -/
theorem control_rho_pattern : signLaw (rhoS 400) [1, 1, -1] [2, 4, 8, 11, 20] = false := by
  decide +kernel

end DualScale.Elenchus.Autoresearch.Known.H09
