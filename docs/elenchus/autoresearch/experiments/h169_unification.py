"""H169: three-sublattice configuration sums against the level-7 3-dissections.

Committed with hypotheses/H169.md BEFORE any run. Usage:  python h169_unification.py [--quick]
Writes results/H169.json. Pure Python + numpy; budget 1800 s.

Objects
- Occupation sequences s_1, s_2, ... with values 0..m-1 and the rule s_j + s_{j+1} <= m-1
  (m = 2: hard-core rule of Rogers-Ramanujan / hard hexagons; m = 3: Gordon k = 3 rule, level 7).
- A ground state g: a period-3 pattern allowed by the rule, not constant (three-sublattice order).
- A weight h on triples (s_j, s_{j+1}, s_{j+2}); a configuration that agrees with g for large j gets
  weight  sum_j j * (h(triple_j) - h_g),  h_g = h on the ground triples (must be the same on the 3 rotations).
- F(h, g, a, b) = sum over configurations with s_1 = a (and s_0 = b for the rule, if b is given) of y^weight.
- Family:  h(a,b,c) = al*|a-c| + be*a*c + ga*b + de*(a*b + b*c),  al, be, ga, de in {-2..2}.
"""
import itertools, json, sys, time
from fractions import Fraction
import numpy as np

QUICK = "--quick" in sys.argv
N = 60 if QUICK else 150          # coefficients compared
NCAL = 40                          # coefficients for calibration
P = 33554393                       # prime < 2^25 for hashing; hits re-checked exactly
T0 = time.time()

# ---------------------------------------------------------------- series helpers (exact ints)
def prod_series(exps_mult, n):
    """prod over (e, k) of (1 - y^e)^k, k may be negative; truncated to n terms."""
    s = [0] * n; s[0] = 1
    for e, k in exps_mult:
        if e <= 0 or e >= n or k == 0:
            continue
        for _ in range(abs(k)):
            if k > 0:
                for i in range(n - 1, e - 1, -1):
                    s[i] -= s[i - e]
            else:
                for i in range(e, n):
                    s[i] += s[i - e]
    return s

def jtrip(r, per, n):  # (y^r, y^(per-r), y^per; y^per)_inf
    ex = []
    for k in range(0, n // per + 2):
        ex += [(r + per * k, 1), (per - r + per * k, 1), (per * (k + 1), 1)]
    return prod_series(ex, n)

def mul(a, b, n):
    out = [0] * n
    for i, x in enumerate(a[:n]):
        if x:
            for j in range(n - i):
                out[i + j] += x * b[j]
    return out

def euler_inv(n):  # 1/(y;y)
    return prod_series([(e, -1) for e in range(1, n)], n)

def frac_ser(num_exps, den_exps, n):
    return mul(prod_series([(e, 1) for e in num_exps], n), prod_series([(e, -1) for e in den_exps], n), n)

def dissect(series, n_out, mod=3):
    return [series[r::mod][:n_out] for r in range(mod)]

# ---------------------------------------------------------------- normalisation and hashing
def normalise(s):
    for v, c in enumerate(s):
        if c:
            return v, c
    return None

def to_modp_norm(s, n):
    nz = normalise(s)
    if nz is None:
        return None
    v, c = nz
    t = s[v:v + n]
    if len(t) < n:
        return None
    inv = pow(c % P, P - 2, P)
    return np.array([(x % P) * inv % P for x in t], dtype=np.int64)

def inv_modp(a, n):
    b = np.zeros(n, dtype=np.int64); b[0] = 1
    for k in range(1, n):
        b[k] = (-int(np.dot(a[1:k + 1][::-1] % P, b[:k] % P) % P)) % P if k > 0 else 1
    return b

def mul_modp(a, b, n):
    out = np.zeros(n, dtype=np.int64)
    for i in range(n):
        if a[i]:
            out[i:] = (out[i:] + a[i] * b[:n - i]) % P
    return out

def exact_ratio_equal(s1, s2, t1, t2, n):
    """s1/s2 == c * t1/t2 for a constant c (after stripping leading monomials), on n terms, exactly."""
    def nrm(s):
        v, c = normalise(s)
        return [Fraction(x, c) for x in s[v:v + n]]
    a, b, c, d = nrm(s1), nrm(s2), nrm(t1), nrm(t2)
    # a*d == b*c on n terms
    for k in range(n):
        if sum(a[i] * d[k - i] for i in range(k + 1)) != sum(b[i] * c[k - i] for i in range(k + 1)):
            return False
    return True

def ratio_key(a_mod, b_mod, n):
    r = mul_modp(a_mod, inv_modp(b_mod, n), n)
    return r.tobytes(), bool(np.all(r[1:] == 0) and r[0] == 1)

# ---------------------------------------------------------------- configuration sums
def grounds(m):
    pats = []
    for p in itertools.product(range(m), repeat=3):
        if len(set(p)) == 1:
            continue
        if all(p[i] + p[(i + 1) % 3] <= m - 1 for i in range(3)):
            pats.append(p)
    return pats  # each rotation listed separately (phases)

def hfun(coef):
    al, be, ga, de = coef
    return lambda a, b, c: al * abs(a - c) + be * a * c + ga * b + de * (a * b + b * c)

def config_sum(h, m, g, a, b, D, L):
    """F as an integer list of length D, or None if invalid (negative relative cost)."""
    gt = [h(g[i % 3], g[(i + 1) % 3], g[(i + 2) % 3]) for i in range(3)]
    if len(set(gt)) != 1:
        return None
    hg = gt[0]
    allowed = [t for t in itertools.product(range(m), repeat=3) if t[0] + t[1] <= m - 1 and t[1] + t[2] <= m - 1]
    if any(h(*t) < hg for t in allowed):
        return None
    if b is not None and a + b > m - 1:
        return []
    gj = lambda j: g[j % 3]
    # state: (s_j, s_{j+1}) -> poly; start j = 1 with s_1 = a, s_2 free
    st = {}
    for s2 in range(m):
        if a + s2 <= m - 1:
            p = np.zeros(D, dtype=np.int64); p[0] = 1
            st[(a, s2)] = p
    for j in range(1, L + 1):
        nst = {}
        for (x, y_), p in st.items():
            nxt = range(m) if j + 2 <= L else [gj(j + 2)]
            for z in nxt:
                if y_ + z > m - 1:
                    continue
                w = j * (h(x, y_, z) - hg)
                if w >= D:
                    continue
                q = nst.setdefault((y_, z), np.zeros(D, dtype=np.int64))
                if w == 0:
                    q += p
                else:
                    q[w:] += p[:D - w]
        st = nst
    # positions L+1, L+2 must be ground
    tot = np.zeros(D, dtype=np.int64)
    for (x, y_), p in st.items():
        if x == gj(L + 1) and y_ == gj(L + 2):
            tot += p
    if np.max(np.abs(tot)) > 2 ** 60:
        raise OverflowError
    return [int(v) for v in tot]

def all_sums(h, m, D):
    out = {}
    for g0 in grounds(m):
        # phase is the rotation itself; label by pattern
        for a in range(m):
            for b in [None] + list(range(m)):
                L1 = D + 4
                f1 = config_sum(h, m, g0, a, b, D, L1)
                if f1 is None:
                    break
                if f1 == [] or not any(f1):
                    continue
                f2 = config_sum(h, m, g0, a, b, D, L1 + 9)
                if f1 != f2:            # not stable: zero-cost deviations, divergent
                    continue
                out[(g0, a, b)] = f1
            else:
                continue
            break
    return out

# ---------------------------------------------------------------- the functions to dissect
def level5_functions(n):  # u = H/G and 1/u, in q, n terms
    G_inv = prod_series([(e, 1) for e in range(1, n) if e % 5 in (1, 4)], n)   # 1/G
    H_inv = prod_series([(e, 1) for e in range(1, n) if e % 5 in (2, 3)], n)   # 1/H
    G = prod_series([(e, -1) for e in range(1, n) if e % 5 in (1, 4)], n)
    H = prod_series([(e, -1) for e in range(1, n) if e % 5 in (2, 3)], n)
    return {"u": mul(H, G_inv, n), "1/u": mul(G, H_inv, n)}

def level7_functions(n):
    out = {}
    for t in (1, 2, 3):
        num = [e for e in range(1, n) if e % 7 in (2 * t % 7, (7 - 2 * t) % 7)]
        den = [e for e in range(1, n) if e % 7 in (t, 7 - t)]
        out["R7_%d" % t] = frac_ser(num, den, n)
        out["1/R7_%d" % t] = frac_ser(den, num, n)
    return out

def component_ratios(funcs, n, mod=3):
    """dict hash -> list of (function, r1, r2, s1, s2) for ordered pairs of distinct components."""
    table = {}
    for name, ser in funcs.items():
        comps = dissect(ser, n + 10, mod)
        mods = [to_modp_norm(c, n) for c in comps]
        for r1, r2 in itertools.permutations(range(mod), 2):
            if mods[r1] is None or mods[r2] is None:
                continue
            key, one = ratio_key(mods[r1], mods[r2], n)
            if one:
                continue
            table.setdefault(key, []).append((name, r1, r2, comps[r1], comps[r2]))
    return table

def match(sums, table, n):
    hits = []
    keys = [k for k in sums if to_modp_norm(sums[k], n) is not None]
    mods = {k: to_modp_norm(sums[k], n) for k in keys}
    invs = {k: inv_modp(mods[k], n) for k in keys}
    for k1, k2 in itertools.permutations(keys, 2):
        r = mul_modp(mods[k1], invs[k2], n)
        key, one = r.tobytes(), bool(np.all(r[1:] == 0) and r[0] == 1)
        if one or key not in table:
            continue
        for (name, r1, r2, c1, c2) in table[key]:
            if exact_ratio_equal(sums[k1], sums[k2], c1, c2, n):
                hits.append({"F_num": str(k1), "F_den": str(k2), "function": name, "comp_num": r1, "comp_den": r2})
    return hits

# ---------------------------------------------------------------- calibration on hard hexagons
def calibration_targets(n):
    ei = euler_inv(n)
    j = lambda r: jtrip(r, 15, n)
    Ta = mul(j(6), ei, n)
    Tb = [0] + mul(j(3), ei, n)[:n - 1]
    Tc = mul([x + y for x, y in zip(j(4), [0] + j(1)[:n - 1])], ei, n)
    return {"j6/(y;y)": Ta, "y*j3/(y;y)": Tb, "(j4+y*j1)/(y;y)": Tc}

def same_up_to_const(s, t, n):
    a, b = normalise(s), normalise(t)
    if a is None or b is None:
        return False
    va, ca = a; vb, cb = b
    A, B = s[va:va + n], t[vb:vb + n]
    return len(A) == n and len(B) == n and all(Fraction(x, ca) == Fraction(y, cb) for x, y in zip(A, B))

def main():
    res = {"N": N, "NCAL": NCAL, "quick": QUICK}
    targets = calibration_targets(NCAL + 5)
    calibrated = []
    for coef in itertools.product(range(-2, 3), repeat=4):
        h = hfun(coef)
        sums = all_sums(h, 2, NCAL + 5)
        found = {tn: [str(k) for k, s in sums.items() if same_up_to_const(s, tt, NCAL)] for tn, tt in targets.items()}
        if all(found.values()):
            calibrated.append({"coef": coef, "found": found})
    res["calibrated"] = calibrated
    res["Q0_calibration"] = len(calibrated) > 0
    print("calibrated weights:", [c["coef"] for c in calibrated], "t=%.0fs" % (time.time() - T0), flush=True)

    nq = 3 * (N + 12)
    tab5 = component_ratios(level5_functions(nq), N)
    tab7 = component_ratios(level7_functions(nq), N)
    tab7_two = component_ratios(level7_functions(nq), N, mod=2)
    per_h = []
    for c in calibrated:
        h = hfun(c["coef"])
        s5 = all_sums(h, 2, N + 5)
        s7 = all_sums(h, 3, N + 5)
        rec = {"coef": c["coef"], "n_sums5": len(s5), "n_sums7": len(s7),
               "control_level5": match(s5, tab5, N),
               "test_level7": match(s7, tab7, N),
               "mutant_M1_F7_vs_level5": match(s7, tab5, N),
               "mutant_M2_F5_vs_level7": match(s5, tab7, N),
               "mutant_M3_F7_vs_2dissection": match(s7, tab7_two, N)}
        ts = sorted({hh["function"].replace("1/", "") for hh in rec["test_level7"]})
        rec["t_matched"] = ts
        per_h.append(rec)
        print(c["coef"], "control", len(rec["control_level5"]), "test", len(rec["test_level7"]), ts,
              "M1", len(rec["mutant_M1_F7_vs_level5"]), "M2", len(rec["mutant_M2_F5_vs_level7"]),
              "M3", len(rec["mutant_M3_F7_vs_2dissection"]), "t=%.0fs" % (time.time() - T0), flush=True)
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
        import os
        out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "results", "H169.json")
        with open(out, "w", encoding="utf-8") as f:
            json.dump(res, f, indent=1, default=str)

if __name__ == "__main__":
    main()
