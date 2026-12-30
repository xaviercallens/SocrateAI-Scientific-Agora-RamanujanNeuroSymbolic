#!/usr/bin/env python3
"""T9 (H42) -- derivation symbolique du developpement a deux termes de D(m,n) = M(m,n) - N(m,n).

Identite exacte (fonctions generatrices d'Atkin--Swinnerton-Dyer et d'Andrews--Garvan), m >= 1, n >= 1 :
  D(m,n) = sum_{k>=1} (-1)^(k-1) [ p(n-a1) - p(n-a2) - p(n-a3) + p(n-a4) ],
  a1 = km + k(k-1)/2, a2 = a1 + k, a3 = km + k(3k-1)/2, a4 = a3 + k.
Hypothese de travail (Hardy--Ramanujan, a = A/beta, A borne) :
  p(n-a)/p(n) = exp(-A) * (1 + beta*g(A) + O(beta^2)),  beta = pi/sqrt(6n),
  g(A) = 6A/pi^2 - 3A^2/(2 pi^2).
On developpe en beta a x = beta*m fixe, puis on somme sur k avec
  L_j(u) = sum_{k>=1} (-1)^(k-1) k^j u^k = (u d/du)^j [u/(1+u)],  u = exp(-x).
Sortie : S(x), S1(x) en fractions rationnelles de u, x0, L = pi^2/(6 x0^2), et la pente c1 dans
  T(m)/m^2 = L + c1/m + O(1/m^2).
"""
import sympy as sp

b, x, k, A, u = sp.symbols('beta x k A u', positive=True)
pi = sp.pi
g = lambda A_: 6 * A_ / pi**2 - sp.Rational(3, 2) * A_**2 / pi**2

r1 = k * (k - 1) / 2; r2 = r1 + k
r3 = k * (3 * k - 1) / 2; r4 = r3 + k
# facteur commun exp(-k x) retire ; F(r) = exp(-beta r) (1 + beta g(kx + beta r))
def F(r):
    return sp.exp(-b * r) * (1 + b * g(k * x + b * r))
expr = F(r1) - F(r2) - F(r3) + F(r4)
ser = sp.series(expr, b, 0, 4).removeO()
c = [sp.expand(ser.coeff(b, i)) for i in range(4)]
print("coeff beta^0, beta^1 (doivent etre nuls):", sp.simplify(c[0]), sp.simplify(c[1]))
print("coeff beta^2 :", sp.factor(c[2]))
print("coeff beta^3 :", sp.collect(sp.expand(c[3]), k))

def Lj(j):
    f = u / (1 + u)
    for _ in range(j):
        f = sp.simplify(u * sp.diff(f, u))
    return sp.factor(f)

def ksum(poly_in_k_and_x):
    """sum_k (-1)^(k-1) e^{-kx} P(k, x), P polynome en k (coefficients en x)."""
    P = sp.Poly(sp.expand(poly_in_k_and_x), k)
    tot = 0
    for (j,), coef in P.terms():
        tot += coef * Lj(j)
    return sp.factor(sp.simplify(tot))

S = ksum(c[2]); S1 = ksum(c[3])
print("S(x)  =", S, "   (u = e^{-x})")
print("S1(x) =", S1)
x0 = sp.log(2 + sp.sqrt(3))
sub = {u: sp.exp(-x)}
Sx = S.subs(sub); S1x = S1.subs(sub)
dS = sp.diff(Sx, x)
S1_0 = sp.nsimplify(sp.simplify(S1x.subs(x, x0)))
dS_0 = sp.simplify(dS.subs(x, x0))
print("x0 = ln(2+sqrt3) =", sp.N(x0, 15))
print("S(x0) =", sp.N(Sx.subs(x, x0), 15))
print("S'(x0) =", sp.simplify(dS_0), "=", sp.N(dS_0, 15))
print("S1(x0) =", sp.simplify(S1x.subs(x, x0)), "=", sp.N(S1x.subs(x, x0), 15))
L = pi**2 / (6 * x0**2)
# seuil : S(x) + beta S1(x) = 0, beta = x/m  ->  x* = x0 - (x0/m) S1(x0)/S'(x0) + O(m^-2)
delta = -S1x.subs(x, x0) / dS_0          # x* = x0 (1 + delta/m)
c1 = -2 * L * delta                        # n*/m^2 = pi^2/(6 x*^2) = L (1 - 2 delta/m)
print("L = pi^2/(6 ln^2(2+sqrt3)) =", sp.N(L, 15))
print("delta = -S1(x0)/S'(x0) =", sp.N(delta, 15))
print("c1 = -2 L delta =", sp.N(c1, 15), "  => T(m)/m^2 ~ L + c1/m")
print("S(0+) =", sp.limit(Sx, x, 0, '+'), " (Andrews-Dyson-Rhoades m=-1 donne -1/8)")
print("S1(0+) =", sp.limit(S1x, x, 0, '+'))
# Lecture probabiliste : S(x) = (1/4) d^2/dx^2 sech^2(x/2) (derivee seconde de la densite logistique de Dyson)
chk = sp.simplify(sp.expand(sp.exp(-x) * (sp.exp(-2*x) - 4*sp.exp(-x) + 1) / (1 + sp.exp(-x))**4
                            - sp.Rational(1, 4) * sp.diff(sp.sech(x / 2)**2, x, 2)).rewrite(sp.exp))
print("S(x) - (1/4) (sech^2(x/2))'' =", chk)
print("tanh^2(x0/2) =", sp.nsimplify(sp.simplify(sp.tanh(x0 / 2)**2)), "(point d'inflexion de sech^2 : 1/3)")
print("forme close S1(x0) = (3 x0^2 - 12 sqrt3 x0 + 2 pi^2)/(18 pi^2) :",
      sp.N(S1x.subs(x, x0) - (3*x0**2 - 12*sp.sqrt(3)*x0 + 2*pi**2)/(18*pi**2), 20))
print("forme close c1 = (3 x0^2 - 12 sqrt3 x0 + 2 pi^2)/(3 sqrt3 x0^2) :",
      sp.N(c1 - (3*x0**2 - 12*sp.sqrt(3)*x0 + 2*pi**2)/(3*sp.sqrt(3)*x0**2), 20))
E5 = u**4 - 26*u**3 + 66*u**2 - 26*u + 1
Pform = (3*x**2 + 2*pi**2)*E5 + 24*x*(u**4 - 10*u**3 + 10*u - 1) + 30*(u**4 - 2*u**3 - 6*u**2 - 2*u + 1)
print("forme regroupee de S1 correcte :", sp.simplify(S1 + u*Pform/(2*pi**2*(1+u)**6)) == 0)
xs = pi / sp.sqrt(6)   # n = m^2  <=>  x = pi/sqrt(6)
print("au bord n = m^2 : x = pi/sqrt6 =", sp.N(xs, 10), " S =", sp.N(Sx.subs(x, xs), 10),
      " S1 =", sp.N(S1x.subs(x, xs), 10))
with open(__file__.replace('.py', '_formules.txt'), 'w') as fh:
    fh.write(f"S={S}\nS1={S1}\n")
