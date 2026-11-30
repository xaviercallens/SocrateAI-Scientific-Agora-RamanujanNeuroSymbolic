import Mathlib
-- Finite check only (NOT the theorem): m=11, pair (a,b)=(1,5), residue class 6 mod 11.
-- Exact input (quintuple product, proved elsewhere, here only the first four exponents of the class series are used):
--   class-6 series of f*(q^11;q^11) = -x^19 + x^20 - x^79 + x^81 + ..., x = q^11, so c_j = sum eps * p(j - jt) over jt <= j.
-- p = partition numbers computed from 1/(x;x)_inf on Int lists (honest definition, no table).
def divStep (k : Nat) (a : List Int) : List Int :=
  a.foldl (fun (acc : List Int) x => acc ++ [x + (if k ≤ acc.length then acc.getD (acc.length - k) 0 else 0)]) []
def pT (N : Nat) : List Int := (List.range N).foldl (fun a k => divStep (k+1) a) (1 :: List.replicate (N-1) 0)
def c6 (p : List Int) (j : Nat) : Int :=
  [(19,(-1:Int)),(20,1),(79,-1),(81,1)].foldl (fun s (jt,e) => if jt ≤ j then s + e * p.getD (j-jt) 0 else s) 0
theorem p_values : pT 11 = [1,1,2,3,5,7,11,15,22,30,42] := by decide +kernel
theorem zero_run_class6 : ∀ j < 19, c6 (pT 30) j = 0 := by decide +kernel
theorem class6_19_20 : c6 (pT 30) 19 = -1 ∧ c6 (pT 30) 20 = 0 := by decide +kernel
theorem nonzero_21_to_25 : ∀ j, 21 ≤ j → j < 30 → c6 (pT 30) j ≠ 0 := by decide +kernel
-- the elementary lemma behind the general rule (monotone p => Abel-type sign argument), true for any monotone p:
theorem pair_nonneg (p : Nat → Int) (hp : Monotone p) (E d j : Nat) : p (j - (E + d)) ≤ p (j - E) :=
  hp (by omega)
