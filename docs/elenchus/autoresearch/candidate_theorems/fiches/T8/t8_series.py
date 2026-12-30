"""Exact integer power-series toolkit for fiche T8 (K3 elliptic genus congruences).

All series are Python lists of int (coefficient of x^i at index i), truncated to a
given length.  Multiplication uses Kronecker substitution with Python big ints,
so everything is exact.  No floating point anywhere.
"""


def _pack(a, B):
    return int.from_bytes(b"".join(x.to_bytes(B, "little") for x in a), "little")


def _unpack(n, B, L):
    bs = n.to_bytes(B * L, "little")
    return [int.from_bytes(bs[i * B:(i + 1) * B], "little") for i in range(L)]


def mul(a, b, L):
    """Exact product of two integer series, truncated to length L."""
    a = list(a[:L])
    b = list(b[:L])
    if not a or not b:
        return [0] * L
    ma = max(abs(x) for x in a).bit_length()
    mb = max(abs(x) for x in b).bit_length()
    if ma == 0 or mb == 0:
        return [0] * L
    bits = ma + mb + min(len(a), len(b)).bit_length() + 2
    B = bits // 8 + 1
    ap = [x if x > 0 else 0 for x in a]
    an = [-x if x < 0 else 0 for x in a]
    bp = [x if x > 0 else 0 for x in b]
    bn = [-x if x < 0 else 0 for x in b]
    Pap, Pan, Pbp, Pbn = (_pack(v, B) for v in (ap, an, bp, bn))
    P = Pap * Pbp + Pan * Pbn
    Q = Pap * Pbn + Pan * Pbp
    S = len(a) + len(b)
    p = _unpack(P, B, S)
    q = _unpack(Q, B, S)
    out = [p[i] - q[i] for i in range(min(L, S))]
    return out + [0] * (L - len(out))


def inv(f, L):
    """Inverse of an integer series with f[0] = +-1 (exact, Newton iteration)."""
    assert f[0] in (1, -1)
    g = [f[0]]
    k = 1
    while k < L:
        k = min(2 * k, L)
        fg = mul(f, g, k)
        t = [-x for x in fg]
        t[0] += 2
        g = mul(g, t, k)
    return g[:L]


def power(f, e, L):
    if e < 0:
        return power(inv(f, L), -e, L)
    r = [1] + [0] * (L - 1)
    base = list(f[:L]) + [0] * (L - len(f[:L]))
    while e:
        if e & 1:
            r = mul(r, base, L)
        e >>= 1
        if e:
            base = mul(base, base, L)
    return r


def euler(L):
    """(x;x)_inf = prod (1-x^n), via the pentagonal number theorem."""
    a = [0] * L
    k = 0
    while True:
        done = True
        for kk in ((k,) if k == 0 else (k, -k)):
            e = kk * (3 * kk - 1) // 2
            if e < L:
                a[e] += -1 if kk % 2 else 1
                done = False
        if done and k > 0:
            break
        k += 1
    return a


def dilate(f, m, L):
    """f(x^m), truncated to length L."""
    out = [0] * L
    for i, c in enumerate(f):
        if i * m >= L:
            break
        out[i * m] = c
    return out


def theta3(L):
    """sum_{n in Z} x^{n^2}"""
    a = [0] * L
    n = 0
    while n * n < L:
        a[n * n] += 1 if n == 0 else 2
        n += 1
    return a


def theta4(L):
    """sum_{n in Z} (-1)^n x^{n^2}"""
    a = [0] * L
    n = 0
    while n * n < L:
        a[n * n] += 1 if n == 0 else 2 * (-1) ** n
        n += 1
    return a


def psi(L):
    """sum_{k>=0} x^{k(k+1)/2}"""
    a = [0] * L
    k = 0
    while k * (k + 1) // 2 < L:
        a[k * (k + 1) // 2] += 1
        k += 1
    return a


def sparse_mul(s, f, L):
    """product with a sparse series s (few nonzero terms)."""
    out = [0] * L
    nz = [(i, c) for i, c in enumerate(s[:L]) if c]
    for i, c in nz:
        for j in range(0, L - i):
            v = f[j]
            if v:
                out[i + j] += c * v
    return out


def sigma(n):
    s = 0
    d = 1
    while d * d <= n:
        if n % d == 0:
            s += d
            if d * d != n:
                s += n // d
        d += 1
    return s
