"""Shared exact tools of round 11 (H144 to H149): integer power series truncated at x^N.

Everything is Python integers: no floating point. A series is a list c[0..N-1] of the coefficients of
x^0 .. x^(N-1). Written 2026-12-28 by an AI agent (Claude); no human review.
"""
from __future__ import annotations


def mul(a: list[int], b: list[int], n: int) -> list[int]:
    """a * b modulo x^n."""
    out = [0] * n
    for i, ai in enumerate(a[:n]):
        if ai:
            for j, bj in enumerate(b[: n - i]):
                if bj:
                    out[i + j] += ai * bj
    return out


def inverse(a: list[int], n: int) -> list[int]:
    """1 / a modulo x^n; needs a[0] = +-1."""
    if a[0] not in (1, -1):
        raise ValueError("leading coefficient must be +-1")
    out = [0] * n
    out[0] = a[0]
    for k in range(1, n):
        s = sum(a[j] * out[k - j] for j in range(1, min(k, len(a) - 1) + 1))
        out[k] = -s * a[0]
    return out


def poch(start: int, step: int, n: int, count: int | None = None) -> list[int]:
    """(x^start; x^step)_count = prod_{j < count} (1 - x^(start + j step)) modulo x^n; count None = infinite.
    start = 0 is not allowed (the factor would be 0)."""
    if start <= 0 or step <= 0:
        raise ValueError("start and step must be positive")
    out = [0] * n
    out[0] = 1
    j = 0
    while (count is None or j < count) and start + j * step < n:
        e = start + j * step
        for i in range(n - 1, e - 1, -1):
            out[i] -= out[i - e]
        j += 1
    return out


def poch_plus(start: int, step: int, n: int, count: int | None = None) -> list[int]:
    """(-x^start; x^step)_count = prod (1 + x^(start + j step))."""
    out = [0] * n
    out[0] = 1
    j = 0
    while (count is None or j < count) and start + j * step < n:
        e = start + j * step
        for i in range(n - 1, e - 1, -1):
            out[i] += out[i - e]
        j += 1
    return out


def product_from_exponents(exps: dict[int, int], n: int) -> list[int]:
    """prod_{m >= 1} (1 - x^m)^(-a_m) modulo x^n, with a_m = exps[m] (missing = 0)."""
    out = [0] * n
    out[0] = 1
    for m in range(1, n):
        k = exps.get(m, 0)
        for _ in range(abs(k)):
            if k > 0:
                for i in range(m, n):
                    out[i] += out[i - m]
            else:
                for i in range(n - 1, m - 1, -1):
                    out[i] -= out[i - m]
    return out


def euler_exponents(c: list[int]) -> list[int]:
    """The integers a_1 .. a_(N-1) with c = prod (1 - x^m)^(-a_m) modulo x^N; needs c[0] = 1 (else ValueError).
    a[0] is 0. Exact: each a_m is the unique value that fixes the coefficient of x^m."""
    if c[0] != 1:
        raise ValueError("c[0] must be 1")
    n = len(c)
    a = [0] * n
    cur = [0] * n
    cur[0] = 1
    for m in range(1, n):
        k = c[m] - cur[m]
        a[m] = k
        for _ in range(abs(k)):
            if k > 0:
                for i in range(m, n):
                    cur[i] += cur[i - m]
            else:
                for i in range(n - 1, m - 1, -1):
                    cur[i] -= cur[i - m]
    return a


def smallest_period(a: list[int], first: int = 1) -> int | None:
    """Smallest P with a[m] = a[m + P] for all first <= m, m + P < len(a), requiring at least two full periods
    to be seen; None if no such P <= (len(a) - first) // 2."""
    L = len(a) - first
    for p in range(1, L // 2 + 1):
        if all(a[m] == a[m + p] for m in range(first, len(a) - p)):
            return p
    return None


def theta_f(a_exp: int, b_exp: int, n: int, sa: int = 1, sb: int = 1) -> list[int]:
    """Ramanujan's f(sa x^a_exp, sb x^b_exp) = sum_{k in Z} A^(k(k+1)/2) B^(k(k-1)/2), with A = sa x^a, B = sb x^b
    and sa, sb in {1, -1}, modulo x^n."""
    out = [0] * n
    k = 0
    while True:
        done = True
        for kk in ((k, -k - 1) if k >= 0 else ()):
            for kv in (kk,):
                p, q = kv * (kv + 1) // 2, kv * (kv - 1) // 2
                e = a_exp * p + b_exp * q
                if e < n:
                    out[e] += (sa ** p) * (sb ** q)
                    done = False
        if done:
            break
        k += 1
    return out


def shift(a: list[int], s: int, n: int) -> list[int]:
    """x^s * a modulo x^n (s >= 0)."""
    return ([0] * s + a)[:n]


def add(*series: list[int], n: int, signs: tuple[int, ...] | None = None) -> list[int]:
    signs = signs or (1,) * len(series)
    return [sum(sg * s[i] for sg, s in zip(signs, series)) for i in range(n)]


def dilate(a: list[int], d: int, n: int) -> list[int]:
    """a(x^d) modulo x^n."""
    out = [0] * n
    for i, v in enumerate(a):
        if i * d >= n:
            break
        out[i * d] = v
    return out
