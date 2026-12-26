import Mathlib.Tactic

/-!
# H08: Watson's third-order identities and the Appell-Lerch form of `f(q)` (known; formalisation only)

Statement tested (from `docs/elenchus/autoresearch/hypotheses/H08.md`). With the third-order mock
theta functions `f = ∑ q^{n²}/(-q;q)_n²`, `φ = ∑ q^{n²}/(-q²;q²)_n`, `ψ = ∑_{n≥1} q^{n²}/(q;q²)_n`:
(W1) `2 φ(-q) - f(q) = f(q) + 4 ψ(-q) = θ₄(0,q) / ∏(1+q^n)`;
(W2) `(q;q)_∞ f(q) = 1 + 4 ∑_{n≥1} (-1)^n q^{n(3n+1)/2}/(1+q^n)`
(equivalently the bilateral Appell-Lerch sum; the bilateral form reduces to the half-sum form by the
substitution `n ↦ -n`, `q^{n(3n+1)/2}/(1+q^n)`, which is NOT formalised here).
This is Watson (1936) / Zwegers (2002): a KNOWN result. Nothing here is a discovery.

## Tier tags

* `W1a_finite`, `W1b_finite`, `W2_finite`: **[FINITE]**. Equalities of integer coefficient lists for the
  exponents `q^0 .. q^(M-1)` with `M = 60` (kernel-checked by `decide +kernel`; `+kernel` is the
  kernel evaluator, it adds no axiom and is not `native_decide`). The series are computed from the
  DEFINING sums (truncated at `q^(M-1)`, where the sum over `n` stops since `q^{n²}` has order `n²`),
  not from the identities. They are NOT the general identities.
* `control_*`: **[FINITE]** refutations (`≠`) of perturbed statements (`φ(q)` for `φ(-q)`, `θ₃` for
  `θ₄`, coefficient 3 for 4, missing sign `(-1)^n`, `f` replaced by `φ`), same range, showing the
  finite certificates are not vacuous.
* `f_coeffs_12`: **[FINITE]** the first twelve coefficients of `f` (sanity for the definition).
* The general identities (all `M`): **[NOT FORMALISED]**. Obstacle: they need the Jacobi triple
  product / Heine transform for q-hypergeometric series in `PowerSeries ℤ`, which Mathlib lacks.

Definitions are on `List ℤ` of length `M` so that the kernel can evaluate them; no `sorry`, no `axiom`.
-/

namespace DualScale.Elenchus.Autoresearch.Known.H08

abbrev Ser := List ℤ

def zerosS (M : ℕ) : Ser := List.replicate M 0
def oneS (M : ℕ) : Ser := 1 :: List.replicate (M - 1) 0
def addS (a b : Ser) : Ser := List.zipWith (· + ·) a b
def subS (a b : Ser) : Ser := List.zipWith (· - ·) a b
def scalS (c : ℤ) (a : Ser) : Ser := a.map (c * ·)
def shiftS (M : ℕ) (a : Ser) (k : ℕ) : Ser := (List.replicate k 0 ++ a).take M
def unitAt (M k : ℕ) (c : ℤ) : Ser := (List.range M).map fun i => if i = k then c else 0

/-- Truncated product (length `M`), Horner scheme. -/
def mulS (M : ℕ) : Ser → Ser → Ser
  | [], _ => zerosS M
  | x :: xs, b => addS (scalS x b) ((0 :: mulS M xs b).take M)

/-- `a · (1 + s q^m)`. -/
def mulBin (a : Ser) (m : ℕ) (s : ℤ) : Ser := addS a (scalS s (List.replicate m 0 ++ a))

/-- chunked recursion for `a / (1 + s q^m)`: `b_i = a_i - s b_{i-m}`. -/
def divGo (m : ℕ) (s : ℤ) : ℕ → Ser → Ser → Ser
  | 0, _, _ => []
  | f + 1, prev, rest =>
    match rest with
    | [] => []
    | _ =>
      let cur := List.zipWith (fun x y => x - s * y) (rest.take m) prev
      cur ++ divGo m s f cur (rest.drop m)

/-- `a / (1 + s q^m)` (for `m ≥ 1`). -/
def divBin (a : Ser) (m : ℕ) (s : ℤ) : Ser := divGo m s a.length (List.replicate m 0) a

def negq (M : ℕ) (a : Ser) : Ser := (List.range M).map fun i => (-1) ^ i * a.getD i 0

def sumS (M : ℕ) (l : List Ser) : Ser := l.foldl addS (zerosS M)

/-- indices `n` with `n² < M`. -/
def nsq (M : ℕ) : List ℕ := (List.range M).filter fun n => n * n < M

/-- `f(q) = ∑ q^{n²}/(-q;q)_n²`. -/
def fS (M : ℕ) : Ser :=
  sumS M ((nsq M).map fun n =>
    (List.range n).foldl (fun a k => divBin (divBin a (k + 1) 1) (k + 1) 1) (shiftS M (oneS M) (n * n)))

/-- `φ(q) = ∑ q^{n²}/(-q²;q²)_n`. -/
def phiS (M : ℕ) : Ser :=
  sumS M ((nsq M).map fun n =>
    (List.range n).foldl (fun a k => divBin a (2 * (k + 1)) 1) (shiftS M (oneS M) (n * n)))

/-- `ψ(q) = ∑_{n≥1} q^{n²}/(q;q²)_n`. -/
def psiS (M : ℕ) : Ser :=
  sumS M (((nsq M).filter fun n => 1 ≤ n).map fun n =>
    (List.range n).foldl (fun a k => divBin a (2 * (k + 1) - 1) (-1)) (shiftS M (oneS M) (n * n)))

/-- `θ₄(0,q) = ∑_{n∈ℤ} (-1)^n q^{n²}`. -/
def theta4S (M : ℕ) : Ser :=
  sumS M ((nsq M).map fun n => unitAt M (n * n) (if n = 0 then 1 else 2 * (-1) ^ n))

/-- `θ₃(0,q) = ∑_{n∈ℤ} q^{n²}` (used only for a control). -/
def theta3S (M : ℕ) : Ser :=
  sumS M ((nsq M).map fun n => unitAt M (n * n) (if n = 0 then 1 else 2))

/-- `∏_{k≥1} (1+q^k)^{-1}`. -/
def invPlusS (M : ℕ) : Ser := (List.range M).foldl (fun a k => if k = 0 then a else divBin a k 1) (oneS M)

/-- `(q;q)_∞ = ∏ (1 - q^k)`. -/
def qinfS (M : ℕ) : Ser := (List.range M).foldl (fun a k => if k = 0 then a else mulBin a k (-1)) (oneS M)

/-- `1 + c ∑_{n≥1} (ε^n) q^{n(3n+1)/2}/(1+q^n)` with `ε = -1` (alternating) or `1`. -/
def appellS (M : ℕ) (c : ℤ) (alt : Bool) : Ser :=
  addS (oneS M) (sumS M (((List.range M).filter fun n => 1 ≤ n ∧ n * (3 * n + 1) / 2 < M).map fun n =>
    scalS c (divBin (unitAt M (n * (3 * n + 1) / 2) (if alt then (-1) ^ n else 1)) n 1)))

/-- right-hand side of (W1): `θ₄ / ∏(1+q^n)`. -/
def w1rhs (M : ℕ) : Ser := mulS M (theta4S M) (invPlusS M)

def W1a (M : ℕ) : Prop := subS (scalS 2 (negq M (phiS M))) (fS M) = w1rhs M
def W1b (M : ℕ) : Prop := addS (fS M) (scalS 4 (negq M (psiS M))) = w1rhs M
def W2 (M : ℕ) : Prop := mulS M (qinfS M) (fS M) = appellS M 4 true

instance (M : ℕ) : Decidable (W1a M) := inferInstanceAs (Decidable (_ = _))
instance (M : ℕ) : Decidable (W1b M) := inferInstanceAs (Decidable (_ = _))
instance (M : ℕ) : Decidable (W2 M) := inferInstanceAs (Decidable (_ = _))

/-- **[FINITE]** sanity of the definition of `f`: `f = 1+q-2q²+3q³-3q⁴+3q⁵-5q⁶+7q⁷-6q⁸+6q⁹-10q¹⁰+12q¹¹+…`. -/
theorem f_coeffs_12 : fS 12 = [1, 1, -2, 3, -3, 3, -5, 7, -6, 6, -10, 12] := by decide +kernel

/-- **[FINITE]** (W1, first equality) `2φ(-q) - f(q) = θ₄(0,q)/∏(1+q^n)` as coefficient lists for
`q^0 .. q^59`. NOT the general identity. -/
theorem W1a_finite : W1a 60 := by unfold W1a; decide +kernel

/-- **[FINITE]** (W1, second equality) `f(q) + 4ψ(-q) = θ₄(0,q)/∏(1+q^n)` for `q^0 .. q^59`. -/
theorem W1b_finite : W1b 60 := by unfold W1b; decide +kernel

/-- **[FINITE]** (W2) `(q;q)_∞ f(q) = 1 + 4 ∑_{n≥1} (-1)^n q^{n(3n+1)/2}/(1+q^n)` for `q^0 .. q^59`. -/
theorem W2_finite : W2 60 := by unfold W2; decide +kernel

/-- **[FINITE]** control: with `φ(q)` instead of `φ(-q)` the first identity FAILS. -/
theorem control_phi_unsigned : subS (scalS 2 (phiS 60)) (fS 60) ≠ w1rhs 60 := by decide +kernel
/-- **[FINITE]** control: `θ₃` instead of `θ₄` fails. -/
theorem control_theta3 : subS (scalS 2 (negq 60 (phiS 60))) (fS 60) ≠ mulS 60 (theta3S 60) (invPlusS 60) := by
  decide +kernel
/-- **[FINITE]** control: coefficient 3 instead of 4 in the Appell form fails. -/
theorem control_coef3 : mulS 60 (qinfS 60) (fS 60) ≠ appellS 60 3 true := by decide +kernel
/-- **[FINITE]** control: missing alternating sign `(-1)^n` fails. -/
theorem control_no_sign : mulS 60 (qinfS 60) (fS 60) ≠ appellS 60 4 false := by decide +kernel
/-- **[FINITE]** control: `f` replaced by `φ` in (W2) fails. -/
theorem control_phi_for_f : mulS 60 (qinfS 60) (phiS 60) ≠ appellS 60 4 true := by decide +kernel

end DualScale.Elenchus.Autoresearch.Known.H08
