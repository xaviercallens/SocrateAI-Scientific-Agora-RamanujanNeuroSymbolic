"""H35: zero density of p(n) mod l OUTSIDE the Ramanujan class. Claim (pre-registered, uniform-residue heuristic): for l in {2,3,5,7,11,13,17},
the proportion of n<N with p(n)==0 mod l, n outside the class 24n==1 (mod l) (for l=5,7,11; all n for others), equals 1/l up to a 4-sigma binomial band.
Exact test: (count - m/l)^2 * l^2 < 16 * m * (l-1)  (integers; m = number of n tested). Also tested per sub-range to expose drift."""
import time, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _qint import emit
t0 = time.time()
L = (2, 3, 5, 7, 11, 13, 17)
M = 1
for l in L: M *= l
N = int(sys.argv[1]) if len(sys.argv) > 1 else 60000
p = [0] * N
p[0] = 1
pent = []
k = 1
while k * (3 * k - 1) // 2 < N:
    pent.append((k * (3 * k - 1) // 2, k * (3 * k + 1) // 2, 1 if k % 2 else -1)); k += 1
for n in range(1, N):
    s = 0
    for g1, g2, sg in pent:
        if g1 > n: break
        t = p[n - g1]
        if g2 <= n: t += p[n - g2]
        s += t if sg > 0 else -t
    p[n] = s % M
res = {}
ok_all = True
for l in L:
    cls = None
    if l in (5, 7, 11):
        cls = (pow(24, -1, l) % l)  # n == 1/24 mod l
    ns = [n for n in range(N) if cls is None or n % l != cls]
    m = len(ns)
    z = sum(1 for n in ns if p[n] % l == 0)
    dev2 = (l * z - m) ** 2           # (z - m/l)^2 * l^2
    ok = dev2 < 16 * m * (l - 1)      # 4 sigma: sigma^2 = m (1/l)(1-1/l) -> l^2 sigma^2 = m (l-1)
    ratio_num = (l * z - m)
    # drift: first half versus second half
    h = N // 2
    z1 = sum(1 for n in ns if n < h and p[n] % l == 0); m1 = sum(1 for n in ns if n < h)
    res[l] = dict(m=m, zeros=z, expected_x_l=Fraction_str if False else None) if False else dict(m=m, zeros=z, exp_zeros_num_den="%d/%d" % (m, l), excess_ratio="%d/%d" % (l * z - m, m),
                  within_4sigma=bool(ok), first_half="%d/%d" % (z1, m1), second_half="%d/%d" % (z - z1, m - m1))
    ok_all = ok_all and ok
# controls: a deliberately wrong expectation (1/(l+1)) must be rejected; and the class itself must be 100% zero
ctrl = {}
for l in (5, 7, 11):
    cls = pow(24, -1, l) % l
    inc = [n for n in range(N) if n % l == cls]
    ctrl["l=%d class all zero" % l] = all(p[n] % l == 0 for n in inc)
for l in (5, 7, 11):
    cls = pow(24, -1, l) % l
    ns = [n for n in range(N) if n % l != cls]
    m = len(ns); z = sum(1 for n in ns if p[n] % l == 0)
    # wrong expectation 1/(l+1): reject if (z*(l+1)-m)^2*? use same band with sigma for q=1/(l+1): sigma^2*(l+1)^2 = m*l/(1)*... exact: (z(l+1)-m)^2 >= 16 m l
    ctrl["l=%d wrong expectation 1/%d rejected" % (l, l + 1)] = (z * (l + 1) - m) ** 2 >= 16 * m * l
emit(id="H35", ok=bool(ok_all), range="p(n), n<%d" % N, cases=N * len(L), controls_failed=sum(1 for v in ctrl.values() if v),
     controls_total=len(ctrl), seconds=round(time.time() - t0, 2), detail=dict(per_l=res, controls=ctrl))
