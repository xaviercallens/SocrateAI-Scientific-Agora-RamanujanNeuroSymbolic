"""Check Hickerson's Theorem 5.0 as reported: F0 = R_{0,2}(0,7), F1 = q R_{2,3}(6,7), F2 = R_{1,2}(2,7),
with R_{b,c}(d,t) = sum_n (N(b,t,tn+d) - N(c,t,tn+d)) q^n, N(r,t,n) = #partitions of n with rank = r mod t.
Ranks from R(z;q) = sum_n q^{n^2} / ((zq;q)_n (q/z;q)_n), coefficients in Z[z]/(z^7-1). Exact integers."""
import sys
M = int(sys.argv[1]) if len(sys.argv) > 1 else 40
NMAX = 7 * M + 3
T = 7
def mul_lin(series, k, e):  # multiply by 1/(1 - z^e q^k)
    for n in range(k, NMAX + 1):
        src = series[n - k]
        dst = series[n]
        for r in range(T):
            dst[(r + e) % T] += src[r]
R = [[0] * T for _ in range(NMAX + 1)]
n = 0
while n * n <= NMAX:
    s = [[0] * T for _ in range(NMAX + 1)]
    s[n * n][0] = 1
    for k in range(1, n + 1):
        mul_lin(s, k, 1); mul_lin(s, k, -1)
    for i in range(NMAX + 1):
        for r in range(T):
            R[i][r] += s[i][r]
    n += 1
N = lambda r, m: R[m][r % T]
# coefficients of F0, F1 (from n = 1), F2 by the definitions
def series(terms):
    out = [0] * (M + 1)
    for e, ks in terms:
        if e > M: continue
        s = [0] * (M + 1); s[e] = 1
        for k in ks:
            for i in range(k, M + 1): s[i] += s[i - k]
        for i in range(M + 1): out[i] += s[i]
    return out
a0 = series([(n * n, range(n + 1, 2 * n + 1)) for n in range(0, M + 1)])
a1 = series([(n * n, range(n, 2 * n)) for n in range(1, M + 1)])
a2 = series([(n * n + n, range(n + 1, 2 * n + 2)) for n in range(0, M + 1)])
p = [sum(R[m]) for m in range(NMAX + 1)]
assert p[:10] == [1, 1, 2, 3, 5, 7, 11, 15, 22, 30], p[:10]
ok0 = all(a0[m] == N(0, 7 * m) - N(2, 7 * m) for m in range(M + 1))
ok1 = all(a1[m] == (N(2, 7 * m - 1) - N(3, 7 * m - 1) if m >= 1 else 0) for m in range(M + 1))
ok2 = all(a2[m] == N(1, 7 * m + 2) - N(2, 7 * m + 2) for m in range(M + 1))
alt0 = all(a0[m] == N(0, 7 * m) - N(3, 7 * m) for m in range(M + 1))
# control: a wrong residue must fail
ctl = all(a0[m] == N(0, 7 * m) - N(1, 7 * m) for m in range(M + 1))
print({"M": M, "partition numbers ok": True, "F0 = R02(0,7)": ok0, "F0 = R03(0,7)": alt0,
       "F1 = q R23(6,7)": ok1, "F2 = R12(2,7)": ok2, "control F0 = R01(0,7) (must be False)": ctl,
       "a0[0..12]": a0[:13], "a1[0..12]": a1[:13], "a2[0..12]": a2[:13]})

# ratios at a few large m (observation only; no claim on the limit)
def coeffs_upto(K):
    def ser(terms):
        out = [0] * (K + 1)
        for e, ks in terms:
            if e > K: continue
            s = [0] * (K + 1); s[e] = 1
            for k in ks:
                for i in range(k, K + 1): s[i] += s[i - k]
            for i in range(K + 1): out[i] += s[i]
        return out
    n_max = int(K ** 0.5) + 1
    return (ser([(n * n, range(n + 1, 2 * n + 1)) for n in range(0, n_max + 1)]),
            ser([(n * n, range(n, 2 * n)) for n in range(1, n_max + 1)]),
            ser([(n * n + n, range(n + 1, 2 * n + 2)) for n in range(0, n_max + 1)]))
if len(sys.argv) > 2:
    K = int(sys.argv[2])
    b0, b1, b2 = coeffs_upto(K)
    assert b0[:M + 1] == a0 and b1[:M + 1] == a1 and b2[:M + 1] == a2
    print({"ratios a0/a2, a1/a2 at m": {m: [round(b0[m] / b2[m], 4), round(b1[m] / b2[m], 4)]
                                        for m in (K // 8, K // 4, K // 2, K)}})
