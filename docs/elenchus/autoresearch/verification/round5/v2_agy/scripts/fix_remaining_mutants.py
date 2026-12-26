#!/usr/bin/env python3
"""Fix mut_H65_3.lean, mut_H71_1.lean, and mut_H71_2.lean so all 5 pending mutants compile cleanly against their mutated claim."""
from __future__ import annotations

import os

W = "/mnt/data/xdev-cache/agora-wt/agy/SocrateAI-Scientific-RajMathRecovery/ram-h61-h76"
OUT = "/mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-out"
LEAN_OUT = os.path.join(OUT, "lean")


def write_lean(name: str, content: str) -> None:
    with open(os.path.join(LEAN_OUT, name), "w", encoding="utf-8") as f:
        f.write(content)


def main() -> None:
    with open(os.path.join(W, "dualscale/lean/DualScale/Elenchus/Autoresearch/H65.lean"), encoding="utf-8") as f:
        h65_lines = f.read().splitlines()

    # Lines 44..48 (0-indexed 43..48): namespace + section Field + variable
    # Lines 115..117 (0-indexed 114..117): lemma s_ne_zero
    # Lines 180..321 (0-indexed 179..321): beta section through `end Field`
    beta_frag = "\n".join(
        ["import Mathlib.Tactic", ""]
        + h65_lines[43:48]
        + [""]
        + h65_lines[114:117]
        + [""]
        + h65_lines[179:321]
        + ["", "end DualScale.Elenchus.Autoresearch.H65", ""]
    )
    old_rhs = "1 / 125 * ((t - 1) / (1 + t ^ 2 / 5)) ^ 8 := by"
    new_rhs = "1 / 125 * ((t - 1) / (1 - t ^ 2 / 5)) ^ 8 := by"
    assert beta_frag.count(old_rhs) == 1
    write_lean("mut_H65_3.lean", beta_frag.replace(old_rhs, new_rhs, 1))

    write_lean(
        "mut_H71_1.lean",
        """import Niemeier.RealZeroIntervals

open LSeries DualScale.Niemeier

-- Mutant H71-1: change threshold h <= 4 to h <= 5 in zExt_ten_neg, keeping original proof
theorem zExt_ten_neg_mut {h : ℕ} (hh : h ≤ 5) : (zExt h ((10 : ℝ) : ℂ)).re < 0 := by
  rw [zExt_ten_re]
  obtain ⟨hz1, -⟩ := zeta_ten_bounds
  obtain ⟨hL1, hL2⟩ := LSeries_tau_re_bounds_of_nine (x := 10) (by norm_num)
  have hc : 24 * (h : ℝ) - 65520 / 691 ≤ 816 / 691 := by
    have : (h : ℝ) ≤ 4 := by exact_mod_cast hh
    linarith
  nlinarith [mul_nonneg (sub_nonneg.mpr hc) (by linarith : (0 : ℝ) ≤ (LSeries FrustratedOptimality.Leech.tau ((10 : ℝ) : ℂ)).re)]
""",
    )

    write_lean(
        "mut_H71_2.lean",
        """import Niemeier.RealZeroIntervals

open DualScale.Niemeier

-- Mutant H71-2: shift unit interval for h = 5 from (10, 11) to (9, 10), keeping original proof
theorem zExt_five_real_zero_mut : ∃ x : ℝ, 9 < x ∧ x < 10 ∧ zExt 5 (x : ℂ) = 0 :=
  zExt_zero_between 5 (by norm_num) (by norm_num) (by norm_num)
    (zExt_ten_pos (le_refl 5)) (zExt_eleven_neg (le_refl 5))
""",
    )
    print("Updated mut_H65_3.lean, mut_H71_1.lean, mut_H71_2.lean")


if __name__ == "__main__":
    main()
