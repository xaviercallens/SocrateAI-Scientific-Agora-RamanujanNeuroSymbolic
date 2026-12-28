"""H12: which pieces of the 8-dissection of omega(q) are eta quotients, and Wang's identity for the piece 8m+3.

c(n): coefficient of q^n in omega(q) = sum_{n>=0} q^{2n(n+1)}/(q;q^2)_{n+1}^2 (exact integers).
For each r, the series sum_m c(8m+r) q^m is written f0 * prod_k (1 - q^k)^{a_k}; it is an eta quotient in
E1, E2, E4 exactly when a_k depends only on gcd(k, 4) (checked on k <= K). Wang's identity
sum_m c(8m+3) q^m = 4 E2^10 / E1^9 is checked for m <= K by direct multiplication.
Exit code 0 only if the checks written below hold.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from prodexp import product_exponents

K = 48

def omega(N: int) -> list[int]:
    c = [0] * N
    n = 0
    while 2 * n * (n + 1) < N:
        t = [0] * N
        t[2 * n * (n + 1)] = 1
        for j in range(n + 1):
            k = 2 * j + 1
            for _ in range(2):
                for i in range(k, N):
                    t[i] += t[i - k]
        for i in range(N):
            c[i] += t[i]
        n += 1
    return c

def E(k: int, M: int) -> list[int]:
    a = [0] * (M + 1); a[0] = 1
    n = 1
    while k * n <= M:
        for i in range(M, k * n - 1, -1):
            a[i] -= a[i - k * n]
        n += 1
    return a

def mul(a: list[int], b: list[int], M: int) -> list[int]:
    r = [0] * (M + 1)
    for i, x in enumerate(a[: M + 1]):
        if x:
            for j in range(M + 1 - i):
                r[i + j] += x * b[j]
    return r

def inv(a: list[int], M: int) -> list[int]:
    r = [0] * (M + 1); r[0] = 1
    for n in range(1, M + 1):
        r[n] = -sum(a[k] * r[n - k] for k in range(1, n + 1))
    return r

def power(a: list[int], e: int, M: int) -> list[int]:
    if e < 0:
        a, e = inv(a, M), -e
    r = [1] + [0] * M
    for _ in range(e):
        r = mul(r, a, M)
    return r

c = omega(8 * K + 16)
ok = True
eta = {}
for r in range(8):
    seq = [c[8 * m + r] for m in range(K + 1)]
    a = product_exponents(seq, K)
    by_class = {g: {a[k] for k in range(1, K + 1) if (k % 4 == 0 and g == 4) or (k % 4 == 2 and g == 2) or (k % 2 == 1 and g == 1)} for g in (1, 2, 4)}
    is_eta = all(len(v) == 1 for v in by_class.values())
    if is_eta:
        x = next(iter(by_class[1])); y = next(iter(by_class[2])) - x; z = next(iter(by_class[4])) - x - y
        eta[r] = (seq[0], int(x), int(y), int(z))
    print(f"c(8m+{r}): f0 = {seq[0]}; eta quotient E1^a E2^b E4^c: {eta.get(r, 'no')}")
expected = {1: (2, -11, 16, -4), 3: (4, -9, 10, 0), 5: (8, -7, 4, 4)}
ok &= eta == expected
lhs = [c[8 * m + 3] for m in range(K + 1)]
rhs = [4 * v for v in mul(power(E(2, K), 10, K), power(E(1, K), -9, K), K)]
wang = lhs == rhs
print(f"Wang's identity sum c(8m+3) q^m = 4 E2^10/E1^9 for m <= {K}: {wang}")
ok &= wang
print("all as expected:", ok)
sys.exit(0 if ok else 1)
