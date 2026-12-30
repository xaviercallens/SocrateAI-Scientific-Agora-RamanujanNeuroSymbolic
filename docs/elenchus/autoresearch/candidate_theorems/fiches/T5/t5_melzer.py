"""T5, physics test of PHYSICS.md: Melzer, hep-th/9412154, eq. (1.5)-(1.7) at k = 2, model SM(2,8).

The two Neveu-Schwarz characters chi_{1,1}, chi_{1,3} of SM(2,8) are computed in t = q^(1/2), independently, from
 (i)   the bosonic (free-field) form (1.5): (-q^(1/2); q)_inf/(q;q)_inf * sum_l (q^(l(16l+8-2s)/2) - q^((2l+1)(8l+s)/2)),
 (ii)  the product form (1.7), first line, k = 2: prod over n not = 2 (mod 4), n not = 0, +-s (mod 8) of 1/(1 - q^(n/2)),
 (iii) the fermionic sums (2.5): sum_m (-q^(1/2); q)_m q^(m(m+2)/2)/(q;q)_m  (s = 1)  and  ... q^(m^2/2) ... (s = 3),
and the ratio chi_{1,1}/chi_{1,3} is compared with GG(t) = (t,t^7;t^8)/(t^3,t^5;t^8) and with 1/GG(t), coefficient by
coefficient. Also the conformal weights and central charge (exact fractions) of the formulas below (1.5).
Integers only. Usage: python -I t5_melzer.py [T]  (T = number of coefficients in t; default 2000)."""
import os
import sys
from fractions import Fraction as Fr

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from t5_lib import mul, inv, prod_form, times_factor  # noqa: E402

T = int(sys.argv[1]) if len(sys.argv) > 1 else 2000


def poch_t(start, step, n, sign=-1):
    """prod_{j>=0} (1 + sign * t^(start + j step)) mod t^n... sign=-1: (t^start; t^step)_inf; sign=+1: (-t^start; t^step)."""
    out = [1] + [0] * (n - 1)
    k = start
    while k < n:
        if sign == -1:
            times_factor(out, k, 1)
        else:
            for i in range(n - 1, k - 1, -1):
                out[i] += out[i - k]
        k += step
    return out


def bosonic(s, n):
    """(1.5) with p = 2, p' = 8, r = 1, eps = 1/2 (NS), in t = q^(1/2)."""
    theta = [0] * n
    for l in range(-n, n + 1):
        e1 = l * (16 * l + 8 - 2 * s)      # q^(e1/2) = t^e1
        e2 = (2 * l + 1) * (8 * l + s)     # q^(e2/2) = t^e2
        if 0 <= e1 < n:
            theta[e1] += 1
        if 0 <= e2 < n:
            theta[e2] -= 1
    pref = mul(poch_t(1, 2, n, +1), inv(poch_t(2, 2, n, -1), n), n)  # (-t; t^2)_inf / (t^2; t^2)_inf
    return mul(pref, theta, n)


def product17(s, n):
    """(1.7) first line, k = 2: prod_{n not = 2 mod 4, n not = 0, +-s mod 8} (1 - t^n)^(-1)."""
    out = [1] + [0] * (n - 1)
    for k in range(1, n):
        if k % 4 != 2 and k % 8 not in (0, s % 8, (-s) % 8):
            times_factor(out, k, -1)
    return out


def fermionic25(s, n):
    """(2.5): sum_m (-t; t^2)_m t^(e(m)) / (t^2; t^2)_m with e(m) = m(m+2) (s = 1), m^2 (s = 3)."""
    out = [0] * n
    m = 0
    num = [1] + [0] * (n - 1)   # (-t; t^2)_m
    den = [1] + [0] * (n - 1)   # 1/(t^2; t^2)_m
    while True:
        e = m * (m + 2) if s == 1 else m * m
        if e >= n:
            break
        term = mul(num, den, n - e)
        for i, v in enumerate(term):
            out[e + i] += v
        # update to m + 1
        k = 2 * m + 1
        num = [num[i] + (num[i - k] if i >= k else 0) for i in range(n)]
        k2 = 2 * m + 2
        den = list(den)
        times_factor(den, k2, -1)
        m += 1
    return out


chi = {}
for s in (1, 3):
    B, Pp, Fm = bosonic(s, T), product17(s, T), fermionic25(s, T)
    print(f"s={s}: bosonic (1.5) = product (1.7): {B == Pp};  = fermionic (2.5): {B == Fm}")
    print(f"      first 16 coefficients in t: {B[:16]}")
    chi[s] = B
ratio = mul(chi[1], inv(chi[3], T), T)
GG = mul(prod_form(8, {1: 1, 7: 1}, T), inv(prod_form(8, {3: 1, 5: 1}, T), T), T)
GGi = inv(GG, T)
print(f"chi_11/chi_13 = GG(t)   coefficient by coefficient to t^{T-1}: {ratio == GG}")
print(f"chi_11/chi_13 = 1/GG(t) coefficient by coefficient to t^{T-1}: {ratio == GGi}")
print(f"chi_13/chi_11 = 1/GG(t): {mul(chi[3], inv(chi[1], T), T) == GGi}")
first_diff = next((i for i in range(T) if ratio[i] != GGi[i]), None)
print("first index where chi_11/chi_13 and 1/GG(t) differ:", first_diff)
print("GG(t) first 16 coefficients:", GG[:16])

# central charge and weights, formulas below (1.5), p = 2, p' = 8
p, pp = 2, 8
c = Fr(3, 2) * (1 - Fr(2 * (pp - p) ** 2, p * pp))
h = {s: Fr((1 * pp - s * p) ** 2 - (pp - p) ** 2, 8 * p * pp) + Fr(2 * Fr(1, 2) - 1, 16) for s in (1, 3)}
print(f"c = {c}, h_11 = {h[1]}, h_13 = {h[3]}, h_11 - h_13 = {h[1] - h[3]}")
print("hence  q^(h11 - c/24) chi_11 / (q^(h13 - c/24) chi_13) = q^(1/4) GG(q^(1/2)) = t^(1/2) GG(t),")
print("which is the Ramanujan-Goellnitz-Gordon continued fraction u(t) = t^(1/2) (t,t^7;t^8)/(t^3,t^5;t^8).")
