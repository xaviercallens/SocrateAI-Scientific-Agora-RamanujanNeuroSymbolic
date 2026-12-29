#!/usr/bin/env python3
"""Step 2 independent audit of scripts/rama_v2.py and scripts/rama_search.py."""
import json
import random
import subprocess
import sys
from pathlib import Path

REPO = Path("/mnt/data/xdev-cache/agora-wt/agy/SocrateAI-Scientific-RajMathRecovery/round12-reading")
sys.path.insert(0, str(REPO / "scripts"))
import rama_search as rs  # noqa: E402
import rama_v2 as v  # noqa: E402


def strict_equal(a, b) -> bool:
    if type(a) is not type(b):
        return False
    if isinstance(a, dict):
        return set(a.keys()) == set(b.keys()) and all(strict_equal(a[k], b[k]) for k in a)
    if isinstance(a, list):
        return len(a) == len(b) and all(strict_equal(x, y) for x, y in zip(a, b))
    return a == b


def norm_term(t):
    e, eps, a, b, sa, sb = t
    # Recall f(x^a, -x^a) = f(-x^(4a), -x^(4a))! Let's check both literal tuple equality and series equality.
    return (e, eps, a, b, sa, sb) if a <= b else (e, eps, b, a, sb, sa)


def main() -> None:
    # 1. Check rama_search.py --selftest vs docs/elenchus/rama/selftest.json["summary"]
    proc = subprocess.run(
        [sys.executable, str(REPO / "scripts/rama_search.py"), "--selftest"],
        capture_output=True,
        text=True,
        check=True,
    )
    printed_summary = json.loads(proc.stdout.strip())
    stored = json.loads((REPO / "docs/elenchus/rama/selftest.json").read_text(encoding="utf-8"))
    stored_summary = stored["summary"]
    print("1. rama_search.py --selftest summary:")
    print("   printed:", json.dumps(printed_summary, sort_keys=True))
    print("   stored :", json.dumps(stored_summary, sort_keys=True))
    print("   strict_equal:", strict_equal(printed_summary, stored_summary))

    # Also check full selftest(500, 1729) dict against stored selftest.json!
    full_rep = rs.selftest(500, 1729)
    print("   full selftest.json strict_equal:", strict_equal(full_rep, stored))

    # 2. Check Ramanujan's f(a,b) directly against brute-force sum_{m=-M..M} A^(m(m+1)/2) B^(m(m-1)/2)
    n = 200
    f_ok = True
    for a in (1, 2, 3, 5, 7):
        for b in (1, 2, 3, 5, 8):
            for sa in (-1, 1):
                for sb in (-1, 1):
                    want = [0] * n
                    for m in range(-25, 26):
                        p = m * (m + 1) // 2
                        q = m * (m - 1) // 2
                        deg = a * p + b * q
                        if 0 <= deg < n:
                            want[deg] += (sa ** p) * (sb ** q)
                    got_dense = v.theta(a, b, sa, sb, n)
                    got_sparse_dict = v._theta_sparse(0, 1, a, b, sa, sb, n)
                    got_sparse = [got_sparse_dict.get(i, 0) for i in range(n)]
                    if got_dense != want or got_sparse != want:
                        print(f"   MISMATCH in theta({a},{b},{sa},{sb})")
                        f_ok = False
    print(f"2. Brute-force check of theta() and _theta_sparse() over 100 parameter quadruples: {f_ok}")

    # Check denominators(n) against standard definitions:
    # f(-x) = prod_{k>=1} (1 - x^k)
    # phi(-x) = sum_{m in Z} (-1)^m x^(m^2)
    # psi(-x) = sum_{k>=0} (-x)^(k(k+1)/2)
    dens = v.denominators(n)
    f_mx = rs._qpoch(1, 1, n)
    f_mx2 = rs._qpoch(2, 2, n)
    phi_mx = [0] * n
    phi_mx2 = [0] * n
    for m in range(-20, 21):
        if m * m < n:
            phi_mx[m * m] += (-1) ** (m & 1)
        if 2 * m * m < n:
            phi_mx2[2 * m * m] += (-1) ** (m & 1)
    psi_mx = [0] * n
    for k in range(30):
        t = k * (k + 1) // 2
        if t < n:
            psi_mx[t] += (-1) ** (t & 1)
    den_ok = (
        dens["f(-x)"] == f_mx
        and dens["f(-x^2)"] == f_mx2
        and dens["phi(-x)"] == phi_mx
        and dens["phi(-x^2)"] == phi_mx2
        and dens["psi(-x)"] == psi_mx
    )
    print(f"   Denominators f(-x), f(-x^2), phi(-x), phi(-x^2), psi(-x) match definitions: {den_ok}")

    # 3. Audit rama_v2.selftest's 50 random two-theta quotients (seed=1729, count=50, n=400):
    # Does selftest check the numerator/denominator, and do all 50 actually match?
    rng = random.Random(1729)
    count, terms = 50, 400
    exact_denom_and_terms = 0
    same_denom_equiv_num = 0
    diff_denom = []
    diff_terms = []
    for idx in range(count):
        dname = rng.choice(list(v.denominators(8)))
        t1 = v._random_theta_term(rng, terms)
        t1 = (0, 1) + t1[2:]
        t2 = v._random_theta_term(rng, terms)
        if t2[0] == 0:
            t2 = (1,) + t2[1:]
        s = v._series_from_terms([t1, t2], dname, terms)
        r = v.theta_stage(s)
        # consume rng in exact same order as rama_v2.selftest!
        _ = rng.randint(terms - terms // 3, terms - 1)
        t3 = v._random_theta_term(rng, terms)
        if t3[0] in (t1[0], t2[0]):
            t3 = (t3[0] + 21,) + t3[1:]

        assert r is not None
        got_set = {norm_term(tuple(x)) for x in r["numerator"]}
        want_set = {norm_term(t1), norm_term(t2)}
        if r["denominator"] == dname and got_set == want_set:
            exact_denom_and_terms += 1
            same_denom_equiv_num += 1
        elif r["denominator"] == dname:
            # Check if numerator series are identical (e.g. f(x^a, -x^a) = f(-x^(4a), -x^(4a)))
            num_want = [0] * terms
            for t in (t1, t2):
                for k, val in v._theta_sparse(*t, terms).items():
                    num_want[k] += val
            num_got = [0] * terms
            for t in r["numerator"]:
                for k, val in v._theta_sparse(*t, terms).items():
                    num_got[k] += val
            if num_want == num_got:
                same_denom_equiv_num += 1
            diff_terms.append((idx, dname, [t1, t2], r))
        else:
            diff_denom.append((idx, dname, [t1, t2], r))

    print(
        f"3. In rama_v2.selftest (50 random 2-theta quotients): "
        f"exact (denom + tuple set)={exact_denom_and_terms}/50, "
        f"same denom + identical numerator series={same_denom_equiv_num}/50, "
        f"diff_denom={len(diff_denom)}, diff_terms={len(diff_terms)}"
    )
    for item in diff_denom[:5]:
        print("   diff_denom example:", item)
    for item in diff_terms[:5]:
        print("   diff_terms example:", item)

    # 4. Probe can theta_stage accept a non-theta sparse polynomial quotient at n=400?
    # Example A: S(x) = (1 + x^90 + x^140) / f(-x) mod x^400  (only 3 monomials in numerator!)
    d_f = v.denominators(400)["f(-x)"]
    inv_f = v.inverse(d_f, 400)
    poly3 = [0] * 400
    poly3[0], poly3[90], poly3[140] = 1, 1, 1
    s_poly3 = v.mul(poly3, inv_f, 400)
    res_poly3 = v.theta_stage(s_poly3)
    print("4. Sparse 3-monomial numerator (1 + x^90 + x^140)/f(-x) at n=400 accepted by theta_stage:")
    print("  ", res_poly3)

    # Example B: 2-term sparse perturbation of f(-x^2, -x^3)/f(-x): G(x) + (x^200 + 2 x^250)/f(-x)
    poly_g_pert = [0] * 400
    for k, val in v._theta_sparse(0, 1, 2, 3, -1, -1, 400).items():
        poly_g_pert[k] += val
    poly_g_pert[200] += 1
    poly_g_pert[250] += 2
    s_g_pert = v.mul(poly_g_pert, inv_f, 400)
    res_g_pert = v.theta_stage(s_g_pert)
    print("   Perturbed Rogers-Ramanujan G + (x^200 + 2x^250)/f(-x) at n=400 accepted by theta_stage:")
    print("  ", res_g_pert)

    # 5. Probe compiler _poch_into edge case: (-1; q)_n -> fac = [-1, 0, 0, 1, 1, 0]
    spec_neg1 = {"kind": "sum", "parts": [{"exp": [0, 1, 0, 1], "num": [[-1, 0, 0, 1, 1, 0]]}]}
    got_neg1 = v.compile_spec(spec_neg1, 10)
    # True sum_{n>=0} q^n (-1; q)_n = 1 + 2q + 2q(1+q)q + ... -> coeff of q^0 is 1, q^1 is 2, q^2 is 2, ...
    print("5. Compiler edge case sum_{n>=0} q^n (-1; q)_n -> compile_spec gives:", got_neg1[:6], "(expected [1, 2, 2, 4, ...])")


if __name__ == "__main__":
    main()
