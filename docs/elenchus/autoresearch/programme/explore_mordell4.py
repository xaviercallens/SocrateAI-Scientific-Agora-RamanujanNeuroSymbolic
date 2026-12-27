"""EXPLORATION (tier X): successive terms of K(t) = (M - G - e^(11t/60) J) / M * p^(-6/5), p = e^(-pi^2/t)."""
import sys
from decimal import Decimal as D, getcontext
sys.argv = [sys.argv[0]]
exec(open("explore_mordell.py").read().split('print("t ')[0])
PHI = (D(5).sqrt() - 1) / 2
known = [(D(0), PHI, "(sqrt 5 - 1)/2"), (D("0.8"), D(1), "1"), (D("2.8"), D(-1), "-1")]
for ts in ["2", "1", "1/2"]:
    num, _, den = ts.partition("/")
    t = D(num) / D(den or 1)
    p = (-PI * PI / t).exp()
    m = M(t)
    K = (m - G(t) - (11 * t / 60).exp() * J(t)) / m / p ** D("1.2")
    r = K
    line = f"t = {ts:4s}"
    for e, c, _ in known:
        r = r - c * p ** e
        line += f" | after p^{e}: exponent {float(-(t * abs(r).ln()) / (PI * PI)):.5f} sign {'+' if r > 0 else '-'}"
    for e in (D("3.8"), D("4")):
        line += f" | r/p^{e} = {float(r / p ** e):.6f}"
    print(line)
