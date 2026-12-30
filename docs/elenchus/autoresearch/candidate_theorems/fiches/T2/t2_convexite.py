# T2 -- independent check of the convexity of Theta(u) = sum_{k in Z} x^(k^2) T_k(u) on [-1, 1].
# Independent of the Jacobi product: Theta'' is computed from the Chebyshev series by the exact
# recurrences for T_k, T_k', T_k''. Precision is chosen so that Theta(-1) = theta_4(x) (tiny when
# x -> 1) is resolved. Then:
#   (a) min of Theta'' and of Theta''' on a grid of u (positivity, monotonicity of Theta'');
#   (b) comparison with the log-derivative identity Theta'' = Theta * ((sum t_n)^2 - sum t_n^2),
#       t_n = 2 x^(2n-1) / (1 + 2 x^(2n-1) u + x^(4n-2))   (which comes from the product);
#   (c) the real-space condition of Betermin-Petrache: alpha >= 1/(2 pi t^2) in their units
#       means x = exp(-pi alpha t^2) <= exp(-1/2); and the root x* of x - 2x^4 + x^9 = 0
#       beyond which k -> x^(k^2) is not even discretely convex at k = 2.
# Run: python -I t2_convexite.py > t2_convexite.txt
import mpmath as mp

def series_derivs(x, u, K):
    """Theta, Theta', Theta'', Theta''' from the Chebyshev series (k = 1..K), mp numbers."""
    T0, T1 = mp.mpf(1), u
    d0, d1 = mp.mpf(0), mp.mpf(1)
    s0, s1 = mp.mpf(0), mp.mpf(0)
    c0, c1 = mp.mpf(0), mp.mpf(0)
    th, th1, th2, th3 = mp.mpf(1), mp.mpf(0), mp.mpf(0), mp.mpf(0)
    for k in range(1, K + 1):
        w = 2 * x ** (k * k)
        th += w * T1; th1 += w * d1; th2 += w * s1; th3 += w * c1
        # T_{k+1} = 2u T_k - T_{k-1}; differentiate three times
        T2 = 2 * u * T1 - T0
        d2 = 2 * T1 + 2 * u * d1 - d0
        s2 = 4 * d1 + 2 * u * s1 - s0
        c2 = 6 * s1 + 2 * u * c1 - c0
        T0, T1, d0, d1, s0, s1, c0, c1 = T1, T2, d1, d2, s1, s2, c1, c2
    return th, th1, th2, th3

def bracket(x, u, digits=60):
    """(sum t_n)^2 - sum t_n^2 at u, by the product side, to ~digits relative accuracy."""
    with mp.workdps(digits + 10):
        x = mp.mpf(x); u = mp.mpf(u)
        S1 = mp.mpf(0); S2 = mp.mpf(0); n = 1
        tol = mp.mpf(10) ** (-digits - 5)
        while True:
            y = x ** (2 * n - 1)
            t = 2 * y / (1 + 2 * y * u + y * y)
            S1 += t; S2 += t * t
            if t < tol * S1:
                break
            n += 1
        return S1 * S1 - S2, n

xs = [mp.mpf(j) / 20 for j in range(1, 20)] + [mp.mpf('0.99'), mp.mpf('0.995'), mp.mpf('0.999')]
NU = 41
print("x | dps | K | min_u Theta'' | argmin u | min_u Theta''' | max rel. gap series vs identity | Theta''(-1)")
worst_gap = mp.mpf(0)
for x in xs:
    lnx = -mp.log(x)
    tail_digits = float(mp.pi ** 2 / (4 * lnx) / mp.log(10))   # Theta(-1) ~ 10^(-tail_digits)
    dps = int(tail_digits) + 60
    with mp.workdps(dps):
        xx = mp.mpf(x)
        K = int(mp.sqrt((dps + 10) * mp.log(10) / (-mp.log(xx)))) + 2
        mins2 = None; arg = None; mins3 = None; gap = mp.mpf(0); th2m1 = None
        for i in range(NU):
            u = mp.mpf(-1) + 2 * mp.mpf(i) / (NU - 1)
            th, th1, th2, th3 = series_derivs(xx, u, K)
            if mins2 is None or th2 < mins2:
                mins2, arg = th2, u
            if mins3 is None or th3 < mins3:
                mins3 = th3
            br, _ = bracket(xx, u)
            ident = th * br
            g = abs(ident - th2) / abs(th2)
            if g > gap:
                gap = g
            if i == 0:
                th2m1 = th2
        worst_gap = max(worst_gap, gap)
        print(f"{mp.nstr(x, 4)} | {dps} | {K} | {mp.nstr(mins2, 6)} | {mp.nstr(arg, 3)} | "
              f"{mp.nstr(mins3, 6)} | {mp.nstr(gap, 3)} | {mp.nstr(th2m1, 6)}")
print("worst relative gap series/identity over all x, u:", mp.nstr(worst_gap, 3))

# (c) real-space condition
mp.mp.dps = 30
print()
print("Betermin-Petrache condition alpha >= 1/(2 pi t^2)  <=>  x <= exp(-1/2) =", mp.nstr(mp.exp(-0.5), 12))
root = mp.findroot(lambda y: y - 2 * y ** 4 + y ** 9, (mp.mpf('0.85'), mp.mpf('0.9')), solver='anderson')
print("root x* in (0.85, 0.9) of x - 2x^4 + x^9 = 0 (second difference at k = 2):", mp.nstr(root, 12))
root1 = mp.findroot(lambda y: 1 - 2 * y + y ** 4, (mp.mpf('0.5'), mp.mpf('0.6')), solver='anderson')
print("root in (0.5, 0.6) of 1 - 2x + x^4 = 0 (second difference at k = 1):", mp.nstr(root1, 12))
for xv in ['0.5', '0.6065', '0.7', '0.8', '0.85', '0.9', '0.95']:
    y = mp.mpf(xv)
    d2 = [y ** ((k - 1) ** 2) - 2 * y ** (k * k) + y ** ((k + 1) ** 2) for k in range(1, 6)]
    print(f"x = {xv}: second differences of k -> x^(k^2) at k = 1..5:", [mp.nstr(v, 4) for v in d2])
