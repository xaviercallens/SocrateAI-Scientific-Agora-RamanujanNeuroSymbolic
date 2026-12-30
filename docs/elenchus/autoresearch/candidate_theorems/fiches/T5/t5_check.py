"""T5 (H162): checks of the written proof of the fiche (integers only, standard library).

Usage: python -I t5_check.py [N]      (N = number of coefficients in x = q^3; default 600)

Sections (numbers as in the fiche):
 A. the splitting of Num = (q,q^7,q^8;q^8) and Den = (q^3,q^5,q^8;q^8) mod 3 (Jacobi triple product), term by term;
 B. the change of variables (m,n) -> (k,l,alpha) of Lemma 2, symbolically on a box, and W = (x;x)(x^4;x^4) to x^(N-1);
 C. the two norms Delta, Delta' (exponent bookkeeping, symbolic) and as series;
 D. the components s0, s2, (1/s)0, (1/s)1 against the q-expansion of GG and 1/GG;
 E. the eta-quotient forms of the fiche against the frozen forms of r14_forms.py (exponent vectors, exact);
 F. controls that must fail.
"""
import os
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from t5_lib import *  # noqa

N = int(sys.argv[1]) if len(sys.argv) > 1 else 600
P = 24
ok_all = True


def report(name, ok):
    global ok_all
    ok_all &= bool(ok)
    print(f"[{'ok' if ok else 'FAIL'}] {name}")


# ---------------------------------------------------------------- A
# Num = sum (-1)^n q^(4n^2-3n), Den = sum (-1)^n q^(4n^2-n). n = 3k+s, q^(...) = q^e0 x^(12k^2+(r-12)k).
def split_check(lin):
    """For 4n^2 - lin*n with n = 3k + s: return {s: (q-exponent e0, r)} and check the identity symbolically."""
    out = {}
    for s in (0, 1, -1):
        e0 = 4 * s * s - lin * s
        # 4(3k+s)^2 - lin(3k+s) - e0 = 36k^2 + (24s - 3 lin)k = 3(12k^2 + (8s - lin)k)
        r = 8 * s - lin + 12
        for k in range(-30, 31):
            n = 3 * k + s
            assert 4 * n * n - lin * n - e0 == 3 * (12 * k * k + (r - 12) * k)
        out[s] = (e0, r)
    return out


print("A. Num: s -> (q^e0, J_r):", split_check(3), " Den:", split_check(1))
report("A. splitting tables (symbolic, |k| <= 30)",
       split_check(3) == {0: (0, 9), 1: (1, 17), -1: (7, 1)} and split_check(1) == {0: (0, 11), 1: (3, 19), -1: (5, 3)})

J = {r: theta_J(r, N) for r in range(1, 24)}
report(f"A. JTP: J_r (sum) = (x^r,x^(24-r),x^24;x^24) (product), r = 1..23, to x^{N-1}",
       all(J[r] == J_prod(r, N) for r in range(1, 24)))
a = J[9]
b = add(J[7], shift(J[1], 2))
c = add(J[11], scal(-1, shift(J[5], 1)))
d = shift(J[3], 1)
M = 3 * N
Num = prod_form(8, {1: 1, 7: 1, 8: 1}, M)
Den = prod_form(8, {3: 1, 5: 1, 8: 1}, M)
# Num = a - q b, Den = c - q^2 d
report("A. Num = a(x) - q b(x), Den = c(x) - q^2 d(x) (as q-series)",
       Num[0::3][:N] == a and Num[1::3][:N] == scal(-1, b) and not any(Num[2::3][:N])
       and Den[0::3][:N] == c and not any(Den[1::3][:N]) and Den[2::3][:N] == scal(-1, d))

# ---------------------------------------------------------------- B
# E(x)E(x^4) = sum_{m,n} (-1)^(m+n) x^((3m^2-m)/2 + 2(3n^2-n)); m = 2(k+l) + al, n = k - l, al = 0..3
bad = 0
seen = set()
for al in range(4):
    for k in range(-12, 13):
        for l in range(-12, 13):
            m, n = 2 * (k + l) + al, k - l
            seen.add((m, n))
            lhs = (3 * m * m - m) // 2 + 2 * (3 * n * n - n)
            rhs = (12 * k * k + (6 * al - 3) * k) + (12 * l * l + (6 * al + 1) * l) + (3 * al * al - al) // 2
            sgn = (-1) ** ((m + n) % 2) == (-1) ** ((al + k + l) % 2)
            bad += (lhs != rhs) or not sgn
# inverse map: al = (m+2n) mod 4, k = (m+2n-al)/4, l = (m-2n-al)/4
inv_ok = all(((m + 2 * n) % 4, (m + 2 * n - (m + 2 * n) % 4) // 4, (m - 2 * n - (m + 2 * n) % 4) // 4)
             is not None and 2 * (((m + 2 * n - (m + 2 * n) % 4) // 4) + ((m - 2 * n - (m + 2 * n) % 4) // 4))
             + (m + 2 * n) % 4 == m and ((m + 2 * n - (m + 2 * n) % 4) // 4) - ((m - 2 * n - (m + 2 * n) % 4) // 4) == n
             for m in range(-40, 41) for n in range(-40, 41))
report("B. change of variables: exponent and sign (|k|,|l| <= 12, al = 0..3), inverse map on |m|,|n| <= 40",
       bad == 0 and inv_ok and len(seen) == 4 * 25 * 25)
# the four classes: al -> (r_k, r_l, constant); r = 6al+9 and 6al+13; J_(r+24) = -x^(-r) J_r
print("B. classes al: (r_k, r_l, const) =", [(6 * al + 9, 6 * al + 13, (3 * al * al - al) // 2) for al in range(4)])
W = add(mul(a, c, N), scal(-1, shift(mul(b, d, N), 1)))
W4 = add(mul(J[9], J[11], N), scal(-1, shift(mul(J[5], J[9], N), 1)), scal(-1, shift(mul(J[3], J[7], N), 2)),
         scal(-1, shift(mul(J[1], J[3], N), 4)))
E = {k: prod_form(k, {k: 1}, N) for k in (1, 2, 3, 4, 6, 8, 24)}
report(f"B. W = ac - x bd = J9J11 - xJ5J9 - x^2J3J7 - x^4J1J3 = (x;x)(x^4;x^4), to x^{N-1}",
       W == W4 and W == mul(E[1], E[4], N))


# ---------------------------------------------------------------- C (bookkeeping of the norm, symbolic)
def norm_exp(classes):
    """prod_{w^3=1} prod_{n >= 1, n mod 8 in classes} (1 - (w q)^n) as exponents of [r] = (x^r; x^24):
    a factor with 3 not dividing n gives 1 - x^n (class n mod 24); n = 3m gives (1 - x^m)^3 (class m mod 24).
    Both conditions are periodic mod 24 in the x-exponent."""
    e = Counter()
    for r in range(1, 25):
        if r % 8 in classes and r % 3:
            e[r] += 1
        if (3 * r) % 8 in classes:
            e[r] += 3
    return {r: v for r, v in e.items() if v}


Dp_exp = norm_exp({0, 1, 7})
Dl_exp = norm_exp({0, 3, 5})
print("C. Delta' exponents of [r]:", dict(sorted(Dp_exp.items())))
print("C. Delta  exponents of [r]:", dict(sorted(Dl_exp.items())))
Dl = add(mul(mul(c, c, N), c, N), scal(-1, shift(mul(mul(d, d, N), d, N), 2)))
Dp = add(mul(mul(a, a, N), a, N), scal(-1, shift(mul(mul(b, b, N), b, N), 1)))
report("C. Delta' = a^3 - x b^3 = norm of (q,q^7,q^8;q^8), series to x^(N-1)", Dp == prod_form(24, Dp_exp, N))
report("C. Delta  = c^3 - x^2 d^3 = norm of (q^3,q^5,q^8;q^8), series to x^(N-1)", Dl == prod_form(24, Dl_exp, N))


def ex(*pairs):
    """Exponent vector (period 24) from (sign, dict) pairs."""
    e = Counter()
    for sg, dct in pairs:
        for r, v in dct.items():
            e[r] += sg * v
    return {r: v for r, v in e.items() if v}


def Ek(k):
    return {r: 1 for r in range(k, 25, k)}


G8 = {1: 1, 7: 1, 8: 1, 9: 1, 15: 1, 16: 1, 17: 1, 23: 1, 24: 1}      # (x,x^7,x^8;x^8)
H8 = {3: 1, 5: 1, 8: 1, 11: 1, 13: 1, 16: 1, 19: 1, 21: 1, 24: 1}     # (x^3,x^5,x^8;x^8)
Jr = {r: ({r: 1, 24 - r: 1, 24: 1} if 2 * r != 24 else {12: 2, 24: 1}) for r in range(1, 24)}
report("C. Delta' = (x,x^7,x^8;x^8)(x^3,x^5,x^8;x^8)^3 / J_9 (exponents)",
       Dp_exp == ex((1, G8), (3, H8), (-1, Jr[9])))
report("C. Delta  = (x^3,x^5,x^8;x^8)(x,x^7,x^8;x^8)^3 / J_3 (exponents)",
       Dl_exp == ex((1, H8), (3, G8), (-1, Jr[3])))

# ---------------------------------------------------------------- D
GG = mul(Num, inv(Den, M), M)
GGi = mul(Den, inv(Num, M), M)
s = [GG[r::3][:N] for r in range(3)]
si = [GGi[r::3][:N] for r in range(3)]
Dli, Dpi = inv(Dl, N), inv(Dp, N)
report("D. s0 = c W/Delta", s[0] == mul(mul(c, W, N), Dli, N))
report("D. s1 = (x a d^2 - b c^2)/Delta", s[1] == mul(add(shift(mul(a, mul(d, d, N), N), 1),
                                                         scal(-1, mul(b, mul(c, c, N), N))), Dli, N))
report("D. s2 = d W/Delta", s[2] == mul(mul(d, W, N), Dli, N))
report("D. (1/s)0 = a W/Delta'", si[0] == mul(mul(a, W, N), Dpi, N))
report("D. (1/s)1 = b W/Delta'", si[1] == mul(mul(b, W, N), Dpi, N))
report("D. (1/s)2 = (b^2 c - a^2 d)/Delta'", si[2] == mul(add(mul(mul(b, b, N), c, N),
                                                             scal(-1, mul(mul(a, a, N), d, N))), Dpi, N))

# ---------------------------------------------------------------- E
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "experiments"))
from r14_forms import FORMS  # noqa: E402  (data only)

F = FORMS["GG"]
GGx = ex((1, {1: 1, 7: 1, 9: 1, 15: 1, 17: 1, 23: 1}), (-1, {3: 1, 5: 1, 11: 1, 13: 1, 19: 1, 21: 1}))  # GG(x)
GGx3 = ex((1, {3: 1, 21: 1}), (-1, {9: 1, 15: 1}))                                                    # GG(x^3)
Phi = ex((2, Ek(2)), (1, Ek(3)), (1, Ek(4)), (2, Ek(24)), (-1, Ek(1)), (-1, Ek(6)), (-4, Ek(8)))
s2_eta = ex((1, Phi), (1, GGx3), (-1, GGx))
si0_eta = ex((1, Phi), (1, GGx), (-1, GGx3))
s2_proof = ex((1, Jr[3]), (1, Ek(1)), (1, Ek(4)), (-1, Dl_exp))          # x J3 E1E4/Delta (without the x)
si0_proof = ex((1, Jr[9]), (1, Ek(1)), (1, Ek(4)), (-1, Dp_exp))         # J9 E1E4/Delta'
second_proof = ex((1, Jr[1]), (1, Ek(1)), (1, Ek(4)), (-1, Dp_exp))      # x^2 J1 E1E4/Delta' (without x^2)
print("E. Phi = E2^2 E3 E4 E24^2/(E1 E6 E8^4) as [r]-exponents:", dict(sorted(Phi.items())))
f = F["products"]
report("E. s r=2: frozen form = x * (x J3 E1E4/Delta)/x = x Phi GG(x^3)/GG(x)",
       f["s r=2"][:3] == (1, 1, 24) and f["s r=2"][3] == s2_proof == s2_eta)
report("E. 1/s r=0: frozen form = J9 E1E4/Delta' = Phi GG(x)/GG(x^3)",
       f["1/s r=0"][:3] == (1, 0, 24) and f["1/s r=0"][3] == si0_proof == si0_eta)
t = F["twos"][0]
report("E. 1/s r=1: frozen = (1/s r=0) t7/t9 + x^2 (J1 E1E4/Delta') ; t7/t9 = J7/J9",
       (t["of"], t["r"], t["base"], t["ta"], t["tb"], t["coef"], t["shift"]) == ("1/s", 1, "1/s r=0", 7, 9, 1, 0)
       and t["second"][:3] == (1, 2, 24) and t["second"][3] == second_proof)

# ---------------------------------------------------------------- F (controls: each must be False)
ctrl = {
    "W with +x^2 J3J7": add(mul(J[9], J[11], N), scal(-1, shift(mul(J[5], J[9], N), 1)),
                            shift(mul(J[3], J[7], N), 2), scal(-1, shift(mul(J[1], J[3], N), 4))) == mul(E[1], E[4], N),
    "W = (x;x)(x^2;x^2)": W == mul(E[1], E[2], N),
    "Delta' with (x^3,x^5,x^8;x^8)^2": Dp == prod_form(24, ex((1, G8), (2, H8), (-1, Jr[9])), N),
    "s2 = x Phi GG(x)/GG(x^3)": s[2] == shift(prod_form(24, ex((1, Phi), (1, GGx), (-1, GGx3)), N), 1),
}
for k, v in ctrl.items():
    report(f"F. control '{k}' is false", not v)

print("ALL OK" if ok_all else "SOME CHECK FAILED", f"(N = {N})")
