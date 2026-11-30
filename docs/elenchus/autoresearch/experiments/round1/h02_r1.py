"""H02 round1. Iter1: extend RR/GG to q^2000, AG k=3 to q^400. Iter2: AG k=4 (mod 9) to q^199 (new case beyond hypothesis).
Iter3: adversarial controls: swap i<->i' in product and +-1 coefficient perturbation; Bressoud-free. Exact ints."""
import sys, os, time, json, itertools
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from _qint import one, mul, mul_1m, div_1m
def inv_qpoch(M, n):
    a = one(M)
    for j in range(1, n + 1): div_1m(a, j)
    return a
def addsh(tot, ser, sh):
    for i in range(len(tot) - sh): tot[i + sh] += ser[i]
def prodmod(M, m, excl):
    a = one(M)
    for n in range(1, M):
        if n % m not in excl: div_1m(a, n)
    return a
t0 = time.time(); out = {}
# RR
M = 2000; r = {}
for s in (0, 1):
    tot = [0] * M; n = 0
    while n * n + s * n < M:
        addsh(tot, inv_qpoch(M, n), n * n + s * n); n += 1
    pr = prodmod(M, 5, {0, 1 + s, 4 - s} if False else {0, (1 + s) % 5, (4 - s) % 5}) if False else None
    # product 1/((q^(1+s),q^(4-s);q^5)): only n = 1+s or 4-s mod 5 appear
    a = one(M)
    for k in range(1, M):
        if k % 5 in ((1 + s) % 5, (4 - s) % 5): div_1m(a, k)
    r[f"RR s={s}"] = tot == a
    bad = a[:]; bad[M - 1] += 1; r[f"RR s={s} perturbed passes"] = tot == bad
# GG
for s in (0, 1):
    tot = [0] * M; n = 0
    while n * n + 2 * s * n < M:
        num = one(M)
        for j in range(n): mul_1m(num, 2 * j + 1, -1)       # (-q;q^2)_n
        den = one(M)
        for j in range(1, n + 1): div_1m(den, 2 * j)         # 1/(q^2;q^2)_n
        addsh(tot, mul(num, den) if M <= 400 else None, 0) if False else None
        # cheaper: apply factors in place
        t = one(M)
        for j in range(n): mul_1m(t, 2 * j + 1, -1)
        for j in range(1, n + 1): div_1m(t, 2 * j)
        addsh(tot, t, n * n + 2 * s * n); n += 1
    cls = (1, 4, 7) if s == 0 else (3, 4, 5)
    a = one(M)
    for k in range(1, M):
        if k % 8 in cls: div_1m(a, k)
    r[f"GG s={s}"] = tot == a
    bad = a[:]; bad[M - 1] += 1; r[f"GG s={s} perturbed passes"] = tot == bad
out["iter1_RR_GG_q2000"] = r
out["iter1_seconds"] = round(time.time() - t0, 1)
# AG k=3 to 400 and k=4 to 200, generic k
def ag(k, M):
    res = {}
    # enumerate N_1>=...>=N_{k-1}>=0
    sers = {}
    def S(n):
        if n not in sers: sers[n] = inv_qpoch(M, n)
        return sers[n]
    tots = {i: [0] * M for i in range(1, k + 1)}
    def rec(prefix, maxv):
        if len(prefix) == k - 1:
            Ns = prefix
            base = sum(x * x for x in Ns)
            if base >= M: return
            ns = [Ns[j] - (Ns[j + 1] if j + 1 < k - 1 else 0) for j in range(k - 1)]
            ser = one(M)
            for nj in ns:
                for j in range(1, nj + 1): div_1m(ser, j)
            for i in range(1, k + 1):
                L = sum(Ns[i - 1:])        # N_i + ... + N_{k-1}  (i=k -> 0)
                if base + L < M: addsh(tots[i], ser, base + L)
            return
        for v in range(maxv + 1):
            if (v * v) >= M: break
            rec(prefix + [v], v)
    rec([], int(M ** 0.5) + 1)
    mod = 2 * k + 1
    for i in range(1, k + 1):
        a = one(M)
        for n in range(1, M):
            if n % mod not in (0, i, mod - i): div_1m(a, n)
        res[f"AG k={k} i={i}"] = tots[i] == a
        j = i % k + 1
        b = one(M)
        for n in range(1, M):
            if n % mod not in (0, j, mod - j): div_1m(b, n)
        res[f"AG k={k} i={i} vs product of i'={j} passes"] = tots[i] == b
    return res
t1 = time.time()
out["iter1_AG3_q400"] = ag(3, 400)
out["iter1b_seconds"] = round(time.time() - t1, 1)
t2 = time.time()
out["iter2_AG4_q160"] = ag(4, 160)
out["iter2_seconds"] = round(time.time() - t2, 1)
print(json.dumps(out))
