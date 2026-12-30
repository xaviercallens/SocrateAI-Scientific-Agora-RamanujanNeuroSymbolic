"""H170: H169 repeated with one change: series are compared after compressing y^d -> y.

Committed with hypotheses/H170.md BEFORE any run. Usage: python h170_unification.py [--quick]
Writes results/H170.json. Reuses the frozen model code of h169_unification.py (configuration sums, weight family,
functions, calibration targets); only the comparison changes.

Comparison (the change): a series s is normalised by stripping its leading monomial c*y^v; a ratio s1/s2 is formed from
normalised series; a series or ratio r = 1 + sum r_k y^k is *compressed* by d = gcd{k : r_k != 0}, i.e. y^d -> y.
Two ratios (or a sum and a target) match if their compressed forms agree on N coefficients.
"""
import itertools, json, math, os, sys, time
from fractions import Fraction
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import h169_unification as B   # frozen model code

# Bug fix after the first run (2026-12-30): a divergent weight (zero-cost deviations) overflowed int64 before the
# stability check could skip it. An overflow is now treated as divergent: the sum is skipped, as the stability rule does.
_config_sum = B.config_sum
def _safe_config_sum(*args):
    try:
        return _config_sum(*args)
    except OverflowError:
        return []
B.config_sum = _safe_config_sum

QUICK = "--quick" in sys.argv
N = 60 if QUICK else 150
NCAL = 40
P = B.P
T0 = time.time()

def norm_list(s):
    nz = B.normalise(s)
    if nz is None:
        return None
    v, c = nz
    return v, c, s[v:]

def compress(r, n):
    """r with r[0] != 0; returns first n coefficients of r(y^(1/d)) or None if too short."""
    ks = [k for k in range(1, len(r)) if r[k] != 0]
    d = 0
    for k in ks:
        d = math.gcd(d, k)
    d = d or 1
    out = r[::d][:n]
    return out if len(out) == n else None

def same_up_to_const(s, t, n):
    a, b = norm_list(s), norm_list(t)
    if a is None or b is None:
        return False
    ca, cb = compress(a[2], n), compress(b[2], n)
    if ca is None or cb is None:
        return False
    return all(Fraction(x, a[1]) == Fraction(y, b[1]) for x, y in zip(ca, cb))

def modp_norm(s, M):
    a = norm_list(s)
    if a is None or len(a[2]) < M:
        return None
    inv = pow(a[1] % P, P - 2, P)
    return np.array([(x % P) * inv % P for x in a[2][:M]], dtype=np.int64)

def ratio_hash(num, den_inv, M, n):
    r = B.mul_modp(num, den_inv, M)
    if r[0] == 1 and not np.any(r[1:]):
        return None
    c = compress(list(r), n)
    return None if c is None else np.array(c, dtype=np.int64).tobytes()

def exact_ratio(s1, s2, M):
    a, b = norm_list(s1), norm_list(s2)
    x = [Fraction(v, a[1]) for v in a[2][:M]]
    y = [Fraction(v, b[1]) for v in b[2][:M]]
    r = []
    for k in range(M):
        r.append(x[k] - sum(r[i] * y[k - i] for i in range(k)))
    return r

def exact_match(s1, s2, t1, t2, M, n):
    c1 = compress(exact_ratio(s1, s2, M), n)
    c2 = compress(exact_ratio(t1, t2, M), n)
    return c1 is not None and c1 == c2

def comp_table(funcs, M, n, mod=3):
    table = {}
    for name, ser in funcs.items():
        comps = B.dissect(ser, M + 10, mod)
        mods = [modp_norm(c, M) for c in comps]
        for r1, r2 in itertools.permutations(range(mod), 2):
            if mods[r1] is None or mods[r2] is None:
                continue
            key = ratio_hash(mods[r1], B.inv_modp(mods[r2], M), M, n)
            if key is not None:
                table.setdefault(key, []).append((name, r1, r2, comps[r1], comps[r2]))
    return table

def match_all(sums, tables, M, n):
    uniq = {}
    for k, s in sums.items():
        uniq.setdefault(tuple(s), k)
    keys = [k for k in uniq.values() if modp_norm(sums[k], M) is not None]
    mods = {k: modp_norm(sums[k], M) for k in keys}
    invs = {k: B.inv_modp(mods[k], M) for k in keys}
    hits = {tn: [] for tn in tables}
    for k1, k2 in itertools.permutations(keys, 2):
        key = ratio_hash(mods[k1], invs[k2], M, n)
        if key is None:
            continue
        for tn, tab in tables.items():
            for (name, r1, r2, c1, c2) in tab.get(key, []):
                if exact_match(sums[k1], sums[k2], c1, c2, M, n):
                    hits[tn].append({"F_num": str(k1), "F_den": str(k2), "function": name,
                                     "comp_num": r1, "comp_den": r2})
    return hits

def main():
    res = {"N": N, "NCAL": NCAL, "quick": QUICK}
    DC = 3 * NCAL + 20
    targets = B.calibration_targets(DC)
    calibrated = []
    for coef in itertools.product(range(-2, 3), repeat=4):
        sums = B.all_sums(B.hfun(coef), 2, DC)
        found = {tn: [str(k) for k, s in sums.items() if same_up_to_const(s, tt, NCAL)] for tn, tt in targets.items()}
        if all(found.values()):
            calibrated.append({"coef": coef, "found": found})
    res["calibrated"] = calibrated
    res["Q0_calibration"] = len(calibrated) > 0
    print("calibrated:", [c["coef"] for c in calibrated], "t=%.0fs" % (time.time() - T0), flush=True)

    M = 3 * N + 15
    nq = 3 * (M + 12)
    f5, f7 = B.level5_functions(nq), B.level7_functions(nq)
    tab5 = comp_table(f5, M, N)
    tab7 = comp_table(f7, M, N)
    f7two = B.level7_functions(2 * (M + 12))
    tab7two = comp_table(f7two, M, N, mod=2)
    print("component ratio classes: level5 %d, level7 %d, level7 2-dissection %d" % (len(tab5), len(tab7), len(tab7two)),
          flush=True)
    per_h = []
    for c in calibrated:
        h = B.hfun(c["coef"])
        s5 = B.all_sums(h, 2, M + 5)
        s7 = B.all_sums(h, 3, M + 5)
        h5 = match_all(s5, {"control": tab5, "M2": tab7}, M, N)
        h7 = match_all(s7, {"test": tab7, "M1": tab5, "M3": tab7two}, M, N)
        rec = {"coef": c["coef"], "n_sums5": len(s5), "n_sums7": len(s7),
               "control_level5": h5["control"], "test_level7": h7["test"],
               "mutant_M1_F7_vs_level5": h7["M1"], "mutant_M2_F5_vs_level7": h5["M2"],
               "mutant_M3_F7_vs_2dissection": h7["M3"]}
        rec["t_matched"] = sorted({x["function"].replace("1/", "") for x in rec["test_level7"]})
        per_h.append(rec)
        print(c["coef"], "sums", len(s5), len(s7), "control", len(h5["control"]), "test", len(h7["test"]),
              rec["t_matched"], "M1", len(h7["M1"]), "M2", len(h5["M2"]), "M3", len(h7["M3"]),
              "t=%.0fs" % (time.time() - T0), flush=True)
    res["per_h"] = per_h
    ok_h = [r for r in per_h if r["control_level5"]]
    res["Q0_control"] = len(ok_h) > 0
    res["P1"] = any(len(r["t_matched"]) == 3 for r in ok_h)
    res["P2"] = any(len(r["t_matched"]) >= 1 for r in ok_h)
    res["mutants_fail"] = all(not r["mutant_M1_F7_vs_level5"] and not r["mutant_M2_F5_vs_level7"]
                              and not r["mutant_M3_F7_vs_2dissection"] for r in per_h)
    res["seconds"] = round(time.time() - T0, 1)
    print({k: res[k] for k in ("Q0_calibration", "Q0_control", "P1", "P2", "mutants_fail", "seconds")})
    if not QUICK:
        out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "results", "H170.json")
        with open(out, "w", encoding="utf-8") as f:
            json.dump(res, f, indent=1, default=str)

if __name__ == "__main__":
    main()
