#!/usr/bin/env python3
"""Generate the figures of the student book, in French and English.

Usage:  python3 docs/book/etudiant/make_figures.py
Output: docs/book/etudiant/{fr,en}/figures/*.svg

Every plotted number is computed here with exact integer arithmetic or mpmath;
nothing is drawn from memory.
"""
import math
import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Rectangle
from mpmath import mp, mpf

HERE = os.path.dirname(os.path.abspath(__file__))
INK, BLUE, RED, GOLD, GREEN, GREY = "#1b1b2f", "#2a6f97", "#c1121f", "#e09f3e", "#2d6a4f", "#8d99ae"

plt.rcParams.update({
    "font.size": 11, "axes.spines.top": False, "axes.spines.right": False,
    "svg.hashsalt": "ramanujan", "figure.dpi": 100,
})

T = {
    "fr": {
        "pipe": ["Intuition\n(Ramanujan)", "Transcription\nde la lettre", "Essai numérique\n30–50 chiffres",
                 "Énoncé\nen Lean 4", "Démonstration\n(Hardy)", "Noyau de Lean\nvérifie chaque pas"],
        "pipe_fail": "écart : la formule est fausse ou mal lue",
        "pipe_open": "pas encore de preuve : énoncé ouvert",
        "pipe_title": "De la lettre de 1913 au théorème vérifié",
        "zeta_title": r"La somme $1+2+3+\cdots$ adoucie",
        "zeta_x": r"$\varepsilon$ (force de l'adoucissement)",
        "zeta_y": r"$\sum n\,e^{-\varepsilon n} \;-\; 1/\varepsilon^2$",
        "zeta_lab": "ce qui reste quand on retire la partie infinie",
        "part_title": "Les onze partitions de 6",
        "pn_title": "Le nombre de partitions et la formule de Hardy–Ramanujan",
        "pn_exact": r"$p(n)$ exact", "pn_hr": "Hardy–Ramanujan (1918)", "pn_ratio": "rapport formule / exact",
        "modes_title": "Les modes d'une corde : seules certaines vibrations sont permises",
        "modes_n": "mode", "modes_e": "énergie de point zéro",
        "hawk_title": "Température de Hawking d'un trou noir",
        "hawk_x": "masse (kg)", "hawk_y": "température (K)",
        "hawk_cmb": "fond cosmologique 2,7 K", "hawk_sun": "masse du Soleil", "hawk_moon": "≈ 60 % de la Lune",
        "hawk_hot": "plus chaud que le ciel :\nil s'évapore", "hawk_cold": "plus froid que le ciel :\nil grossit",
        "can_title": "Vingt-quatre étages de boulets font un carré de 70 × 70",
        "can_left": "pyramide : $1^2 + 2^2 + \\cdots + 24^2$", "can_right": "$70 \\times 70 = 4900$",
        "it7_title": "Où la règle de « l'entier le plus proche » échoue",
        "it7_x": "$n$", "it7_y": "expression de Ramanujan − coefficient exact",
        "it7_band": "zone où la règle est vraie", "it7_fail": "échec", "it7_lean": "démontré en Lean",
        "taxi_title": "Sommes de deux cubes $a^3 + b^3$ : la première répétition",
        "taxi_x": "$a$", "taxi_y": "$b$",
    },
    "en": {
        "pipe": ["Intuition\n(Ramanujan)", "Transcription\nof the letter", "Numerical test\n30–50 digits",
                 "Statement\nin Lean 4", "Proof\n(Hardy)", "Lean kernel\nchecks every step"],
        "pipe_fail": "mismatch: the formula is false or misread",
        "pipe_open": "no proof yet: open statement",
        "pipe_title": "From the 1913 letter to a verified theorem",
        "zeta_title": r"The sum $1+2+3+\cdots$, smoothed",
        "zeta_x": r"$\varepsilon$ (strength of the smoothing)",
        "zeta_y": r"$\sum n\,e^{-\varepsilon n} \;-\; 1/\varepsilon^2$",
        "zeta_lab": "what is left once the infinite part is removed",
        "part_title": "The eleven partitions of 6",
        "pn_title": "The partition numbers and the Hardy–Ramanujan formula",
        "pn_exact": r"exact $p(n)$", "pn_hr": "Hardy–Ramanujan (1918)", "pn_ratio": "ratio formula / exact",
        "modes_title": "Modes of a string: only certain vibrations are allowed",
        "modes_n": "mode", "modes_e": "zero-point energy",
        "hawk_title": "Hawking temperature of a black hole",
        "hawk_x": "mass (kg)", "hawk_y": "temperature (K)",
        "hawk_cmb": "cosmic background 2.7 K", "hawk_sun": "mass of the Sun", "hawk_moon": "≈ 60% of the Moon",
        "hawk_hot": "hotter than the sky:\nit evaporates", "hawk_cold": "colder than the sky:\nit grows",
        "can_title": "Twenty-four layers of cannonballs make a 70 × 70 square",
        "can_left": "pyramid: $1^2 + 2^2 + \\cdots + 24^2$", "can_right": "$70 \\times 70 = 4900$",
        "it7_title": "Where the “nearest integer” rule fails",
        "it7_x": "$n$", "it7_y": "Ramanujan's expression − exact coefficient",
        "it7_band": "zone where the rule holds", "it7_fail": "failure", "it7_lean": "proved in Lean",
        "taxi_title": "Sums of two cubes $a^3 + b^3$: the first repetition",
        "taxi_x": "$a$", "taxi_y": "$b$",
    },
}


def partitions(n, largest=None):
    largest = n if largest is None else largest
    if n == 0:
        yield []
        return
    for k in range(min(n, largest), 0, -1):
        for rest in partitions(n - k, k):
            yield [k] + rest


def p_table(nmax):
    p = [1] + [0] * nmax
    for k in range(1, nmax + 1):
        for n in range(k, nmax + 1):
            p[n] += p[n - k]
    return p


def theta_inverse_coeffs(nmax):
    th = [0] * (nmax + 1)
    th[0] = 1
    k = 1
    while k * k <= nmax:
        th[k * k] = 2 * (-1) ** k
        k += 1
    c = [1]
    for n in range(1, nmax + 1):
        c.append(-sum(th[j] * c[n - j] for j in range(1, n + 1)))
    return c


def fig_pipeline(t, out):
    fig, ax = plt.subplots(figsize=(11, 3.4))
    ax.set_xlim(0, 12.2), ax.set_ylim(0, 3.4), ax.axis("off")
    cols = [GOLD, GREY, BLUE, BLUE, GREEN, INK]
    for i, (lab, col) in enumerate(zip(t["pipe"], cols)):
        x = 0.15 + i * 2.02
        ax.add_patch(FancyBboxPatch((x, 1.5), 1.7, 1.1, boxstyle="round,pad=0.04", fc="white", ec=col, lw=2))
        ax.text(x + 0.85, 2.05, lab, ha="center", va="center", fontsize=9.5, color=INK)
        if i < 5:
            ax.add_patch(FancyArrowPatch((x + 1.76, 2.05), (x + 1.98, 2.05), arrowstyle="-|>", mutation_scale=14, color=INK))
    ax.add_patch(FancyArrowPatch((5.04, 1.45), (5.04, 0.75), arrowstyle="-|>", mutation_scale=14, color=RED))
    ax.text(5.04, 0.5, t["pipe_fail"], ha="center", va="center", color=RED, fontsize=9.5)
    ax.add_patch(FancyArrowPatch((9.08, 1.45), (9.08, 0.75), arrowstyle="-|>", mutation_scale=14, color=GOLD))
    ax.text(9.08, 0.5, t["pipe_open"], ha="center", va="center", color="#9a6b00", fontsize=9.5)
    ax.set_title(t["pipe_title"], fontsize=12, color=INK)
    fig.savefig(out, bbox_inches="tight"), plt.close(fig)


def fig_zeta(t, out):
    mp.dps = 30
    eps = [mpf(k) / 200 for k in range(4, 201)]
    vals = [mp.exp(-e) / (1 - mp.exp(-e)) ** 2 - 1 / e ** 2 for e in eps]  # closed form of sum n e^{-en}
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.plot([float(e) for e in eps], [float(v) for v in vals], color=BLUE, lw=2.2, label=t["zeta_lab"])
    ax.axhline(-1 / 12, color=RED, ls="--", lw=1.2)
    ax.text(0.7, -1 / 12 + 0.0002, r"$-\frac{1}{12}$", color=RED, fontsize=14, va="bottom")
    ax.set_xlabel(t["zeta_x"]), ax.set_ylabel(t["zeta_y"]), ax.set_title(t["zeta_title"], color=INK)
    ax.set_xlim(0, 1), ax.legend(frameon=False, loc="upper left")
    fig.savefig(out, bbox_inches="tight"), plt.close(fig)


def fig_partitions(t, out):
    parts = list(partitions(6))
    assert len(parts) == 11
    fig, ax = plt.subplots(figsize=(12, 3.2))
    x0 = 0
    for part in parts:
        for r, k in enumerate(part):
            for c in range(k):
                ax.add_patch(Rectangle((x0 + c, -r - 1), 0.9, 0.9, fc=GOLD, ec=INK, lw=0.8))
        lab = "+".join(map(str, part))
        w = max(max(part), 0.5 * len(lab))
        ax.text(x0 + max(part) / 2 - 0.05, 0.45, lab, ha="center", fontsize=8, color=INK)
        x0 += w + 1.3
    ax.set_xlim(-0.5, x0), ax.set_ylim(-6.6, 1.6), ax.set_aspect("equal"), ax.axis("off")
    ax.set_title(t["part_title"], color=INK)
    fig.savefig(out, bbox_inches="tight"), plt.close(fig)


def fig_pn(t, out):
    N = 200
    p = p_table(N)
    assert p[200] == 3972999029388 and p[100] == 190569292
    ns = list(range(1, N + 1))
    hr = [math.exp(math.pi * math.sqrt(2 * n / 3)) / (4 * n * math.sqrt(3)) for n in ns]
    fig, (a, b) = plt.subplots(1, 2, figsize=(11, 3.8))
    a.semilogy(ns, [p[n] for n in ns], color=INK, lw=2.4, label=t["pn_exact"])
    a.semilogy(ns, hr, color=RED, lw=1.4, ls="--", label=t["pn_hr"])
    a.set_xlabel("$n$"), a.legend(frameon=False)
    b.plot(ns, [h / p[n] for h, n in zip(hr, ns)], color=BLUE, lw=2)
    b.axhline(1, color=GREY, lw=1, ls=":"), b.set_xlabel("$n$"), b.set_ylabel(t["pn_ratio"]), b.set_ylim(0.95, 1.9)
    fig.suptitle(t["pn_title"], color=INK)
    fig.savefig(out, bbox_inches="tight"), plt.close(fig)


def fig_modes(t, out):
    fig, ax = plt.subplots(figsize=(8, 4))
    xs = [i / 400 for i in range(401)]
    for n in range(1, 5):
        y0 = 5 - n
        ax.plot(xs, [y0 + 0.36 * math.sin(n * math.pi * x) for x in xs], color=BLUE, lw=2)
        ax.plot(xs, [y0 - 0.36 * math.sin(n * math.pi * x) for x in xs], color=BLUE, lw=1, alpha=0.4)
        ax.text(-0.04, y0, f"{t['modes_n']} $n={n}$", ha="right", va="center")
        ax.text(1.04, y0, rf"$\frac{{{n}}}{{2}}\,\hbar\omega_1$", ha="left", va="center", color=RED, fontsize=13)
    ax.text(1.04, 4.75, t["modes_e"], ha="left", color=RED, fontsize=9)
    ax.plot([0, 0], [0.4, 4.6], color=INK, lw=3), ax.plot([1, 1], [0.4, 4.6], color=INK, lw=3)
    ax.text(0.5, -0.35, r"$\frac{1}{2}(1+2+3+4+\cdots)\ \longrightarrow\ \frac{1}{2}\,\zeta(-1) = -\frac{1}{24}$",
            ha="center", fontsize=13, color=INK)
    ax.set_xlim(-0.35, 1.45), ax.set_ylim(-0.7, 5), ax.axis("off"), ax.set_title(t["modes_title"], color=INK)
    fig.savefig(out, bbox_inches="tight"), plt.close(fig)


def fig_hawking(t, out):
    hbar, c, G, kB = 1.054571817e-34, 2.99792458e8, 6.67430e-11, 1.380649e-23
    K = hbar * c ** 3 / (8 * math.pi * G * kB)  # T = K / M
    Msun, Mmoon = 1.98847e30, 7.342e22
    Mcmb = K / 2.725
    assert abs(K / Msun - 6.17e-8) < 0.02e-8 and abs(Mcmb / Mmoon - 0.61) < 0.02
    Ms = [10 ** (18 + 0.1 * i) for i in range(151)]
    fig, ax = plt.subplots(figsize=(7.5, 4.2))
    ax.loglog(Ms, [K / m for m in Ms], color=INK, lw=2.2)
    ax.axhline(2.725, color=RED, ls="--", lw=1.2), ax.text(1e28, 4.5, t["hawk_cmb"], color=RED, fontsize=9.5)
    ax.plot([Msun], [K / Msun], "o", color=GOLD, ms=9), ax.text(Msun / 2.5, K / Msun / 12, t["hawk_sun"], ha="right")
    ax.plot([Mcmb], [2.725], "o", color=BLUE, ms=9), ax.text(Mcmb * 3, 2.725 * 12, t["hawk_moon"], color=BLUE)
    ax.text(2e18, 3e-3, t["hawk_hot"], color=GREY), ax.text(2e23, 3e-8, t["hawk_cold"], color=GREY)
    ax.set_xlabel(t["hawk_x"]), ax.set_ylabel(t["hawk_y"]), ax.set_title(t["hawk_title"], color=INK)
    fig.savefig(out, bbox_inches="tight"), plt.close(fig)


def fig_cannonball(t, out):
    assert sum(k * k for k in range(1, 25)) == 70 * 70
    fig, (a, b) = plt.subplots(1, 2, figsize=(10, 4.2))
    for k in range(1, 25):
        a.add_patch(Rectangle((-k / 2, 24 - k), k, 0.92, fc=GOLD, ec=INK, lw=0.5))
    a.text(13.2, 23.4, "$1^2$", fontsize=9), a.text(13.2, 0.3, "$24^2$", fontsize=9)
    a.set_xlim(-14, 16), a.set_ylim(-0.5, 24.5), a.set_aspect("equal"), a.axis("off"), a.set_title(t["can_left"])
    for i in range(71):
        b.plot([i, i], [0, 70], color=GOLD, lw=0.35), b.plot([0, 70], [i, i], color=GOLD, lw=0.35)
    b.add_patch(Rectangle((0, 0), 70, 70, fill=False, ec=INK, lw=1.5))
    b.set_xlim(-2, 72), b.set_ylim(-2, 72), b.set_aspect("equal"), b.axis("off"), b.set_title(t["can_right"])
    fig.suptitle(t["can_title"], color=INK)
    fig.savefig(out, bbox_inches="tight"), plt.close(fig)


def fig_item7(t, out):
    mp.dps = 40
    N = 40
    c = theta_inverse_coeffs(N)
    assert c[20] == 7336 and c[36] == 504886
    d = []
    for n in range(1, N + 1):
        s = mp.pi * mp.sqrt(n)
        d.append(float((mp.cosh(s) - mp.sinh(s) / s) / (4 * n) - c[n]))
    assert abs(d[19] - 0.516) < 1e-3 and d[35] < -1.5
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.axhspan(-0.5, 0.5, color=GREEN, alpha=0.15, label=t["it7_band"])
    ok = [abs(x) < 0.5 for x in d]
    ax.scatter([n for n, o in zip(range(1, N + 1), ok) if o], [x for x, o in zip(d, ok) if o], color=GREEN, s=22, zorder=3)
    ax.scatter([n for n, o in zip(range(1, N + 1), ok) if not o], [x for x, o in zip(d, ok) if not o],
               color=RED, s=26, zorder=3, label=t["it7_fail"])
    ax.annotate("$n=20$", (20, d[19]), (14, 1.3), arrowprops=dict(arrowstyle="->", color=INK))
    ax.annotate(f"$n=36$\n{t['it7_lean']}", (36, d[35]), (37.2, -0.95), arrowprops=dict(arrowstyle="->", color=INK))
    ax.axhline(0, color=GREY, lw=0.8), ax.set_xlabel(t["it7_x"]), ax.set_ylabel(t["it7_y"])
    ax.set_title(t["it7_title"], color=INK), ax.legend(frameon=False, loc="lower left")
    fig.savefig(out, bbox_inches="tight"), plt.close(fig)


def fig_taxicab(t, out):
    sums = {}
    for a in range(1, 13):
        for b in range(a, 13):
            sums.setdefault(a ** 3 + b ** 3, []).append((a, b))
    rep = {s: v for s, v in sums.items() if len(v) > 1}
    assert rep == {1729: [(1, 12), (9, 10)]}
    fig, ax = plt.subplots(figsize=(6.4, 5.6))
    for a in range(1, 13):
        for b in range(a, 13):
            hit = a ** 3 + b ** 3 == 1729
            ax.add_patch(Rectangle((a - 0.5, b - 0.5), 1, 1, fc=RED if hit else "white", ec=GREY, lw=0.6))
            ax.text(a, b, str(a ** 3 + b ** 3), ha="center", va="center", fontsize=6.3,
                    color="white" if hit else INK, weight="bold" if hit else "normal")
    ax.set_xlim(0.5, 12.5), ax.set_ylim(0.5, 12.5), ax.set_aspect("equal")
    ax.set_xticks(range(1, 13)), ax.set_yticks(range(1, 13)), ax.set_xlabel(t["taxi_x"]), ax.set_ylabel(t["taxi_y"])
    ax.set_title(t["taxi_title"], color=INK)
    fig.savefig(out, bbox_inches="tight"), plt.close(fig)


FIGS = {
    "pipeline": fig_pipeline, "zeta_regularisation": fig_zeta, "partitions_6": fig_partitions,
    "partitions_asymptotic": fig_pn, "string_modes": fig_modes, "hawking_temperature": fig_hawking,
    "cannonball_24": fig_cannonball, "item7_refutation": fig_item7, "taxicab_1729": fig_taxicab,
}

if __name__ == "__main__":
    for lang, t in T.items():
        d = os.path.join(HERE, lang, "figures")
        os.makedirs(d, exist_ok=True)
        for name, f in FIGS.items():
            f(t, os.path.join(d, name + ".svg"))
            if os.environ.get("FIG_PREVIEW_DIR"):
                f(t, os.path.join(os.environ["FIG_PREVIEW_DIR"], f"{lang}_{name}.png"))
            print(lang, name)
