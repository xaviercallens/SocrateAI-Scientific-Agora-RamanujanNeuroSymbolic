#!/usr/bin/env python3
"""T3 / H135 -- four registries: numerical companions of the written proof (LP / Hermite certificate).

Notation: x = e^{-eps} in (0,1); Theta(f) = sum_{k in Z} x^{k^2} cos(2 pi k f) = theta_3(pi f, x); u = cos(2 pi f).
Proof (fiche, section 3): with nu = (mu - delta_1/4)/(3/4), int u dnu >= -1/3 (rho_1 >= 0), int u^2 dnu >= 1/3 (rho_2 >= 0),
and Q(u) = Theta(0) + Theta'(0) u + c u^2, c = Theta(-1) - Theta(0) + Theta'(0) (Hermite interpolant at 0 (double), -1),
Theta - Q >= 0 on [-1,1] because Theta is absolutely monotone in u.  Here we check numerically:
 (A) h = Theta - Q >= 0 on a grid of u, Theta'(0) > 0, c > 0, for a grid of x up to 0.999 (mpmath, 60 digits;
     dual Poisson form Theta(f) = sqrt(pi/eps) sum_n exp(-pi^2 (f-n)^2/eps) for x > 1/2);
 (B) exhaustive: all words over 4 letters of length L <= 12 (first letter fixed), D_s(x) = sum_{k>=1} (rho_k - [4|k]) x^{k^2}
     at 10 values of x (float64): D >= 0 with zeros exactly on the repetitions of a 4-cycle;
 (C) the same certificate for m registries (m = 3..9): Hermite interpolant Q of degree m-2 at the nodes cos(2 pi j/m)
     (double, single at -1); the argument works iff its Chebyshev coefficients b_1..b_{m-2} are >= 0.
 (D) for m = 5, 6: exhaustive words of length <= 10 (m=5) / <= 9 (m=6) at the x where (C) fails, if any.
Run:  python -I t3_h135.py > t3_h135.txt
"""
import itertools
import numpy as np
import mpmath as mp

mp.mp.dps = 60


def theta_f(f, x, deriv=0):
    """Theta(f) or dTheta/df, choosing the convergent representation."""
    x = mp.mpf(x)
    f = mp.mpf(f)
    if x <= mp.mpf(1) / 2:
        return mp.jtheta(3, mp.pi * f, x, deriv) * mp.pi ** deriv
    eps = -mp.log(x)
    s = mp.mpf(0)
    for n in range(-3, 4):
        g = mp.exp(-mp.pi ** 2 * (f - n) ** 2 / eps)
        s += g if deriv == 0 else g * (-2 * mp.pi ** 2 * (f - n) / eps)
    return mp.sqrt(mp.pi / eps) * s


def theta_u(u, x, deriv=0):
    f = mp.acos(u) / (2 * mp.pi)
    if deriv == 0:
        return theta_f(f, x)
    # dTheta/du = (dTheta/df) / (du/df), du/df = -2 pi sin(2 pi f)
    return theta_f(f, x, 1) / (-2 * mp.pi * mp.sin(2 * mp.pi * f))


XS_A = ["0.01", "0.05", "0.1", "0.2", "0.3", "0.4", "0.5", "0.6", "0.7", "0.8", "0.9", "0.95", "0.98", "0.99", "0.995", "0.999"]
print("(A) four registries: Hermite certificate Q(u) = Theta(0) + Theta'(0) u + c u^2")
allA = True
for xs in XS_A:
    x = mp.mpf(xs)
    T0, T1, Tm = theta_u(0, x), theta_u(0, x, 1), theta_u(-1, x)
    c = Tm - T0 + T1
    hmin, umin = None, None
    for i in range(1, 400):
        u = mp.mpf(-1) + mp.mpf(i) / 200
        if abs(u) < mp.mpf("1e-9"):
            continue
        h = (theta_u(u, x) - T0 - T1 * u - c * u * u) / (u * u) / max(abs(c), mp.mpf("1e-300"))
        # relative remainder (h/u^2)/c should be >= 0  (it vanishes at u = -1)
        if hmin is None or h < hmin:
            hmin, umin = h, u
    good = T1 > 0 and c > 0 and hmin >= 0
    allA = allA and good
    print(f"  x={xs:>6}: Theta'(0)={mp.nstr(T1, 6):>12}  c={mp.nstr(c, 6):>12}  min_u (Theta-Q)/(c u^2)={mp.nstr(hmin, 6):>10} at u={mp.nstr(umin, 4)}  ok={good}")
print(f"  all x: {allA}")

# (B) exhaustive four-letter words
def word_chunks(m, L, chunk=1 << 20):
    """all words of length L over m letters with first letter 0, as int8 arrays, in chunks."""
    n = m ** (L - 1)
    for start in range(0, n, chunk):
        idx = np.arange(start, min(n, start + chunk), dtype=np.int64)
        W = np.zeros((idx.size, L), dtype=np.int8)
        for pos in range(L - 1, 0, -1):
            W[:, pos] = idx % m
            idx //= m
        yield W


def rho_of(W):
    L = W.shape[1]
    return np.stack([(W == np.roll(W, -k, axis=1)).sum(axis=1) for k in range(L)], axis=1).astype(np.float64) / L


print("(B) exhaustive four-letter words, L <= 12, float64")
XB = [0.05, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9]
KMAX = 40
gmin = {x: (np.inf, None) for x in XB}
nwords, nzero, bad = 0, 0, 0
for L in range(1, 13):
    target = np.array([1.0 if k % 4 == 0 else 0.0 for k in range(L)])
    for W in word_chunks(4, L):
        rho = rho_of(W)
        nwords += W.shape[0]
        cyc = np.all(np.abs(rho - target) < 1e-12, axis=1) if L % 4 == 0 else np.zeros(W.shape[0], bool)
        nzero += int(cyc.sum())
        for x in XB:
            wr = np.zeros(L)
            for k in range(1, KMAX + 1):
                wr[k % L] += x ** (k * k)
            D = rho @ wr - sum(x ** (k * k) for k in range(4, KMAX + 1, 4))
            if np.any(np.abs(D[cyc]) > 1e-13):
                bad += 1
            Dn = D[~cyc]
            if Dn.size:
                if np.any(Dn <= 0):
                    bad += 1
                j = int(np.argmin(Dn))
                if Dn[j] / x ** 4 < gmin[x][0]:
                    gmin[x] = (Dn[j] / x ** 4, "".join("ABCD"[c] for c in W[~cyc][j]))
print(f"  words (first letter A): {nwords}; zeros (4-cycle repetitions): {nzero}; violations: {bad}")
for x in XB:
    print(f"  x={x}: least D/x^4 over the other words = {gmin[x][0]:.6g}  (word {gmin[x][1]})")
# (C) m registries
mp.mp.dps = 250
print("(C) m registries: Chebyshev coefficients of the Hermite interpolant (must be >= 0 for the certificate); 250 digits")
XC = ["0.01", "0.05"] + [str(j / 20) for j in range(2, 20)] + ["0.97", "0.99", "0.995"]
failures = {}
for m in range(3, 10):
    nodes = []
    for j in range(1, m // 2 + 1):
        u = mp.cos(2 * mp.pi * j / m)
        nodes.append((u, 1 if (m % 2 == 0 and j == m // 2) else 2))
    deg = sum(mult for _, mult in nodes) - 1
    assert deg == m - 2
    worst = None
    for xs in XC:
        x = mp.mpf(xs)
        rows, rhs = [], []
        for u, mult in nodes:
            # value condition
            rows.append([mp.chebyt(n, u) for n in range(deg + 1)])
            rhs.append(theta_u(u, x))
            if mult == 2:
                rows.append([n * mp.chebyu(n - 1, u) if n > 0 else mp.mpf(0) for n in range(deg + 1)])
                rhs.append(theta_u(u, x, 1))
        bvec = mp.lu_solve(mp.matrix(rows), mp.matrix(rhs))
        bs = [bvec[i] for i in range(1, deg + 1)]
        mn = min(bs) / bvec[0] if bs else mp.mpf(1)
        if worst is None or mn < worst[0]:
            worst = (mn, xs, [mp.nstr(v / bvec[0], 4) for v in bs])
        if bs and min(bs) < 0:
            failures.setdefault(m, []).append(xs)
    print(f"  m={m}: degree {deg}; least b_k/b_0 over x = {mp.nstr(worst[0], 5)} at x={worst[1]}  (b_1..b_m-2 / b_0 = {worst[2]});"
          f" negative at x in {failures.get(m, [])}")

# (D) brute force for m = 5, 6 at a few x
print("(D) brute force: is the m-cycle the minimiser of sum_{k>=1} rho_k x^{k^2}?  (float64)")
for m, LM in ((5, 10), (6, 9)):
    for x in (0.3, 0.6, 0.9):
        best = (np.inf, None)
        for L in range(1, LM + 1):
            wr = np.zeros(L)
            for k in range(1, KMAX + 1):
                wr[k % L] += x ** (k * k)
            for W in word_chunks(m, L):
                S = rho_of(W) @ wr
                j = int(np.argmin(S))
                if S[j] < best[0] - 1e-15:
                    best = (S[j], "".join("ABCDEF"[c] for c in W[j]))
        cyc_val = sum(x ** (k * k) for k in range(m, KMAX + 1, m))
        print(f"  m={m}, L<={LM}, x={x}: least sum = {best[0]:.12g} (word {best[1]}); m-cycle value = {cyc_val:.12g}")

