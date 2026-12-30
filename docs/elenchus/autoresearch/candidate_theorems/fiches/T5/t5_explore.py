"""T5 exploration: the splitting mod 3 of numerator and denominator of GG, the series W, the norms,
and the product exponents of every quantity (discovery step; the proof checks are in t5_check.py)."""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from t5_lib import *

N = int(sys.argv[1]) if len(sys.argv) > 1 else 400
J = {r: theta_J(r, N) for r in range(1, 24)}
for r in range(1, 12):
    assert J[r] == J_prod(r, N), r
print(f"JTP sums = products for J_1..J_11 to x^{N-1}: ok")

a = J[9]
b = add(J[7], shift(J[1], 2))
c = add(J[11], scal(-1, shift(J[5], 1)))
d = shift(J[3], 1)
W = add(mul(a, c, N), scal(-1, shift(mul(b, d, N), 1)))
Dl = add(mul(mul(c, c, N), c, N), scal(-1, shift(mul(mul(d, d, N), d, N), 2)))
Dp = add(mul(mul(a, a, N), a, N), scal(-1, shift(mul(mul(b, b, N), b, N), 1)))


def show(name, f):
    s = next(i for i, v in enumerate(f) if v)
    g = f[s:] + [0] * s
    sign = g[0]
    g = scal(sign, g)
    e = product_exponents(g, N - s)
    pe = periodic_exponents(e, 24, N - s - 1)
    print(f"{name}: {sign:+d} x^{s} * ", "period-24 product " + str(pe) if pe is not None else
          "NOT a period-24 product; first exponents " + str(dict(list(e.items())[:12])))


for name, f in [("a=J9", a), ("b=J7+x^2J1", b), ("c=J11-xJ5", c), ("W=ac-xbd", W), ("Delta=c^3-x^2d^3", Dl),
                ("Delta'=a^3-xb^3", Dp)]:
    show(name, f)

# the components of GG and 1/GG, directly from the q-series
M = 3 * N
num = prod_form(8, {1: 1, 7: 1}, M)
den = prod_form(8, {3: 1, 5: 1}, M)
GG = mul(num, inv(den, M), M)
GGi = mul(den, inv(num, M), M)
s = [GG[r::3][:N] for r in range(3)]
si = [GGi[r::3][:N] for r in range(3)]
Dli = inv(Dl, N)
Dpi = inv(Dp, N)
print("s0 = c W / Delta:", s[0] == mul(mul(c, W, N), Dli, N))
print("s2 = d W / Delta:", s[2] == mul(mul(d, W, N), Dli, N))
print("s1 = (x a d^2 - b c^2)/Delta:", s[1] == mul(add(shift(mul(a, mul(d, d, N), N), 1),
                                                         scal(-1, mul(b, mul(c, c, N), N))), Dli, N))
print("(1/s)0 = a W / Delta':", si[0] == mul(mul(a, W, N), Dpi, N))
print("(1/s)1 = b W / Delta':", si[1] == mul(mul(b, W, N), Dpi, N))
print("(1/s)2 = (b^2 c - a^2 d)/Delta':", si[2] == mul(add(mul(mul(b, b, N), c, N),
                                                             scal(-1, mul(mul(a, a, N), d, N))), Dpi, N))
for k in range(3):
    show(f"s r={k}", s[k])
    show(f"1/s r={k}", si[k])
show("x a d^2 - b c^2", add(shift(mul(a, mul(d, d, N), N), 1), scal(-1, mul(b, mul(c, c, N), N))))
show("b^2 c - a^2 d", add(mul(mul(b, b, N), c, N), scal(-1, mul(mul(a, a, N), d, N))))
