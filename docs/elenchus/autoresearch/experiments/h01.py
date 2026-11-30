"""H01: Ramanujan-Watson congruences for prime powers (calibration, known). Exact integers."""
import time, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _qint import partitions, emit
t0 = time.time()
N = 40000
p = partitions(N)
cases = 0
fails = []
def check(l, k, e):
    """claim: p(l^k n + d) == 0 mod l^e, 24 d == 1 mod l^k"""
    global cases
    M = l ** k
    d = pow(24, -1, M)
    n = 0
    while M * n + d < N:
        cases += 1
        if p[M * n + d] % (l ** e):
            return False, n
        n += 1
    return True, n
claims = [(5, 1, 1), (5, 2, 2), (5, 3, 3), (5, 4, 4), (7, 1, 1), (7, 2, 2), (7, 3, 2), (7, 4, 3), (11, 1, 1), (11, 2, 2), (13, 1, 1)]
claims = [c for c in claims if c[0] != 13]   # 13 has no such congruence: used as a control below
res = {}
for (l, k, e) in claims:
    ok, n = check(l, k, e)
    res["%d^%d mod %d^%d" % (l, k, l, e)] = ok
    if not ok:
        fails.append((l, k, e, n))
# controls: perturbed claims that must be REFUTED
ctrl = []
for (l, k, e) in [(5, 1, 2), (5, 2, 3), (7, 1, 2), (7, 3, 3), (7, 2, 3), (11, 1, 2), (13, 1, 1)]:
    ok, n = check(l, k, e)
    ctrl.append(((l, k, e), not ok))          # True = refuted as expected
# wrong residue classes for 5, 7, 11 (every class except the Ramanujan one must fail)
wrong = 0
wrong_ref = 0
for l in (5, 7, 11):
    d = pow(24, -1, l)
    for b in range(l):
        if b != d:
            wrong += 1
            if any(p[l * n + b] % l for n in range((N - b) // l)):
                wrong_ref += 1
# p(243) = 245 mod 343 style check of Ramanujan's 1919 letter slip (Watson 1938: modulus is 7^2 for 7^3)
slip = p[243] % 343
emit(id="H01", ok=(not fails) and all(r for _, r in ctrl) and wrong == wrong_ref,
     range="p(n), n<%d" % N, cases=cases,
     controls_failed=sum(r for _, r in ctrl) + wrong_ref, controls_total=len(ctrl) + wrong,
     seconds=round(time.time() - t0, 2),
     detail=dict(claims=res, fails=fails, p243_mod_343=slip, p243_mod_49=p[243] % 49,
                 controls=[(list(c), r) for c, r in ctrl]))
