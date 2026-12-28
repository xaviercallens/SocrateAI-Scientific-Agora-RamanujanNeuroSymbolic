"""Product exponents: write f = f0 * prod_{k>=1} (1 - q^k)^{a_k}; print a_k (rational if f0 does not divide)."""
from fractions import Fraction
def product_exponents(f: list[int], K: int) -> list[Fraction]:
    f0 = Fraction(f[0])
    g = [Fraction(x) / f0 for x in f[: K + 1]]
    # log derivative: q g'/g = sum_k a_k * (-k q^k/(1-q^k)) = -sum_n (sum_{k|n} k a_k) q^n
    # compute L = q g'/g
    inv = [Fraction(0)] * (K + 1); inv[0] = Fraction(1)
    for n in range(1, K + 1):
        inv[n] = -sum(g[k] * inv[n - k] for k in range(1, n + 1))
    dg = [n * g[n] for n in range(K + 1)]
    L = [sum(dg[k] * inv[n - k] for k in range(n + 1)) for n in range(K + 1)]
    a = [Fraction(0)] * (K + 1)
    for n in range(1, K + 1):
        s = -L[n] - sum(k * a[k] for k in range(1, n) if n % k == 0)
        a[n] = s / n
    return a
