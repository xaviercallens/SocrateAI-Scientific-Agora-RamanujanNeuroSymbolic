#!/usr/bin/env python3
"""Second figure set of the student book (F10-F23), in French and English.

Usage:  python3 docs/book/etudiant/make_figures2.py
Output: docs/book/etudiant/{fr,en}/figures/f10_*.svg ... f23_*.svg
Preview (optional): FIG_PREVIEW_DIR=/some/dir python3 make_figures2.py  -> PNG copies.

Everything plotted is computed here (exact integers, mpmath, scipy.constants) or is a
sourced constant listed in SOURCES below. No network access at plot time.
Honest status: finite agreements asserted here are evidence, not proofs.
"""
import glob
import json
import math
import os
from collections import Counter
from fractions import Fraction

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Rectangle
from mpmath import mp, mpf
from scipy import constants as C
from scipy.integrate import quad

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
INK, BLUE, RED, GOLD, GREEN, GREY = "#1b1b2f", "#2a6f97", "#c1121f", "#e09f3e", "#2d6a4f", "#8d99ae"
LIGHT = "#e9edf2"
plt.rcParams.update({
    "font.size": 10, "axes.spines.top": False, "axes.spines.right": False,
    "svg.hashsalt": "ramanujan", "figure.dpi": 100, "svg.fonttype": "path",
    "text.color": INK, "axes.labelcolor": INK, "xtick.color": INK, "ytick.color": INK,
    "axes.edgecolor": INK, "axes.titleweight": "bold", "axes.titlesize": 11,
    "mathtext.fontset": "dejavusans",
})
LANG = "en"


def tr(fr, en):
    return fr if LANG == "fr" else en


def note(fig, text, y=0.005):
    fig.text(0.01, y, text, fontsize=6.8, color="#555", ha="left", va="bottom")


def sci(x, d=1):
    m, e = f"{x:.{d}e}".split("e")
    return f"${m.replace('.', ',') if LANG == 'fr' else m}\\times10^{{{int(e)}}}$"


def save(fig, out):
    fig.savefig(out, bbox_inches="tight")
    plt.close(fig)


# ---------------------------------------------------------------- exact data
def partition_table(nmax):
    p = [0] * (nmax + 1)
    p[0] = 1
    for n in range(1, nmax + 1):
        s, k = 0, 1
        while True:
            g1 = k * (3 * k - 1) // 2
            if g1 > n:
                break
            sign = 1 if k % 2 else -1
            s += sign * p[n - g1]
            g2 = k * (3 * k + 1) // 2
            if g2 <= n:
                s += sign * p[n - g2]
            k += 1
        p[n] = s
    return p


P = partition_table(400)
assert P[1:11] == [1, 2, 3, 5, 7, 11, 15, 22, 30, 42] and P[100] == 190569292 and P[200] == 3972999029388
assert all(P[5 * k + 4] % 5 == 0 for k in range(80)) and all(P[7 * k + 5] % 7 == 0 for k in range(57))
assert all(P[11 * k + 6] % 11 == 0 for k in range(36))


def dedekind_s(h, k):
    s = Fraction(0)
    for i in range(1, k):
        x = Fraction(h * i, k)
        fr = x - math.floor(x)
        s += Fraction(i, k) * (fr - Fraction(1, 2) if fr != 0 else 0)
    return s


mp.dps = 40
_A_cache = {}


def A_k(k, n):
    key = (k, n % (24 * k))  # depends on n mod 24k only through the exponent; keep simple
    tot = mpf(0)
    for h in range(1, k + 1):
        if math.gcd(h, k) != 1:
            continue
        s = dedekind_s(h, k)
        tot += mp.cos(mp.pi * mpf(s.numerator) / s.denominator - 2 * mp.pi * n * h / k)
    return tot


def rademacher_term(k, n):
    x = mpf(n) - mpf(1) / 24
    c = mp.pi / k * mp.sqrt(mpf(2) / 3)
    f1 = c * mp.cosh(c * mp.sqrt(x)) / (2 * x) - mp.sinh(c * mp.sqrt(x)) / (2 * x ** mpf(1.5))
    return A_k(k, n) * mp.sqrt(k) * f1 / (mp.pi * mp.sqrt(2))


def hardy_ramanujan(n):
    return mp.exp(mp.pi * mp.sqrt(mpf(2) * n / 3)) / (4 * n * mp.sqrt(3))


# --------------------------------------------------------------------- F10
def fig10():
    ns = list(range(1, 301))
    R = {n: [rademacher_term(k, n) for k in range(1, 6)] for n in ns}
    # assert: the 5-term Rademacher sum rounds to the exact p(n) for these n
    for n in (50, 100, 200, 300):
        assert abs(sum(R[n]) - P[n]) < 0.5, n
    fig, (a, r_, b) = plt.subplots(3, 1, figsize=(7.4, 8.6), gridspec_kw={"height_ratios": [0.9, 1, 1]})
    exact = [float(mp.log10(P[n])) for n in ns]
    a.plot(ns, exact, color=INK, lw=2.6, label=tr("$p(n)$ exact", "exact $p(n)$"))
    hr = [float(mp.log10(hardy_ramanujan(n))) for n in ns]
    a.plot(ns, hr, color=GREY, lw=1.4, ls="--", label=tr("terme de tête de Hardy–Ramanujan", "Hardy–Ramanujan leading term"))
    cols = {1: RED, 2: GOLD, 5: GREEN}
    errs = {}
    ratio = {}
    for K, c in cols.items():
        v = [sum(R[n][:K]) for n in ns]
        a.plot(ns, [float(mp.log10(x)) for x in v], color=c, lw=1.0, label=tr(f"Rademacher, {K} terme{'s' if K > 1 else ''}", f"Rademacher, {K} term{'s' if K > 1 else ''}"))
        errs[K] = [abs(float((x - P[n]) / P[n])) for x, n in zip(v, ns)]
        ratio[K] = [float(x / P[n]) for x, n in zip(v, ns)]
    errs["hr"] = [abs(float((hardy_ramanujan(n) - P[n]) / P[n])) for n in ns]
    ratio["hr"] = [float(hardy_ramanujan(n) / P[n]) for n in ns]
    r_.axhline(1, color=INK, lw=2.0)
    r_.plot(ns, ratio["hr"], color=GREY, ls="--", lw=1.4, label="Hardy–Ramanujan")
    for K, c in cols.items():
        r_.plot(ns, ratio[K], color=c, lw=1.1, label=f"K = {K}")
    r_.set_xlim(0, 100)
    r_.set_ylim(0.8, 1.2)
    r_.set_ylabel(tr("approximation / $p(n)$", "approximation / $p(n)$"))
    r_.set_title(tr("Zoom ($n\\leq100$) : le rapport tend vers 1", "Zoom ($n\\leq100$): the ratio tends to 1"))
    r_.legend(frameon=False, ncol=4, fontsize=8, loc="upper right")
    a.set_ylabel(r"$\log_{10}\,p(n)$")
    a.set_title(tr("Le nombre de partitions $p(n)$ et ses approximations", "The partition numbers $p(n)$ and their approximations"))
    a.legend(frameon=False, loc="upper left", fontsize=8.5)
    a.text(300, 2.0, tr(r"$p(300)\approx 9{,}25\times 10^{15}$", r"$p(300)\approx 9.25\times 10^{15}$"), ha="right", fontsize=8.5)
    a.set_xlim(0, 300)
    b.semilogy(ns, errs["hr"], color=GREY, ls="--", lw=1.4, label=tr("Hardy–Ramanujan (1918)", "Hardy–Ramanujan (1918)"))
    for K, c in cols.items():
        e = np.maximum(errs[K], 1e-21)
        b.semilogy(ns, e, color=c, lw=1.0, label=f"K = {K}")
    b.set_xlabel("n")
    b.set_ylabel(tr(r"erreur relative $|\,\mathrm{approx}-p(n)|/p(n)$", r"relative error $|\,\mathrm{approx}-p(n)|/p(n)$"))
    b.set_ylim(1e-20, 1)
    b.legend(frameon=False, ncol=4, fontsize=8, loc="lower left")
    b.set_title(tr("L'erreur relative : chaque terme de Rademacher gagne des chiffres", "Relative error: each Rademacher term gains digits"))
    note(fig, tr("Données : $p(n)$ exact (entiers, relation d'Euler) ; Rademacher (1937) calculée avec mpmath (40 chiffres) ; les valeurs nulles seraient sous 1e-20.",
                 "Data: exact $p(n)$ (integers, Euler recurrence); Rademacher (1937) sum with mpmath (40 digits); zero values would lie below 1e-20."))
    fig.tight_layout(rect=(0, 0.025, 1, 1))
    return fig


# --------------------------------------------------------------------- F11
def tau_table(N):
    # prod (1-q^n)^3 = sum_m (-1)^m (2m+1) q^{m(m+1)/2}  (Jacobi); Delta = q * (that)^8
    f = [0] * (N + 1)
    m = 0
    while m * (m + 1) // 2 <= N:
        f[m * (m + 1) // 2] = (-1) ** m * (2 * m + 1)
        m += 1
    nz = [(k, f[k]) for k in range(1, N + 1) if f[k]]
    r = 8
    c = [0] * (N + 1)
    c[0] = 1
    for n in range(1, N + 1):
        s = sum(((r + 1) * k - n) * fk * c[n - k] for k, fk in nz if k <= n)
        assert s % n == 0
        c[n] = s // n
    return {n: c[n - 1] for n in range(1, N + 1)}  # tau(n) = coeff of q^{n-1} in (.)^8


def primes_upto(N):
    s = bytearray([1]) * (N + 1)
    s[0:2] = b"\x00\x00"
    for i in range(2, int(N ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = bytearray(len(s[i * i::i]))
    return [i for i in range(N + 1) if s[i]]


TAU = tau_table(5000)
assert [TAU[i] for i in range(1, 11)] == [1, -24, 252, -1472, 4830, -6048, -16744, 84480, -113643, -115920]
assert TAU[6] == TAU[2] * TAU[3] and TAU[35] == TAU[5] * TAU[7]


def fig11():
    pr = primes_upto(5000)
    for p in pr:  # Deligne's theorem, finite check
        assert abs(TAU[p]) <= 2 * p ** 5.5 * (1 + 1e-12)
    n = np.arange(1, 1001)
    ratio = np.array([TAU[i] / i ** 5.5 for i in n])
    ndiv = np.array([sum(1 for d in range(1, i + 1) if i % d == 0) for i in n])
    assert all(abs(TAU[i]) <= ndiv[i - 1] * i ** 5.5 * (1 + 1e-12) for i in range(1, 1001))
    isp = np.isin(n, primes_upto(1000))
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.6, 3.9), gridspec_kw={"width_ratios": [1.5, 1]})
    a.scatter(n[~isp], ratio[~isp], s=4, color=GREY, alpha=0.7, lw=0, label=tr("$n$ composé", "$n$ composite"))
    a.scatter(n[isp], ratio[isp], s=9, color=RED, lw=0, label=tr("$n$ premier", "$n$ prime"))
    a.plot(n, 2 * np.ones_like(n), color=INK, lw=0.9, ls="--")
    a.plot(n, -2 * np.ones_like(n), color=INK, lw=0.9, ls="--")
    a.set_ylim(-5.5, 5.5)
    a.text(1000, -3.2, tr("premiers : $|\\cdot|\\leq 2$ (Deligne)", "primes: $|\\cdot|\\leq 2$ (Deligne)"), ha="right", fontsize=8)
    a.set_xlabel("n")
    a.set_ylabel(r"$\tau(n)/n^{11/2}$")
    a.set_title(tr(r"$\tau(n)$ normalisé, $n\leq 1000$", r"Normalised $\tau(n)$, $n\leq 1000$"))
    a.legend(frameon=False, fontsize=7.5, loc="upper right", ncol=2)
    x = np.array([TAU[p] / (2 * p ** 5.5) for p in pr])
    b.hist(x, bins=np.linspace(-1, 1, 21), density=True, color=BLUE, alpha=0.55, edgecolor="white", label=tr(f"{len(pr)} premiers $\\leq 5000$", f"{len(pr)} primes $\\leq 5000$"))
    xs = np.linspace(-1, 1, 400)
    b.plot(xs, 2 / np.pi * np.sqrt(1 - xs ** 2), color=RED, lw=2, label=tr("Sato–Tate $\\frac{2}{\\pi}\\sqrt{1-x^2}$", "Sato–Tate $\\frac{2}{\\pi}\\sqrt{1-x^2}$"))
    b.set_xlabel(r"$\tau(p)/(2p^{11/2})$")
    b.set_ylabel(tr("densité", "density"))
    b.set_title(tr("Histogramme et loi de Sato–Tate", "Histogram and Sato–Tate law"))
    b.legend(frameon=False, fontsize=7.5, loc="lower center")
    fig.tight_layout(rect=(0, 0.07, 1, 1))
    note(fig, tr("Données : $\\tau(n)$ exact (coefficients de $q\\prod(1-q^n)^{24}$). Deligne 1974 ; Sato–Tate pour $\\tau$ : Barnet-Lamb–Geraghty–Harris–Taylor, Publ. RIMS 47 (2011) [littérature].",
                 "Data: exact $\\tau(n)$ (coefficients of $q\\prod(1-q^n)^{24}$). Deligne 1974; Sato–Tate for $\\tau$: Barnet-Lamb–Geraghty–Harris–Taylor, Publ. RIMS 47 (2011) [literature]."))
    return fig


# --------------------------------------------------------------------- F12
def fig12():
    mp.dps = 260
    PI = +mp.pi

    def digits(x):
        e = abs(x - PI)
        return 200.0 if e < mpf(10) ** -200 else float(-mp.log10(e))

    # Machin-like: pi = 16 atan(1/5) - 4 atan(1/239); N terms of each series
    def atan_inv(x, N):
        s, t = mpf(0), mpf(1) / x
        for j in range(N):
            s += (-1) ** j * t / (2 * j + 1)
            t /= x * x
        return s

    mach = [(N, digits(16 * atan_inv(5, N) - 4 * atan_inv(239, N))) for N in range(1, 151)]

    def ram(N):
        s = mpf(0)
        for k in range(N):
            s += mp.factorial(4 * k) * (1103 + 26390 * k) / (mp.factorial(k) ** 4 * mpf(396) ** (4 * k))
        return 1 / (2 * mp.sqrt(2) / 9801 * s)

    def chud(N):
        s = mpf(0)
        for k in range(N):
            s += (-1) ** k * mp.factorial(6 * k) * (13591409 + 545140134 * k) / (mp.factorial(3 * k) * mp.factorial(k) ** 3 * mpf(640320) ** (3 * k))
        return 1 / (12 * s / mp.sqrt(mpf(640320) ** 3))

    rm = [(N, digits(ram(N))) for N in range(1, 27)]
    ch = [(N, digits(chud(N))) for N in range(1, 16)]
    assert ch[0][1] > 13 and rm[0][1] > 7 and (rm[5][1] - rm[4][1]) > 7.9 and (ch[5][1] - ch[4][1]) > 14.0
    # Leibniz with float64 (error never below 1e-16 for the 1e6 terms used here)
    Ns = np.unique(np.logspace(0, 6, 120).astype(int))
    cs = np.cumsum(4 * (-1.0) ** np.arange(10 ** 6) / (2 * np.arange(10 ** 6) + 1))
    lb = [(int(N), float(-np.log10(abs(cs[N - 1] - math.pi)))) for N in Ns]
    fig, ax = plt.subplots(figsize=(7.4, 4.6))
    for dat, c, lab in ((lb, GREY, tr("Leibniz (1674) : $\\pi/4=1-\\frac{1}{3}+\\frac{1}{5}-\\cdots$", "Leibniz (1674): $\\pi/4=1-\\frac{1}{3}+\\frac{1}{5}-\\cdots$")),
                         (mach, GOLD, "Machin (1706) : $16\\arctan\\frac{1}{5}-4\\arctan\\frac{1}{239}$"),
                         (rm, BLUE, tr("Ramanujan (1914), 8 chiffres/terme", "Ramanujan (1914), 8 digits/term")),
                         (ch, RED, tr("Chudnovsky (1988), 14 chiffres/terme", "Chudnovsky (1988), 14 digits/term"))):
        xs, ys = zip(*dat)
        ax.plot(xs, ys, color=c, lw=2, marker="o", ms=2.5, label=lab)
    ax.set_xscale("log")
    ax.set_ylim(0, 205)
    ax.set_xlim(0.9, 1.2e6)
    ax.set_xlabel(tr("nombre de termes de la série (échelle log)", "number of terms of the series (log scale)"))
    ax.set_ylabel(tr("décimales exactes de $\\pi$", "correct decimals of $\\pi$"))
    ax.set_title(tr("Combien de décimales de $\\pi$ par terme ?", "How many decimals of $\\pi$ per term?"))
    ax.legend(frameon=False, fontsize=8, loc="center right")
    ax.axhline(200, color=INK, lw=0.6, ls=":")
    ax.text(2e3, 196, tr("plafond de la comparaison : 200 décimales", "comparison ceiling: 200 decimals"), fontsize=7.5, va="top")
    note(fig, tr("Données : sommes partielles calculées avec mpmath (260 chiffres) et comparées à $\\pi$ ; Leibniz en double précision (limite 1e-16).",
                 "Data: partial sums computed with mpmath (260 digits) and compared with $\\pi$; Leibniz in double precision (floor 1e-16)."), y=-0.02)
    fig.tight_layout(rect=(0, 0.01, 1, 1))
    mp.dps = 40
    return fig


# --------------------------------------------------------------- physics
G, HB, CC, KB = C.G, C.hbar, C.c, C.k
MSUN = 1.98841e30  # IAU 2015 nominal: GM_sun / G
T_CMB = 2.72548  # K, Fixsen 2009 (FIRAS)
OBJS = [
    # (key, kg, fr, en)
    ("ceres", 9.38e20, "Cérès", "Ceres"),
    ("moon", 7.342e22, "Lune", "Moon"),
    ("earth", 5.972e24, "Terre", "Earth"),
    ("sun", MSUN, "Soleil", "Sun"),
    ("gw", 62 * MSUN, "GW150914 (final)", "GW150914 (final)"),
    ("sgr", 4.30e6 * MSUN, "Sgr A*", "Sgr A*"),
    ("m87", 6.5e9 * MSUN, "M87*", "M87*"),
]


def T_H(M):
    return HB * CC ** 3 / (8 * math.pi * G * M * KB)


def t_evap(M):  # photon-only estimate, seconds
    return 5120 * math.pi * G ** 2 * M ** 3 / (HB * CC ** 4)


def S_BH(M):
    return 4 * math.pi * G * M ** 2 / (HB * CC)


YR = 365.25 * 86400
M_cmb = HB * CC ** 3 / (8 * math.pi * G * KB * T_CMB)
assert abs(M_cmb - 4.5e22) < 0.1e22  # about 0.6 Moon
assert 6e-8 < T_H(MSUN) < 6.3e-8
assert 2e67 < t_evap(MSUN) / YR < 2.2e67
assert all(T_H(m) < T_CMB for k, m, *_ in OBJS if k != "ceres")
M_age = (13.787e9 * YR * HB * CC ** 4 / (5120 * math.pi * G ** 2)) ** (1 / 3)  # lifetime = age of universe


def label_objs(ax, yfun, offs):
    for k, m, fr, en in OBJS:
        ax.plot([m], [yfun(m)], "o", color=RED, ms=5, zorder=5)
        dx, dy, ha = offs.get(k, (6, 6, "left"))
        ax.annotate(tr(fr, en), (m, yfun(m)), xytext=(dx, dy), textcoords="offset points", fontsize=8, ha=ha, color=INK)


def fig13():
    M = np.logspace(10, 42, 400)
    fig, (a, b) = plt.subplots(2, 1, figsize=(7.4, 7.6), sharex=True)
    a.loglog(M, [T_H(m) for m in M], color=BLUE, lw=2.2)
    a.axhline(T_CMB, color=GOLD, lw=1.6)
    a.text(1.5e10, T_CMB * 0.12, tr("fond diffus cosmologique 2,7255 K", "cosmic microwave background 2.7255 K"), fontsize=8.5, color="#8a5a00")
    a.fill_between(M, T_CMB, 1e30, where=[T_H(m) > T_CMB for m in M], color=RED, alpha=0.07, lw=0)
    a.fill_between(M, 1e-40, T_CMB, where=[T_H(m) < T_CMB for m in M], color=BLUE, alpha=0.07, lw=0)
    a.text(1.5e10, 1e4, tr("plus chaud que le ciel :\nil s'évapore", "hotter than the sky:\nit evaporates"), fontsize=8.5, va="center")
    a.text(1e41, 1e-8, tr("plus froid que le ciel :\nil absorbe plus qu'il ne rayonne\net grossit", "colder than the sky:\nabsorbs more than it radiates,\ngrows"), fontsize=8.5, ha="right", va="center")
    offs = {"ceres": (6, 8, "left"), "moon": (-8, -14, "right"), "earth": (8, 8, "left"), "sun": (-6, 8, "right"), "gw": (-4, -16, "right"),
            "sgr": (-6, -14, "right"), "m87": (-6, 8, "right")}
    label_objs(a, T_H, offs)
    a.set_ylim(1e-19, 1e14)
    a.set_ylabel(tr("température de Hawking (K)", "Hawking temperature (K)"))
    a.set_title(tr("Température de Hawking : à partir d'une masse lunaire, plus froid que le ciel", "Hawking temperature: from a Moon mass upward, colder than the sky"))
    b.loglog(M, [t_evap(m) / YR for m in M], color=BLUE, lw=2.2)
    b.axhline(13.787e9, color=GOLD, lw=1.6)
    b.text(1.5e10, 13.787e9 * 4, tr("âge de l'Univers 13,8 milliards d'années", "age of the Universe 13.8 billion years"), fontsize=8.5, color="#8a5a00")
    b.plot([M_age], [13.787e9], "s", color=GOLD, ms=6)
    b.annotate(tr(f"$\\approx$ {sci(M_age)} kg :\nfinit de s'évaporer aujourd'hui", f"$\\approx$ {sci(M_age)} kg:\nfinishes evaporating today"), (M_age, 13.787e9), xytext=(10, -34), textcoords="offset points", fontsize=8)
    label_objs(b, lambda m: t_evap(m) / YR, {**offs, "ceres": (6, -14, "left"), "moon": (6, -14, "left"), "earth": (6, -14, "left"), "sun": (6, -14, "left"), "gw": (6, -14, "left"), "sgr": (-6, 8, "right"), "m87": (-6, 8, "right")})
    b.set_ylim(1e-10, 1e110)
    b.set_xlabel(tr("masse du trou noir (kg)", "black-hole mass (kg)"))
    b.set_ylabel(tr("durée d'évaporation (années)", "evaporation time (years)"))
    b.set_title(tr("Durée d'évaporation (formule de Hawking, photons seuls)", "Evaporation time (Hawking's formula, photons only)"))
    b.set_xlim(1e10, 1e42)
    note(fig, tr("$T=\\hbar c^3/(8\\pi G M k_B)$, $t=5120\\pi G^2M^3/(\\hbar c^4)$ (CODATA via scipy). Masses : Sgr A* $4{,}30\\times10^6\\,M_\\odot$ (GRAVITY 2022, arXiv:2112.07478) ; M87* $6{,}5\\times10^9\\,M_\\odot$ (EHT 2019, arXiv:1906.11243) ;\nGW150914 final $62\\,M_\\odot$ (LIGO/Virgo 2016, arXiv:1602.03840) ; $T_{CMB}$ = 2,72548 K (Fixsen 2009) ; Cérès, Lune, Terre, Soleil : masses de ces corps, comme s'ils étaient des trous noirs (hypothèse) ; valeurs standard.",
                 "$T=\\hbar c^3/(8\\pi G M k_B)$, $t=5120\\pi G^2M^3/(\\hbar c^4)$ (CODATA via scipy). Masses: Sgr A* $4.30\\times10^6\\,M_\\odot$ (GRAVITY 2022, arXiv:2112.07478); M87* $6.5\\times10^9\\,M_\\odot$ (EHT 2019, arXiv:1906.11243);\nGW150914 final $62\\,M_\\odot$ (LIGO/Virgo 2016, arXiv:1602.03840); $T_{CMB}$ = 2.72548 K (Fixsen 2009); Ceres, Moon, Earth, Sun: masses of these bodies as if they were black holes (hypothetical); standard values."), y=-0.015)
    fig.tight_layout(rect=(0, 0.04, 1, 1))
    return fig


# --------------------------------------------------------------------- F14
def fig14():
    # CMB photon entropy in the observable universe: computed, not measured
    zeta3 = 1.2020569031595942
    kT_hc = KB * T_CMB / (HB * CC)  # 1/m
    n_gam = 2 * zeta3 / math.pi ** 2 * kT_hc ** 3
    s_per_k = 2 * math.pi ** 4 / (45 * zeta3) * n_gam  # entropy density / k_B
    R = 46.5e9 * 9.4607e15  # comoving radius, 46.5 Gly
    S_cmb = s_per_k * 4 / 3 * math.pi * R ** 3
    assert 1e89 < S_cmb < 1e90, S_cmb
    assert 1e76 < S_BH(MSUN) < 2e77
    assert S_BH(62 * MSUN) > 1e22 * 1e58
    M = np.logspace(10, 42, 300)
    fig, ax = plt.subplots(figsize=(7.4, 5.0))
    ax.loglog(M, [S_BH(m) for m in M], color=BLUE, lw=2.2, label=tr("trou noir : $S/k_B=4\\pi G M^2/(\\hbar c)$", "black hole: $S/k_B=4\\pi G M^2/(\\hbar c)$"))
    label_objs(ax, S_BH, {"ceres": (8, -14, "left"), "moon": (-6, 8, "right"), "earth": (-6, 8, "right"), "sun": (-8, 10, "right"), "gw": (-6, 8, "right"), "sgr": (-6, 8, "right"), "m87": (-6, 8, "right")})
    # thermodynamic entropy of the Sun: order-of-magnitude band
    ax.add_patch(Rectangle((MSUN * 0.7, 1e57), MSUN * 0.6, 9e57, color=GOLD, alpha=0.9, zorder=4))
    ax.annotate(tr("Soleil, entropie thermodynamique\n$\\sim10^{57}$–$10^{58}\\,k_B$ (ordre de grandeur)", "Sun, thermodynamic entropy\n$\\sim10^{57}$–$10^{58}\\,k_B$ (order of magnitude)"),
                (MSUN, 3e57), xytext=(-12, -42), textcoords="offset points", fontsize=8, ha="right", va="top", arrowprops=dict(arrowstyle="-", color="#8a5a00", lw=0.8))
    ax.axhline(S_cmb, color=GREY, lw=1.2, ls="--")
    ax.text(1.5e10, S_cmb * 1.8, tr(f"photons du fond cosmologique de l'Univers observable : $\\approx$ {sci(S_cmb, 0)}$\\,k_B$ (calculé)", f"CMB photons of the observable Universe: $\\approx$ {sci(S_cmb, 0)}$\\,k_B$ (computed)"), fontsize=8, color="#555")
    ax.annotate("", xy=(MSUN * 62, S_BH(MSUN * 62)), xytext=(MSUN * 62, 3e57), arrowprops=dict(arrowstyle="<->", color=RED, lw=1.3))
    ax.text(MSUN * 62 * 1.5, 1e66, tr("un trou noir de 62 $M_\\odot$ :\nplus de $10^{22}$ fois l'entropie\ndu Soleil", "a 62 $M_\\odot$ black hole:\nmore than $10^{22}$ times the\nentropy of the Sun"), fontsize=8, color=RED, va="center")
    ax.set_ylim(1e30, 1e100)
    ax.set_xlim(1e10, 1e42)
    ax.set_xlabel(tr("masse (kg)", "mass (kg)"))
    ax.set_ylabel(tr("entropie $S/k_B$", "entropy $S/k_B$"))
    ax.set_title(tr("L'entropie de Bekenstein–Hawking : un trou noir contient plus que l'étoile qui l'a fait", "Bekenstein–Hawking entropy: a black hole holds more than the star that made it"))
    ax.legend(frameon=False, loc="lower right", fontsize=8.5)
    fig.tight_layout(rect=(0, 0.07, 1, 1))
    note(fig, tr("Masses : mêmes sources que la figure F13. Entropie du Soleil : estimation d'ordre de grandeur ($\\sim10^{57}$ baryons $\\times$ quelques dizaines de $k_B$), non tirée d'une table ; entropie des photons du CMB\ncalculée ($s=\\frac{2\\pi^4}{45\\zeta(3)}n_\\gamma k_B$, $T=2{,}7255$ K, rayon comobile 46,5 milliards d'années-lumière), ce n'est pas une mesure.",
                 "Masses: same sources as figure F13. Sun's entropy: order-of-magnitude estimate ($\\sim10^{57}$ baryons $\\times$ a few tens of $k_B$), not taken from a table; CMB photon entropy computed\n($s=\\frac{2\\pi^4}{45\\zeta(3)}n_\\gamma k_B$, $T=2.7255$ K, comoving radius 46.5 billion light-years), not a measurement."), y=0.0)
    return fig


# --------------------------------------------------------------------- F15
def fig15():
    I, _ = quad(lambda x: x ** 3 / math.expm1(x), 0, 80)
    assert abs(I - math.pi ** 4 / 15) < 1e-9
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.8, 3.9), gridspec_kw={"width_ratios": [1, 1.05]})
    x = np.linspace(1e-6, 16, 800)
    f = x ** 3 / np.expm1(x)
    a.plot(x, f, color=INK, lw=1.6)
    a.fill_between(x, f, color=BLUE, alpha=0.35, lw=0)
    a.text(8.3, 0.9, r"$\int_0^\infty \frac{x^3}{e^x-1}\,dx=\Gamma(4)\,\zeta(4)=\frac{\pi^4}{15}\approx6{,}494$" if LANG == "fr" else r"$\int_0^\infty \frac{x^3}{e^x-1}\,dx=\Gamma(4)\,\zeta(4)=\frac{\pi^4}{15}\approx6.494$",
           fontsize=8.5, ha="center", va="bottom", bbox=dict(boxstyle="round,pad=0.3", fc="white", ec=GREY, lw=0.6))
    a.set_ylim(0, 1.9)
    a.set_xlabel(tr(r"$x=h\nu/(k_BT)$ (sans dimension)", r"$x=h\nu/(k_BT)$ (dimensionless)"))
    a.set_ylabel(r"$x^3/(e^x-1)$")
    a.set_title(tr("L'aire est $\\pi^4/15=\\Gamma(4)\\,\\zeta(4)$", "The area is $\\pi^4/15=\\Gamma(4)\\,\\zeta(4)$"), fontsize=10)
    nu = np.linspace(1e9, 1000e9, 800)
    B = 2 * C.h * nu ** 3 / C.c ** 2 / np.expm1(C.h * nu / (C.k * T_CMB)) / 1e-20  # MJy/sr
    b.plot(nu / 1e9, B, color=INK, lw=1.6)
    b.fill_between(nu / 1e9, B, color=BLUE, alpha=0.35, lw=0)
    nupk = 2.821439372 * C.k * T_CMB / C.h
    assert abs(nupk / 1e9 - 160.2) < 0.3
    b.axvline(nupk / 1e9, color=GOLD, lw=1)
    b.text(nupk / 1e9 + 150, B.max() * 0.62, tr(f"maximum à {nupk / 1e9:.0f} GHz\n(c/ν ≈ 1,9 mm ; maximum en longueur d'onde : 1,06 mm)", f"peak at {nupk / 1e9:.0f} GHz\n(c/ν ≈ 1.9 mm; per-wavelength peak: 1.06 mm)"), fontsize=8.5)
    b.set_xlabel(tr("fréquence (GHz)", "frequency (GHz)"))
    b.set_ylabel(tr("luminance $B_\\nu$ (MJy/sr)", "radiance $B_\\nu$ (MJy/sr)"))
    b.set_title(tr("Le ciel à $T=2{,}7255$ K", "The sky at $T=2.7255$ K"), fontsize=10)
    u = (math.pi ** 2 / 15) * (C.k * T_CMB) ** 4 / (C.hbar * C.c) ** 3
    b.text(980, B.max() * 0.9, tr(f"énergie rayonnée\n$u=aT^4=$ {sci(u, 2)} J/m³", f"radiated energy\n$u=aT^4=$ {sci(u, 2)} J/m³"), ha="right", fontsize=8.5)
    fig.tight_layout(rect=(0, 0.06, 1, 1))
    note(fig, tr("Constantes : CODATA via scipy.constants ; $T$ = 2,72548 K (COBE/FIRAS, Fixsen 2009). La loi de Stefan–Boltzmann découle de l'intégrale de gauche (calculée ici par quadrature, accord à 1e-9).",
                 "Constants: CODATA via scipy.constants; $T$ = 2.72548 K (COBE/FIRAS, Fixsen 2009). The Stefan–Boltzmann law follows from the left integral (computed here by quadrature, agreement to 1e-9)."))
    return fig


# --------------------------------------------------------------------- F16
def fig16():
    d = np.logspace(-7, -5, 300)
    Pa = np.pi ** 2 * C.hbar * C.c / (240 * d ** 4)
    v1 = math.pi ** 2 * C.hbar * C.c / (240 * 1e-6 ** 4)
    assert abs(v1 - 1.3e-3) < 0.05e-3
    fig, ax = plt.subplots(figsize=(7.2, 4.4))
    ax.loglog(d * 1e6, Pa, color=BLUE, lw=2.4)
    for dd in (0.1, 1.0, 10.0):
        val = math.pi ** 2 * C.hbar * C.c / (240 * (dd * 1e-6) ** 4)
        ax.plot([dd], [val], "o", color=RED, ms=5)
        ax.annotate(sci(val, 1) + " Pa", (dd, val), xytext=(7, 4), textcoords="offset points", fontsize=8.5)
    ax.axhline(101325, color=GREY, ls="--", lw=1)
    ax.text(0.105, 101325 * 1.4, tr("pression atmosphérique (101 325 Pa)", "atmospheric pressure (101,325 Pa)"), fontsize=8)
    ax.set_xlabel(tr("distance entre les plaques $d$ (micromètres)", "distance between the plates $d$ (micrometres)"))
    ax.set_ylabel(tr("pression d'attraction $|P|$ (pascals)", "attractive pressure $|P|$ (pascals)"))
    ax.set_title(tr("L'effet Casimir : $P=-\\pi^2\\hbar c/(240\\,d^4)$", "The Casimir effect: $P=-\\pi^2\\hbar c/(240\\,d^4)$"))
    ax.text(1.4, 3e2, tr("courbe théorique seule :\nplaques idéales, $T=0$ ;\ndivisée par 10 000\nquand $d$ est multiplié par 10", "theoretical curve only:\nideal plates, $T=0$;\ndivided by 10,000\nwhen $d$ is multiplied by 10"), fontsize=8.5)
    ax.set_xlim(0.1, 10)
    from matplotlib.ticker import FixedLocator, FixedFormatter
    ax.xaxis.set_major_locator(FixedLocator([0.1, 1, 10]))
    ax.xaxis.set_major_formatter(FixedFormatter(["0,1", "1", "10"] if LANG == "fr" else ["0.1", "1", "10"]))
    ax.xaxis.set_minor_formatter(FixedFormatter([]))
    fig.tight_layout(rect=(0, 0.05, 1, 1))
    note(fig, tr("Constantes CODATA (scipy). Aucun point expérimental tracé : les mesures de Lamoreaux (1997) et Mohideen–Roy (1998) portent sur une sphère et un plan, pas sur deux plaques ;\nelles s'accordent avec la théorie corrigée (conductivité finie, rugosité, température) à environ 1 %, mais leurs chiffres n'ont pas été retranscrits ici.",
                 "CODATA constants (scipy). No experimental points drawn: the Lamoreaux (1997) and Mohideen–Roy (1998) measurements use a sphere and a plate, not two plates;\nthey agree with corrected theory (finite conductivity, roughness, temperature) at about the 1% level, but their numbers were not transcribed here."), y=0.0)
    return fig


# --------------------------------------------------------------------- F17
def crank_rank_tables(nmax=99):
    W = 2 * nmax + 1
    off = nmax

    def new():
        return np.zeros((nmax + 1, W), dtype=np.int64)

    def geom(A, k, s):  # multiply by 1/(1 - z^s q^k)
        for n in range(k, nmax + 1):
            if s >= 0:
                A[n, s:] += A[n - k, :W - s]
            else:
                A[n, :W + s] += A[n - k, -s:]

    A = new()
    A[0, off] = 1
    for k in range(1, nmax + 1):
        geom(A, k, 1)
        geom(A, k, -1)
        for n in range(nmax, k - 1, -1):  # multiply by (1 - q^k)
            A[n] -= A[n - k]
    crank = A
    # rank: sum_n q^{n^2} / ((zq;q)_n (q/z;q)_n)
    B = new()
    B[0, off] = 1
    Rk = new()
    n0 = 0
    while n0 * n0 <= nmax:
        sh = n0 * n0
        Rk[sh:] += B[: nmax + 1 - sh]
        j = n0 + 1
        if j <= nmax:
            geom(B, j, 1)
            geom(B, j, -1)
        n0 += 1
    return crank, Rk, off


def fig17():
    crank, rank, off = crank_rank_tables(99)

    def classes(T, n, m):
        c = [0] * m
        for r in range(-n, n + 1):
            c[r % m] += int(T[n, off + r])
        return c

    for n in range(2, 100):
        assert sum(int(x) for x in crank[n]) == P[n], n
        assert sum(int(x) for x in rank[n]) == P[n], n
    assert [int(rank[4, off + m]) for m in (3, 1, 0, -1, -3)] == [1, 1, 1, 1, 1]
    cfg = [(5, 4), (11, 6)]
    data = {}
    for m, r0 in cfg:
        ns = list(range(r0, 100, m))
        data[m] = (ns, {n: classes(crank, n, m) for n in ns}, {n: classes(rank, n, m) for n in ns})
        for n in ns:
            assert data[m][1][n] == [P[n] // m] * m, (m, n)  # Andrews-Garvan: finite check only
    # Dyson 1944 / Atkin-Swinnerton-Dyer 1954: the rank also splits 5k+4 evenly (checked here), but not 11k+6
    assert all(len(set(data[5][2][n])) == 1 for n in data[5][0])
    assert all(len(set(data[11][2][n])) > 1 for n in data[11][0])
    fig, axes = plt.subplots(2, 2, figsize=(8.2, 6.4), gridspec_kw={"width_ratios": [2.1, 1.1]})
    cmap = plt.cm.viridis
    for ci, (m, r0) in enumerate(cfg):
        ns, cc, rc = data[m]
        w = 0.8 / m
        for ri, (dat, ttl) in enumerate(((cc, tr("crank", "crank")), (rc, tr("rang", "rank")))):
            ax = axes[ri, ci]
            for r in range(m):
                ax.bar(np.arange(len(ns)) + (r - (m - 1) / 2) * w, [dat[n][r] / (P[n] / m) for n in ns], w, color=cmap(r / (m - 1)))
            ax.axhline(1, color=INK, lw=0.7, ls=":")
            ax.set_ylim(0, 2.6 if m == 11 else 2.0)
            equal = all(len(set(dat[n])) == 1 for n in ns)
            ax.set_title(tr(f"{ttl}, classes mod {m}, $n={m}k+{r0}$ : ", f"{ttl}, classes mod {m}, $n={m}k+{r0}$: ") + (tr("toutes égales", "all equal") if equal else tr("inégales", "unequal")),
                         fontsize=9, color=GREEN if equal else RED)
            ax.set_xticks(range(len(ns)))
            step = 1 if len(ns) < 12 else 2
            ax.set_xticks(range(0, len(ns), step))
            ax.set_xticklabels([str(ns[i]) for i in range(0, len(ns), step)], fontsize=7)
            ax.set_ylabel(tr("effectif / ($p(n)/m$)", "count / ($p(n)/m$)"), fontsize=8.5)
            if ri == 1:
                ax.set_xlabel("n")
    note(fig, tr("Données : effectifs exacts, d'après les fonctions génératrices du crank $\\prod(1-q^n)/((1-zq^n)(1-q^n/z))$ et du rang $\\sum q^{n^2}/((zq)_n(q/z)_n)$ ; chaque barre = (effectif de la classe) / ($p(n)/m$), couleur = classe $0..m-1$.\n"
                 "Le crank (Andrews–Garvan 1988) répartit également $5k+4$, $7k+5$ et $11k+6$ ; le rang (Dyson 1944, Atkin–Swinnerton-Dyer 1954) seulement $5k+4$ et $7k+5$. Ici : $n\\leq 99$, un accord fini, non une preuve.",
                 "Data: exact counts from the generating functions of the crank $\\prod(1-q^n)/((1-zq^n)(1-q^n/z))$ and of the rank $\\sum q^{n^2}/((zq)_n(q/z)_n)$; each bar = (class count) / ($p(n)/m$), colour = class $0..m-1$.\n"
                 "The crank (Andrews–Garvan 1988) splits $5k+4$, $7k+5$ and $11k+6$ evenly; the rank (Dyson 1944, Atkin–Swinnerton-Dyer 1954) only $5k+4$ and $7k+5$. Here: $n\\leq 99$, a finite agreement, not a proof."), y=0.0)
    assert P[99] == 169229875
    fig.tight_layout(rect=(0, 0.07, 1, 1))
    return fig


# --------------------------------------------------------------------- F18
def mock_f(N):
    out = [0] * (N + 1)
    A = [0] * (N + 1)
    A[0] = 1
    n0 = 0
    while n0 * n0 <= N:
        sh = n0 * n0
        for i in range(N + 1 - sh):
            out[sh + i] += A[i]
        j = n0 + 1
        for _ in range(2):  # divide by (1+q^j) twice
            for i in range(j, N + 1):
                A[i] -= A[i - j]
        n0 += 1
    return out


def fig18():
    N = 400
    a = mock_f(N)
    # independent check by direct power-series arithmetic with sympy on a small range
    import sympy as sp
    q = sp.symbols("q")
    tot = 0
    for n0 in range(0, 5):
        den = sp.prod([(1 + q ** j) for j in range(1, n0 + 1)]) ** 2
        tot += sp.series(q ** (n0 * n0) / den, q, 0, 13).removeO()
    co = sp.Poly(sp.expand(tot), q).all_coeffs()[::-1]
    assert [int(c) for c in co[:13]] == a[:13]
    assert a[:6] == [1, 1, -2, 3, -3, 3]
    assert all((a[n] > 0) == (n % 2 == 1) for n in range(1, N + 1))  # sign (-1)^{n-1}
    ns = np.arange(1, N + 1)

    def asym(n):
        x = mpf(n)
        return mp.exp(mp.pi * mp.sqrt(x / 6 - mpf(1) / 144)) / (2 * mp.sqrt(x - mpf(1) / 24))

    la = [float(mp.log10(abs(mpf(a[n])))) for n in ns]
    ls = [float(mp.log10(asym(int(n)))) for n in ns]
    rel = [abs(float(abs(mpf(a[n])) / asym(int(n)) - 1)) for n in ns]
    assert rel[-1] < 0.05
    fig, (ax, bx, cx) = plt.subplots(3, 1, figsize=(7.4, 7.4), gridspec_kw={"height_ratios": [0.5, 1.3, 1]})
    cx_ = cx
    ax.bar(ns, [1 if a[n] > 0 else -1 for n in ns], width=1.0, color=[BLUE if a[n] > 0 else RED for n in ns])
    ax.set_yticks([-1, 1])
    ax.set_yticklabels(["−", "+"])
    ax.set_xlim(0, 60)
    ax.set_title(tr("Signe de $a(n)$ : $(-1)^{n-1}$ (premiers 60 termes)", "Sign of $a(n)$: $(-1)^{n-1}$ (first 60 terms)"))
    bx.plot(ns, la, color=INK, lw=2.4, label=tr("$\\log_{10}|a(n)|$ exact", "exact $\\log_{10}|a(n)|$"))
    bx.plot(ns, ls, color=RED, lw=1.0, ls="--", label=tr("asymptotique de la dernière lettre", "last-letter asymptotics"))
    bx.set_ylabel(r"$\log_{10}|a(n)|$")
    bx.legend(frameon=False, loc="upper left", fontsize=8.5)
    bx.set_title(tr("$f(q)=\\sum q^{n^2}/(-q;q)_n^2$ : croissance des coefficients", "$f(q)=\\sum q^{n^2}/(-q;q)_n^2$: growth of the coefficients"))
    bx.text(395, 1.0, r"$\frac{e^{\pi\sqrt{n/6-1/144}}}{2\sqrt{n-1/24}}$", ha="right", fontsize=11)
    cx_.semilogy(ns, rel, color=BLUE, lw=1.2)
    cx_.set_xlabel("n")
    cx_.set_ylabel(tr("erreur relative", "relative error"))
    cx_.set_title(tr("L'accord s'affine quand $n$ croît", "The agreement sharpens as $n$ grows"))
    note(fig, tr("Données : $a(n)$ exact (entiers) pour $n\\leq400$, vérifié contre un développement symbolique indépendant (sympy, $n\\leq12$). Formule : Dragonette (1952), Andrews (1966), exacte par Bringmann–Ono (2006)\n[littérature] ; ici le terme de tête seul, comparé numériquement : c'est un accord, pas une preuve.",
                 "Data: exact $a(n)$ (integers) for $n\\leq400$, checked against an independent symbolic expansion (sympy, $n\\leq12$). Formula: Dragonette (1952), Andrews (1966), exact by Bringmann–Ono (2006)\n[literature]; only the leading term is compared numerically here: an agreement, not a proof."), y=0.0)
    fig.tight_layout(rect=(0, 0.05, 1, 1))
    return fig


# --------------------------------------------------------------------- F19
def rr_counts(N):
    # (a) parts differing by >= 2, by direct dynamic programming on (sum, largest part)
    dp = [[0] * (N + 1) for _ in range(N + 1)]  # dp[m][L]: partitions of m, largest part exactly L
    for m in range(1, N + 1):
        for L in range(1, m + 1):
            if m == L:
                dp[m][L] = 1
            else:
                dp[m][L] = sum(dp[m - L][Lp] for Lp in range(1, min(L - 2, m - L) + 1))
    a = [1] + [sum(dp[m][1:m + 1]) for m in range(1, N + 1)]  # a[0] = empty partition
    # (b) parts = 1 or 4 mod 5, coin DP
    b = [0] * (N + 1)
    b[0] = 1
    for part in range(1, N + 1):
        if part % 5 in (1, 4):
            for s in range(part, N + 1):
                b[s] += b[s - part]
    return a, b


def parts_diff2(n):
    res = []

    def rec(rem, maxp, cur):
        if rem == 0:
            res.append(cur[:])
            return
        for x in range(min(rem, maxp), 0, -1):
            rec(rem - x, x - 2, cur + [x])

    rec(n, n, [])
    return res


def parts_mod5(n):
    res = []
    allowed = [x for x in range(n, 0, -1) if x % 5 in (1, 4)]

    def rec(rem, idx, cur):
        if rem == 0:
            res.append(cur[:])
            return
        for i in range(idx, len(allowed)):
            if allowed[i] <= rem:
                rec(rem - allowed[i], i, cur + [allowed[i]])

    rec(n, 0, [])
    return res


def fig19():
    a, b = rr_counts(100)
    assert a[1:11] == [1, 1, 1, 2, 2, 3, 3, 4, 5, 6]
    assert all(a[n] == b[n] for n in range(0, 101)), "finite check of Rogers-Ramanujan failed"
    d10a, d10b = parts_diff2(10), parts_mod5(10)
    assert len(d10a) == len(d10b) == 6
    ns = np.arange(1, 101)
    fig = plt.figure(figsize=(7.6, 5.8))
    gs = fig.add_gridspec(2, 2, height_ratios=[2.2, 0.8], width_ratios=[2.5, 1.1], hspace=0.38, wspace=0.12)
    ax = fig.add_subplot(gs[0, 0])
    ax.set_yscale("log")
    ax.bar(ns - 0.2, [a[n] for n in ns], 0.4, color=BLUE, label=tr("parties qui diffèrent d'au moins 2", "parts differing by at least 2"))
    ax.bar(ns + 0.2, [b[n] for n in ns], 0.4, color=GOLD, label=tr("parties $\\equiv 1$ ou $4$ (mod 5)", "parts $\\equiv 1$ or $4$ (mod 5)"))
    ax.set_xlim(0, 101)
    ax.set_ylabel(tr("nombre de partitions de $n$", "number of partitions of $n$"))
    ax.legend(frameon=False, fontsize=8.5, loc="upper left")
    ax.set_title(tr("Rogers–Ramanujan : deux dénombrements\nindépendants coïncident", "Rogers–Ramanujan: two independent\ncounts coincide"), fontsize=10.5)
    bx = fig.add_subplot(gs[1, 0], sharex=ax)
    bx.plot(ns, [a[n] - b[n] for n in ns], "o", color=GREEN, ms=3)
    bx.axhline(0, color=GREEN, lw=0.8)
    bx.set_ylim(-1, 1)
    bx.set_yticks([-1, 0, 1])
    bx.set_ylabel(tr("différence", "difference"))
    bx.set_xlabel("n")
    bx.text(50, 0.45, tr("différence = 0 pour $n=1,\\dots,100$", "difference = 0 for $n=1,\\dots,100$"), ha="center", fontsize=9, color=GREEN)
    ix = fig.add_subplot(gs[:, 1])
    ix.axis("off")
    ix.text(0, 1.0, tr("$n=10$ : $6+6$ partitions", "$n=10$: $6+6$ partitions"), fontsize=10, fontweight="bold", transform=ix.transAxes, va="top")
    ya = 0.93
    ix.text(0, ya, tr("écart $\\geq 2$ :", "gap $\\geq 2$:"), fontsize=9, fontweight="bold", color=BLUE, transform=ix.transAxes)
    for i, pt in enumerate(sorted(d10a, reverse=True)):
        ix.text(0.02, ya - 0.06 * (i + 1), "+".join(map(str, pt)), fontsize=9, transform=ix.transAxes, family="DejaVu Sans Mono")
    yb = ya - 0.06 * 8
    ix.text(0, yb, tr("parties $\\equiv\\pm1$ (mod 5) :", "parts $\\equiv\\pm1$ (mod 5):"), fontsize=9, fontweight="bold", color="#8a5a00", transform=ix.transAxes)
    for i, pt in enumerate(sorted(d10b, reverse=True)):
        s = "+".join(map(str, pt))
        ix.text(0.02, yb - 0.06 * (i + 1), s, fontsize=8, transform=ix.transAxes, family="DejaVu Sans Mono")
    note(fig, tr("Données : deux dénombrements exacts par programmation dynamique, sans utiliser l'identité. 100 égalités sur 100 : un accord fini (indice, pas preuve) ; la preuve est au chapitre 7.",
                 "Data: two exact counts by dynamic programming, without using the identity. 100 equalities out of 100: a finite agreement (evidence, not proof); the proof is in chapter 7."), y=0.0)
    return fig


# --------------------------------------------------------------------- F20
def fig20():
    N = 240
    from matplotlib.colors import ListedColormap
    fig, axes = plt.subplots(3, 1, figsize=(7.8, 4.7))
    specs = [(5, 4), (7, 5), (11, 6)]
    for ax, (m, r) in zip(axes, specs):
        vals = np.array([P[n] % m for n in range(N + 1)])
        cols = ["#d62828"] + [plt.cm.Blues(0.25 + 0.6 * i / (m - 1)) for i in range(1, m)]
        ax.imshow(vals[None, :], aspect="auto", cmap=ListedColormap(cols), vmin=-0.5, vmax=m - 0.5, extent=(-0.5, N + 0.5, 0, 1), interpolation="nearest")
        marked = [n for n in range(N + 1) if n % m == r]
        assert all(vals[n] == 0 for n in marked)
        for n in marked:
            ax.plot([n], [1.1], marker="v", color=INK, ms=2.6, clip_on=False)
        zero_all = [n for n in range(N + 1) if vals[n] == 0]
        ax.set_ylim(0, 1.0)
        ax.set_yticks([])
        ax.set_ylabel(f"mod {m}", rotation=0, ha="right", va="center", fontsize=10)
        ax.spines[["left", "bottom", "top", "right"]].set_visible(False)
        ax.set_xlim(-0.5, N + 0.5)
        if ax is not axes[-1]:
            ax.set_xticks([])
        ax.text(N + 4, 0.5, tr(f"$n\\equiv{r}\\ (\\mathrm{{mod}}\\ {m})$ : {len(marked)} colonnes, toutes à 0", f"$n\\equiv{r}\\ (\\mathrm{{mod}}\\ {m})$: {len(marked)} columns, all 0"), va="center", fontsize=8, color=INK, clip_on=False)
        ax.set_title(tr(f"$p(n)$ mod {m} (rouge = reste 0) ; ▼ = colonnes $n={m}k+{r}$", f"$p(n)$ mod {m} (red = remainder 0); ▼ = columns $n={m}k+{r}$"), fontsize=9, loc="left", pad=16)
    axes[-1].set_xlabel("n")
    axes[-1].set_xticks(range(0, N + 1, 20))
    axes[-1].spines["bottom"].set_visible(True)
    fig.subplots_adjust(left=0.1, right=0.66, top=0.93, bottom=0.12, hspace=0.9)
    note(fig, tr("Données : $p(n)$ exact, $n=0..240$. Le rouge ailleurs est le hasard (une chance sur $m$). Congruences de Ramanujan (1919) : $p(5k+4)\\equiv0\\ (5)$, $p(7k+5)\\equiv0\\ (7)$, $p(11k+6)\\equiv0\\ (11)$ ; ici vérifiées sur cette plage seulement.",
                 "Data: exact $p(n)$, $n=0..240$. Red elsewhere is chance (one in $m$). Ramanujan's congruences (1919): $p(5k+4)\\equiv0\\ (5)$, $p(7k+5)\\equiv0\\ (7)$, $p(11k+6)\\equiv0\\ (11)$; here checked on this range only."), y=0.0)
    return fig


# --------------------------------------------------------------------- F21
def fig21():
    from matplotlib.patches import FancyArrowPatch
    X = [0, 5.8, 11.6, 17.4]
    nodes = {
        "jacobi": (X[0], 4.4, "Triple produit\nde Jacobi", "Jacobi triple\nproduct", "ch. 6, 7"),
        "euler": (X[0], 2.6, "Produit d'Euler\n$\\eta=q^{1/24}\\prod(1-q^n)$", "Euler product\n$\\eta=q^{1/24}\\prod(1-q^n)$", "ch. 4, 6"),
        "zeta": (X[0], 0.0, "Régularisation $\\zeta$\n$1+2+3+\\cdots=-1/12$", "$\\zeta$-regularisation\n$1+2+3+\\cdots=-1/12$", "ch. 2"),
        "rr": (X[1], 4.4, "Rogers–Ramanujan", "Rogers–Ramanujan", "ch. 7, App. F"),
        "part": (X[1], 2.6, "Partitions\nHardy–Ramanujan–\nRademacher", "Partitions\nHardy–Ramanujan–\nRademacher", "ch. 4"),
        "mod": (X[1], 0.9, "Formes modulaires\n$\\Delta$, $\\tau$, Deligne", "Modular forms\n$\\Delta$, $\\tau$, Deligne", "ch. 6"),
        "casimir": (X[1], -1.0, "Effet Casimir", "Casimir effect", "ch. 3"),
        "bh": (X[3], 4.4, "Entropie des trous noirs\nformule de Cardy", "Black-hole entropy\nCardy formula", "ch. 5"),
        "crank": (X[2], 2.6, "Crank et rang\n(congruences de $p(n)$)", "Crank and rank\n(congruences of $p(n)$)", "ch. 4, 8"),
        "eis": (X[2], 0.9, "Séries d'Eisenstein\net séries pour $1/\\pi$", "Eisenstein series\nand series for $1/\\pi$", "ch. 6"),
        "d26": (X[3], 0.0, "Dimension critique 26\n(et 10)", "Critical dimension 26\n(and 10)", "ch. 3, App. E"),
        "mock": (X[3], 2.6, "Fonctions thêta fausses\nformes modulaires factices", "Mock theta functions\nmock modular forms", "ch. 8, App. F"),
    }
    # (from, to, french label, english label, label position t along the centre line, arc rad)
    edges = [
        ("jacobi", "euler", "$\\prod(1-q^n)^3$", "$\\prod(1-q^n)^3$", 0.5, 0),
        ("jacobi", "rr", "cas $q$-spécial", "$q$-special case", 0.5, 0),
        ("euler", "part", "1/produit =\nsérie des $p(n)$", "1/product =\nseries of $p(n)$", 0.5, 0),
        ("euler", "mod", "$\\eta^{24}=\\Delta$", "$\\eta^{24}=\\Delta$", 0.5, 0),
        ("zeta", "euler", "$\\eta$ : $-1/24$", "$\\eta$: $-1/24$", 0.5, 0),
        ("zeta", "casimir", "$\\zeta(-3)=1/120$", "$\\zeta(-3)=1/120$", 0.5, 0),
        ("part", "rr", "écart 2", "gap 2", 0.5, 0),
        ("part", "bh", "$\\ln p(n)\\sim\\pi\\sqrt{2n/3}$", "$\\ln p(n)\\sim\\pi\\sqrt{2n/3}$", 0.5, 0),
        ("part", "crank", "congruences\nmod 5, 7, 11", "congruences\nmod 5, 7, 11", 0.5, 0),
        ("mod", "eis", "même algèbre", "same algebra", 0.5, 0),
        ("mod", "mock", "partie\nholomorphe", "holomorphic\npart", 0.72, 0),
        ("casimir", "d26", "$24\\times(-1/24)$", "$24\\times(-1/24)$", 0.4, 0),
        ("d26", "bh", "cordes → Cardy", "strings → Cardy", 0.5, 0.9),
        ("bh", "mock", "trous noirs\nquantiques", "quantum\nblack holes", 0.5, 0),
        ("crank", "mock", "rang et $f(q)$", "rank and $f(q)$", 0.5, 0),
    ]
    colors = {"euler": BLUE, "jacobi": BLUE, "part": GREEN, "rr": GREEN, "mod": BLUE, "eis": BLUE, "zeta": GOLD, "casimir": GOLD, "d26": GOLD, "bh": RED, "mock": "#6d597a", "crank": GREEN}
    fig, ax = plt.subplots(figsize=(12.6, 7.4))
    ax.set_xlim(-2.2, 21.4)
    ax.set_ylim(-2.1, 5.3)
    ax.axis("off")
    W, H = 3.5, 1.05
    rects = {}
    for k, (x, y, fr, en, ch) in nodes.items():
        r = Rectangle((x - W / 2, y - H / 2), W, H, fc="white", ec=colors[k], lw=1.8, zorder=4)
        ax.add_patch(r)
        rects[k] = r
        ax.text(x, y + 0.1, tr(fr, en), ha="center", va="center", fontsize=7.4, zorder=5, fontweight="bold", linespacing=1.15)
        ax.text(x, y - H / 2 + 0.11, ch, ha="center", va="center", fontsize=6.8, color=colors[k], zorder=5)
    for a, b, fr, en, t, rad in edges:
        xa, ya = nodes[a][:2]
        xb, yb = nodes[b][:2]
        ax.add_patch(FancyArrowPatch((xa, ya), (xb, yb), arrowstyle="-|>", mutation_scale=11, color="#7b8794", lw=1.2, patchA=rects[a], patchB=rects[b], shrinkA=0, shrinkB=1,
                                     connectionstyle=f"arc3,rad={rad}", zorder=1))
        if rad:
            dx, dy = xb - xa, yb - ya
            lx, ly = (xa + xb) / 2 + 0.5 * rad * dy + 1.0, (ya + yb) / 2 - 0.5 * rad * dx
        else:
            lx, ly = xa + t * (xb - xa), ya + t * (yb - ya)
        ax.text(lx, ly, tr(fr, en), fontsize=7, ha="center", va="center", color="#333", zorder=3, linespacing=1.1, bbox=dict(boxstyle="round,pad=0.18", fc="white", ec="none"))
    ax.set_title(tr("La trame du livre : un fil d'Euler à Cardy et aux fonctions thêta fausses", "The thread of the book: from Euler to Cardy and mock theta functions"), fontsize=12.5)
    ax.text(-2.1, -2.05, tr("Chaque flèche résume un énoncé du livre ; son statut (Lean, littérature, conjecture) est donné au chapitre cité. Une flèche n'est pas une preuve.",
                            "Each arrow summarises a statement of the book; its status (Lean, literature, conjecture) is given in the chapter cited. An arrow is not a proof."), fontsize=8, color="#555")
    return fig


# --------------------------------------------------------------------- F22
def fig22():
    files = sorted(glob.glob(os.path.join(REPO, "docs", "elenchus", "lost_notebook", "ledger", "p*.json")))
    assert len(files) == 133
    per = []
    kinds = {}
    tot = Counter()
    for f in files:
        d = json.load(open(f))
        c = Counter(e.get("status") for e in d["entries"])
        per.append((d["page"], c))
        tot.update(c)
        for e in d["entries"]:
            kinds.setdefault(e.get("kind"), Counter())[e.get("status")] += 1
    assert tot["VERIFIED_TO_N"] + tot["MISMATCH"] + tot["NOT_CHECKED"] == sum(tot.values())
    st = [("VERIFIED_TO_N", GREEN, tr("vérifié jusqu'à $n$ (accord fini)", "verified to $N$ (finite agreement)")), ("MISMATCH", RED, tr("désaccord", "mismatch")), ("NOT_CHECKED", GREY, tr("non vérifié", "not checked"))]
    pages = [p for p, _ in per]
    fig, (a, b) = plt.subplots(2, 1, figsize=(7.8, 6.6), gridspec_kw={"height_ratios": [1.2, 1]})
    bottom = np.zeros(len(per))
    for key, col, lab in st:
        v = np.array([c[key] for _, c in per])
        a.bar(pages, v, 0.85, bottom=bottom, color=col, label=lab)
        bottom += v
    for g in range(0, 134, 10):
        a.axvline(g + 0.5, color=INK, lw=0.4, alpha=0.35)
    a.set_xlim(0.2, 133.8)
    a.set_xlabel(tr("page du Carnet perdu (Narosa 1988)", "page of the Lost Notebook (Narosa 1988)"))
    a.set_ylabel(tr("entrées par page", "entries per page"))
    a.set_title(tr(f"Les 133 pages du registre : {sum(tot.values())} entrées", f"The 133 pages of the ledger: {sum(tot.values())} entries"))
    a.legend(frameon=False, fontsize=8, ncol=3, loc="upper center", bbox_to_anchor=(0.5, 1.0))
    a.set_ylim(0, max(bottom) * 1.3)
    order = sorted(kinds, key=lambda k: -sum(kinds[k].values()))
    left = np.zeros(len(order))
    kn = {"q_series": ("séries $q$", "$q$-series"), "other": ("autres", "other"), "numeric": ("numérique", "numeric"), "mock_theta": ("fonctions thêta fausses", "mock theta"),
          "asymptotic": ("asymptotique", "asymptotic"), "partial_theta": ("thêta partielle", "partial theta"), "continued_fraction": ("fraction continue", "continued fraction"),
          "modular_equation": ("équation modulaire", "modular equation"), "integral": ("intégrale", "integral")}
    for key, col, lab in st:
        v = np.array([kinds[k][key] for k in order])
        b.barh(range(len(order)), v, left=left, color=col, label=lab)
        left += v
    b.set_yticks(range(len(order)))
    b.set_yticklabels([tr(*kn[k]) for k in order], fontsize=8.5)
    b.invert_yaxis()
    for i, k in enumerate(order):
        b.text(left[i] + 6, i, str(sum(kinds[k].values())), va="center", fontsize=8)
    b.set_xlabel(tr("nombre d'entrées", "number of entries"))
    b.set_title(tr("Entrées par type d'énoncé", "Entries by kind of statement"))
    note(fig, tr("Données : docs/elenchus/lost_notebook/ledger/p*.json. Lectures faites par des agents IA, non revues par un paléographe ; « vérifié » = accord numérique à un ordre fini, jamais une preuve.",
                 "Data: docs/elenchus/lost_notebook/ledger/p*.json. Readings were made by AI agents, not reviewed by a palaeographer; “verified” = numerical agreement to a finite order, never a proof."), y=0.0)
    fig.tight_layout(rect=(0, 0.04, 1, 1))
    return fig


# --------------------------------------------------------------------- F23
def fig23():
    from PIL import Image
    nb = Image.open(os.path.join(REPO, "input", "LostNotebook_Narosa_1988", "images", "lost_nb_p-049.jpg")).convert("RGB")
    lt = Image.open(os.path.join(REPO, "inputs", "6-ramanujans-letters-from-ono-75.png")).convert("RGB")
    box_nb = (150, 120, 1250, 690)  # q-series evaluations (top of page 13)
    box_lt = (100, 650, 800, 850)  # item (4)
    c1 = nb.crop(box_nb)
    c2 = lt.crop(box_lt).resize((1400, 400), Image.LANCZOS)
    fig = plt.figure(figsize=(7.6, 6.6))
    gs = fig.add_gridspec(2, 1, height_ratios=[1.4, 0.62], hspace=0.32)
    a = fig.add_subplot(gs[0])
    a.imshow(c1)
    a.axis("off")
    # annotation: the sign written over a deleted sign in first line (ledger p013-01), crop coords
    rx, ry, rw, rh = 590 - box_nb[0], 150 - box_nb[1], 250, 80
    a.add_patch(Rectangle((rx, ry), rw, rh, fill=False, ec=RED, lw=2))
    a.text(rx - 8, ry - 8, "1", color="white", fontsize=9, fontweight="bold", ha="right", va="bottom", bbox=dict(boxstyle="circle,pad=0.25", fc=RED, ec=RED))
    a.text(0, -0.03, tr("1 : un « + » écrit sur un signe effacé (lecture du registre, entrée p013-01).", "1: a “+” written over a deleted sign (ledger reading, entry p013-01)."), transform=a.transAxes, fontsize=8.5, color=RED, va="top")
    a.set_title(tr("Carnet perdu, page 13 (Narosa 1988) : évaluations de séries $q$", "Lost Notebook, page 13 (Narosa 1988): evaluations of $q$-series"), fontsize=9.5, loc="left")
    b = fig.add_subplot(gs[1])
    b.imshow(c2)
    b.axis("off")
    b.add_patch(Rectangle((100, 92), 78, 78, fill=False, ec=RED, lw=2))
    b.text(94, 90, "2", color="white", fontsize=9, fontweight="bold", ha="right", va="bottom", bbox=dict(boxstyle="circle,pad=0.25", fc=RED, ec=RED))
    b.text(0, -0.04, tr("2 : le numérateur de $\\mathrm{?}/x^3$ est le « 2 » de $2\\zeta(3)/x^3$ ; ce chiffre se lit facilement « 3 ».", "2: the numerator of $\\mathrm{?}/x^3$ is the “2” of $2\\zeta(3)/x^3$; the digit is easily read as “3”."), transform=b.transAxes, fontsize=8.5, color=RED, va="top")
    b.set_title(tr("Lettres de Ramanujan (Ono), p. 75, point (4) : $\\sum n^2/(e^{nx}-1)$", "Ramanujan's letters (Ono), p. 75, item (4): $\\sum n^2/(e^{nx}-1)$"), fontsize=9.5, loc="left")
    note(fig, tr("Images : reproductions de manuscrits (recadrées, redimensionnées), reproduites avec l'autorisation de l'auteur du dépôt ; annotations ajoutées par programme. Les lectures ont été faites par des agents IA.",
                 "Images: manuscript reproductions (cropped, resized), reproduced with the repository author's authorisation; annotations drawn by code. Readings were made by AI agents."), y=0.0)
    return fig


FIGS = {
    "f10_partition_growth": fig10, "f11_tau_deligne": fig11, "f12_pi_series": fig12, "f13_hawking_real": fig13,
    "f14_entropy_real": fig14, "f15_planck_cmb": fig15, "f16_casimir_curve": fig16, "f17_crank_equidistribution": fig17,
    "f18_mock_theta_growth": fig18, "f19_rr_partitions": fig19, "f20_residues_heatmap": fig20, "f21_concept_map": fig21,
    "f22_notebook_ledger": fig22, "f23_manuscript_pages": fig23,
}

if __name__ == "__main__":
    import sys
    only = sys.argv[1:]
    for lang in ("fr", "en"):
        LANG = lang
        d = os.path.join(HERE, lang, "figures")
        os.makedirs(d, exist_ok=True)
        for name, f in FIGS.items():
            if only and not any(o in name for o in only):
                continue
            fig = f()
            if os.environ.get("FIG_PREVIEW_DIR"):
                fig.savefig(os.path.join(os.environ["FIG_PREVIEW_DIR"], f"{lang}_{name}.png"), bbox_inches="tight", dpi=110)
            save(fig, os.path.join(d, name + ".svg"))
            print(lang, name)
