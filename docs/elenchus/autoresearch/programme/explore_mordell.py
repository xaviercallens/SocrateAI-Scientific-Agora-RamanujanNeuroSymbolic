"""EXPLORATION (tier X, no error control beyond 110 working digits): is M - G = e^(11t/60) J(t) up to exponentially small terms,
J(t) = pi^(-1/2) int e^(-x^2) cosh(3wx) / (2cosh(10wx) - 1) dx, w = sqrt(t/15)?  Not evidence; a way to choose the next statement."""
from decimal import Decimal as D, getcontext
import sys
getcontext().prec = 130
def atan_inv(q):
    s = D(0); p = D(1) / q; k = 0
    while p > D(10) ** -135:
        s += (p / (2 * k + 1)) * (1 if k % 2 == 0 else -1); p /= q * q; k += 1
    return s
PI = 16 * atan_inv(5) - 4 * atan_inv(239)
def cosh(x): e = x.exp(); return (e + 1 / e) / 2
def G(t):
    q = (-t).exp(); qn = D(1); w = D(1); s = D(1)
    while True:
        qn *= q; w *= qn * (1 + qn); s += w
        if qn < D("0.25") and w < D(10) ** -125: return s
def M(t):
    return (2 / (5 - D(5).sqrt())).sqrt() * (PI / t).sqrt() * (PI * PI / (60 * t) + 11 * t / 60).exp()
def J(t, a=3, h=None):
    w = (t / 15).sqrt()
    d = PI / (30 * w)                       # distance of the nearest pole to the real line
    h = h or (2 * PI * d / 330)             # trapezoid error about e^(-2 pi d / h) = e^(-330)
    n = int(D(18) / h) + 1
    s = D(0)
    for k in range(-n, n + 1):
        x = h * k
        s += (-x * x).exp() * cosh(a * w * x) / (2 * cosh(10 * w * x) - 1)
    return s * h / PI.sqrt()
print("t        M-G                 e^(11t/60) J          delta = M-G-e^(11t/60)J     -t ln|delta/M| / pi^2")
for ts in sys.argv[1:]:
    num, _, den = ts.partition("/")
    t = D(num) / D(den or 1)
    m, g = M(t), G(t)
    tail = (11 * t / 60).exp() * J(t)
    delta = m - g - tail
    c = -(t * (abs(delta) / m).ln()) / (PI * PI) if delta != 0 else None
    print(f"{ts:6s} {float(m-g): .15e} {float(tail): .15e} {float(delta): .6e}   c = {float(c):.6f}   sign {'+' if delta > 0 else '-'}")
