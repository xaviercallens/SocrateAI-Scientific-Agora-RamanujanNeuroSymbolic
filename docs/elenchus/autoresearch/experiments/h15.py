#!/usr/bin/env python3
"""H15: product-exponent (eta-quotient) classification of notebook sequences. Exact integers only."""
import json, time, os
t0 = time.time()
HERE = os.path.dirname(os.path.abspath(__file__))
SEQ = os.path.join(HERE, '..', '..', 'lost_notebook', 'sequences.json')

def exponents(a):
    """a[0]=1, integer. Return e_1..e_{L-1} with A = prod (1-q^d)^(-e_d)."""
    L = len(a); c = [0]*L; e = [0]*L
    for k in range(1, L):
        c[k] = k*a[k] - sum(c[j]*a[k-j] for j in range(1, k))
        s = c[k] - sum(d*e[d] for d in range(1, k) if k % d == 0)
        assert s % k == 0
        e[k] = s//k
    return e[1:]

def periodic(e, maxM=12, minchecks=12):
    for M in range(1, maxM+1):
        n = len(e)-M
        if n >= minchecks and all(e[i] == e[i+M] for i in range(n)):
            return M
    return None

def classify(coeffs):
    s = next((i for i, x in enumerate(coeffs) if x), None)
    if s is None: return None
    a = coeffs[s:]
    if abs(a[0]) != 1: return 'lead_not_unit'
    if a[0] == -1: a = [-x for x in a]
    # allow q -> -q variant: try both
    e1 = exponents(a); M1 = periodic(e1)
    b = [x*(-1)**i for i, x in enumerate(a)]
    e2 = exponents(b); M2 = periodic(e2)
    if M1 or M2: return 'periodic'
    return 'not_periodic'

d = json.load(open(SEQ))
res = {}
rows = [s for s in d.values() if not s['param'] and not s['trivial'] and len(s['coeffs']) >= 40]
from collections import Counter
cnt = Counter(); mock_periodic = []
for s in rows:
    c = classify(s['coeffs'])
    cnt[(s['kind'], c)] += 1
    if s['kind'] == 'mock_theta' and c == 'periodic': mock_periodic.append(s['ids'][0])
# positive control: known eta quotients / theta
def series_prod(f, N=40):
    """prod_{k>=1} prod_{d in f} (1-q^{d k})^{f[d]} (eta-quotient-like), truncated."""
    a = [1]+[0]*(N-1)
    for d, ex in f.items():
        for k in range(1, N):
            m = d*k
            if m >= N: break
            for _ in range(abs(ex)):
                if ex > 0: a = [a[i]-(a[i-m] if i >= m else 0) for i in range(N)]
                else:
                    for i in range(m, N): a[i] += a[i-m]
    return a
pos = [series_prod({1:-1}), series_prod({1:1,2:-1,3:-1,6:1}), series_prod({1:24})]
pos_ok = sum(classify(x) == 'periodic' for x in pos)
# negative control: perturb a coefficient of an eta quotient (q^7 term +1)
neg = []
for x in pos:
    y = list(x); y[7] += 1; neg.append(y)
neg_ok = sum(classify(y) == 'not_periodic' for y in neg)
# negative control 2: the partition function times 1+q^3 (not an eta quotient)
y = [x for x in series_prod({1:-1})]; y = [y[i]+(y[i-3] if i>=3 else 0) for i in range(40)]
neg_ok += classify(y) == 'not_periodic'
out = {"id": "H15", "ok": len(mock_periodic) == 0 and pos_ok == 3 and neg_ok == 4,
       "range": "40 coefficients, periods M<=12 (>=12 equalities), also q->-q",
       "cases": len(rows), "controls_failed": (3-pos_ok)+(4-neg_ok), "controls_total": 7,
       "seconds": round(time.time()-t0, 2),
       "detail": {"counts": {f"{k}|{v}": n for (k, v), n in sorted(cnt.items())},
                  "mock_theta_periodic_ids": mock_periodic}}
print(json.dumps(out))
