# T7: c(n) mod 7 (and mod 5, 11) for n <= NBIG, by the Hecke-type identity
#   (q^2;q^2)_inf * omega(q) = sum_{m>=0} (-1)^m q^{3m(m+1)} (1+q^{2m+1})/(1-q^{2m+1})
# (classical; re-checked here coefficient by coefficient against the exact values of
#  t7_verify.py for n <= 20000), then multiplication by 1/(q^2;q^2)_inf computed by
# Newton inversion with FFT products, all reduced mod 385 = 5*7*11.  Each factor is
# split into base-20 digits, so every FFT convolution value is < 20*20*2^23 < 2^32,
# far below the float64 rounding threshold; rint() recovers the integers.
# Control: the result is compared with the exact values (t7_verify.py) for n <= 20000.
# Run: python -I t7_big.py [NBIG]
import sys, json, time
import numpy as np

NBIG = int(sys.argv[1]) if len(sys.argv) > 1 else 2_100_000
MODS = (5, 7, 11)
P = 5 * 7 * 11          # work mod 385 so one pass serves the three primes


def mulmod(a, b, L, p):
    n = 1
    while n < len(a) + len(b):
        n *= 2
    fa = np.fft.rfft(a.astype(np.float64), n)
    fb = np.fft.rfft(b.astype(np.float64), n)
    r = np.fft.irfft(fa * fb, n)[:L]
    return np.rint(r).astype(np.int64) % p


def mulmod_safe(a, b, L, p):
    # split each factor into base-20 digits to keep FFT values small (p = 385)
    B = 20
    a0, a1 = a % B, a // B
    b0, b1 = b % B, b // B
    r00 = mulmod(a0, b0, L, 10**12); r01 = mulmod(a0, b1, L, 10**12)
    r10 = mulmod(a1, b0, L, 10**12); r11 = mulmod(a1, b1, L, 10**12)
    return (r00 + B * (r01 + r10) + B * B * r11) % p


def euler_mod(L, p):
    e = np.zeros(L, dtype=np.int64)
    e[0] = 1
    k = 1
    while True:
        g1 = k * (3 * k - 1) // 2; g2 = k * (3 * k + 1) // 2
        if g1 >= L: break
        s = -1 if k % 2 else 1
        e[g1] += s
        if g2 < L: e[g2] += s
        k += 1
    return e % p


def inverse_mod(h, L, p):
    g = np.array([1], dtype=np.int64)
    cur = 1
    while cur < L:
        cur = min(2 * cur, L)
        hg = mulmod_safe(h[:cur], g, cur, p)
        two_minus = (-hg) % p
        two_minus[0] = (two_minus[0] + 2) % p
        g = mulmod_safe(g, two_minus, cur, p)
    return g[:L]


t0 = time.time()
N = NBIG
A = np.zeros(N + 1, dtype=np.int64)
m = 0
while 3 * m * (m + 1) <= N:
    s = 3 * m * (m + 1); d = 2 * m + 1; sg = 1 if m % 2 == 0 else -1
    A[s] += sg
    A[s + d::d] += 2 * sg
    m += 1
A %= P
half = N // 2 + 1
pinv = inverse_mod(euler_mod(half, P), half, P)        # 1/(q;q) mod P
Pq2 = np.zeros(N + 1, dtype=np.int64)
Pq2[0::2] = pinv[: (N // 2) + 1]
C = mulmod_safe(A, Pq2, N + 1, P)
t1 = time.time()

D = json.load(open("t7_data.json"))
exact = [int(x) for x in D["c"]]
ok = all(int(C[n]) == exact[n] % P for n in range(len(exact)))

np.save("c_mod385_hecke.npy", C)
out = {"NBIG": N, "time_s": round(t1 - t0, 1), "agrees_with_exact_n<=20000_mod385": ok}


def leg(a, p):
    a %= p
    if a == 0: return 0
    return 1 if pow(a, (p - 1) // 2, p) == 1 else -1

laws = {5: (3, -1), 7: (7, 1), 11: (3, 1)}
n = np.arange(N + 1)
for l, (r, eps) in laws.items():
    resid = (3 * n + 2) % l
    sq = {(x * x) % l for x in range(1, l)}
    chi = np.array([0] + [1 if x in sq else -1 for x in range(1, l)])[resid]
    mask = (n % 8 == r) & (chi == eps)
    cl = C[mask] % l
    out[f"law_mod{l}"] = {"cases": int(mask.sum()), "violations": int((cl != 0).sum())}
    # control: same class mod 8, opposite sign
    m2 = (n % 8 == r) & (chi == -eps)
    out[f"control_mod{l}_opposite_sign_divisible"] = [int((C[m2] % l == 0).sum()), int(m2.sum())]
print(json.dumps(out, indent=1))
