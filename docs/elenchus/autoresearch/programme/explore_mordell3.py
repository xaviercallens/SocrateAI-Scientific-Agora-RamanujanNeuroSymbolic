"""EXPLORATION (tier X): third term of K(t) = (M - G - e^(11t/60) J) / M * e^(6 pi^2/(5t))."""
import sys
from decimal import Decimal as D, getcontext
sys.argv = [sys.argv[0]]
exec(open("explore_mordell.py").read().split('print("t ')[0])
PHI = (D(5).sqrt() - 1) / 2
for ts in ["4", "2", "1", "1/2", "1/4"]:
    num, _, den = ts.partition("/")
    t = D(num) / D(den or 1)
    m = M(t)
    K = (m - G(t) - (11 * t / 60).exp() * J(t)) / m * (6 * PI * PI / (5 * t)).exp()
    r3 = K - PHI - (-4 * PI * PI / (5 * t)).exp()
    c3 = -(t * abs(r3).ln()) / (PI * PI)
    p = (-PI * PI / t).exp()
    print(f"{ts:5s} r3 = {float(r3): .8e}  c3 = {float(c3):.6f}  r3/p^2 = {float(r3 / p**2): .8f}  r3/p^(9/5) = {float(r3 / (p**D('1.8'))): .8f} r3/p^(8/5) = {float(r3 / (p**D('1.6'))): .8f}")
