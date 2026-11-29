"""Independent Layer-0 audit of the Elenchus candidates (not reusing workflow code)."""
import mpmath as mp
from math import isqrt

# --- Ono75 item (7): overpartitions 1/phi(-x), exact integers ---
N = 200
theta = [0]*(N+1); theta[0] = 1
k = 1
while k*k <= N:
    theta[k*k] = 2*(-1)**k; k += 1
c = [0]*(N+1); c[0] = 1
for n in range(1, N+1):
    c[n] = -sum(theta[j]*c[n-j] for j in range(1, n+1))
assert c[1:6] == [2, 4, 8, 14, 24], c[1:6]   # overpartition numbers
mp.mp.dps = 60
mism = []
for n in range(1, N+1):
    s = mp.pi*mp.sqrt(n)
    rhs = (mp.cosh(s) - mp.sinh(s)/s)/(4*n)
    r = int(mp.floor(rhs + mp.mpf(1)/2))
    if r != c[n]: mism.append((n, c[n], mp.nstr(rhs, 12)))
print("ono75_item7: mismatches n<=200:", len(mism), "first:", mism[:2])

# --- Ono71: Gamma closed form of the product, two test points ---
mp.mp.dps = 30
def ono71(a, b):
    a, b = mp.mpf(a), mp.mpf(b)
    f = lambda x: (mp.gamma(b+1)**2 * abs(mp.gamma(a+1j*x))**2) / (mp.gamma(a)**2 * abs(mp.gamma(b+1+1j*x))**2)
    lhs = mp.quad(f, [0, 1, 10, 100, mp.inf])
    rhs = mp.sqrt(mp.pi)/2*mp.gamma(a+0.5)*mp.gamma(b+1)*mp.gamma(b-a+0.5)/(mp.gamma(a)*mp.gamma(b+0.5)*mp.gamma(b-a+1))
    return lhs, rhs
for ab in [(1, 2), (0.5, 1), (0.3, 0.7)]:
    l, r = ono71(*ab); print("ono71", ab, mp.nstr(l, 20), mp.nstr(r, 20), "diff", mp.nstr(l-r, 3))
# cross-check closed form vs truncated product at one x
a, b, x = mp.mpf(0.5), mp.mpf(1), mp.mpf(0.7)
prod = mp.nprod(lambda k: (1+(x/(b+k+1))**2)/(1+(x/(a+k))**2), [0, mp.inf])
closed = (mp.gamma(b+1)**2*abs(mp.gamma(a+1j*x))**2)/(mp.gamma(a)**2*abs(mp.gamma(b+1+1j*x))**2)
print("ono71 product vs closed form at x=0.7:", mp.nstr(prod-closed, 3))

# --- Ono76 continued fractions (bottom-up evaluation, depth 200) ---
mp.mp.dps = 50
def cf(a, b, depth):
    v = a(depth)/b(depth)
    for k in range(depth-1, -1, -1):
        v = a(k)/(b(k) + v)
    return v
for x in [1, 2, mp.mpf('0.37')]:
    v = cf(lambda k: 4 if k == 0 else (2*k-1)**2, lambda k: x if k == 0 else 2*x, 4000)
    t = (mp.gamma((x+1)/4)/mp.gamma((x+3)/4))**2
    print("ono76_item1 x=", x, "diff", mp.nstr(v-t, 3))
v5 = cf(lambda k: 1 if k == 0 else mp.exp(-2*mp.pi*k), lambda k: 1, 60)
t5 = (mp.sqrt((5+mp.sqrt(5))/2) - (mp.sqrt(5)+1)/2)*mp.exp(2*mp.pi/5)
v6 = cf(lambda k: 1 if k == 0 else (-1)**k*mp.exp(-mp.pi*k), lambda k: 1, 60)
t6 = (mp.sqrt((5-mp.sqrt(5))/2) - (mp.sqrt(5)-1)/2)*mp.exp(mp.pi/5)
print("ono76_item5 diff", mp.nstr(v5-t5, 3), " item6 diff", mp.nstr(v6-t6, 3))

# --- Ono75 item (1): residual of sum k^2 log k ---
mp.mp.dps = 40
z3 = mp.zeta(3)
for X in [10, 100, 1000]:
    s = mp.fsum(mp.mpf(k)**2*mp.log(k) for k in range(1, X+1))
    f = X*(X+1)*(2*X+1)/mp.mpf(6)*mp.log(X) - mp.mpf(X)**3/9 + z3/(4*mp.pi**2) + mp.mpf(X)/12
    print("ono75_item1 X=", X, "residual", mp.nstr(s-f, 4), " residual*360X", mp.nstr((s-f)*360*X, 6))
