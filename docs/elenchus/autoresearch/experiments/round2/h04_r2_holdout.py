"""H04 round 2, hold-out: out-of-sample test of (i) closed form Z(m)=(m^3+2m+3)/6 for the largest zero (pair a=1,b=(m-1)/2) and (ii) rule R, on primes 73..109
never used to find them (Z fitted on m<=31). Exact integers. Formula route only (quintuple identity verified in h04_r2_deep.py)."""
import sys, os, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _qint import partitions, emit
import importlib.util
t0 = time.time()
def exps(m, b, Emax):
    K = int((2 * Emax / (3 * m)) ** 0.5) + b + 6
    T = []
    for n in range(-K, K + 1):
        sg = -1 if n % 2 else 1
        base = m * n * (3 * n + 1) // 2
        for e in (base + 3 * n * b, base - (3 * n + 1) * b):
            E = e + b
            if 0 <= E <= Emax:
                T.append((E, sg))
    T.sort()
    return T
res = {}
bad = []
primes = (73, 79, 83, 89, 97, 101, 103)
for m in primes:
    J = m * m // 3 + 300
    p = partitions(J)
    Emax = m * J
    for b in sorted({(m - 1) // 2, 1, 3}):
        cl = {r: [] for r in range(m)}
        for E, s in exps(m, b, Emax):
            cl[E % m].append((E // m, s))
        last = -1
        for r in range(m):
            c = cl[r]
            Z = []
            for j in range(J):
                s = 0
                for (jt, e) in c:
                    if jt > j: break
                    s += e * p[j - jt]
                if s == 0: Z.append(j)
            j1, e1 = c[0]
            pr = set(range(j1))
            if len(c) > 1 and c[1][0] == j1 + 1 and c[1][1] == -e1: pr.add(j1 + 1)
            if set(Z) != pr: bad.append((m, b, r))
            if Z: last = max(last, m * Z[-1] + r)
        res["%d:b=%d" % (m, b)] = last
        if b == (m - 1) // 2:
            res["%d:Z_formula" % m] = (m ** 3 + 2 * m + 3) // 6
    if time.time() - t0 > 240: break
emit(id="H04", round=2, part="holdout", results=res, rule_R_mismatches=bad, seconds=round(time.time() - t0, 1),
     formula_ok=all(res["%d:b=%d" % (m, (m - 1) // 2)] == res["%d:Z_formula" % m] for m in primes if "%d:Z_formula" % m in res))
