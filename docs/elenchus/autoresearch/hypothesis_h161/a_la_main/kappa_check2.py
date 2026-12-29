# Thermodynamic consistency of Baxter's ordered-regime formulas (as quoted by Campbell 2405.08425, sec. 5.1):
# mean density (rho1+rho2+rho3)/3 must equal z d ln(kappa)/dz.  With theta = x d/dx:
# z dln kappa/dz = theta ln kappa / theta ln z = - theta ln kappa / theta ln w,  w = 1/z = x H^5/G^5,
# kappa = x^(1/3) G^3 Q(x^5)^2 / H^2 * (x;x)/(x^3;x^3)^3  [prod (1-x^{3n-2})(1-x^{3n-1})/(1-x^{3n})^2 = Q(x)/Q(x^3)^3].
from fractions import Fraction
N = 40
def mul(a, b):
    c = [Fraction(0)]*N
    for i, ai in enumerate(a):
        if ai:
            for k in range(N - i): c[i+k] += ai*b[k]
    return c
def inv(a):
    b = [Fraction(0)]*N; b[0] = Fraction(1)/a[0]
    for m in range(1, N): b[m] = -sum(a[k]*b[m-k] for k in range(1, m+1))/a[0]
    return b
def prod(es):
    r = [Fraction(0)]*N; r[0] = Fraction(1)
    for e in es:
        if e < N: r = [r[i] - (r[i-e] if i >= e else 0) for i in range(N)]
    return r
def sub(a, k):
    r = [Fraction(0)]*N
    for i, c in enumerate(a):
        if i*k < N: r[i*k] += c
    return r
def shift(a, s): return ([Fraction(0)]*s + list(a))[:N]
def theta_log(f):  # x f'/f for f with f[0] != 0
    return mul([i*c for i, c in enumerate(f)], inv(f))
add = lambda a, b, s=1: [p + s*q for p, q in zip(a, b)]
scal = lambda a, s: [s*p for p in a]
Q = prod(range(1, N)); Ginv = prod([e for e in range(1, N) if e % 5 in (1, 4)]); Hinv = prod([e for e in range(1, N) if e % 5 in (2, 3)])
G, H = inv(Ginv), inv(Hinv)
Q3, Q5, Q9 = sub(Q, 3), sub(Q, 5), sub(Q, 9)
H9 = sub(H, 9)
den = inv(mul(Q3, Q3))
rho1 = mul(mul(mul(H, Q), add(mul(G, Q), shift(mul(H9, Q9), 2))), den)
rho2 = mul(mul(mul(H, Q), shift(mul(H9, Q9), 2)), den)
# theta ln kappa = 1/3 + 3 th lnG + 2 th lnQ5 - 2 th lnH + th lnQ - 3 th lnQ3
tk = add(add(add(add(scal(theta_log(G), 3), scal(theta_log(Q5), 2)), scal(theta_log(H), -2)), theta_log(Q)), scal(theta_log(Q3), -3))
tk[0] += Fraction(-1, 3)  # kappa ~ z^(1/3) = x^(-1/3) at close packing
tw = add(scal(theta_log(H), 5), scal(theta_log(G), -5)); tw[0] += 1
rho_mean = scal(mul(tk, inv(tw)), -1)
target = scal(add(rho1, scal(rho2, 2)), Fraction(1, 3))
diff = [a - b for a, b in zip(rho_mean, target)]
print("first coefficients of z dln(kappa)/dz :", [str(c) for c in rho_mean[:8]])
print("first coefficients of (rho1+2rho2)/3  :", [str(c) for c in target[:8]])
print("max |difference| over", N, "terms:", max(abs(d) for d in diff))

