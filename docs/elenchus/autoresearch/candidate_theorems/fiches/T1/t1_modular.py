# T1 (H161), fiche: modular reading of the 3-dissection.  mpmath, 40 digits.
# Run: python -I t1_modular.py > t1_modular.txt
# Notation: q = e^{2 pi i tau}, x = q^3, u = H/G = N/T, N = (q,q^4,q^5;q^5), T = (q^2,q^3,q^5;q^5),
# j_r(x) = (x^r, x^{15-r}, x^{15}; x^{15}),  P = j1 j4 j5^2 j6/(j2 j3^2 j7),  K = j7 - x j2.
# H161: A2 = j3/P, A1 = -(j2 j7/j3)/P, A0 = K/P.
# eps_i(tau) := q^i A_i(q^3) / u(q)  ->  eps_0 + eps_1 + eps_2 = 1   (this is the 3-dissection).
import mpmath as mp
import random, math
mp.mp.dps = 40
random.seed(1)

def qp(a, b):
    return mp.qp(a, b)

def jr(r, x):
    return qp(x**r, x**15)*qp(x**(15-r), x**15)*qp(x**15, x**15)

def comps(tau):
    q = mp.exp(2j*mp.pi*tau); x = q**3
    j = {r: jr(r, x) for r in range(1, 8)}
    P = j[1]*j[4]*j[5]**2*j[6]/(j[2]*j[3]**2*j[7])
    K = j[7] - x*j[2]
    A0, A1, A2 = K/P, -(j[2]*j[7]/j[3])/P, j[3]/P
    N = qp(q, q**5)*qp(q**4, q**5)*qp(q**5, q**5)
    T = qp(q**2, q**5)*qp(q**3, q**5)*qp(q**5, q**5)
    u = N/T
    return q, x, u, A0, A1, A2

def eps(tau):
    q, x, u, A0, A1, A2 = comps(tau)
    return A0/u, q*A1/u, q**2*A2/u

def eta(t):
    return mp.exp(2j*mp.pi*t/24)*qp(mp.exp(2j*mp.pi*t), mp.exp(2j*mp.pi*t))

print("0. The 3-dissection itself at random tau: |eps0+eps1+eps2-1|")
for t in [mp.mpc(0.13, 0.21), mp.mpc(-0.31, 0.12)]:
    e = eps(t); print("  ", t, mp.nstr(abs(e[0]+e[1]+e[2]-1), 3))

def act(g, t):
    a, b, c, d = g
    return (a*t + b)/(c*t + d)

def random_gamma(N, dmod=None, c_mult=1):
    """matrix (a b; c d) with c = N*c_mult, d = dmod (mod N) if given."""
    c = N*c_mult
    while True:
        d = random.randrange(-5*N, 5*N)
        if dmod is not None and d % N != dmod % N: continue
        if math.gcd(c, d) != 1: continue
        # solve a d - b c = 1
        a = pow(d, -1, c)  # a d = 1 mod c
        b = (a*d - 1)//c
        assert a*d - b*c == 1
        return (a, b, c, d)

def test_function(name, f, gammas, tval=1.3):
    print(f"  {name}:")
    for g in gammas:
        a, b, c, d = g
        t = (-d + 1j*tval)/c        # then Im(g t) = 1/(tval c): both points have moderate height
        r = f(act(g, t))/f(t)
        print(f"    gamma=({a},{b};{c},{d})  d mod 45 = {d % 45:2d}  f(g t)/f(t) = {mp.nstr(r, 12)}")

print()
print("1. Invariance of eps_1, eps_2 (generalized eta quotients, q-variable) under Gamma_1(45),")
print("   and their multipliers under other elements of Gamma_0(45) and Gamma_0(15).")
G1 = [random_gamma(45, 1), random_gamma(45, 1), random_gamma(45, 1)]
G0 = [random_gamma(45, d) for d in (2, 4, 11, 14, 19, 44)]
G15 = [random_gamma(15, 1)]
G15 = [g for g in G15 if g[2] % 45 != 0] or [(1, 0, 15, 1)]
for k in (1, 2):
    f = (lambda kk: (lambda t: eps(t)[kk]))(k)
    test_function(f"eps_{k}, Gamma_1(45)", f, G1)
    test_function(f"eps_{k}, Gamma_0(45), other d", f, G0)
    test_function(f"eps_{k}, Gamma_1(15) element with 45 not dividing c", f, [(1, 0, 15, 1), (16, 1, 15, 1)])
f0 = lambda t: eps(t)[0]
test_function("eps_0, Gamma_1(45)", f0, G1)

print()
print("2. D and Baxter's order parameter.  delta(tau) := eta(9t)eta(45t)/eta(15t)^2 = -q D(q^3).")
RB = lambda t: eta(t)*eta(5*t)/eta(3*t)**2
dl = lambda t: eta(9*t)*eta(45*t)/eta(15*t)**2
for t in [mp.mpc(0.11, 0.05), mp.mpc(-0.2, 0.08)]:
    q = mp.exp(2j*mp.pi*t); x = q**3
    D = -qp(x**3, x**3)*qp(x**15, x**15)/qp(x**5, x**5)**2
    print(f"  tau={t}: |delta + q D(q^3)| = {mp.nstr(abs(dl(t) + q*D), 3)};  "
          f"|R_B(-1/(45 tau)) - (3/sqrt5) delta(tau)| = {mp.nstr(abs(RB(-1/(45*t)) - 3/mp.sqrt(5)*dl(t)), 3)}")
print("  Multipliers of R_B and delta under Gamma_0(45) (expected: Legendre symbol (d/5)):")
for g in G1[:1] + G0:
    a, b, c, d = g
    t = (-d + 1.3j)/c
    m1 = RB(act(g, t))/RB(t); m2 = dl(act(g, t))/dl(t)
    print(f"    d mod 5 = {d % 5}: R_B -> {mp.nstr(m1, 10)},  delta -> {mp.nstr(m2, 10)}")
print("  Atkin-Lehner W_5, W_9 images of R_B are NOT delta (eta exponents):")
print("    W_5: (1,5,3,9,15,45) -> (5,1,15,45,3,9): R_B = eta1 eta5/eta3^2 -> eta5 eta1/eta15^2")
print("    W_9: -> (9,45,3,1,15,5):                 R_B -> eta9 eta45/eta3^2;  W_45: -> eta45 eta9/eta15^2 = delta")

print()
print("3. Critical behaviour (Baxter's x = e^{-2 pi s}, ordered regime, z = 1/(x u(x)^5), z_c = phi^5).")
phi = (1 + mp.sqrt(5))/2
zc = phi**5
rhoc = (5 - mp.sqrt(5))/10
mp.mp.dps = 100   # z/z_c - 1 reaches 1e-40 at s = 1/80
phi = (1 + mp.sqrt(5))/2; zc = phi**5
for s in [mp.mpf(1)/20, mp.mpf(1)/40, mp.mpf(1)/80]:
    t = 1j*s
    x = mp.exp(-2*mp.pi*s)
    Q = lambda y: qp(y, y)
    G = 1/(qp(x, x**5)*qp(x**4, x**5)); H = 1/(qp(x**2, x**5)*qp(x**3, x**5))
    z = G**5/(x*H**5)
    R = Q(x)*Q(x**5)/Q(x**3)**2
    amp = 3*mp.power(5, -mp.mpf(2)/3)*mp.power(z/zc - 1, mp.mpf(1)/9)
    print(f"  s=1/{int(1/s)}: z/z_c-1 = {mp.nstr(z/zc-1, 6)}, R_B = {mp.nstr(R, 15)}, "
          f"3*5^(-2/3)*(z/z_c-1)^(1/9) = {mp.nstr(amp, 15)}, ratio = {mp.nstr(R/amp, 15)}")

print()
print("4. The A1 term in Baxter's variables: T_A1 = C x A1(x^3) = -x H Q (j2 j7/j3)(x^3)/Q(x^3)^2,")
print("   rho2 = x^2 H Q j3(x^3)/Q(x^3)^2 ;  limits at criticality (x -> 1).")
lim_pred = -mp.sin(2*mp.pi/15)*mp.sin(7*mp.pi/15)/mp.sin(mp.pi/5)**2
for s in [mp.mpf(1)/20, mp.mpf(1)/40, mp.mpf(1)/80, mp.mpf(1)/160]:
    x = mp.exp(-2*mp.pi*s); y = x**3
    j = {r: jr(r, y) for r in range(1, 8)}
    Q = lambda w: qp(w, w)
    HQ = qp(x, x**5)*qp(x**4, x**5)*qp(x**5, x**5)
    rho2 = x**2*HQ*j[3]/Q(y)**2
    rho1 = HQ*(j[7] - y*j[2])/Q(y)**2
    TA1 = -x*HQ*(j[2]*j[7]/j[3])/Q(y)**2
    print(f"  s=1/{int(1/s)}: rho1={mp.nstr(rho1, 12)} rho2={mp.nstr(rho2, 12)} T_A1={mp.nstr(TA1, 12)} "
          f"T_A1/rho2={mp.nstr(TA1/rho2, 15)}")
print(f"  rho_c = (5-sqrt5)/10 = {mp.nstr(rhoc, 15)};  -sin(2pi/15)sin(7pi/15)/sin(pi/5)^2 = {mp.nstr(lim_pred, 15)}")
print(f"  rho_c * that = {mp.nstr(rhoc*lim_pred, 15)}")
# local rate of T_A1/rho2 - limit
vals = []
for inv_s in (40, 60, 80, 100):
    s = mp.mpf(1)/inv_s; x = mp.exp(-2*mp.pi*s); y = x**3
    j = {r: jr(r, y) for r in range(1, 8)}
    vals.append((inv_s, -(j[2]*j[7]/(x*j[3]**2)) - lim_pred))
for (i1, v1), (i2, v2) in zip(vals, vals[1:]):
    print(f"  local rate of (T_A1/rho2 - limit) between 1/s={i1},{i2}: "
          f"{mp.nstr((mp.log(abs(v1)) - mp.log(abs(v2)))/(i2 - i1), 12)}  (2pi/45={mp.nstr(2*mp.pi/45, 8)}, "
          f"2pi/9={mp.nstr(2*mp.pi/9, 8)}, 2pi/15={mp.nstr(2*mp.pi/15, 8)})")
