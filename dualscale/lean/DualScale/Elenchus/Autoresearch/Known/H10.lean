import Mathlib.Tactic
import Mathlib.NumberTheory.LegendreSymbol.Basic
import Mathlib.Combinatorics.Enumerative.Pentagonal.PowerSeries
import DualScale.Elenchus.Autoresearch.H06

/-!
# H10: congruences for the K3 / Mathieu-moonshine mock modular form `H(τ)` (known theorem; formalisation only)

Statement tested (from `docs/elenchus/autoresearch/hypotheses/H10.md`, `deep/H10.md`). Let
`H(τ) = q^{-1/8} ∑ h_n q^n = -2 q^{-1/8} + 90 q^{7/8} + 462 q^{15/8} + …`. For `p ∈ {3,5,7,11,23}` and
every `n ≥ 1` with Legendre symbol `((1-8n)/p) = -1`: `p ∣ h_n`. Status: KNOWN theorem
(Miezaki 2012; Miezaki-Waldherr, Sturm-type argument for mock theta functions); the Legendre-symbol
form is a reformulation of the residue-class lists of Miezaki's Theorem 3.1. Nothing here is new.

## What the series `hS` is

`hS N` is the integer list computed by the SAME recipe as `experiments/h10.py::h_fast` (specialisation
`y = -1` of the K3 elliptic genus: `Z = 8(θ₄²/θ₃² + θ₃²/θ₄²)` in `q^{1/2}`, minus `24 μ`-term, divided by
`θ₁²/η³`). That this recipe equals the Mathieu moonshine function is NOT proved in Lean; it is checked
in Python against a second independent implementation and the OEIS values (the first values
`-2, 90, 462, 1540, 4554, 11592, 27830, 61686` are re-checked below, `hS_first_values`).
So every `[FINITE]` item below is a statement about the output of that recipe.

## Tier tags

* `hS_first_values`: **[FINITE]** `h_0..h_7` of the recipe.
* `F_div48_finite`: **[FINITE]** `n < 200`: `∏(1-q^m)^3 · ∑ h_n q^n = -2 + 48·(…)`, i.e. all coefficients of
  `F = η³H` beyond the constant `-2` are divisible by 48 (evidence for the hypothesis `hF` below).
* `H10_finite_p3/p5/p7/p11/p23`: **[FINITE]** for `1 ≤ n < 200` and `legendreSym p (1-8n) = -1`, `p ∣ h_n`
  (`h_n` from the recipe). Not the all-`n` theorem.
* `legendre_nonvacuous_*`: **[FINITE]** number of `n < 200` in the class `-1` (so the finite statement
  is not vacuous): 67, 80, 86, 90, 96.
* `control_*`: **[FINITE]** the Legendre `+1` class for `p = 3, 23`, the primes `13, 17, 19`, and the
  small-range pattern `h_n mod 23 ∈ {0,2,21,22}` are REFUTED on `n < 200`.
* `legendre3_iff`: **[GENERAL]** for all `n`: `legendreSym 3 (1-8n) = -1 ↔ n ≡ 1 (mod 3)`.
* `frob_support`, `H10_p3_conditional`: **[CONDITIONAL]** `p = 3`, all `n`. Hypotheses (explicit, R1):
  `E ∈ (ZMod 3)⟦X⟧` with constant coefficient 1 (or, in `H10_p3_euler`, `E = ∏(1-q^m)` Mathlib's
  `pentagonalSeries`) and `hF : E^3 · (∑ h_n q^n) = -2` in `ZMod 3`, i.e. `η³ H ≡ -2 (mod 3)`. This is
  the unproved lemma of `deep/H10.md` §3 (it needs the Appell-Lerch integrality argument); conclusion:
  `3 ∣ h_n` for `n ≢ 0 (mod 3)`, and for `legendreSym 3 (1-8n) = -1`. The hypothesis `hF` is exercised
  numerically by `F_div48_finite` but NOT proved.
* `p ∈ {5,7,11,23}`, all `n`: **[NOT FORMALISED]**. Obstacle: needs mock modularity mod `p`
  (Sturm bound for mod-`p` modular forms, weight-1/2 shadow); none is in Mathlib.
-/

namespace DualScale.Elenchus.Autoresearch.Known.H10

open PowerSeries

abbrev Ser := List ℤ

def zerosS (M : ℕ) : Ser := List.replicate M 0
def oneS (M : ℕ) : Ser := 1 :: List.replicate (M - 1) 0
def addS (a b : Ser) : Ser := List.zipWith (· + ·) a b
def subS (a b : Ser) : Ser := List.zipWith (· - ·) a b
def scalS (c : ℤ) (a : Ser) : Ser := a.map (c * ·)
def unitAt (M k : ℕ) (c : ℤ) : Ser := (List.range M).map fun i => if i = k then c else 0
def sumS (M : ℕ) (l : List Ser) : Ser := l.foldl addS (zerosS M)

def mulS (M : ℕ) : Ser → Ser → Ser
  | [], _ => zerosS M
  | x :: xs, b => addS (scalS x b) ((0 :: mulS M xs b).take M)

def mulBin (a : Ser) (m : ℕ) (s : ℤ) : Ser := addS a (scalS s (List.replicate m 0 ++ a))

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

/-- general quotient `a / b` for `b₀ = 1`. -/
def divSGo (b : Ser) : ℕ → Ser → Ser → Ser
  | 0, _, _ => []
  | _ + 1, _, [] => []
  | f + 1, rq, x :: xs =>
    let q := x - (List.zipWith (· * ·) b.tail rq).sum
    q :: divSGo b f (q :: rq) xs

def divS (a b : Ser) : Ser := divSGo b a.length [] a

/-- `∑_{n∈ℤ} (±1)^n p^{n²}` (`sgn = 1` for `θ₃`, `-1` for `θ₄`), in the variable `p = q^{1/2}`. -/
def thetaS (M : ℕ) (sgn : ℤ) : Ser :=
  sumS M (((List.range M).filter fun n => n * n < M).map fun n =>
    unitAt M (n * n) (if n = 0 then 1 else 2 * sgn ^ n))

/-- `∏_{k=1}^{N-1} (1 + s q^k)^{e}` for `e : ℕ` (as a product) -/
def prodPow (N : ℕ) (s : ℤ) (e : ℕ) : Ser :=
  (List.range N).foldl (fun a k => if k = 0 then a else (List.range e).foldl (fun b _ => mulBin b k s) a) (oneS N)

/-- `∏_{k=1}^{N-1} (1 + s q^k)^{-e}`. -/
def prodInvPow (N : ℕ) (s : ℤ) (e : ℕ) : Ser :=
  (List.range N).foldl (fun a k => if k = 0 then a else (List.range e).foldl (fun b _ => divBin b k s) a) (oneS N)

/-- even-indexed entries. -/
def evens : Ser → Ser
  | [] => []
  | [x] => [x]
  | x :: _ :: r => x :: evens r

/-- Mirror of `experiments/h10.py::h_fast` (`c = 24`): the integer sequence `h_0, …, h_{N-1}`. -/
def hS (N : ℕ) : Ser :=
  let M := 2 * N
  let t3 := thetaS M 1
  let t4 := thetaS M (-1)
  let t3sq := mulS M t3 t3
  let t4sq := mulS M t4 t4
  let Zp := scalS 8 (addS (divS t4sq t3sq) (divS t3sq t4sq))
  let Z := evens Zp
  -- Q = ∏ (1+q^n)²/(1-q^n)²
  let Q := mulS N (prodPow N 1 2) (prodInvPow N (-1) 2)
  -- A = 2 ∑_{m≥1} q^{m(m+1)/2}/(1+q^m)
  let A := scalS 2 (sumS N (((List.range N).filter fun m => 1 ≤ m ∧ m * (m + 1) / 2 < N).map fun m =>
    divBin (unitAt N (m * (m + 1) / 2) 1) m 1))
  let B := (scalS (-2) A).zipWith (fun x y => x + y) (unitAt N 0 (-1))
  let U := (mulS N Q B).map (fun x => -x)
  let V := (subS Z (scalS 24 U)).map (fun x => x / 4)
  -- h = V / Ψ, Ψ = ∏ (1+q^n)^4/(1-q^n)
  mulS N (mulS N V (prodPow N (-1) 1)) (prodInvPow N 1 4)

/-- **[FINITE]** the first values of the recipe: `-2, 90, 462, 1540, 4554, 11592, 27830, 61686`
(the Mathieu moonshine multiplicities `h_n = 2 A_n`, `A_n = 45, 231, 770, 2277, 5796, 13915, 30843`). -/
theorem hS_first_values : (hS 200).take 8 = [-2, 90, 462, 1540, 4554, 11592, 27830, 61686] := by
  decide +kernel

/-- `∏_{k<N} (1-q^k)^3`. -/
def eta3S (N : ℕ) : Ser := prodPow N (-1) 3

/-- **[FINITE]** `n < 200`: `∏(1-q^m)^3 ∑ h_n q^n` has constant term `-2` and every other coefficient
divisible by `48`. Evidence for hypothesis `hF` of `H10_p3_conditional` (which needs only mod 3). -/
theorem F_div48_finite :
    (mulS 200 (eta3S 200) (hS 200)).head? = some (-2) ∧
    ((mulS 200 (eta3S 200) (hS 200)).tail.all fun x => x % 48 == 0) = true := by
  decide +kernel

/-- computed Legendre symbol: `0` if `p ∣ a`, `1` if `a` is a nonzero square mod `p`, else `-1`. -/
def lsB (p : ℕ) (a : ℤ) : ℤ :=
  if a % p = 0 then 0 else if ∃ x < p, ((x : ℤ) * x) % p = a % p then 1 else -1

instance (p : ℕ) (a : ℤ) : Decidable (∃ x < p, ((x : ℤ) * x) % p = a % p) := inferInstance

/-- `true` iff for every `1 ≤ n < |L|` with `lsB p (1-8n) = c`, `p ∣ L n`. -/
def lawB (p : ℕ) (c : ℤ) (L : Ser) : Bool :=
  (List.range L.length).all fun n =>
    !(decide (1 ≤ n) && decide (lsB p (1 - 8 * (n : ℤ)) = c)) || (L.getD n 0 % p == 0)

theorem lsB_of_legendre (p : ℕ) [hp : Fact p.Prime] (a : ℤ) (h : legendreSym p a = -1) : lsB p a = -1 := by
  have hns : ¬ IsSquare (a : ZMod p) := (legendreSym.eq_neg_one_iff p).mp h
  unfold lsB
  have hcast : ((a % p : ℤ) : ZMod p) = (a : ZMod p) := ZMod.intCast_mod a p
  split_ifs with h1 h2
  · exfalso; apply hns
    rw [← hcast, h1]; simp
  · exfalso; apply hns
    obtain ⟨x, -, hx⟩ := h2
    refine ⟨(x : ZMod p), ?_⟩
    rw [← hcast, ← hx]; push_cast
    rw [← ZMod.intCast_mod ((x : ℤ) * x) p]; simp
  · rfl

theorem lawB_sound (p : ℕ) (L : Ser) (h : lawB p (-1) L = true) (n : ℕ) (hn1 : 1 ≤ n) (hn : n < L.length)
    (hl : lsB p (1 - 8 * (n : ℤ)) = -1) : (p : ℤ) ∣ L.getD n 0 := by
  unfold lawB at h
  rw [List.all_eq_true] at h
  have := h n (List.mem_range.mpr hn)
  simp only [Bool.or_eq_true, Bool.not_eq_true', Bool.and_eq_false_iff, decide_eq_false_iff_not,
    beq_iff_eq, decide_eq_true_eq] at this
  rcases this with h1 | h1
  · rcases h1 with h1 | h1
    · omega
    · exact absurd hl h1
  · exact Int.dvd_of_emod_eq_zero h1

instance fact5 : Fact (Nat.Prime 5) := ⟨by norm_num⟩
instance fact7 : Fact (Nat.Prime 7) := ⟨by norm_num⟩
instance fact11 : Fact (Nat.Prime 11) := ⟨by norm_num⟩
instance fact23 : Fact (Nat.Prime 23) := ⟨by norm_num⟩
instance fact3 : Fact (Nat.Prime 3) := ⟨by norm_num⟩

theorem law3 : lawB 3 (-1) (hS 200) = true := by decide +kernel
theorem law5 : lawB 5 (-1) (hS 200) = true := by decide +kernel
theorem law7 : lawB 7 (-1) (hS 200) = true := by decide +kernel
theorem law11 : lawB 11 (-1) (hS 200) = true := by decide +kernel
theorem law23 : lawB 23 (-1) (hS 200) = true := by decide +kernel

theorem hS_length : (hS 200).length = 200 := by decide +kernel

/-- **[FINITE]** `p = 3`: for `1 ≤ n < 200` with `((1-8n)/3) = -1`: `3 ∣ h_n` (recipe). -/
theorem H10_finite_p3 (n : ℕ) (h1 : 1 ≤ n) (hn : n < 200) (hl : legendreSym 3 (1 - 8 * (n : ℤ)) = -1) :
    (3 : ℤ) ∣ (hS 200).getD n 0 := by
  have := lawB_sound 3 _ law3 n h1 (by rw [hS_length]; exact hn) (lsB_of_legendre 3 _ hl)
  exact_mod_cast this

/-- **[FINITE]** `p = 5`, same statement. -/
theorem H10_finite_p5 (n : ℕ) (h1 : 1 ≤ n) (hn : n < 200) (hl : legendreSym 5 (1 - 8 * (n : ℤ)) = -1) :
    (5 : ℤ) ∣ (hS 200).getD n 0 := by
  have := lawB_sound 5 _ law5 n h1 (by rw [hS_length]; exact hn) (lsB_of_legendre 5 _ hl)
  exact_mod_cast this

/-- **[FINITE]** `p = 7`, same statement. -/
theorem H10_finite_p7 (n : ℕ) (h1 : 1 ≤ n) (hn : n < 200) (hl : legendreSym 7 (1 - 8 * (n : ℤ)) = -1) :
    (7 : ℤ) ∣ (hS 200).getD n 0 := by
  have := lawB_sound 7 _ law7 n h1 (by rw [hS_length]; exact hn) (lsB_of_legendre 7 _ hl)
  exact_mod_cast this

/-- **[FINITE]** `p = 11`, same statement. -/
theorem H10_finite_p11 (n : ℕ) (h1 : 1 ≤ n) (hn : n < 200) (hl : legendreSym 11 (1 - 8 * (n : ℤ)) = -1) :
    (11 : ℤ) ∣ (hS 200).getD n 0 := by
  have := lawB_sound 11 _ law11 n h1 (by rw [hS_length]; exact hn) (lsB_of_legendre 11 _ hl)
  exact_mod_cast this

/-- **[FINITE]** `p = 23`, same statement. -/
theorem H10_finite_p23 (n : ℕ) (h1 : 1 ≤ n) (hn : n < 200) (hl : legendreSym 23 (1 - 8 * (n : ℤ)) = -1) :
    (23 : ℤ) ∣ (hS 200).getD n 0 := by
  have := lawB_sound 23 _ law23 n h1 (by rw [hS_length]; exact hn) (lsB_of_legendre 23 _ hl)
  exact_mod_cast this

/-- number of `1 ≤ n < N` in the Legendre class `c` for `p`. -/
def classCount (p : ℕ) (c : ℤ) (N : ℕ) : ℕ :=
  ((List.range N).filter fun n => 1 ≤ n ∧ lsB p (1 - 8 * (n : ℤ)) = c).length

/-- **[FINITE]** non-vacuity: class `-1` has 67, 80, 86, 90, 96 members below 200. -/
theorem legendre_nonvacuous :
    classCount 3 (-1) 200 = 67 ∧ classCount 5 (-1) 200 = 80 ∧ classCount 7 (-1) 200 = 86 ∧
    classCount 11 (-1) 200 = 90 ∧ classCount 23 (-1) 200 = 96 := by decide +kernel

/-- **[FINITE]** control: class `+1` for `p = 3` is NOT always divisible. -/
theorem control_plus1_p3 : lawB 3 1 (hS 200) = false := by decide +kernel
/-- **[FINITE]** control: class `+1` for `p = 23`. -/
theorem control_plus1_p23 : lawB 23 1 (hS 200) = false := by decide +kernel
/-- **[FINITE]** control: `p = 13` on class `-1` fails. -/
theorem control_p13 : lawB 13 (-1) (hS 200) = false := by decide +kernel
/-- **[FINITE]** control: `p = 17` on class `-1` fails. -/
theorem control_p17 : lawB 17 (-1) (hS 200) = false := by decide +kernel
/-- **[FINITE]** control: `p = 19` on class `-1` fails. -/
theorem control_p19 : lawB 19 (-1) (hS 200) = false := by decide +kernel
/-- **[FINITE]** control (law of small numbers): "`h_n mod 23 ∈ {0,2,21,22}` for all `n < 200`" is FALSE
(it holds for small `n` and first fails at `n = 171`). -/
theorem control_small_mod23 :
    ((hS 200).all fun x => x % 23 == 0 || x % 23 == 2 || x % 23 == 21 || x % 23 == 22) = false := by
  decide +kernel

/-! ### General (all `n`) facts for `p = 3` -/

/-- **[GENERAL]** `((1-8n)/3) = -1` iff `n ≡ 1 (mod 3)`. -/
theorem legendre3_iff (n : ℕ) : legendreSym 3 (1 - 8 * (n : ℤ)) = -1 ↔ n % 3 = 1 := by
  rw [legendreSym.eq_neg_one_iff 3]
  have hn : (n : ZMod 3) = ((n % 3 : ℕ) : ZMod 3) := by rw [ZMod.natCast_mod]
  have hc : (((1 - 8 * (n : ℤ) : ℤ)) : ZMod 3) = 1 - 8 * ((n % 3 : ℕ) : ZMod 3) := by
    push_cast; rw [← hn]
  rw [hc]
  have hlt : n % 3 < 3 := Nat.mod_lt _ (by norm_num)
  interval_cases h : n % 3 <;> simp <;> decide

/-- **[GENERAL]** Frobenius support: if `E` has constant coefficient 1 and `E^3 · H = -2` over `ZMod 3`,
then `H = expand 3 (-2 · E⁻¹)`, so `coeff n H = 0` unless `3 ∣ n`. -/
theorem frob_support (E H : PowerSeries (ZMod 3)) (hE0 : constantCoeff E = 1)
    (hF : E ^ 3 * H = C (-2 : ZMod 3)) (n : ℕ) (hn : n % 3 ≠ 0) : coeff n H = 0 := by
  have hexp : E ^ 3 = expand 3 (by norm_num) E :=
    DualScale.Elenchus.Autoresearch.H06.frobenius_powerSeries 3 E
  have hu : constantCoeff E ≠ 0 := by rw [hE0]; exact one_ne_zero
  have hEinv : E * E⁻¹ = 1 := PowerSeries.mul_inv_cancel _ hu
  have hH : H = expand 3 (by norm_num) (C (-2 : ZMod 3) * E⁻¹) := by
    have h1 : expand 3 (by norm_num) E * H = C (-2 : ZMod 3) := by rw [← hexp]; exact hF
    have h2 : expand 3 (by norm_num) E * expand 3 (by norm_num) E⁻¹ = 1 := by
      rw [← map_mul, hEinv, map_one]
    calc H = (expand 3 (by norm_num) E * expand 3 (by norm_num) E⁻¹) * H := by rw [h2, one_mul]
      _ = expand 3 (by norm_num) E⁻¹ * (expand 3 (by norm_num) E * H) := by ring
      _ = expand 3 (by norm_num) E⁻¹ * C (-2 : ZMod 3) := by rw [h1]
      _ = expand 3 (by norm_num) (C (-2 : ZMod 3) * E⁻¹) := by
        rw [map_mul, mul_comm]
        congr 1
        ext m; simp [coeff_expand, coeff_C]
        split_ifs <;> simp_all
  rw [hH, coeff_expand]
  split_ifs with hd
  · exact absurd (Nat.mod_eq_zero_of_dvd hd) hn
  · rfl

/-- **[CONDITIONAL]** `p = 3`, all `n`. Hypotheses: `E` with constant term 1, and `hF : E³ · ∑ h_n q^n = -2`
in `(ZMod 3)⟦X⟧` (i.e. `η³H ≡ -2 mod 3`; unproved lemma of `deep/H10.md` §3). Conclusion: `3 ∣ h_n` for
every `n ≢ 0 (mod 3)`; in particular for every `n ≥ 1` with `((1-8n)/3) = -1`. -/
theorem H10_p3_conditional (h : ℕ → ℤ) (E : PowerSeries (ZMod 3)) (hE0 : constantCoeff E = 1)
    (hF : E ^ 3 * PowerSeries.mk (fun n => ((h n : ℤ) : ZMod 3)) = C (-2 : ZMod 3)) :
    (∀ n, n % 3 ≠ 0 → (3 : ℤ) ∣ h n) ∧
    (∀ n, 1 ≤ n → legendreSym 3 (1 - 8 * (n : ℤ)) = -1 → (3 : ℤ) ∣ h n) := by
  have key : ∀ n, n % 3 ≠ 0 → (3 : ℤ) ∣ h n := by
    intro n hn
    have := frob_support E _ hE0 hF n hn
    rw [coeff_mk] at this
    exact (ZMod.intCast_zmod_eq_zero_iff_dvd (h n) 3).mp this
  refine ⟨key, fun n _ hl => key n ?_⟩
  have := (legendre3_iff n).mp hl
  omega

/-- **[CONDITIONAL]** the same for the genuine Euler product `E = ∏(1-q^m)` (Mathlib `pentagonalSeries`);
only hypothesis: `hF : (∏(1-q^m))³ · ∑ h_n q^n = -2` in `ZMod 3`. -/
theorem H10_p3_euler (h : ℕ → ℤ)
    (hF : (PowerSeries.pentagonalSeries (ZMod 3)) ^ 3 * PowerSeries.mk (fun n => ((h n : ℤ) : ZMod 3))
      = C (-2 : ZMod 3)) :
    (∀ n, n % 3 ≠ 0 → (3 : ℤ) ∣ h n) := by
  refine (H10_p3_conditional h _ ?_ hF).1
  have h0 := PowerSeries.coeff_pentagonalSeries_pentagonal (R := ZMod 3) 0
  have h00 : pentagonal 0 = 0 := by simp [pentagonal]
  rw [h00] at h0
  rw [← coeff_zero_eq_constantCoeff_apply, h0]
  simp

end DualScale.Elenchus.Autoresearch.Known.H10
