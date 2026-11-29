-- DualScale/HoloAlg/F1Falsification.lean
import Mathlib.Data.Rat.Init
import Mathlib.Tactic.NormNum
import DualScale.HoloAlg.VertexOperatorAlgebra
/-!
# F1 Wald Entropy & Kerr Asymptotics Formalization (Tier X Falsification Record)
================================================================================

Formalizes the exact Cardy microstate ratio for the `k = -91.5` Deep Burn
candidate confronted with the 4D extremal Kerr metric (`c_eff_kerr = 3`).

## Mathematical Results (Corrected Cusp-0 Sign):
1. `c_eff_deep_burn` = `-823 / 2310`
2. `c_eff_kerr` = `3`
3. `entropy_ratio_squared deep_burn_voa` = `(-823 / 2310) / 3 = -823 / 6930 < 0`
4. Tier X Falsification: Under the true modular cusp-0 sign (`-∑ r_d / d`), the
   naive cusp-0 Kerr Cardy ratio is strictly negative, falsifying the legacy
   positive-`c_eff(0)` Kerr/VOA unitarity claim.
-/


namespace DualScale.HoloAlg.F1

open Classical
open DualScale.HoloAlg.VOA

/-- Kerr/CFT reference central charge c_eff = 3 (Sen 2012). -/
def c_eff_kerr : ℚ := 3

/-- Squared asymptotic entropy ratio: (S_DB / S_Kerr)² = c_eff_DB / c_eff_Kerr. -/
def entropy_ratio_squared (v : RamanujanVOA) : ℚ :=
  v.central_charge / c_eff_kerr

/-- Theorem: Exact cusp-0 squared entropy ratio for Deep Burn vs Kerr (`-823 / 6930`). -/
theorem deep_burn_entropy_ratio_squared_exact :
    entropy_ratio_squared deep_burn_voa = -823 / 6930 := by
  dsimp [entropy_ratio_squared, c_eff_kerr, deep_burn_voa, RamanujanVOA.central_charge]
  norm_num

/-- Tier X falsification: Under the corrected cusp-0 sign `-823 / 2310`,
    `entropy_ratio_squared deep_burn_voa < 0`, falsifying the legacy positive
    cusp-0 Cardy microstate claim. -/
theorem deep_burn_entropy_ratio_negative :
    entropy_ratio_squared deep_burn_voa < 0 := by
  dsimp [entropy_ratio_squared, c_eff_kerr, deep_burn_voa, RamanujanVOA.central_charge]
  norm_num

end DualScale.HoloAlg.F1
