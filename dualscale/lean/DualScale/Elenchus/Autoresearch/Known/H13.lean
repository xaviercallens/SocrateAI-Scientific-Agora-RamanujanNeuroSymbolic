import Mathlib.Tactic

/-!
# H13: Andrews-Dragonette exact formula for the coefficients of `f(q)` (known theorem; mostly NOT formalised)

Statement tested (from `docs/elenchus/autoresearch/hypotheses/H13.md`). With `f(q) = 1 + ∑ α(n) q^n`
(third-order mock theta function), `α(n) = π (24n-1)^{-1/4} ∑_{k≥1} (-1)^{⌊(k+1)/2⌋}
A_{2k}(n - k(1+(-1)^k)/4)/k · I_{1/2}(π √(24n-1)/(12k))`, `A_c(m) = ∑_{h mod c, (h,c)=1} exp(π i s(h,c) -
2π i m h/c)`. Tested numerically: the `K = 40` partial sum (certified interval arithmetic) lies within
`1/2` of `α(n)` for `1 ≤ n ≤ 1600` and every 23rd `n` up to 3993. The formula is the
Andrews-Dragonette conjecture, a THEOREM of Bringmann-Ono (Invent. Math. 165, 2006).

## Tier tags

* The exact formula and the interval certificate: **[NOT FORMALISED]**. Obstacles: Mathlib has no modified
  Bessel function `I_{1/2}` (it equals `√(2/(πx)) sinh x`, elementary, but the sum over `k` converges only
  conditionally and its tail is not certified even in Python); no Dedekind sums `s(h,c)` and Kloosterman-type
  sums `A_c(m)`; no certified-interval machinery for `π`, `sinh`, `exp (π i s)` at this precision; the
  theorem itself needs the circle method / Maass-Poincare series (Bringmann-Ono). The Python run is
  a normalisation check only.
* `alpha_values_41`: **[FINITE]** the exact integers `α(0..40)` from the DEFINING sum
  `∑ q^{n²}/(-q;q)_n²` (same list arithmetic as `Known/H08.lean`, duplicated here so the files stay
  independent). These are the integers the analytic formula is a formula FOR; the equality of the
  formula with them is NOT proved. `α(0)=1`, then `1,-2,3,-3,3,-5,7,-6,6,-10,12,-11,13,-17,20,…`.
* `alpha_ne_zero_41`: **[FINITE]** `α(n) ≠ 0` for `0 ≤ n < 41`, and `α(n) < 0` for even `n`, `α(n) > 0` for odd `n`,
  for `1 ≤ n < 41` (consistent with, but not a proof of, the sign pattern behind the formula's leading term).
-/

namespace DualScale.Elenchus.Autoresearch.Known.H13

abbrev Ser := List ℤ

def zerosS (M : ℕ) : Ser := List.replicate M 0
def oneS (M : ℕ) : Ser := 1 :: List.replicate (M - 1) 0
def addS (a b : Ser) : Ser := List.zipWith (· + ·) a b
def shiftS (M : ℕ) (a : Ser) (k : ℕ) : Ser := (List.replicate k 0 ++ a).take M
def sumS (M : ℕ) (l : List Ser) : Ser := l.foldl addS (zerosS M)

def divGo (m : ℕ) (s : ℤ) : ℕ → Ser → Ser → Ser
  | 0, _, _ => []
  | f + 1, prev, rest =>
    match rest with
    | [] => []
    | _ =>
      let cur := List.zipWith (fun x y => x - s * y) (rest.take m) prev
      cur ++ divGo m s f cur (rest.drop m)

/-- `a / (1 + s q^m)`. -/
def divBin (a : Ser) (m : ℕ) (s : ℤ) : Ser := divGo m s a.length (List.replicate m 0) a

/-- `f(q) = ∑ q^{n²}/(-q;q)_n²` truncated to `q^0..q^{M-1}`; entry `n` is `α(n)`. -/
def alpha (M : ℕ) : Ser :=
  sumS M (((List.range M).filter fun n => n * n < M).map fun n =>
    (List.range n).foldl (fun a k => divBin (divBin a (k + 1) 1) (k + 1) 1) (shiftS M (oneS M) (n * n)))

/-- **[FINITE]** `α(0..40)`. -/
theorem alpha_values_41 : alpha 41 =
    [1, 1, -2, 3, -3, 3, -5, 7, -6, 6, -10, 12, -11, 13, -17, 20, -21, 21, -27, 34, -33, 36, -46, 51,
     -53, 58, -68, 78, -82, 89, -104, 118, -123, 131, -154, 171, -179, 197, -221, 245, -262] := by
  decide +kernel

/-- **[FINITE]** `α(n) ≠ 0` for `n < 41`; `α(n) > 0` for odd `n`, `α(n) < 0` for even `n ≥ 2`. -/
theorem alpha_ne_zero_41 :
    ((List.range 41).all fun n => (alpha 41).getD n 0 != 0 &&
      (n == 0 || (if n % 2 = 0 then decide ((alpha 41).getD n 0 < 0) else decide (0 < (alpha 41).getD n 0)))) = true := by
  decide +kernel

end DualScale.Elenchus.Autoresearch.Known.H13
