"""Exact integer q-series helpers shared by the autoresearch experiments (Python ints only).
A series is a list of N Python ints (coefficients of q^0..q^(N-1)). No floating point anywhere."""
import json, time


def one(N):
    return [1] + [0] * (N - 1)


def mul_1m(a, k, s=1):
    """a * (1 - s*q^k), in place, truncated."""
    for i in range(len(a) - 1, k - 1, -1):
        a[i] -= s * a[i - k]
    return a


def div_1m(a, k):
    """a / (1 - q^k), in place."""
    for i in range(k, len(a)):
        a[i] += a[i - k]
    return a


def mul(a, b):
    N = len(a)
    out = [0] * N
    for i, x in enumerate(a):
        if x:
            for j in range(N - i):
                y = b[j]
                if y:
                    out[i + j] += x * y
    return out


def inv(a):
    """Inverse of a series with a[0] = +-1."""
    N = len(a)
    assert a[0] in (1, -1)
    b = [0] * N
    b[0] = a[0]
    for n in range(1, N):
        b[n] = -a[0] * sum(a[k] * b[n - k] for k in range(1, n + 1))
    return b


def residue_ratio(N, m, num, den):
    """prod_{k<N, k mod m in num} (1-q^k) / prod_{k<N, k mod m in den} (1-q^k)."""
    a = one(N)
    numset, denset = {x % m for x in num}, {x % m for x in den}
    for k in range(1, N):
        r = k % m
        if r in numset:
            mul_1m(a, k)
        if r in denset:
            div_1m(a, k)
    return a


def theta_ratio(N, m, a, b):
    """(q^a,q^(m-a);q^m)_inf / (q^b,q^(m-b);q^m)_inf."""
    return residue_ratio(N, m, (a, m - a), (b, m - b))


def partitions(N):
    """p(0..N-1) by Euler's pentagonal recurrence."""
    p = [0] * N
    p[0] = 1
    for n in range(1, N):
        s, k = 0, 1
        while True:
            g1 = k * (3 * k - 1) // 2
            if g1 > n:
                break
            sg = 1 if k % 2 else -1
            s += sg * p[n - g1]
            g2 = k * (3 * k + 1) // 2
            if g2 <= n:
                s += sg * p[n - g2]
            k += 1
        p[n] = s
    return p


def primes_below(N):
    s = bytearray([1]) * N
    s[0:2] = b"\x00\x00"
    for i in range(2, int(N ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = bytearray(len(s[i * i::i]))
    return [i for i in range(N) if s[i]]


def v2(x):
    x = abs(x)
    c = 0
    while x and x % 2 == 0:
        x //= 2
        c += 1
    return c


def emit(**kw):
    print(json.dumps(kw, sort_keys=True, default=str))
