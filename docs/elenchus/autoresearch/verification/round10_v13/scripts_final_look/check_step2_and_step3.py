#!/usr/bin/env python3
"""Independent verification script for Steps 2 and 3 of the final pre-publication review (commit 7364a88).

No tracked file is modified; no network call is made.
"""
from __future__ import annotations

import cmath
import json
import math
import re
import sys
from collections import Counter
from fractions import Fraction
from pathlib import Path

REPO = Path("/mnt/data/xdev-cache/agora-wt/agy/SocrateAI-Scientific-RajMathRecovery/final-look-v13")
OUT = Path("/mnt/data/xdev-cache/agora-wt/agy-final-look-v13-out")
EXP = REPO / "docs" / "elenchus" / "autoresearch" / "experiments"
sys.path.insert(0, str(EXP))

from round5_lib import primes_upto  # noqa: E402
from round6_lib import RI, zeta_and_deriv  # noqa: E402
from round10_lib import lchi4_iv, npow, ratio_coeffs, zeta_iv  # noqa: E402


def zeta_complex(s: complex, N: int = 16) -> complex:
    """Euler-Maclaurin analytic continuation of Riemann zeta(s) to Re s > -15 (s != 1)."""
    try:
        import mpmath as mp
        mp.mp.dps = 35
        return complex(mp.zeta(mp.mpc(s.real, s.imag)))
    except ImportError:
        from round5_lib import bernoulli
        B = bernoulli(20)
        if abs(s - 1.0) < 1e-13:
            raise ValueError("pole at s = 1")
        tot = sum(n ** (-s) for n in range(1, N))
        tot += (N ** (1.0 - s)) / (s - 1.0) + 0.5 * (N ** (-s))
        for k in range(1, 10):
            two_k = 2 * k
            bk = float(B[two_k])
            poch = 1.0 + 0.0j
            for m in range(two_k - 1):
                poch *= (s + m)
            tot += (bk / math.factorial(two_k)) * poch * (N ** (-s - two_k + 1))
        return tot


def check_e8_zeros() -> dict:
    """Verify every clause of the new E8 zeros sentence in round10.tex:64-70."""
    def F118(s: complex) -> complex:
        return -16.0 * (1.0 - 2.0 ** (4.0 - s)) * zeta_complex(s) * zeta_complex(s - 3.0)

    def F119(s: complex) -> complex:
        return 16.0 * (1.0 - 2.0 ** (1.0 - s)) * (1.0 - 2.0 ** (4.0 - s)) * zeta_complex(s) * zeta_complex(s - 3.0)

    eps = 1e-8
    # 1. s = 4 pole-zero cancellation
    f118_4 = F118(4.0 + eps)
    f119_4 = F119(4.0 + eps)
    exact_118_4 = -16.0 * math.log(2.0) * (math.pi ** 4 / 90.0)
    exact_119_4 = 14.0 * math.log(2.0) * (math.pi ** 4 / 90.0)

    # 2. s = 1 pole-zero cancellation
    e1 = 1e-5
    f118_1 = (F118(1.0 + e1) + F118(1.0 - e1)) / 2.0
    f119_1_val = (F119(1.0 + e1) + F119(1.0 - e1)) / 2.0
    f119_1_deriv = (F119(1.0 + e1) - F119(1.0 - e1)) / (2.0 * e1)
    exact_118_1 = -28.0 * zeta_complex(3.0).real / (math.pi ** 2)
    exact_119_1_deriv = math.log(2.0) * (+28.0 * zeta_complex(3.0).real / (math.pi ** 2))

    # 3. Trivial zeros at ALL negative integers s = -1..-6 via exact Bernoulli formula zeta(-k) = -B_{k+1}/(k+1) for k >= 1, zeta(0) = -1/2
    from round5_lib import bernoulli
    B = bernoulli(20)
    def zeta_neg_int(m: int) -> Fraction:
        assert m <= 0
        if m == 0:
            return Fraction(-1, 2)
        k = -m
        if k % 2 == 0:
            return Fraction(0)
        return -B[k + 1] / (k + 1)

    neg_ints = {}
    for m in range(-6, 0):
        z_s = zeta_neg_int(m)
        z_sm3 = zeta_neg_int(m - 3)
        v118 = -16 * (1 - 2 ** (4 - m)) * z_s * z_sm3
        v119 = 16 * (1 - 2 ** (1 - m)) * (1 - 2 ** (4 - m)) * z_s * z_sm3
        neg_ints[str(m)] = {"F118": float(abs(v118)), "F119": float(abs(v119)), "zeta_s": str(z_s), "zeta_s_minus_3": str(z_sm3)}
    non_zeros = {}
    for m in (0, 2, 3):
        non_zeros[str(m)] = {"F118": F118(float(m)).real, "F119": F119(float(m)).real}

    # 4. Points 4 + 2*pi*i*k/log 2 (k != 0) and 1 + 2*pi*i*k/log 2 (k != 0)
    line4 = {}
    line1 = {}
    for k in (-2, -1, 1, 2):
        s4 = 4.0 + 2.0j * math.pi * k / math.log(2.0)
        s1 = 1.0 + 2.0j * math.pi * k / math.log(2.0)
        line4[str(k)] = {"F118": abs(F118(s4)), "F119": abs(F119(s4))}
        line1[str(k)] = {"F118": abs(F118(s1)), "F119": abs(F119(s1))}

    # 5. First non-trivial zeta zero in both strips
    gamma1 = 14.134725141734693790
    nt_strip1 = {"F118": abs(F118(0.5 + 1j * gamma1)), "F119": abs(F119(0.5 + 1j * gamma1))}
    nt_strip2 = {"F118": abs(F118(3.5 + 1j * gamma1)), "F119": abs(F119(3.5 + 1j * gamma1))}

    return {
        "s_eq_4_nonzero_both": abs(f118_4 - exact_118_4) < 1e-6 and abs(f119_4 - exact_119_4) < 1e-6,
        "F118_at_4": f118_4.real,
        "F119_at_4": f119_4.real,
        "s_eq_1_H118_nonzero_H119_simple_zero": (
            abs(f118_1 - exact_118_1) < 1e-6
            and abs(f119_1_val) < 1e-7
            and abs(f119_1_deriv - exact_119_1_deriv) < 1e-4
        ),
        "F118_at_1": f118_1.real,
        "F119_deriv_at_1": f119_1_deriv.real,
        "all_negative_integers_are_zeros": all(
            v["F118"] < 1e-11 and v["F119"] < 1e-11 for v in neg_ints.values()
        ),
        "s_0_2_3_nonzero": all(
            abs(v["F118"]) > 0.05 and abs(v["F119"]) > 0.05 for v in non_zeros.values()
        ),
        "line4_k_ne_0_zeros_both": all(
            v["F118"] < 1e-10 and v["F119"] < 1e-10 for v in line4.values()
        ),
        "line1_k_ne_0_zeros_H119_only": all(
            v["F118"] > 0.1 and v["F119"] < 1e-10 for v in line1.values()
        ),
        "nontrivial_strips_zeros_both": (
            nt_strip1["F118"] < 1e-9 and nt_strip1["F119"] < 1e-9
            and nt_strip2["F118"] < 1e-9 and nt_strip2["F119"] < 1e-9
        ),
    }


def check_majorants_monotonicity() -> dict:
    """Verify circle-max proof (24x^2 - 6 <= 0) and Euler-factor monotonicity in p^(-sigma)."""
    # 1. Check derivative identity d/dc [(1 - 8xc + 16x^2)/(1 - 2xc + x^2)] = x(24x^2 - 6)/(1 - 2xc + x^2)^2
    ident_ok = True
    for x_num in range(1, 51):
        x = Fraction(x_num, 100)  # 0.01 .. 0.50
        # Compare value at c1 < c2 in [-1, 1]
        for c1, c2 in [(Fraction(-1), Fraction(-1, 2)), (Fraction(-1, 2), Fraction(0)), (Fraction(0), Fraction(1))]:
            v1 = (1 - 8 * x * c1 + 16 * x * x) / (1 - 2 * x * c1 + x * x)
            v2 = (1 - 8 * x * c2 + 16 * x * x) / (1 - 2 * x * c2 + x * x)
            if x < Fraction(1, 2):
                if not (v1 > v2):
                    ident_ok = False
            else:  # x == 1/2: 24*(1/4) - 6 == 0 -> constant 4
                if not (v1 == v2 == Fraction(4)):
                    ident_ok = False

    # 2. Check Euler factors increase with y = p^(-sigma)
    # p = 2: F2_1(x) = 2x^2(1+4x)/(1+x) on (0, 1/2], F2_0(x) = (1+4x)/(1+x) on (0, 1/2]
    p2_inc = True
    for i in range(1, 50):
        x1, x2 = Fraction(i, 100), Fraction(i + 1, 100)
        f1_a = 2 * x1 * x1 * (1 + 4 * x1) / (1 + x1)
        f1_b = 2 * x2 * x2 * (1 + 4 * x2) / (1 + x2)
        f0_a = (1 + 4 * x1) / (1 + x1)
        f0_b = (1 + 4 * x2) / (1 + x2)
        if not (0 < f1_a < f1_b and 0 < f0_a < f0_b):
            p2_inc = False

    # p = 3 mod 4: check exact Taylor formula for h_p(y) and g_p(y) against ratio_coeffs
    p3_taylor_positive = True
    for p in primes_upto(200):
        if p % 4 != 3:
            continue
        hp_c = ratio_coeffs([1, p + 1, p], [1, -(p + 1), p], 25)
        gp_c = ratio_coeffs([1, p * p - 1, -p * p], [1, 1 - p * p, -p * p], 25)
        hp_formula = [1] + [2 * (p + 1) * (p ** n - 1) // (p - 1) for n in range(1, 25)]
        gp_formula = [1] + [2 * (p * p - 1) * (p ** (2 * n) - ((-1) ** n)) // (p * p + 1) for n in range(1, 25)]
        if hp_c != hp_formula or gp_c != gp_formula:
            p3_taylor_positive = False
        if not (all(c > 0 for c in hp_c) and all(c > 0 for c in gp_c)):
            p3_taylor_positive = False

    # 3. Check display-float rounding error vs 1e-9 margin in sharper_factor_at_2.py
    def M1_ri(s: Fraction) -> RI:
        x = npow(2, s)
        one = RI.of(1)
        return x * x * 2 * (one + x * 4) * (one - x * 2) * zeta_iv(s) * zeta_iv(s - 1) / (lchi4_iv(s) * lchi4_iv(s - 1))

    def M0_ri(s: Fraction) -> RI:
        x = npow(2, s)
        one = RI.of(1)
        return ((one + x * 4) * (one - x * 4) / ((one - x) * (one - x))) * zeta_iv(s - 2) * lchi4_iv(s) / (zeta_iv(s) * lchi4_iv(s - 2))

    m1_22 = M1_ri(Fraction(22, 10))
    m0_33 = M0_ri(Fraction(33, 10))
    h125 = json.loads((REPO / "docs/elenchus/autoresearch/results/H125.json").read_text())
    h126 = json.loads((REPO / "docs/elenchus/autoresearch/results/H126.json").read_text())
    disp_125_hi = Fraction(h125["run_detail"]["M_1(2.15), M_1(2.2), M_1(2.3), M_1(2.4) (display of the enclosures)"][1][1])
    disp_126_hi = Fraction(h126["run_detail"]["M_0(3.3), M_0(3.35), M_0(3.4), M_0(3.45) (display of the enclosures)"][0][1])
    true_125_hi = Fraction(m1_22.hi, 1 << 128)
    true_126_hi = Fraction(m0_33.hi, 1 << 128)

    return {
        "circle_square_nonincreasing_0_lt_x_le_half": ident_ok,
        "p2_factors_strictly_increasing_in_x": p2_inc,
        "p3mod4_all_taylor_coeffs_strictly_positive_exact_formula": p3_taylor_positive,
        "float_display_plus_1e9_strictly_dominates_true_RI_hi": (
            disp_125_hi + Fraction(1, 10 ** 9) > true_125_hi
            and disp_126_hi + Fraction(1, 10 ** 9) > true_126_hi
        ),
        "max_float_rounding_gap": float(max(abs(disp_125_hi - true_125_hi), abs(disp_126_hi - true_126_hi))),
    }


def check_two_layer_eleven() -> dict:
    """Verify the two-layer rule partition on the 11 sums of H123.json."""
    h123 = json.loads((REPO / "docs/elenchus/autoresearch/results/H123.json").read_text())
    cases = h123["run_detail"]["cases"]
    mismatches = []
    for name, c in cases.items():
        p = c["p"]
        n1, n2 = c["first two layers (n1, n2)"]
        ratio = Fraction(n2, n1)
        # Check if ratio is p^k for k >= 1
        k = 0
        val = 1
        while val < ratio and ratio.denominator == 1:
            val *= p
            k += 1
        is_pow_p = (Fraction(val) == ratio and k >= 1)
        a1, a2 = int(c["a(n1), a(n2)"][0]), int(c["a(n1), a(n2)"][1])
        nz_N = [v for v in c["N (coefficients in X)"] if v != 0]
        signs_match = (a1 > 0) == (nz_N[0] > 0) and (a2 > 0) == (nz_N[1] > 0)
        predicted_exact = is_pow_p and signs_match
        if predicted_exact != c["agree"]:
            mismatches.append((name, predicted_exact, c["agree"]))
    return {"total_cases": len(cases), "partition_mismatches": mismatches}


def check_metadata_and_register() -> dict:
    """Check all counts, DOIs, and simulated zenodo_draft.py output for Step 3."""
    sys.path.insert(0, str(REPO / "docs/elenchus/autoresearch/register"))
    import make_register as reg
    rows = reg.load()
    results_dir = REPO / "docs/elenchus/autoresearch/results"
    results = [json.loads(p.read_text(encoding="utf-8")) for p in sorted(results_dir.glob("H*.json"))]
    status_counts = Counter(r["status"] for r in rows)
    rounds = sorted({int(r["round"]) for r in rows})
    r1_8 = [r for r in rows if int(r["id"][1:]) <= 88]
    r1_8_counts = Counter(r["status"] for r in r1_8)
    levels_all = Counter(reg.LEVEL_OF[r["id"]][0] for r in rows if r["status"] == "keep")

    # Simulate zenodo_draft.py expansion on paper_principles/zenodo.json + verification.json
    pp_dir = REPO / "docs/elenchus/autoresearch/paper_principles"
    z_pp = json.loads((pp_dir / "zenodo.json").read_text(encoding="utf-8"))["metadata"]
    ver = json.loads((pp_dir / "verification.json").read_text(encoding="utf-8"))
    p_pp = json.loads((pp_dir / "paper.json").read_text(encoding="utf-8"))

    sentence = (
        f"A model of another family ({ver['model']}) read this text and the files it quotes and returned "
        f"the verdict {ver['verdict']} with {len(ver['findings'])} findings; the PDF lists them with what "
        "was done with each."
    )
    if ver.get("second_look"):
        sentence += " " + ver["second_look"]
    note = f"Cross-family reading: {ver['model']}, verdict {ver['verdict']}, {len(ver['findings'])} findings."
    esc = sentence.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    desc_filled = z_pp["description"].replace("VERIFICATION_SENTENCE", esc)
    notes_filled = z_pp["notes"].replace("VERIFICATION_NOTE", note)

    # Check straight escaped quotes in verification.json finding/action text
    straight_quotes_in_ver = [
        (i, k, f[k])
        for i, f in enumerate(ver["findings"], 1)
        for k in ("finding", "action")
        if '"' in f[k]
    ]

    # Check open items count in main.tex
    tex_text = (pp_dir / "main.tex").read_text(encoding="utf-8")
    open_table = tex_text[:tex_text.index("\\label{tab:open}")]
    open_table = open_table[open_table.rindex("\\begin{longtable}"):]
    n_open = len(re.findall(r"^O\d+b? &", open_table, re.M))

    # Check round10 known statements that are NOT literature findings
    r10_known_notes = {
        r["id"]: r.get("novelty_search", "")
        for r in results
        if r.get("round") == 10 and r.get("status") == "known"
    }

    return {
        "total_hypotheses": len(rows),
        "raw_json_count": len(results),
        "rounds": rounds,
        "status_counts_all_143": dict(status_counts),
        "kept_levels_all_42": dict(levels_all),
        "status_counts_H01_H88": dict(r1_8_counts),
        "open_table_O_remaining": n_open,
        "pp_version_matches": p_pp["paper_version"] == z_pp["version"] == "1.3",
        "pp_doi": p_pp["doi"],
        "straight_quotes_in_verification_json": straight_quotes_in_ver,
        "simulated_VERIFICATION_SENTENCE": sentence,
        "simulated_VERIFICATION_NOTE": note,
        "zenodo_pp_says_65_found_in_the_literature": "65 found in the literature" in desc_filled,
        "zenodo_pp_claims_reading_covered_this_text": "read this text and the files it quotes and returned the verdict REJECT with 16 findings" in sentence,
        "r10_known_non_literature_examples": {
            k: v[:120] for k, v in r10_known_notes.items() if k in ("H110", "H114", "H116", "H117", "H127", "H130")
        },
    }


def main() -> int:
    report = {
        "e8_zeros": check_e8_zeros(),
        "majorants_monotonicity": check_majorants_monotonicity(),
        "two_layer_eleven": check_two_layer_eleven(),
        "metadata_and_register": check_metadata_and_register(),
    }
    out_path = OUT / "step2_3_checks.json"
    out_path.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
