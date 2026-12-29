# Check: D(x) = -(x^3;x^3)(x^15;x^15)/(x^5;x^5)^2 (H161 determinant)
# equals -(sqrt5/3) x^(-1/3) * B(W15 tau), where B(tau) = eta(tau)eta(5tau)/eta(3tau)^2
# is Baxter's hard-hexagon order parameter R = Q(x)Q(x^5)/Q(x^3)^2, x = e^{2 pi i tau}.
import mpmath as mp
mp.mp.dps = 40

def eta(t):
    qq = mp.exp(2j*mp.pi*t)
    return mp.exp(2j*mp.pi*t/24) * mp.qp(qq)

def B(t):
    return eta(t)*eta(5*t)/eta(3*t)**2

def D(t):
    x = mp.exp(2j*mp.pi*t)
    return -mp.qp(x**3)*mp.qp(x**15)/mp.qp(x**5)**2

for t in [mp.mpc(0.1, 0.35), mp.mpc(-0.2, 0.5), mp.mpc(0.03, 0.27)]:
    x13 = mp.exp(2j*mp.pi*t/3)  # x^(1/3), principal branch consistent with eta's q^(1/24)
    lhs = D(t)
    rhs = -(mp.sqrt(5)/3) / x13 * B(-1/(15*t))
    print(t, mp.nstr(lhs, 15), mp.nstr(rhs, 15), mp.nstr(abs(lhs-rhs), 5))
# Also Baxter disordered regime: z = -x (H/G)^5 ; check low-order: z = x - 5x^2 + ...? (activity series)
