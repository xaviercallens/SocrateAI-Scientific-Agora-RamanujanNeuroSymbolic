#!/usr/bin/env python3
"""Dump exact Lean declarations for all remaining cited theorems to verify statement/hypothesis match."""
from __future__ import annotations

import re
import sys
from pathlib import Path

REPO = Path("/mnt/data/xdev-cache/agora-wt/agy/SocrateAI-Scientific-RajMathRecovery/ram-review-journal-v12")
sys.path.insert(0, str(REPO / "docs/elenchus/autoresearch/paper_round5"))
import lean_statements as ls

TARGETS = [
    ("dualscale/lean/DualScale/Elenchus/Autoresearch/A2Design.lean",
     ["moment_one", "moment_two", "moment_three", "moment_four", "moment_four_rank_one", "not_four_design", "moment_four_not_radial"]),
    ("dualscale/lean/DualScale/Elenchus/Autoresearch/SymmetricInvolution.lean",
     ["family", "family_unique"]),
    ("dualscale/lean/DualScale/Elenchus/Autoresearch/OddDetermination.lean",
     ["even_coeff_determined", "eq_of_odd_coeffs", "perturb", "exists_law_with_odd_coeffs", "even_coeff_eq_eval₂", "E_mem_span", "even_coeff_mem_span"]),
    ("dualscale/lean/DualScale/Elenchus/Autoresearch/OddDeterminationChecks.lean",
     ["two_torsion_counterexample", "O2", "E_mem_supported", "E_unique", "E_low", "E_coeff_pure_power", "E_two_not_mem_span_two", "E_zero_not_mem_span", "rogersRamanujan_even_coeffs", "affine_of_odd_coeffs_zero", "truncation_not_law"]),
    ("dualscale/lean/DualScale/Elenchus/Autoresearch/CatalanInvolution.lean",
     ["cat_eq", "catalan_relation", "catalan_involution", "Dcat_mul_cat3", "catalan_law", "catUnit_law", "catalan_coeffs", "d6_mutant", "d6_mutant_direct"]),
    ("dualscale/lean/DualScale/Elenchus/Autoresearch/GenocchiCoefficient.lean",
     ["genocchi", "genocchiSeries_mul", "genocchi_coeff"]),
    ("dualscale/lean/DualScale/Elenchus/Autoresearch/OddDescent.lean",
     ["terms_divisible", "descent_odd_c", "descent_odd_c_pow", "four_496", "not_four_31", "even_c_mutant"]),
    ("dualscale/lean/DualScale/Elenchus/Autoresearch/H65.lean",
     ["ink_reading_ne"]),
    ("dualscale/lean/DualScale/Elenchus/Autoresearch/H88Checks.lean", []),
    ("dualscale/lean/DualScale/Elenchus/Autoresearch/H61Full.lean", ["H61_rogersRamanujan"]),
    ("dualscale/lean/DualScale/Elenchus/Autoresearch/H61Coefficients.lean", ["rogersRamanujan_coeff_tower", "coeff_tower"]),
    ("dualscale/lean/DualScale/Elenchus/Autoresearch/H76.lean",
     ["eight_2192", "family_mod_sixteen", "family_121", "family_137", "pow_sixteen_mul_iff"]),
    ("dualscale/lean-niemeier/Niemeier/LevelTwoTrace.lean",
     ["trace_identity", "G_succ", "h62_i", "h62_ii", "neg_ctrl_i", "roots_vieta"]),
    ("dualscale/lean-niemeier/Niemeier/RealZeros.lean",
     ["zExt_nine_pos", "zExt_nine_neg", "niemeier_real_zero"]),
    ("dualscale/lean-niemeier/Niemeier/RealZeroIntervals.lean",
     ["niemeier_real_zero_interval"]),
]

for rel, names in TARGETS:
    p = REPO / rel
    txt = p.read_text(encoding="utf-8")
    print(f"================ {rel} ================")
    if not names:
        print(txt)
        continue
    for n in names:
        try:
            print(ls.declaration(txt, n))
        except Exception as e:
            # fallback regex search
            m = re.search(r"^(?:@\[[^\]]*\]\s*)*(?:private\s+|protected\s+|noncomputable\s+)*(?:theorem|lemma|def)\s+(?:\S+\.)?" + re.escape(n) + r"\b.*?(?::=\s*by|where|\n\n)", txt, re.M | re.S)
            print(m.group(0) if m else f"  [NOT FOUND BY HELPER] {n}: {e}")
        print("---")

# Also check moment_four_not_radial proof in A2Design.lean for |x|^2=8, 360, 576, and RealZeros for |tau(n)| <= 6/5 n^6, and neg_ctrl_card_coxeterNumber & g_recurrence_control
a2 = (REPO / "dualscale/lean/DualScale/Elenchus/Autoresearch/A2Design.lean").read_text()
idx = a2.find("moment_four_not_radial")
print("=== A2Design moment_four_not_radial snippet ===")
print(a2[max(0, idx-100):idx+900])

for extra_name in ["g_recurrence_control", "neg_ctrl_card_coxeterNumber", "threshold_between"]:
    for root in [REPO / "dualscale/lean", REPO / "dualscale/lean-niemeier"]:
        for fp in sorted(root.rglob("*.lean")):
            if {".lake", "lake-packages"} & set(fp.parts) or fp.name.startswith("verify_"):
                continue
            t = fp.read_text()
            m = re.search(r"^(?:theorem|lemma)\s+" + re.escape(extra_name) + r"\b.*?(:=)", t, re.M | re.S)
            if m:
                print(f"=== {fp.relative_to(REPO)}: {extra_name} ===")
                print(m.group(0))

rz = (REPO / "dualscale/lean-niemeier/Niemeier/RealZeros.lean").read_text()
print("=== RealZeros.lean header (first 55 lines) ===")
print("\n".join(rz.splitlines()[:55]))
