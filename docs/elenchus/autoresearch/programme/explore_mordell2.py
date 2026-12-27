"""EXPLORATION (tier X): K(t) = (M - G - e^(11t/60) J) / M * e^(6 pi^2/(5t)) against (sqrt 5 - 1)/2, and the next exponent."""
import sys, time
from decimal import Decimal as D, getcontext
sys.argv = [sys.argv[0]]
exec(open("explore_mordell.py").read().split('print("t ')[0])
PHI = (D(5).sqrt() - 1) / 2
print("t      K(t)                                  K(t) - (sqrt5-1)/2      -t ln|K - (sqrt5-1)/2| / pi^2")
for ts in ["2", "1", "1/2", "1/4", "1/8"]:
    t0 = time.time()
    num, _, den = ts.partition("/")
    t = D(num) / D(den or 1)
    m = M(t)
    delta = m - G(t) - (11 * t / 60).exp() * J(t)
    K = delta / m * (6 * PI * PI / (5 * t)).exp()
    diff = K - PHI
    c2 = -(t * abs(diff).ln()) / (PI * PI)
    print(f"{ts:5s}  {str(K)[:36]}  {float(diff): .6e}   c2 = {float(c2):.6f}   ({time.time()-t0:.0f} s)")
