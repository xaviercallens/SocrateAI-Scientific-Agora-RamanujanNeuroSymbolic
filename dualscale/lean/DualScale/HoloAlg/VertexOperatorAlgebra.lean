-- DualScale/HoloAlg/VertexOperatorAlgebra.lean
import Mathlib.Data.Rat.Init
import Mathlib.Tactic.NormNum
/-!
# Ramanujan-Moonshine Vertex Operator Algebras (VOAs)
=====================================================

Formalizes the algebraic structure of the Ramanujan-Moonshine VOA V_r,
its graded characters, and the identification with Dirac Bra-Ket states:

  ch_{V_r}(q) = Tr_{V_r} q^{L_0 - c/24} = ⟨τ | Ω_r⟩

## Structure:
- `RamanujanVOA`: Representation of the chiral module V_r.
- `RamanujanVOA.central_charge`: Cusp-0 effective central charge `c_eff = -∑ (r_d / d)`.
- `RamanujanVOA.is_unitary`: `c_eff > 0` at cusp 0.
- Tier X falsification of the legacy positive cusp-0 claim for `deep_burn_voa`:
  under the corrected modular cusp-0 sign (`DualScale/QSeries/EtaQuotient.lean` and
  `AllNAndPropositionsVerified.lean`), `deep_burn_voa.central_charge = -823 / 2310 < 0`,
  so `deep_burn_voa` is NOT unitary at cusp 0 (it is an alternating-sign index).
-/


namespace DualScale.HoloAlg.VOA

open Classical

/-- Ramanujan-Moonshine VOA chiral state vector |Ω_r⟩. -/
structure RamanujanVOA where
  name : String
  factors : List (ℕ × ℤ)
  q_shift_24 : ℤ := 0
  deriving Repr

/-- Cusp-0 Virasoro central charge `c_eff(0) = -∑ (r_d / d)`. -/
def RamanujanVOA.central_charge (v : RamanujanVOA) : ℚ :=
  v.factors.foldl (fun acc dr => acc - (dr.2 : ℚ) / (dr.1 : ℚ)) 0

/-- Modular weight k = (1/2) ∑ r_d. -/
def RamanujanVOA.modular_weight (v : RamanujanVOA) : ℚ :=
  (v.factors.foldl (fun acc dr => acc + (dr.2 : ℚ)) 0) / 2

/-- Unitarity condition at cusp 0: `c_eff > 0` ensures positive Hilbert space norms. -/
def RamanujanVOA.is_unitary (v : RamanujanVOA) : Prop :=
  v.central_charge > 0

/-- The Deep Burn Candidate state vector |Ω_DB⟩ at k = -91.5 -/
def deep_burn_voa : RamanujanVOA := {
  name := "DeepBurn_k_neg_91_5",
  factors := [
    (1, 24), (2, 23), (3, -14), (4, -24), (5, -24), (6, -24),
    (7, -24), (8, -24), (9, -24), (10, -24), (11, -24), (12, -24)
  ],
  q_shift_24 := 0
}

theorem deep_burn_modular_weight : deep_burn_voa.modular_weight = -183 / 2 := by
  dsimp [deep_burn_voa, RamanujanVOA.modular_weight]
  norm_num

/-- Exact cusp-0 central charge of Deep Burn: `c_eff(0) = -823 / 2310`. -/
theorem deep_burn_central_charge_exact : deep_burn_voa.central_charge = -823 / 2310 := by
  dsimp [deep_burn_voa, RamanujanVOA.central_charge]
  norm_num

/-- Tier X falsification of the legacy positive Kerr/VOA cusp-0 claim:
    `deep_burn_voa.central_charge < 0` at cusp 0. -/
theorem deep_burn_central_charge_negative : deep_burn_voa.central_charge < 0 := by
  dsimp [deep_burn_voa, RamanujanVOA.central_charge]
  norm_num

/-- Tier X falsification: `deep_burn_voa` is NOT unitary at cusp 0
    (`¬ deep_burn_voa.is_unitary`). -/
theorem deep_burn_not_unitary : ¬ deep_burn_voa.is_unitary := by
  dsimp [RamanujanVOA.is_unitary, deep_burn_voa, RamanujanVOA.central_charge]
  norm_num

end DualScale.HoloAlg.VOA
