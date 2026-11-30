#!/usr/bin/env python3
"""H09: periodic sign laws for the third-order mock theta functions phi, chi (and rho, nu as controls/calibration).

Statement (n >= 0; c(n) = coefficient of q^n):
  rho(q)  (calibration, Ghosh Dastidar 2026): sign c(n) = (+,-,-)[n mod 3] or c(n)=0, zeros exactly {2,4,8,11,20}.
  phi(q)  = sum q^{n^2}/(-q^2;q^2)_n : sign c(n) = (+,+,-,-)[n mod 4] or 0, zeros exactly {2,8,10,26}.
  chi(q)  = sum q^{n^2}/prod_{k<=n}(1-q^k+q^{2k}) : sign c(n) = (+,+,+,-,-,-)[n mod 6] or 0, zeros exactly
            {3,4,5,8,9,11,16,17,18,20,21,23,27,32,35,41,44,47,68,71,80}.
  nu(q)   : sign c(n) = (-1)^n, never zero.
The patterns and zero sets were read off the range n < 1500 (exploration); n in [1500, N) is the fresh test.
Exact integers, from the defining sums. Single process. Prints one JSON line.
"""
import json, sys, time

N = int(sys.argv[1]) if len(sys.argv) > 1 else 6000
DISC = 1500


def one():
    return [1] + [0] * (N - 1)


def shift(a, k):
    return [0] * k + a[: N - k] if k < N else [0] * N


def div1(a, m, s):  # a/(1+s q^m)
    b = list(a)
    for i in range(m, N):
        b[i] -= s * b[i - m]
    return b


def mul1(a, m, s):  # a*(1+s q^m)
    return [a[i] + (s * a[i - m] if i >= m else 0) for i in range(N)]


def divq2(a, k):  # a/(1-q^k+q^{2k})
    b = list(a)
    for i in range(k, N):
        b[i] += b[i - k] - (b[i - 2 * k] if i >= 2 * k else 0)
    return b


def total(term):
    tot = [0] * N
    n = 0
    while True:
        t = term(n)
        if t is None:
            return tot
        tot = [x + y for x, y in zip(tot, t)]
        n += 1


def phi():
    def t(n):
        if n * n >= N:
            return None
        a = shift(one(), n * n)
        for k in range(1, n + 1):
            a = div1(a, 2 * k, +1)
        return a
    return total(t)


def chi():
    def t(n):
        if n * n >= N:
            return None
        a = shift(one(), n * n)
        for k in range(1, n + 1):
            a = divq2(a, k)
        return a
    return total(t)


def rho():  # sum q^{2n(n+1)} (q;q^2)_{n+1}/(q^3;q^6)_{n+1}
    def t(n):
        if 2 * n * (n + 1) >= N:
            return None
        a = shift(one(), 2 * n * (n + 1))
        for k in range(n + 1):
            a = div1(mul1(a, 2 * k + 1, -1), 6 * k + 3, -1)
        return a
    return total(t)


def nu():  # sum q^{n(n+1)}/(-q;q^2)_{n+1}
    def t(n):
        if n * (n + 1) >= N:
            return None
        a = shift(one(), n * (n + 1))
        for k in range(n + 1):
            a = div1(a, 2 * k + 1, +1)
        return a
    return total(t)


def sgn(x):
    return (x > 0) - (x < 0)


def check(c, pat, zeros, lo=0, hi=None):
    """returns (#violations of sign pattern, zero set mismatch list) over n in [lo,hi)."""
    hi = hi or len(c)
    m = len(pat)
    bad_sign = [n for n in range(lo, hi) if sgn(c[n]) not in (0, pat[n % m])]
    zset = [n for n in range(lo, hi) if c[n] == 0]
    mism = sorted(set(zset) ^ {z for z in zeros if lo <= z < hi})
    return bad_sign, mism


def main():
    t0 = time.time()
    P = {"rho": rho(), "phi": phi(), "chi": chi(), "nu": nu()}
    laws = {
        "rho": ([1, -1, -1], [2, 4, 8, 11, 20]),
        "phi": ([1, 1, -1, -1], [2, 8, 10, 26]),
        "chi": ([1, 1, 1, -1, -1, -1],
                [3, 4, 5, 8, 9, 11, 16, 17, 18, 20, 21, 23, 27, 32, 35, 41, 44, 47, 68, 71, 80]),
        "nu": ([1, -1], []),
    }
    tests, fresh = {}, {}
    for k, (pat, zs) in laws.items():
        bs, mm = check(P[k], pat, zs)
        tests[k] = {"sign_violations": bs[:5], "zero_set_mismatch": mm[:5], "ok": not bs and not mm}
        bs2, mm2 = check(P[k], pat, zs, DISC, N)
        fresh[k] = not bs2 and not mm2
    # controls: perturbed statements on the same data, must FAIL (some violation)
    ctrl = {}
    def fails(c, pat, zs):
        bs, mm = check(c, pat, zs)
        return bool(bs or mm)
    ctrl["phi_pattern_shifted_by_1"] = fails(P["phi"], [1, -1, -1, 1], laws["phi"][1])
    ctrl["phi_pattern_period_3"] = fails(P["phi"], [1, 1, -1], laws["phi"][1])
    ctrl["phi_extra_zero_claimed_n=3"] = fails(P["phi"], laws["phi"][0], laws["phi"][1] + [3])
    ctrl["phi_zero_n=26_dropped"] = fails(P["phi"], laws["phi"][0], [2, 8, 10])
    ctrl["chi_pattern_period_6_shifted"] = fails(P["chi"], [1, 1, -1, -1, -1, 1], laws["chi"][1])
    ctrl["chi_pattern_period_3"] = fails(P["chi"], [1, 1, -1], laws["chi"][1])
    ctrl["chi_zero_n=80_dropped"] = fails(P["chi"], laws["chi"][0], laws["chi"][1][:-1])
    ctrl["chi_using_phi_pattern"] = fails(P["chi"], laws["phi"][0], laws["chi"][1])
    ctrl["rho_pattern_(+,+,-)"] = fails(P["rho"], [1, 1, -1], laws["rho"][1])
    ctrl["nu_pattern_all_positive"] = fails(P["nu"], [1], [])
    # sparsity sanity: share of coefficients equal to 0 beyond the exceptional zeros
    ok = all(v["ok"] for v in tests.values()) and all(fresh.values())
    print(json.dumps({
        "id": "H09", "ok": bool(ok), "range": f"n<{N} (pattern read off n<{DISC}; fresh n in [{DISC},{N}))",
        "cases": 4 * N, "controls_failed": sum(ctrl.values()), "controls_total": len(ctrl),
        "seconds": round(time.time() - t0, 1),
        "detail": {"tests": tests, "fresh_range_ok": fresh, "controls_refuted": ctrl,
                   "max_abs_coeff_digits": {k: len(str(max(abs(x) for x in v))) for k, v in P.items()},
                   "note": "controls_failed = perturbed statements correctly refuted (want = controls_total). "
                           "Verified to n<N is evidence, not proof; the all-n statement needs asymptotics (circle method)."}}))


if __name__ == "__main__":
    main()
