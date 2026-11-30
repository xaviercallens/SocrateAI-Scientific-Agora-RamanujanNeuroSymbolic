#!/usr/bin/env python3
"""H12: congruences for the third-order mock theta function omega(q) = sum_{n>=0} q^{2n(n+1)} / (q;q^2)_{n+1}^2 = sum c(n) q^n.

Claim (n >= 0, Legendre symbol (a/l)):
  l=5 : n = 3 (mod 8) and (3n+2 / 5)  = -1  =>  5  | c(n)     [contains Waldherr's 5 | c(40n+27), 5 | c(40n+35)]
  l=7 : n = 7 (mod 8) and (3n+2 / 7)  = +1  =>  7  | c(n)
  l=11: n = 3 (mod 8) and (3n+2 / 11) = +1  =>  11 | c(n)
Origin: a scan over primes l in {3,5,7,11,13}, moduli M <= 240, all residues, on n < 1500 (statements tried: about 5*(sum_{M<=240} M)
= 144,595 residue classes (5*sum_{M=2}^{240} M), each requiring >= 12 data points) left 12 primitive survivors (l,M,r) for omega (0 for f, phi, psi, chi, rho);
the Legendre form is the compact description found afterwards (so it counts as fitted to n<1500). Fresh test: n in [1500, N).
Exact integers from the defining sum; single process; prints one JSON line.
"""
import json, sys, time

N = int(sys.argv[1]) if len(sys.argv) > 1 else 6000


def one():
    return [1] + [0] * (N - 1)


def shift(a, k):
    return [0] * k + a[: N - k] if k < N else [0] * N


def div1(a, m, s):
    b = list(a)
    for i in range(m, N):
        b[i] -= s * b[i - m]
    return b


def omega():
    tot = [0] * N
    n = 0
    while 2 * n * (n + 1) < N:
        a = shift(one(), 2 * n * (n + 1))
        for k in range(n + 1):
            a = div1(div1(a, 2 * k + 1, -1), 2 * k + 1, -1)
        tot = [x + y for x, y in zip(tot, a)]
        n += 1
    return tot


def leg(a, p):
    a %= p
    if a == 0:
        return 0
    return 1 if pow(a, (p - 1) // 2, p) == 1 else -1


def holds(c, l, r8, eps, lo=0, hi=None):
    hi = hi or len(c)
    sel = [n for n in range(lo, hi) if n % 8 == r8 and leg(3 * n + 2, l) == eps]
    return sel, [n for n in sel if c[n] % l]


def main():
    t0 = time.time()
    c = omega()
    claims = {5: (3, -1), 7: (7, +1), 11: (3, +1)}
    tests, fresh = {}, {}
    for l, (r8, eps) in claims.items():
        sel, bad = holds(c, l, r8, eps)
        _, badf = holds(c, l, r8, eps, 1500, N)
        tests[l] = {"cases": len(sel), "violations": bad[:5]}
        fresh[l] = not badf
    # controls: every other (r8, eps) combination for l=5,7,11, and all combinations for l=3,13,17,19
    ctrl = {}
    for l in (5, 7, 11):
        for r8 in range(8):
            for eps in (+1, -1):
                if (r8, eps) == claims[l]:
                    continue
                sel, bad = holds(c, l, r8, eps)
                ctrl[f"l{l}_r8={r8}_eps={eps:+d}"] = bool(bad)
    for l in (3, 13, 17, 19):
        for r8 in range(8):
            for eps in (+1, -1):
                sel, bad = holds(c, l, r8, eps)
                if sel:  # skip empty classes (e.g. l=3: (3n+2/3) = (2/3) = -1 always)
                    ctrl[f"l{l}_r8={r8}_eps={eps:+d}"] = bool(bad)
    controls_unrefuted = [k for k, v in ctrl.items() if not v]
    # known calibration: Waldherr 5|c(40n+27), 5|c(40n+35)
    cal = all(c[40 * n + 27] % 5 == 0 and c[40 * n + 35] % 5 == 0 for n in range((N - 36) // 40))
    # sporadic, observed on n<1500 only, NOT claimed: 5 | c(80n+6), 5 | c(80n+66)
    spor = all(c[80 * n + 6] % 5 == 0 and c[80 * n + 66] % 5 == 0 for n in range((N - 67) // 80))
    ok = all(not v["violations"] for v in tests.values()) and all(fresh.values()) and cal
    print(json.dumps({
        "id": "H12", "ok": bool(ok), "range": f"n<{N} (scan on n<1500; fresh [1500,{N}))",
        "cases": sum(v["cases"] for v in tests.values()),
        "controls_failed": sum(ctrl.values()), "controls_total": len(ctrl),
        "seconds": round(time.time() - t0, 1),
        "detail": {"tests": {str(k): v for k, v in tests.items()}, "fresh_ok": {str(k): v for k, v in fresh.items()},
                   "waldherr_40n+27_40n+35_mod5": cal, "sporadic_5|c(80n+6),c(80n+66)_observed": spor,
                   "controls_unrefuted": controls_unrefuted,
                   "note": "controls_failed = perturbed statements correctly refuted (want = controls_total). Empty classes are skipped. "
                           " Verified to n<N is evidence, not proof."}}))


if __name__ == "__main__":
    main()
