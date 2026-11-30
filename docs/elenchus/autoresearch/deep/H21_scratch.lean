import Mathlib
-- coefficients of q*prod_{n<=4}(1-q^n)^24, truncated at q^5, as an honest computation on Int lists
def pmul (x y : List Int) (N : Nat) : List Int :=
  (List.range N).map fun k => ((List.range (k+1)).map fun i => x.getD i 0 * y.getD (k-i) 0).sum
def fac (n N : Nat) : List Int := (List.range N).map fun k => if k = 0 then 1 else if k = n then -1 else 0
def pw (x : List Int) (m N : Nat) : List Int := (List.range m).foldl (fun acc _ => pmul acc x N) ((List.range N).map fun k => if k = 0 then 1 else 0)
def prodq (N : Nat) : List Int := (List.range' 1 (N-1)).foldl (fun acc n => pmul acc (pw (fac n N) 24 N) N) ((List.range N).map fun k => if k = 0 then 1 else 0)
def tauT (n : Nat) : Int := (prodq 6).getD (n-1) 0
example : [tauT 1, tauT 2, tauT 3, tauT 4] = [1,-24,252,-1472] := by decide +kernel
def sigma (b n : Nat) : Int := ((Nat.divisors n).sum fun d => d^b : Nat)
def Cong (l a b : Nat) (n : Nat) : Prop := (tauT n - (n:Int)^a * sigma b n) % (l:Int) = 0
instance (l a b n) : Decidable (Cong l a b n) := by unfold Cong; infer_instance
example : ∀ a < 11, ∀ b < 22, ¬ (Cong 11 a b 2 ∧ Cong 11 a b 3 ∧ Cong 11 a b 4) := by decide +kernel
example : ∀ a < 13, ∀ b < 26, ¬ (Cong 13 a b 2 ∧ Cong 13 a b 3 ∧ Cong 13 a b 4) := by decide +kernel
#print axioms tauT
