# T7: large-range consistency check of the level-2 reformulation, mod 7.
#   W(q) = (1/4) E(q) [ -2^24 q (q^2;q^2)^43/(q;q)^46 - 19*2^12 (q^2;q^2)^19/(q;q)^22 ]
# (constants A = -1, B = -19 from t7_wang.py).  Claim (from Wang's Lemma 5.1, p = 7):
#   w(b) = 2 (1 + chi7(3b+2)) c(b)  (mod 7)   whenever 7 does not divide 3b+2.
# Computed mod 7 with numpy FFT products; compared with c(n) mod 385 from t7_big.py
# (file c_mod385_hecke.npy).  Run: python -I t7_wang_big.py [NW]
import sys
import numpy as np

NW = int(sys.argv[1]) if len(sys.argv) > 1 else 300_000
p = 7


def mulmod(a, b, L):
    n = 1
    while n < len(a) + len(b): n *= 2
    r = np.fft.irfft(np.fft.rfft(a.astype(np.float64), n) * np.fft.rfft(b.astype(np.float64), n), n)[:L]
    return np.rint(r).astype(np.int64) % p


def euler(L, step):
    e = np.zeros(L, dtype=np.int64); e[0] = 1; k = 1
    while True:
        g1 = k * (3 * k - 1) // 2; g2 = k * (3 * k + 1) // 2
        if step * g1 >= L: break
        s = -1 if k % 2 else 1
        e[step * g1] += s
        if step * g2 < L: e[step * g2] += s
        k += 1
    return e % p


def inverse(h, L):
    g = np.array([pow(int(h[0]), p - 2, p)], dtype=np.int64); cur = 1
    while cur < L:
        cur = min(2 * cur, L)
        t = (-mulmod(h[:cur], g, cur)) % p; t[0] = (t[0] + 2) % p
        g = mulmod(g, t, cur)
    return g[:L]


def power(h, e, L):
    if e < 0:
        h = inverse(h, L); e = -e
    r = np.zeros(L, dtype=np.int64); r[0] = 1
    base = h.copy()
    while e:
        if e & 1: r = mulmod(r, base, L)
        base = mulmod(base, base, L); e >>= 1
    return r


L = NW + 1
f1 = euler(L, 1); f2 = euler(L, 2)
n = np.arange(L)
sig = np.zeros(L, dtype=np.int64)
for d in range(1, L, 2):
    sig[d::d] += d
E = (24 * sig) % p; E[0] = 1
P1 = mulmod(power(f2, 43, L), power(f1, -46, L), L)
P1 = np.concatenate([[0], P1[:-1]])                 # times q
P2 = mulmod(power(f2, 19, L), power(f1, -22, L), L)
inner = ((-pow(2, 24, p)) * P1 + (-19 * pow(2, 12, p)) * P2) % p
W = (mulmod(E, inner, L) * pow(4, p - 2, p)) % p

C = np.load("c_mod385_hecke.npy")[:L] % p
s = (3 * n + 2) % p
sq = {1, 2, 4}
chi = np.array([0, 1, 1, -1, 1, -1, -1])[s]
mask = s != 0
pred = (2 * (1 + chi) * C) % p
ok = bool(np.all(W[mask] == pred[mask]))
print(f"NW = {NW}: w(b) = 2(1+chi7(3b+2)) c(b) mod 7 for all b <= NW with 7 not | 3b+2: {ok}")
cls = (n % 8 == 7) & (chi == 1)
print(f"   T7 classes: w(b) = 0 mod 7 on {int((W[cls] == 0).sum())}/{int(cls.sum())}")
