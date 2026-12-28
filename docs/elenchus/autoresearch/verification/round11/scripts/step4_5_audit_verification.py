#!/usr/bin/env python3
"""Steps 4 & 5: Exact computational verification of all textual, counting, register,
and proposal-design findings."""
import json
import pathlib
import sys

REPO = pathlib.Path("/mnt/data/xdev-cache/agora-wt/agy/SocrateAI-Scientific-RajMathRecovery/round11-reading")
OUT = pathlib.Path("/mnt/data/xdev-cache/agora-wt/agy-round11-out")
sys.path.insert(0, str(REPO / "scripts"))
sys.path.insert(0, str(REPO / "docs/elenchus/autoresearch/experiments"))

import rama_search as rs  # noqa: E402
from round11_lib import add, inverse, mul, poch, shift, theta_f  # noqa: E402
from r11_page50 import FORMULAS, numerator  # noqa: E402


def ternary(s: list[int]) -> bool:
    return all(abs(c) <= 1 for c in s)


def check_h148_variants() -> dict:
    seqs = json.loads((REPO / "docs/elenchus/lost_notebook/sequences.json").read_text(encoding="utf-8"))
    near50 = ["p050-07", "p050-08", "p050-09", "p050-12", "p050-14"]

    # Variant 1: Literal frozen Statement (c): c[0] == 1, full 40 coefficients
    tried_lit, acc_lit = 0, []
    # Variant 2: H148.json status_note wording: c[0] in (1, -1), full 40 coefficients
    tried_pm1_c0, acc_pm1_c0 = 0, []
    # Variant 3: h148.py actual code: strip leading zeros, abs(body[0]) == 1, len(body) coefficients
    tried_code, acc_code = 0, []
    shifted_in_code = []
    non40_in_code = []

    for s in seqs.values():
        if s.get("param") or s.get("trivial"):
            continue
        c = s["coeffs"]
        sid = s["ids"][0]
        if c and c[0] == 1:
            tried_lit += 1
            if ternary(mul(c, poch(1, 1, len(c)), len(c))):
                acc_lit.append(sid)
        if c and abs(c[0]) == 1:
            tried_pm1_c0 += 1
            if ternary(mul(c, poch(1, 1, len(c)), len(c))):
                acc_pm1_c0.append(sid)
        nz = [i for i, x in enumerate(c) if x]
        if not nz:
            continue
        body = c[nz[0]:]
        if abs(body[0]) != 1:
            continue
        tried_code += 1
        if nz[0] > 0:
            shifted_in_code.append((sid, nz[0], len(body)))
        if len(c) != 40:
            non40_in_code.append((sid, len(c)))
        if ternary(mul(body, poch(1, 1, len(body)), len(body))):
            acc_code.append(sid)

    checked_further_ids = {f"p050-{i:02d}" for i in range(5, 15)} | {f"p054-{i}" for i in range(20, 24)}
    in_acc_checked_further = sorted(x for x in acc_code if x in checked_further_ids)
    in_acc_not_checked_further = sorted(x for x in acc_code if x not in checked_further_ids)

    return {
        "literal_c0_eq_1": {
            "tried": tried_lit,
            "accepted_count": len(acc_lit),
            "near50_accepted": [n for n in near50 if n in acc_lit],
        },
        "c0_in_pm1_no_shift": {
            "tried": tried_pm1_c0,
            "accepted_count": len(acc_pm1_c0),
            "near50_accepted": [n for n in near50 if n in acc_pm1_c0],
        },
        "h148_py_actual_leading_nonzero_pm1": {
            "tried": tried_code,
            "accepted_count": len(acc_code),
            "near50_accepted": [n for n in near50 if n in acc_code],
            "count_with_c0_eq_0_shifted": len(shifted_in_code),
            "count_with_raw_len_ne_40": len(non40_in_code),
            "non40_examples": non40_in_code[:10],
        },
        "checked_further_audit": {
            "total_accepted": len(acc_code),
            "checked_further_count": len(in_acc_checked_further),
            "checked_further_ids": in_acc_checked_further,
            "not_checked_further_count": len(in_acc_not_checked_further),
            "not_checked_further_ids": in_acc_not_checked_further,
        },
    }


def check_corrections_numerators_vs_components() -> dict:
    """Test whether f(-x) * numerator is ternary for page-50 numerators (CORRECTIONS.md line 33 wording)."""
    M = 60
    f1 = poch(1, 1, M)
    out = {}
    for (s, k), form in FORMULAS.items():
        num = numerator(form, M)
        fx_times_num = mul(f1, num, M)
        first_non_ternary = next(((i, v) for i, v in enumerate(fx_times_num) if abs(v) > 1), None)
        out[f"{s}_(5m+{k})"] = {
            "numerator_is_ternary": ternary(num),
            "fx_times_numerator_is_ternary": ternary(fx_times_num),
            "first_coeff_outside_ternary_in_fx_times_num": first_non_ternary,
        }
    return out


def check_page54_quintuple_and_p2() -> dict:
    """Verify exact positive-sign f(+x^a, +x^b) - x^e f(+x^c, +x^d) representation of (x;x)_inf * page54 sums,
    and prove no 2-term negative-sign ±x^e1 f(-x^a1, -x^b1) ± x^e2 f(-x^a2, -x^b2) form exists for p054-20."""
    N = 400
    f1 = poch(1, 1, N)

    def page54_lhs(expo, den):
        out = [0] * N
        k = 0
        while expo(k) < N:
            out = add(out, shift(inverse(poch(1, 1, N, den(k)), N), expo(k), N), n=N)
            k += 1
        return out

    # Quintuple product formula:
    # (-z, -Q/z, Q; Q)_inf (z*Q, Q/z; Q^2)_inf = sum_{k in Z} Q^(3k^2/2) * ...
    # With Q = x^10 and z = -x^r (r in {1, 2, 3, 4}):
    # (x^r, x^(10-r), x^10; x^10)_inf (x^(10+r), x^(10-r)_? wait: z*Q = -x^(10+r) -> (1 - z Q^(2j+1)) = (1 + x^(10+r + 20j))?
    # Let's directly verify f(+x^a1, +x^b1) - x^e f(+x^a2, +x^b2) against f(-x) * LHS!
    # Recall sum_{k in Z} x^(15 k^2 + c k) = f(x^(15+c), x^(15-c)) because a*k(k+1)/2 + b*k(k-1)/2 = ((a+b)/2)k^2 + ((a-b)/2)k!
    # Wait: for c = 11, 15 - 11 = 4, 15 + 11 = 26 -> f(x^26, x^4)!
    # What if c > 15, e.g. 15k^2 + 17k + 4? Shift k -> k + 1: 15(k+1)^2 - 13(k+1)? Wait: 15(k^2+2k+1) - 13k - 13 + ...
    # Let's inspect the exact nonzero terms of f(-x) * LHS for all 4 page-54 sums!
    specs = {
        "p054-20": (lambda k: k * k, lambda k: 2 * k, (16, 14), 2, (26, 4)),
        "p054-21": (lambda k: k * (k + 1), lambda k: 2 * k + 1, (17, 13), 1, (23, 7)),
        "p054-22": (lambda k: k * (k + 1), lambda k: 2 * k, (19, 11), 1, (21, 9)),
        "p054-23": (lambda k: k * (k + 2), lambda k: 2 * k + 1, (18, 12), 2, (24, 6)),
    }
    res = {}
    for name, (efn, dfn, (a1, b1), sh, (a2, b2)) in specs.items():
        s = page54_lhs(efn, dfn)
        num = mul(f1, s, N)
        pos_theta_diff = add(theta_f(a1, b1, N, +1, +1), shift(theta_f(a2, b2, N, +1, +1), sh, N), n=N, signs=(1, -1))
        nz_terms = [(i, num[i]) for i in range(60) if num[i] != 0]
        res[name] = {
            "matches_pos_theta_diff_to_400": (num == pos_theta_diff),
            "formula": f"f(+x^{a1}, +x^{b1}) - x^{sh} f(+x^{a2}, +x^{b2})",
            "first_nonzero_terms": nz_terms[:8],
        }

    # Can p054-20 numerator (1 - x^2 - x^6 + x^14 + x^16 - x^28 - x^38 + ...) be written as
    # s1 * x^e1 * f(-x^a1, -x^b1) + s2 * x^e2 * f(-x^a2, -x^b2) for ANY e1,e2 >= 0, a1,b1,a2,b2 >= 1, s1,s2 in {-1,0,1}?
    # Let's do an exhaustive exact check on x^0..x^45!
    M_chk = 45
    target = mul(poch(1, 1, M_chk), page54_lhs(lambda k: k * k, lambda k: 2 * k)[:M_chk], M_chk)
    found_neg_theta = False
    # Without loss of generality e1 == 0 and s1 == 1 (unless s2*x^e2 contributes x^0, i.e. e2==0; if both e1=e2=0, constant term is s1+s2 != 1 unless one is 0)
    # Test single f(-x^a, -x^b): starts 1 - x^a - x^b + x^(3a+b)... If a=2, b=6, 3a+b = 12 (not 14)!
    for e1 in range(M_chk):
        if e1 > 0:
            continue
        for s1 in (-1, 1):
            for a1 in range(1, M_chk + 5):
                for b1 in range(a1, M_chk + 5):
                    t1 = [s1 * v for v in theta_f(a1, b1, M_chk, -1, -1)]
                    rem = [target[i] - t1[i] for i in range(M_chk)]
                    if all(v == 0 for v in rem):
                        found_neg_theta = True
                    nz_rem = [i for i, v in enumerate(rem) if v != 0]
                    if not nz_rem:
                        continue
                    e2 = nz_rem[0]
                    s2 = rem[e2]
                    if abs(s2) != 1:
                        continue
                    # In s2 * x^e2 * (1 - x^a2 - x^b2 + ...), the next negative/opposite-sign terms are at e2+a2, e2+b2
                    opp = [i - e2 for i in nz_rem[1:] if rem[i] == -s2]
                    for idx_a in range(len(opp)):
                        a2 = opp[idx_a]
                        for b2 in opp[idx_a:] + [M_chk + 1]:
                            t2 = [s2 * v for v in shift(theta_f(a2, b2, M_chk, -1, -1), e2, M_chk)]
                            if rem == t2:
                                found_neg_theta = True
    res["p054_20_representable_as_two_neg_sign_thetas"] = found_neg_theta
    return res


def check_p1_and_p2_thresholds() -> dict:
    """Verify exact minimum term count for RAMA on period-20 (d=1) and page-22 (d=2, P=10),
    and check 40-term visibility of page-50 parameters."""
    N = 100
    # Build p054-20 and p022-03 to 100 terms
    p54 = [0] * N
    k = 0
    while k * k < N:
        p54 = add(p54, shift(inverse(poch(1, 1, N, 2 * k), N), k * k, N), n=N)
        k += 1

    # p022-03
    psi2 = [0] * N
    m = 0
    while m * (m + 1) < N:
        psi2[m * (m + 1)] += 1
        m += 1
    p22_03 = mul(psi2, inverse(mul(poch(4, 20, N), poch(16, 20, N), N), N), N)

    min_len_p54_20 = next(L for L in range(20, N + 1) if rs.search(p54[:L], max_period=20)[0] is not None)
    at_46_p54_20 = rs.search(p54[:46], max_period=20)[0] is not None
    min_len_p22_03_p12 = next(L for L in range(20, N + 1) if rs.search(p22_03[:L], max_period=12)[0] is not None)

    # Visibility of page-50 exponents below x^40 (accounting for outer shift xp: ledger has 40 terms x^0..x^39,
    # so body has 40 - xp terms, meaning numerator exponents < 40 - xp are visible)
    p50_vis = {}
    for (s, k), (sg, xp, (a1, b1), e2, s2, (a2, b2)) in FORMULAS.items():
        horizon = 40 - xp
        p50_vis[f"{s}_(5m+{k})"] = {
            "horizon_after_shift": horizon,
            "exponents_needed": {"a1": a1, "b1": b1, "e2": e2, "e2+a2": e2 + a2, "e2+b2": e2 + b2},
            "b1_visible_in_40": (b1 < horizon),
            "e2_plus_b2_visible_in_40": (e2 + b2 < horizon),
        }

    return {
        "p054_20_period_20_found_at_2P_plus_6_eq_46": at_46_p54_20,
        "p054_20_exact_min_terms_needed": min_len_p54_20,
        "formula_3P_plus_4_at_P20": 3 * 20 + 4,
        "p022_03_exact_min_q_terms_needed_at_max_period_12": min_len_p22_03_p12,
        "page50_40term_visibility": p50_vis,
    }


def main() -> None:
    report = {
        "h148_variants": check_h148_variants(),
        "corrections_numerators_vs_components": check_corrections_numerators_vs_components(),
        "page54_quintuple_and_p2": check_page54_quintuple_and_p2(),
        "p1_and_p2_thresholds": check_p1_and_p2_thresholds(),
    }
    out_path = OUT / "step4_5_audit_verification.json"
    out_path.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
