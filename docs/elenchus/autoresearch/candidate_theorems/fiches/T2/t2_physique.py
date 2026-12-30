# T2 -- the PHYSICS.md test for the Gaussian-core model (GCM), v(r) = eps exp(-r^2/sigma^2), eps = sigma = 1.
# For close-packed stackings at reduced density rho* (ideal spacing): a^3 = sqrt(2)/rho*, h = a sqrt(2/3).
#  1. Direct 3D lattice sums (explicit enumeration of points, mpmath, 40 digits, cutoff exp(-R^2) < 1e-45)
#     for the stackings ABC, AB (HCP), ABAC (dhcp), ABCACB (6H), and for FCC and BCC built as Bravais
#     lattices from cubic coordinates (independent of the stacking code).
#  2. "Fit" of the axial couplings J_k = A x^(k^2), x = exp(-h^2), on ONE number: E_HCP - E_FCC.
#  3. Prediction of E_s - E_FCC = A * sum_k (rho_k(s) - [3|k]) x^(k^2) for dhcp and 6H, and of the
#     ratio (E_dhcp - E_FCC)/(E_HCP - E_FCC); comparison with the direct sums; A compared with
#     theta_0 - theta_tau (2D sums); the J_2-only (ANNNI-like) value 1/2 is shown for comparison.
#  4. Anchor against a published statement: FCC and BCC have equal GCM energy at rho* = pi^(-3/2)
#     (Stillinger 1976, as quoted by Prestipino-Saija-Giaquinta, cond-mat/0506012), FCC lower below it.
# Run: python -I t2_physique.py > t2_physique.txt
import mpmath as mp

mp.mp.dps = 40
R2 = mp.mpf(45) * mp.log(10)          # exp(-R2) = 1e-45
R = mp.sqrt(R2)
S3 = mp.sqrt(3)

def V(r2):
    return mp.exp(-r2)

def stacking_energy(word, a):
    """energy per particle, direct enumeration of the 3D points of the stacking."""
    h = a * mp.sqrt(mp.mpf(2) / 3)
    tau = (a / 2, a / (2 * S3))
    L = len(word)
    nz = int(R / h) + 1
    M = int(R / (a * S3 / 2)) + 2
    tot = mp.mpf(0)
    for i in range(L):
        pi_ = (word[i] * tau[0], word[i] * tau[1], i * h)
        for n in range(i - nz, i + nz + 1):
            sn = word[n % L]
            z = n * h - pi_[2]
            if z * z > R2:
                continue
            for n1 in range(-M, M + 1):
                for n2 in range(-M, M + 1):
                    if n == i and n1 == 0 and n2 == 0:
                        continue
                    X = n1 * a + n2 * a / 2 + sn * tau[0] - pi_[0]
                    Y = n2 * a * S3 / 2 + sn * tau[1] - pi_[1]
                    r2 = X * X + Y * Y + z * z
                    if r2 <= R2:
                        tot += V(r2)
    return tot / (2 * L)

def bravais_energy(kind, rho):
    """FCC = (c/2){i+j+k even}, density 4/c^3; BCC = (b/2){i,j,k same parity}, density 2/b^3."""
    if kind == 'fcc':
        c = (mp.mpf(4) / rho) ** (mp.mpf(1) / 3)
    else:
        c = (mp.mpf(2) / rho) ** (mp.mpf(1) / 3)
    s = c / 2
    N = int(R / s) + 1
    tot = mp.mpf(0)
    for i in range(-N, N + 1):
        for j in range(-N, N + 1):
            for k in range(-N, N + 1):
                if (i, j, k) == (0, 0, 0):
                    continue
                if kind == 'fcc' and (i + j + k) % 2:
                    continue
                if kind == 'bcc' and not (i % 2 == j % 2 == k % 2):
                    continue
                r2 = s * s * (i * i + j * j + k * k)
                if r2 <= R2:
                    tot += V(r2)
    return tot / 2

def rho_k(word, k):
    L = len(word)
    return mp.mpf(sum(1 for i in range(L) if word[i] == word[(i + k) % L])) / L

def G(word, x, K=60):
    return sum((rho_k(word, k) - (1 if k % 3 == 0 else 0)) * x ** (k * k) for k in range(1, K + 1))

def theta_diff(a):
    """theta_0 - theta_tau for the in-plane triangular lattice of side a, Gaussian exp(-r^2)."""
    tau = (a / 2, a / (2 * S3))
    M = int(R / (a * S3 / 2)) + 2
    t0 = mp.mpf(0); tt = mp.mpf(0)
    for n1 in range(-M, M + 1):
        for n2 in range(-M, M + 1):
            X = n1 * a + n2 * a / 2; Y = n2 * a * S3 / 2
            t0 += V(X * X + Y * Y)
            t2 = (X + tau[0]) ** 2 + (Y + tau[1]) ** 2
            tt += V(t2)
    return t0 - tt

W = {'FCC(ABC)': (0, 1, 2), 'HCP(AB)': (0, 1), 'dhcp(ABAC)': (0, 1, 0, 2), '6H(ABCACB)': (0, 1, 2, 0, 2, 1)}
dens = [mp.mpf('0.05'), mp.mpf('0.1'), mp.pi ** (-1.5), mp.mpf('0.5'), mp.mpf('1'), mp.mpf('3'), mp.mpf('6')]
print("GCM, ideal spacing. Energies per particle in units of eps. x = exp(-h^2/sigma^2).")
for rho in dens:
    a = (mp.sqrt(2) / rho) ** (mp.mpf(1) / 3)
    h = a * mp.sqrt(mp.mpf(2) / 3)
    x = mp.exp(-h * h)
    E = {name: stacking_energy(w, a) for name, w in W.items()}
    Efcc = bravais_energy('fcc', rho)
    Ebcc = bravais_energy('bcc', rho)
    dH = E['HCP(AB)'] - E['FCC(ABC)']
    A = dH / G(W['HCP(AB)'], x)
    Ath = theta_diff(a)
    print()
    print(f"rho* = {mp.nstr(rho, 6)}: a = {mp.nstr(a, 6)}, x = {mp.nstr(x, 6)} "
          f"({'beyond' if x > mp.exp(-0.5) else 'within'} the Betermin-Petrache range x <= e^(-1/2))")
    print(f"  E_FCC (Bravais) = {mp.nstr(Efcc, 20)}; E(ABC stacking) - E_FCC(Bravais) = {mp.nstr(E['FCC(ABC)'] - Efcc, 3)}")
    print(f"  E_BCC - E_FCC = {mp.nstr(Ebcc - Efcc, 6)}")
    for name in W:
        print(f"  E[{name}] - E_FCC = {mp.nstr(E[name] - E['FCC(ABC)'], 12)}")
    print(f"  fitted A = {mp.nstr(A, 12)};  theta_0 - theta_tau = {mp.nstr(Ath, 12)};  rel. diff = {mp.nstr(abs(A - Ath) / Ath, 3)}")
    for name in ['dhcp(ABAC)', '6H(ABCACB)']:
        pred = A * G(W[name], x)
        dirv = E[name] - E['FCC(ABC)']
        print(f"  {name}: predicted {mp.nstr(pred, 12)}, direct {mp.nstr(dirv, 12)}, rel. diff {mp.nstr(abs(pred - dirv) / abs(dirv), 3)}")
    rp = G(W['dhcp(ABAC)'], x) / G(W['HCP(AB)'], x)
    rd = (E['dhcp(ABAC)'] - E['FCC(ABC)']) / dH
    print(f"  ratio dhcp/HCP: predicted {mp.nstr(rp, 15)}, direct {mp.nstr(rd, 15)}, J2-only value 0.5")
    print(f"  order FCC < 6H < dhcp < HCP: {E['FCC(ABC)'] < E['6H(ABCACB)'] < E['dhcp(ABAC)'] < E['HCP(AB)']}")
