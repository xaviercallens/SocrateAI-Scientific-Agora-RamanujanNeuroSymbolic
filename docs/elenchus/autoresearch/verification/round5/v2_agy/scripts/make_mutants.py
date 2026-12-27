#!/usr/bin/env python3
"""Create 15 small Lean mutant files (3 per hypothesis) in OUT/lean/."""
from __future__ import annotations

import os

W = "/mnt/data/xdev-cache/agora-wt/agy/SocrateAI-Scientific-RajMathRecovery/ram-h61-h76"
OUT = "/mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-out"
LEAN_OUT = os.path.join(OUT, "lean")


def read_w(rel: str) -> str:
    with open(os.path.join(W, rel), encoding="utf-8") as f:
        return f.read()


def write_lean(name: str, content: str) -> None:
    with open(os.path.join(LEAN_OUT, name), "w", encoding="utf-8") as f:
        f.write(content)


def replace_once(text: str, old: str, new: str) -> str:
    assert text.count(old) == 1, f"Expected 1 occurrence of {old!r}, got {text.count(old)}"
    return text.replace(old, new, 1)


def main() -> None:
    # --- H61 mutants (Toolchain A) ---
    h61 = read_w("dualscale/lean/DualScale/Elenchus/Autoresearch/H61.lean")
    # Mutant 1: drop minus sign on RHS of G_symm
    write_lean(
        "mut_H61_1.lean",
        replace_once(
            h61,
            "G x p D⁻¹ (-u * ((D⁻¹ : Rˣ) : R)) K M = -(D : R) * G x p D u K M := by",
            "G x p D⁻¹ (-u * ((D⁻¹ : Rˣ) : R)) K M = (D : R) * G x p D u K M := by",
        ),
    )
    # Mutant 2: flip -u/D to +u/D in G_symm
    write_lean(
        "mut_H61_2.lean",
        replace_once(
            h61,
            "G x p D⁻¹ (-u * ((D⁻¹ : Rˣ) : R)) K M = -(D : R) * G x p D u K M := by",
            "G x p D⁻¹ (u * ((D⁻¹ : Rˣ) : R)) K M = -(D : R) * G x p D u K M := by",
        ),
    )
    # Mutant 3: change (-1 : Rˣ) to (1 : Rˣ) in c_zero_neg_one
    write_lean(
        "mut_H61_3.lean",
        replace_once(
            h61,
            "theorem c_zero_neg_one (x : R) (M : ℕ) : c x (-1 : Rˣ) 0 M = 0 := by",
            "theorem c_zero_neg_one (x : R) (M : ℕ) : c x (1 : Rˣ) 0 M = 0 := by",
        ),
    )

    # --- H62 mutants (Toolchain B, importing Niemeier.LevelTwoTrace) ---
    write_lean(
        "mut_H62_1.lean",
        """import Niemeier.LevelTwoTrace

open PowerSeries DualScale.Niemeier.LevelTwo
open DualScale.Elenchus.Autoresearch.Tau691

-- Mutant H62-1: change coefficient 3 to 2 in h62_i, keeping original proof
theorem h62_i_mut (n : ℕ) :
    2 * coeff n (E4 * invE6) + coeff n invPhi = 4 * coeff (2 * n) invPhi := by
  have h := trace_coeff 1 n
  rw [G_one, pow_one, pow_one, mul_assoc, coeff_ofNat_mul] at h
  norm_num at h
  linarith
""",
    )
    write_lean(
        "mut_H62_2.lean",
        """import Niemeier.LevelTwoTrace

open PowerSeries DualScale.Niemeier.LevelTwo
open DualScale.Elenchus.Autoresearch.Tau691

-- Mutant H62-2: flip +48 * E6^4 to -48 * E6^4 in G_six, keeping original proof
theorem G_six_mut : G 6 = 729 * E4 ^ 6 - 648 * (E4 ^ 3 * E6 ^ 2) - 48 * E6 ^ 4 := by
  rw [G_succ 3, G_five, G_three]; ring
""",
    )
    write_lean(
        "mut_H62_3.lean",
        """import Niemeier.LevelTwoTrace

open PowerSeries DualScale.Niemeier.LevelTwo
open DualScale.Elenchus.Autoresearch.Tau691

-- Mutant H62-3: change 2^(k+1) to 2^k in trace_coeff, keeping original proof
theorem trace_coeff_mut (k n : ℕ) :
    (-1) ^ k * coeff n (invPhi ^ k) + 2 ^ k * coeff (2 * n) (invPhi ^ k) =
      coeff n (G k * invE6 ^ k) := by
  have h : Tr k = G k * invE6 ^ k := by
    rw [← trace_identity k]
    calc Tr k = Tr k * (E6 * invE6) ^ k := by rw [E6_mul_invE6, one_pow, mul_one]
      _ = E6 ^ k * Tr k * invE6 ^ k := by ring
  rw [← h, coeff_Tr]
""",
    )

    # --- H65 mutants (Toolchain A, self-contained Field fragments without Pow.Real) ---
    h65_lines = read_w("dualscale/lean/DualScale/Elenchus/Autoresearch/H65.lean").splitlines()
    # Lines 44..178 (1-indexed) cover namespace + Field section through alpha_identity
    alpha_frag = "\n".join(
        ["import Mathlib.Tactic", ""]
        + h65_lines[43:178]
        + ["", "end Field", "end DualScale.Elenchus.Autoresearch.H65", ""]
    )
    # Mutant 1: change 1 / 5 to 1 / 25 on RHS of alpha_identity
    write_lean(
        "mut_H65_1.lean",
        replace_once(
            alpha_frag,
            "1 / 5 * ((c - 1) / (c ^ 2 + 1)) ^ 8 := by",
            "1 / 25 * ((c - 1) / (c ^ 2 + 1)) ^ 8 := by",
        ),
    )
    # Mutant 2: change c to c^2 inside denominator 1 + ((1+s)/2) c of alpha_identity (the ink reading!)
    write_lean(
        "mut_H65_2.lean",
        alpha_frag.replace(
            "(1 + (1 + s) / 2 * c)) ^ 8",
            "(1 + (1 + s) / 2 * c ^ 2)) ^ 8",
        ),
    )
    assert "c ^ 2)) ^ 8" in open(os.path.join(LEAN_OUT, "mut_H65_2.lean")).read()

    # Beta fragment: namespace + Field header (lines 44..49) + s_ne_zero (lines 113..116) + lines 180..322
    beta_frag = "\n".join(
        ["import Mathlib.Tactic", ""]
        + h65_lines[43:49]
        + [""]
        + h65_lines[112:116]
        + [""]
        + h65_lines[179:322]
        + ["", "end DualScale.Elenchus.Autoresearch.H65", ""]
    )
    # Mutant 3: flip + to - in (1 + t^2 / 5) on RHS of beta_identity
    write_lean(
        "mut_H65_3.lean",
        replace_once(
            beta_frag,
            "1 / 125 * ((t - 1) / (1 + t ^ 2 / 5)) ^ 8 := by",
            "1 / 125 * ((t - 1) / (1 - t ^ 2 / 5)) ^ 8 := by",
        ),
    )

    # --- H71 mutants (Toolchain B, importing Niemeier.RealZeroIntervals) ---
    write_lean(
        "mut_H71_1.lean",
        """import Niemeier.RealZeroIntervals

open DualScale.Niemeier

-- Mutant H71-1: change threshold h <= 4 to h <= 5 in zExt_ten_neg, keeping original proof
theorem zExt_ten_neg_mut {h : ℕ} (hh : h ≤ 5) : (zExt h ((10 : ℝ) : ℂ)).re < 0 := by
  rw [zExt_ten_re]
  obtain ⟨hz1, -⟩ := zeta_ten_bounds
  obtain ⟨hL1, hL2⟩ := LSeries_tau_re_bounds_of_nine (x := 10) (by norm_num)
  have hc : 24 * (h : ℝ) - 65520 / 691 ≤ 816 / 691 := by
    have : (h : ℝ) ≤ 4 := by exact_mod_cast hh
    linarith
  nlinarith [mul_nonneg (sub_nonneg.mpr hc) (by linarith : (0 : ℝ) ≤ (LSeries.LSeries FrustratedOptimality.Leech.tau ((10 : ℝ) : ℂ)).re)]
""",
    )
    write_lean(
        "mut_H71_2.lean",
        """import Niemeier.RealZeroIntervals

open DualScale.Niemeier

-- Mutant H71-2: shift unit interval for h = 5 from (10, 11) to (9, 10), closing with zExt_five_real_zero
theorem zExt_five_real_zero_mut : ∃ x : ℝ, 9 < x ∧ x < 10 ∧ zExt 5 (x : ℂ) = 0 :=
  zExt_five_real_zero
""",
    )
    write_lean(
        "mut_H71_3.lean",
        """import Niemeier.RealZeroIntervals

open DualScale.Niemeier

-- Mutant H71-3: lower threshold in zExt_ge_six_real_zero from 6 <= h to 5 <= h, keeping original proof
theorem zExt_ge_six_real_zero_mut {h : ℕ} (hh : 5 ≤ h) :
    ∃ x : ℝ, 11 < x ∧ x < 12 ∧ zExt h (x : ℂ) = 0 :=
  zExt_zero_before_twelve h (by norm_num) (by norm_num) (zExt_eleven_pos hh)
""",
    )

    # --- H76 mutants (Toolchain A) ---
    h76 = read_w("dualscale/lean/DualScale/Elenchus/Autoresearch/H76.lean")
    # Mutant 1: relax k <= 7 to k <= 8 in sixteen_mul_iff
    write_lean(
        "mut_H76_1.lean",
        replace_once(
            h76,
            "theorem sixteen_mul_iff {k n : ℕ} (hk : k ≤ 7) :",
            "theorem sixteen_mul_iff {k n : ℕ} (hk : k ≤ 8) :",
        ),
    )
    # Mutant 2: change 8 to 9 in not_eight_137
    write_lean(
        "mut_H76_2.lean",
        replace_once(
            h76,
            "theorem not_eight_137 : ¬ IsSumOfLoeschSq 8 137 := by",
            "theorem not_eight_137 : ¬ IsSumOfLoeschSq 9 137 := by",
        ),
    )
    # Mutant 3: change m % 16 = 8 to m % 16 = 4 in family_mod_sixteen
    write_lean(
        "mut_H76_3.lean",
        replace_once(
            h76,
            "theorem family_mod_sixteen (j : ℕ) {m : ℕ} (hm : m % 16 = 8) :",
            "theorem family_mod_sixteen (j : ℕ) {m : ℕ} (hm : m % 16 = 4) :",
        ),
    )
    print("Created 15 mutant files successfully.")


if __name__ == "__main__":
    main()
