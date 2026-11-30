import Mathlib

namespace H12
/-- truncated power series as coefficient lists of length N (Int). -/
def N : Nat := 60
def mulGeom (a : List Int) (m : Nat) : List Int :=   -- a / (1 - q^m)
  (List.range N).foldl (fun (acc : List Int) i =>
    acc ++ [a.getD i 0 + (if m ≤ i then acc.getD (i - m) 0 else 0)]) []
def term (k : Nat) : List Int :=
  let base := (List.range N).map (fun i => if i = 2*k*(k+1) then (1:Int) else 0)
  (List.range (k+1)).foldl (fun a j => mulGeom (mulGeom a (2*j+1)) (2*j+1)) base
def omega : List Int :=
  (List.range 5).foldl (fun acc k => List.zipWith (· + ·) acc (term k)) (List.replicate N 0)
-- 2k(k+1) < 60 => k <= 4
def c (n : Nat) : Int := omega.getD n 0

#eval (omega.take 12)
-- finite-range claims
#eval ((List.range N).filter fun n => n % 8 = 3 ∧ legendreSym 5 (3*n+2) = -1 ∧ c n % 5 ≠ 0)
example : c 27 % 5 = 0 := by decide +kernel
example : c 35 % 5 = 0 := by decide +kernel
#check @legendreSym
#check @ZMod.euler_criterion
#check @PowerSeries.invOfUnit
end H12
