"""T5 (H162): exact power-series tools (integers only, standard library).

Notation of the fiche: x = q^3, J_r = (x^r, x^(24-r), x^24; x^24)_inf, and [r] = (x^r; x^24)_inf.
A series is a list of ints (coefficients of x^0 .. x^(N-1)).
"""


def mul(a, b, n):
    out = [0] * n
    for i, ai in enumerate(a[:n]):
        if ai:
            for j, bj in enumerate(b[:n - i]):
                if bj:
                    out[i + j] += ai * bj
    return out


def add(*terms):
    n = len(terms[0])
    return [sum(t[i] for t in terms) for i in range(n)]


def scal(c, a):
    return [c * v for v in a]


def shift(a, s):
    """x^s a (truncated to the same length)."""
    n = len(a)
    return ([0] * s + a)[:n]


def inv(a, n):
    """1/a mod x^n for a[0] = +-1 (exact recursion)."""
    assert a[0] in (1, -1)
    b = [0] * n
    b[0] = a[0]
    for k in range(1, n):
        s = 0
        for i in range(1, min(k, len(a) - 1) + 1):
            if a[i]:
                s += a[i] * b[k - i]
        b[k] = -s * a[0]
    return b


def times_factor(g, k, e):
    """g * (1 - x^k)^e in place, e any integer (one factor at a time, O(n) each)."""
    n = len(g)
    for _ in range(abs(e)):
        if e > 0:
            for i in range(n - 1, k - 1, -1):
                g[i] -= g[i - k]
        else:
            for i in range(k, n):
                g[i] += g[i - k]
    return g


def prod_form(p, exps, n):
    """prod_r (x^r; x^p)_inf^exps[r] mod x^n."""
    out = [1] + [0] * (n - 1)
    for r, e in sorted(exps.items()):
        k = r
        while k < n:
            times_factor(out, k, e)
            k += p
    return out


def theta_J(r, n, P=24):
    """sum_k (-1)^k x^(P k^2/2 + (r - P/2) k), the series side of the Jacobi triple product for J_r."""
    out = [0] * n
    half = P // 2
    for kk in range(-n, n + 1):
        e = half * kk * kk + (r - half) * kk
        if 0 <= e < n:
            out[e] += -1 if kk % 2 else 1
    return out


def J_prod(r, n, P=24):
    """J_r = (x^r, x^(P-r), x^P; x^P)_inf as a product."""
    e = {r: 1, P - r: 1, P: 1} if 2 * r != P else {r: 2, P: 1}
    return prod_form(P, e, n)


def product_exponents(f, n, cap=60):
    """e_k with f = prod_{k>=1} (1 - x^k)^(e_k) mod x^n (f[0] = 1).
    Stops (returns the exponents found so far, with key 'too_large') as soon as some |e_k| > cap: a series that
    is not a product with small exponents gives exponents that grow very fast."""
    assert f[0] == 1
    g = list(f[:n])
    e = {}
    for k in range(1, n):
        c = g[k]
        if c:
            e[k] = -c
            if abs(c) > cap:
                e["too_large"] = k
                return e
            times_factor(g, k, c)  # divide by (1-x^k)^(-c)
    return e


def periodic_exponents(e, P, n):
    """If e_k depends only on k mod P (1 <= k < n), return {r: e_r}; else None."""
    if "too_large" in e:
        return None
    out = {}
    for k in range(1, n):
        r = (k - 1) % P + 1
        v = e.get(k, 0)
        if r in out and out[r] != v:
            return None
        out[r] = v
    return {r: v for r, v in out.items() if v}
