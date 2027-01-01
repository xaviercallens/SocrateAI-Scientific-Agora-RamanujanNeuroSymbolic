"""Petite boîte à outils : séries entières à coefficients entiers, tronquées à N termes."""

def mul(a, b, N):
    """Produit de deux séries (listes de coefficients), tronqué à N termes."""
    c = [0] * N
    for i, x in enumerate(a[:N]):
        if x:
            for j, y in enumerate(b[:N - i]):
                c[i + j] += x * y
    return c

def inv(a, N):
    """Inverse d'une série de terme constant 1 : d_n = -sum_{k>=1} a_k d_{n-k}."""
    d = [1] + [0] * (N - 1)
    for n in range(1, N):
        d[n] = -sum(a[k] * d[n - k] for k in range(1, min(n, len(a) - 1) + 1))
    return d

def prod(exposants, N, signe=1):
    """prod (1 - q^e)^signe sur les exposants e donnés, tronqué à N termes."""
    s = [1] + [0] * (N - 1)
    for e in exposants:
        if 0 < e < N:
            if signe > 0:                      # multiplier par (1 - q^e)
                for n in range(N - 1, e - 1, -1):
                    s[n] -= s[n - e]
            else:                              # diviser par (1 - q^e)
                for n in range(e, N):
                    s[n] += s[n - e]
    return s

def classes(mod, restes, N):
    """Les entiers 1 <= n < N dont le reste modulo mod est dans restes."""
    return [n for n in range(1, N) if n % mod in restes]

def dissection(f, m=3):
    """Les m piles : f = F_0(q^m) + q F_1(q^m) + ... ; renvoie [F_0, F_1, ...]."""
    return [f[r::m] for r in range(m)]
