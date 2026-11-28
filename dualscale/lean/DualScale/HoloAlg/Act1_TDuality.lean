-- DualScale/HoloAlg/Act1_TDuality.lean
import Mathlib.Data.Real.Basic
import DualScale.HoloAlg.Basic
import DualScale.HoloAlg.Operators
import DualScale.HoloAlg.Functors

namespace DualScale.HoloAlg

open Classical

/--
  Act I — Theorem 1 (T-Dual Asymptotics):
  For any unitary, BPS-protected Ramanujan vacuum state |Ω_r⟩ ∈ Category N,
  the HoloAlg Functor Φ maps `objN` to a `CategoryG` object `objG` whose
  BPS entropy equals `rademacher_entropy (OpC objN.state : ℝ) n`, satisfies
  `objG.bps_entropy ≥ 0` (witnessed by `objG.is_physical`), and has strictly
  positive central charge `objG.central_charge > 0`.
-/
theorem act1_tdual_asymptotics (objN : CategoryN) (n : ℝ) (hn : n > 0) :
    let objG := HoloAlgFunctor n hn objN
    objG.bps_entropy = rademacher_entropy (OpC objN.state : ℝ) n ∧
    objG.bps_entropy ≥ 0 ∧ objG.central_charge > 0 := by
  intro objG
  refine ⟨?_, objG.is_physical, ?_⟩
  · simp only [objG, HoloAlgFunctor]
  · dsimp [objG, HoloAlgFunctor]
    have h_unit : OpC objN.state > 0 := objN.is_unitary
    exact (Rat.cast_pos (α := ℝ)).mpr h_unit

end DualScale.HoloAlg
