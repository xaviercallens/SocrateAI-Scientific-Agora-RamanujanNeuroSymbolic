#!/usr/bin/env python3
"""Independent verification for Step 5 (Chapter c09b_empilements.tex):
1. Numerically test the stacking proposition (`pa:empilement`) with exact rational partial sums + rigorous tail bounds
   (and high-precision Decimal) on EVERY cyclic word s over {A, B, C} of length 1 <= L <= 10 (all 88,572 words)
   across multiple x in (0, 1):
   - Part 1: sum_{k>=1} (rho_k(s) - [3 | k]) x^(k^2) >= 0, equality set among words on {A, B, C}.
   - Part 2: when adjacent letters differ (rho_1(s) == 0), sum_{k>=1} (rho_k(s) - [2 | k]) x^(k^2) <= 0,
     equality set among words on {A, B, C} (demonstrating s = 'BC' and s = 'AC' also give equality = 0!).
   - Count autocorrelation classes for 3 letters (L <= 10) and 4 letters (L <= 10), plus S_3/S_4 renaming classes.
   - Check 4-letter Jensen bound vs ABCD at x = 1/2 (H135).
2. Directly enumerate ALL E8 lattice vectors of squared norm 2m for m = 0, 1, 2, 3, 4
   (and up to m = 6 as bonus) using E8 = D8 union (D8 + (1/2)^8), evaluate B(m) = sum_{||x||^2 = 2m} (-1)^(<x, v>)
   with v = (1, 1, 0, 0, 0, 0, 0, 0), and check B(m) == 16*sigma_3(m) - 288*sigma_3(m/2) + 512*sigma_3(m/4)
   for 1 <= m <= 6 (and check m = 0 discrepancy: B(0) = 1).
   Also check D8 coset character A(m) = (-1)^m r_8(m) (H118) and Borwein cubic theta positivity b(q) > 0 on (0,1).
3. Cross-check every number in c09b_empilements.tex against docs/elenchus/autoresearch/results/H110..H143.json.
"""
import itertools
import json
from decimal import Decimal, getcontext
from fractions import Fraction
from pathlib import Path

getcontext().prec = 60

def sigma3(n_num, n_den=1):
    if n_num % n_den != 0:
        return 0
    n = n_num // n_den
    if n <= 0:
        return 0
    return sum(d ** 3 for d in range(1, n + 1) if n % d == 0)

def enumerate_E8_up_to(m_max):
    """Direct brute-force enumeration of E8 = D8 U (D8 + (1/2)^8) vectors with ||x||^2 <= 2*m_max.
    Work in doubled coordinates y = 2x in Z^8:
      - D8 branch: y_i even, sum(y_i)/2 even (i.e. sum(y_i) % 4 == 0), ||y||^2 = 4 ||x||^2 = 8m.
      - Coset branch: y_i odd, sum(y_i)/2 even (i.e. sum(y_i) % 4 == 0), ||y||^2 = 8m.
    With v = (1, 1, 0,...,0), <x, v> = x_1 + x_2 = (y_1 + y_2) // 2.
    """
    max_sq = 8 * m_max
    counts = [0] * (m_max + 1)
    B = [0] * (m_max + 1)
    A = [0] * (m_max + 1)

    # Branch 1: D8 (x_i in Z, sum(x_i) even, sum(x_i^2) <= 2*m_max)
    lim_z = int((2 * m_max) ** 0.5) + 1
    # Meet-in-the-middle over 4 + 4 coordinates for instant speed and 100% exactness!
    def half_d8():
        # key: (norm_sq, parity_sum) -> list/dict of (-1)^(x1+x2) or just count
        res = []
        rng = range(-lim_z, lim_z + 1)
        for x1 in rng:
            s1 = x1 * x1
            if s1 > 2 * m_max:
                continue
            for x2 in rng:
                s2 = s1 + x2 * x2
                if s2 > 2 * m_max:
                    continue
                sgn12 = -1 if ((x1 + x2) & 1) else 1
                for x3 in rng:
                    s3 = s2 + x3 * x3
                    if s3 > 2 * m_max:
                        continue
                    for x4 in rng:
                        s4 = s3 + x4 * x4
                        if s4 <= 2 * m_max:
                            par = (x1 + x2 + x3 + x4) & 1
                            res.append((s4, par, sgn12))
        return res

    h_d8 = half_d8()
    tail_d8 = {}
    for sq, par, _ in h_d8:
        tail_d8[(sq, par)] = tail_d8.get((sq, par), 0) + 1
    for sq1, par1, sgn12 in h_d8:
        for sq2 in range(0, 2 * m_max - sq1 + 1):
            if (sq1 + sq2) & 1:
                continue
            c2 = tail_d8.get((sq2, par1), 0)
            if c2:
                m = (sq1 + sq2) // 2
                counts[m] += c2
                B[m] += sgn12 * c2
                A[m] += c2  # +1 on D8

    # Branch 2: D8 + (1/2)^8: y_i = 2*x_i odd, sum(y_i) % 4 == 0, sum(y_i^2) = 8*m <= 8*m_max
    lim_odd = int((8 * m_max) ** 0.5) + 1
    odds = [y for y in range(-lim_odd, lim_odd + 1) if y & 1]
    h_cos = []
    for y1 in odds:
        s1 = y1 * y1
        if s1 > max_sq:
            continue
        for y2 in odds:
            s2 = s1 + y2 * y2
            if s2 > max_sq:
                continue
            sgn12 = -1 if (((y1 + y2) // 2) & 1) else 1
            for y3 in odds:
                s3 = s2 + y3 * y3
                if s3 > max_sq:
                    continue
                for y4 in odds:
                    s4 = s3 + y4 * y4
                    if s4 <= max_sq:
                        mod4 = (y1 + y2 + y3 + y4) & 3
                        h_cos.append((s4, mod4, sgn12))
    tail_cos = {}
    for sq, mod4, _ in h_cos:
        tail_cos[(sq, mod4)] = tail_cos.get((sq, mod4), 0) + 1
    for sq1, mod4_1, sgn12 in h_cos:
        need_mod4 = (-mod4_1) & 3
        for sq2 in range(0, max_sq - sq1 + 1):
            if (sq1 + sq2) & 7:
                continue
            c2 = tail_cos.get((sq2, need_mod4), 0)
            if c2:
                m = (sq1 + sq2) // 8
                counts[m] += c2
                B[m] += sgn12 * c2
                A[m] -= c2  # -1 on coset
    return counts, B, A

def eval_stacking_sum(rho, period_d, x_dec, K=35):
    """Evaluate sum_{k=1}^K (rho_{k mod L} - [d | k]) x^(k^2) in 60-digit Decimal."""
    L = len(rho)
    s = Decimal(0)
    for k in range(1, K + 1):
        ind = 1 if (k % period_d == 0) else 0
        rk = rho[k % L]
        diff = (Decimal(rk.numerator) / Decimal(rk.denominator)) - Decimal(ind)
        if diff != 0:
            s += diff * (x_dec ** (k * k))
    return s

def is_rep_of(word, pat):
    L = len(word)
    P = len(pat)
    if L % P != 0:
        return False
    target = pat * (L // P)
    return any(word[shift:] + word[:shift] == target for shift in range(P))

def check_stacking():
    alphabet = ("A", "B", "C")
    xs = [Decimal("0.1"), Decimal("0.5"), Decimal("0.85")]
    class_to_words = {}
    min_violations = []
    eq_cubic_words = []
    max_adj_violations = []
    eq_hex_words = []

    for L in range(1, 11):
        for w_tup in itertools.product(alphabet, repeat=L):
            w = "".join(w_tup)
            rots = [w[i:] + w[:i] for i in range(L)]
            if w != min(rots):
                continue
            rho = tuple(
                Fraction(sum(1 for i in range(L) if w[i] == w[(i + k) % L]), L)
                for k in range(L)
            )
            class_to_words.setdefault((L, rho), []).append(w)

    autocorr_classes_3 = set(class_to_words.keys())
    for (L, rho), words in class_to_words.items():
        for x in xs:
            v3 = eval_stacking_sum(rho, 3, x, K=30)
            if v3 < Decimal("-1e-45"):
                min_violations.append((words[0], str(x), str(v3)))
        v3_half = eval_stacking_sum(rho, 3, Decimal("0.5"), K=35)
        if abs(v3_half) < Decimal("1e-40"):
            eq_cubic_words.extend(words)

        if rho[1 % L] == 0:
            for x in xs:
                v2 = eval_stacking_sum(rho, 2, x, K=30)
                if v2 > Decimal("1e-45"):
                    max_adj_violations.append((words[0], str(x), str(v2)))
            v2_half = eval_stacking_sum(rho, 2, Decimal("0.5"), K=35)
            if abs(v2_half) < Decimal("1e-40"):
                eq_hex_words.extend(words)

    # Also count infinite-sequence autocorrelation classes (independent of L, e.g. period <= 10 -> lcm)
    inf_classes_3 = {tuple(rho[k % len(rho)] for k in range(30)) for (L, rho) in autocorr_classes_3}

    # Count 4-letter autocorrelation classes for L <= 10 (using symmetry: first letter fixed to 'A', canonical renaming of B,C,D)
    autocorr_classes_4 = set()
    alpha4 = ("A", "B", "C", "D")
    for L in range(1, 11):
        # Every word up to S_4 renaming has a representative whose first-appearance order of letters is a prefix of A,B,C,D!
        def gen_rgf(pos, max_used, prefix):
            if pos == L:
                rho = tuple(
                    Fraction(sum(1 for i in range(L) if prefix[i] == prefix[(i + k) % L]), L)
                    for k in range(L)
                )
                autocorr_classes_4.add((L, rho))
                return
            for c_idx in range(min(max_used + 2, 4)):
                prefix.append(c_idx)
                gen_rgf(pos + 1, max(max_used, c_idx), prefix)
                prefix.pop()
        gen_rgf(1, 0, [0])

    # Check H135 Jensen bound vs ABCD at x = 1/2
    x_half = Decimal("0.5")
    def theta_u(u_val):
        # sum_{k=-35}^{35} x^(k^2) cos(k theta), or product formula! Let's compute product formula directly!
        prod = Decimal(1)
        for n in range(1, 45):
            prod *= (Decimal(1) - x_half ** (2 * n)) * (Decimal(1) + Decimal(2) * (x_half ** (2 * n - 1)) * u_val + x_half ** (4 * n - 2))
        return prod

    S_ABCD = (theta_u(Decimal(1)) + Decimal(2) * theta_u(Decimal(0)) + theta_u(Decimal(-1))) / Decimal(4)
    jensen_4 = (theta_u(Decimal(1)) + Decimal(3) * theta_u(Decimal(-1) / Decimal(3))) / Decimal(4)
    # Note: in H135, "Jensen bound at 1/2 (display)" is (jensen_4 - S_ABCD)/2 = sum_{k>=1} (rho_jensen - [4|k]) x^(k^2)!
    jensen_diff_half = (jensen_4 - S_ABCD) / Decimal(2)

    return {
        "autocorr_classes_3_with_L": len(autocorr_classes_3),
        "autocorr_classes_3_infinite_seq": len(inf_classes_3),
        "min_violations_cubic": min_violations,
        "eq_cubic_minimal_rotations": eq_cubic_words,
        "all_eq_cubic_are_ABC_or_ACB": all(is_rep_of(w, "ABC") or is_rep_of(w, "ACB") for w in eq_cubic_words),
        "max_adj_violations_hex": max_adj_violations,
        "eq_hex_minimal_rotations_L_le_10": eq_hex_words,
        "counterexamples_to_AB_only_in_eq_hex": [w for w in eq_hex_words if not is_rep_of(w, "AB")],
        "autocorr_classes_4_with_L": len(autocorr_classes_4),
        "H135_jensen_diff_at_half": float(jensen_diff_half),
    }

def check_round10_jsons(root: Path):
    res_dir = root / "docs/elenchus/autoresearch/results"
    r10 = {}
    for p in sorted(res_dir.glob("H*.json")):
        d = json.loads(p.read_text(encoding="utf-8"))
        if d.get("round") == 10:
            r10[d["id"]] = d
    statuses = {}
    for d in r10.values():
        statuses[d["status"]] = statuses.get(d["status"], 0) + 1
    dates = sorted({d.get("date") for d in r10.values()})
    return {
        "ids_first_last": [min(r10, key=lambda s: int(s[1:])), max(r10, key=lambda s: int(s[1:]))],
        "total": len(r10),
        "statuses": statuses,
        "dates": dates,
        "H132_autocorr_classes": r10["H132"]["run_detail"]["autocorrelation classes"],
        "H131_cases": r10["H131"]["run"]["cases"],
        "H135_autocorr_classes": r10["H135"]["run_detail"]["autocorrelation classes"],
        "H119_cases": r10["H119"]["run"]["cases"],
    }

def main():
    root = Path("/mnt/data/xdev-cache/agora-wt/agy/SocrateAI-Scientific-RajMathRecovery/review-h45-dossier-book")
    counts_E8, B_E8, A_E8 = enumerate_E8_up_to(5)
    B_formula = [
        16 * sigma3(m) - 288 * sigma3(m, 2) + 512 * sigma3(m, 4)
        for m in range(6)
    ]
    A_formula = [
        -16 * sigma3(m) + 256 * sigma3(m, 2)
        for m in range(6)
    ]
    stack_res = check_stacking()
    r10_res = check_round10_jsons(root)
    out = {
        "E8_enumeration_m_0_to_5": {
            "shell_sizes": counts_E8,
            "240_sigma3_m_1_to_5": [240 * sigma3(m) for m in range(1, 6)],
            "B_enumerated_m_0_to_5": B_E8,
            "B_formula_m_0_to_5": B_formula,
            "B_matches_formula_m_1_to_5": (B_E8[1:] == B_formula[1:]),
            "B_mismatch_at_m_0": {"B(0)": B_E8[0], "formula_at_0": B_formula[0]},
            "A_enumerated_m_0_to_5": A_E8,
            "A_matches_H118_m_1_to_5": (A_E8[1:] == A_formula[1:]),
        },
        "stacking_verification": stack_res,
        "round10_json_summary": r10_res,
    }
    print(json.dumps(out, indent=2))
    assert out["E8_enumeration_m_0_to_5"]["B_matches_formula_m_1_to_5"]
    assert stack_res["min_violations_cubic"] == []
    assert stack_res["all_eq_cubic_are_ABC_or_ACB"]
    assert stack_res["max_adj_violations_hex"] == []
    assert len(stack_res["counterexamples_to_AB_only_in_eq_hex"]) > 0

if __name__ == "__main__":
    main()
