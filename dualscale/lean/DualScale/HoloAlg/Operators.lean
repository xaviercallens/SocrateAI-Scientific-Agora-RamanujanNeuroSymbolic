-- DualScale/HoloAlg/Operators.lean
import Mathlib.Data.Rat.Init
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import DualScale.HoloAlg.Basic

namespace DualScale.HoloAlg

/--
  The Supersymmetry Operator Ŵ acting on |Ω_r⟩.
  Ŵ |Ω_r⟩ = k |Ω_r⟩, where k = (1/2) ∑ r_d.
-/
def OpW (state : RamanujanState) : ℚ :=
  state.weight

/--
  The Central Charge Operator Ĉ acting on |Ω_r⟩.
  Ĉ |Ω_r⟩ = c_eff |Ω_r⟩, where c_eff = -∑ (r_d / d) at cusp 0.
-/
def OpC (state : RamanujanState) : ℚ :=
  state.c_eff

/--
  The Ground Energy Operator Ê_0 acting on |Ω_r⟩.
  Ê_0 |Ω_r⟩ = E_0 |Ω_r⟩, where E_0 = -(1/24) ∑ (d * r_d).
-/
def OpE0 (state : RamanujanState) : ℚ :=
  state.ground_energy

/--
  A Ramanujan state is BPS-protected if and only if it is an eigenvector
  of the Supersymmetry Operator Ŵ with eigenvalue 1/2.
-/
def isBPSProtected (state : RamanujanState) : Prop :=
  OpW state = 1 / 2

/--
  A state is unitary at cusp 0 if its central charge eigenvalue is strictly positive.
-/
def isUnitary (state : RamanujanState) : Prop :=
  OpC state > 0

/--
  The empty vacuum state has modular weight 0 under Ŵ.
-/
theorem opW_empty : OpW ⟨[], 0⟩ = 0 := by
  dsimp [OpW, RamanujanState.weight]
  norm_num

/--
  The empty vacuum state has cusp-0 central charge 0 under Ĉ.
-/
theorem opC_empty : OpC ⟨[], 0⟩ = 0 := by
  dsimp [OpC, RamanujanState.c_eff]
  norm_num

/--
  Single-factor weight eigenvalue: Ŵ |Ω_{(d, r)}⟩ = r / 2.
-/
theorem opW_single (d : ℕ) (r : ℤ) : OpW ⟨[(d, r)], 0⟩ = (r : ℚ) / 2 := by
  dsimp [OpW, RamanujanState.weight]
  ring

/--
  Single-factor cusp-0 central charge eigenvalue: Ĉ |Ω_{(d, r)}⟩ = -r / d.
-/
theorem opC_single (d : ℕ) (r : ℤ) : OpC ⟨[(d, r)], 0⟩ = -(r : ℚ) / (d : ℚ) := by
  dsimp [OpC, RamanujanState.c_eff]
  ring

/--
  The integer partition generating state `1/η(τ)` (`[(1, -1)]`) is unitary (`c_eff = 1 > 0`).
-/
theorem partition_state_is_unitary : isUnitary ⟨[(1, -1)], 0⟩ := by
  dsimp [isUnitary, OpC, RamanujanState.c_eff]
  norm_num

end DualScale.HoloAlg
