"""H02: Rogers-Ramanujan, Goellnitz-Gordon, Andrews-Gordon (k=3) sum = product identities (calibration, known)."""
import time, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _qint import one, mul_1m, div_1m, mul, residue_ratio, emit, inv
t0 = time.time()
def qinv_poch(n, N):                    # 1/(q;q)_n
    a = one(N)
    for k in range(1, n + 1):
        div_1m(a, k)
    return a
def shift(a, s):
    N = len(a)
    return ([0] * s + a)[:N]
def add(a, b):
    return [x + y for x, y in zip(a, b)]
def prod_gen(N, m, excl):                # prod over n not in excl mod m of 1/(1-q^n)
    a = one(N)
    for k in range(1, N):
        if k % m not in excl:
            div_1m(a, k)
    return a
res = {}
N = 400
# Rogers-Ramanujan: sum q^(n^2+s n)/(q)_n = 1/(q^(1+s),q^(4-s);q^5)
for s, excl in ((0, {0, 2, 3}), (1, {0, 1, 4})):
    tot = [0] * N
    n = 0
    while n * n + s * n < N:
        tot = add(tot, shift(qinv_poch(n, N), n * n + s * n)); n += 1
    res["RR s=%d" % s] = tot == prod_gen(N, 5, excl)
    # control: wrong product (swap classes) must differ
    res["RR s=%d control" % s] = tot != prod_gen(N, 5, {0, 2, 3} if s else {0, 1, 4})
# Goellnitz-Gordon: sum q^(n^2+2sn)(-q;q^2)_n/(q^2;q^2)_n = 1/(q^(3s+1)... ) :
# s=0: 1/(q,q^4,q^7;q^8); s=1: 1/(q^3,q^4,q^5;q^8)
for s, excl in ((0, {0, 2, 3, 5, 6}), (1, {0, 1, 2, 6, 7})):
    tot = [0] * N
    n = 0
    while n * n + 2 * s * n < N:
        a = one(N)
        for k in range(1, n + 1):
            for i in range(N - 1, 2 * k - 2, -1):
                a[i] += a[i - (2 * k - 1)]       # * (1 + q^(2k-1))
            div_1m(a, 2 * k)
        tot = add(tot, shift(a, n * n + 2 * s * n)); n += 1
    res["GG s=%d" % s] = tot == prod_gen(N, 8, excl)
    res["GG s=%d control" % s] = tot != prod_gen(N, 8, {0, 1, 2, 6, 7} if s == 0 else {0, 2, 3, 5, 6})
# Andrews-Gordon k=3: sum q^(N1^2+N2^2 + s1 N1 + s2 N2)/((q)_n1 (q)_n2), N1=n1+n2, N2=n2
N2 = 150
inv_t = [qinv_poch(n, N2) for n in range(0, 20)]
for i, (lin, bad) in enumerate((((1, 1), 1), ((0, 1), 2), ((0, 0), 3))):
    tot = [0] * N2
    n1 = 0
    while n1 * n1 < N2:
        n2 = 0
        while (n1 + n2) ** 2 + n2 ** 2 < N2:
            e = (n1 + n2) ** 2 + n2 ** 2 + lin[0] * (n1 + n2) + lin[1] * n2
            if e < N2:
                tot = add(tot, shift(mul(inv_t[n1], inv_t[n2]), e))
            n2 += 1
        n1 += 1
    good = prod_gen(N2, 7, {0, bad, 7 - bad})
    res["AG k=3 i=%d" % (i + 1)] = tot == good
    wrong = prod_gen(N2, 7, {0, (bad % 3) + 1, 7 - ((bad % 3) + 1)})
    res["AG k=3 i=%d control" % (i + 1)] = tot != wrong
claims = {k: v for k, v in res.items() if "control" not in k}
ctrls = {k: v for k, v in res.items() if "control" in k}
emit(id="H02", ok=all(claims.values()) and all(ctrls.values()), range="q^0..q^%d (RR,GG), q^0..q^%d (AG)" % (N - 1, N2 - 1),
     cases=len(claims), controls_failed=sum(ctrls.values()), controls_total=len(ctrls),
     seconds=round(time.time() - t0, 2), detail=dict(claims=claims, controls=ctrls))
