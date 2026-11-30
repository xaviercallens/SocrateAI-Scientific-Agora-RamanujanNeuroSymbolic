"""H35 iteration 2 (exploratory, not a claim): zero fractions of p(n) mod l by residue class n mod l and n mod l^2."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _qint import emit
N = 60000
L = (13, 17, 19, 23)
M = 13*17*19*23
p = [0] * N; p[0] = 1
pent = []; k = 1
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
out = {}
for l in L:
    byc = {}
    for r in range(l):
        ns = [n for n in range(r, N, l)]
        byc[r] = "%d/%d" % (sum(1 for n in ns if p[n] % l == 0), len(ns))
    l2 = {}
    for r in range(l * l):
        ns = range(r, N, l * l)
        z = sum(1 for n in ns if p[n] % l == 0)
        l2[r] = z * l * l * 1000 // N
    # classes mod l^2 whose zero permille > 1.5 * 1000/l and not inside Ramanujan class
    cls = pow(24, -1, l) % l if l > 3 else None
    hot = sorted((v, r) for r, v in l2.items() if v > 1500 // l and (r % l != cls))[::-1][:8]
    out[l] = dict(by_class=byc, hot_mod_l2_permille=hot)
emit(id="H35_disc", detail=out)
