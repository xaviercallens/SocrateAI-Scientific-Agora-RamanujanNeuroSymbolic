#!/usr/bin/env python3
"""Third figure set of the student book (F30-F33): the interlude on the brain, FR and EN.

Usage:  python3 docs/book/etudiant/parts/make_figures3.py [name-substring ...]
Output: docs/book/etudiant/{fr,en}/figures/f30_*.svg ... f33_*.svg
Preview (optional): FIG_PREVIEW_DIR=/some/dir python3 make_figures3.py -> PNG copies.

Every number plotted is either (a) a published number, listed in SOURCES below with its
source in words, or (b) computed here from a published model parameter (curves of the
approximate number system). Nothing is drawn from memory. Status: these are descriptive
statistics from the cited studies; they do not explain Ramanujan.
"""
import math
import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Rectangle

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, ".."))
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

SOURCES = {
    "brain_mass_energy": "Raichle & Gusnard 2002, PNAS 99:10237 (brain about 2% of body weight, about 20% of oxygen/calories)",
    "neurons": "Azevedo et al. 2009, J. Comp. Neurol. 513:532 (86.1 +/- 8.1 billion neurons, 84.6 +/- 9.8 billion non-neuronal; ~19% of neurons in cortex, cortex 82% of mass)",
    "weber": "Halberda & Feigenson 2008, Dev. Psychol. 44:1457, Table 5, psychophysics model: w = .525 (3 y), .383 (4 y), .229 (5 y), .179 (6 y), .108 (adults)",
    "infants": "Xu & Spelke 2000, Cognition 74:B1: 6-month-olds discriminate 8 vs 16 but not 8 vs 12",
    "wagner": "Wagner et al. 2004, Nature 427:352: insight 13/22 (59.1%) after sleep vs 5/22 (22.7%) in either wake group",
    "cai": "Cai et al. 2009, PNAS 106:10130: REM nap, improvement of almost 40% over morning performance on primed problems",
    "chess": "Simon & Chase 1973, American Scientist (secondary summary of Chase & Simon 1973): about 93% vs about 33% on game positions of ~25 pieces; 3-4 pieces for everybody on random positions",
    "macnamara": "Macnamara, Hambrick & Oswald 2014, Psychol. Sci. 25:1608: variance explained by deliberate practice: games 26%, music 21%, sports 18%, overall 12%, education 4%, professions <1%",
}


def tr(fr, en):
    return fr if LANG == "fr" else en


def dec(x, nd=1):
    s = f"{x:.{nd}f}"
    return s.replace(".", ",") if LANG == "fr" else s


def note(fig, text, y=0.005):
    fig.text(0.01, y, text, fontsize=6.8, color="#555", ha="left", va="bottom")


def save(fig, out):
    fig.savefig(out, bbox_inches="tight")
    plt.close(fig)


# ------------------------------------------------------------------ F30
def fig30():
    fig, (a, b) = plt.subplots(1, 2, figsize=(9.2, 3.9), gridspec_kw={"width_ratios": [1, 1.15]})
    labs = [tr("part de la\nmasse du corps", "share of\nbody mass"),
            tr("part de l'énergie\nau repos", "share of\nresting energy")]
    vals = [2, 20]
    bars = a.bar(labs, vals, color=[GREY, GOLD], width=0.55)
    for r, v in zip(bars, vals):
        a.text(r.get_x() + r.get_width() / 2, v + 0.6, f"≈ {v} %", ha="center", fontsize=11, fontweight="bold")
    a.set_ylim(0, 25)
    a.set_ylabel("%")
    a.set_title(tr("Le cerveau : petit, mais coûteux", "The brain: small, but expensive"), loc="left")
    a.text(0.5, -0.30, tr("≈ 20 W si le corps au repos dépense ≈ 100 W\n(simple arithmétique, pas une mesure citée)",
                          "≈ 20 W if the resting body spends ≈ 100 W\n(plain arithmetic, not a cited measurement)"),
           transform=a.transAxes, ha="center", fontsize=7.8, color="#555")
    # right: cells
    labs2 = [tr("neurones", "neurons"), tr("cellules\nnon neuronales", "non-neuronal\ncells")]
    v2 = [86.1, 84.6]
    e2 = [8.1, 9.8]
    bars = b.bar(labs2, v2, yerr=e2, color=[BLUE, LIGHT], edgecolor=INK, width=0.55, capsize=5)
    for r, v in zip(bars, v2):
        b.text(r.get_x() + r.get_width() / 2, 14, f"{dec(v)}", ha="center", fontsize=11, fontweight="bold",
               color="white" if r.get_facecolor()[0] < 0.5 else INK)
    b.set_ylim(0, 105)
    b.set_ylabel(tr("milliards de cellules", "billions of cells"))
    b.set_title(tr("Un cerveau d'homme adulte : le décompte direct", "An adult male brain: the direct count"), loc="left")
    b.text(0.5, -0.30, tr("environ 19 % des neurones sont dans le cortex,\nqui fait 82 % de la masse du cerveau (barres : ± écart-type)",
                          "about 19% of the neurons sit in the cortex,\nwhich is 82% of the brain's mass (bars: ± s.d.)"),
           transform=b.transAxes, ha="center", fontsize=7.8, color="#555")
    fig.suptitle(tr("Le budget du cerveau : ce que l'on a vraiment mesuré", "The brain's budget: what has actually been measured"),
                 fontsize=12, fontweight="bold", y=1.02)
    fig.subplots_adjust(bottom=0.27, wspace=0.3)
    note(fig, tr("Sources : Raichle et Gusnard 2002 (PNAS) ; Azevedo et al. 2009 (J. Comp. Neurol.). Ces nombres décrivent un cerveau moyen ; ils n'expliquent pas Ramanujan.",
                 "Sources: Raichle & Gusnard 2002 (PNAS); Azevedo et al. 2009 (J. Comp. Neurol.). These numbers describe an average brain; they do not explain Ramanujan."), y=-0.03)
    return fig


# ------------------------------------------------------------------ F31
def anp_correct(r, w):
    """Halberda-style psychophysics model: P(correct) for numerosities n and r*n."""
    return 1 - 0.5 * math.erfc((r - 1) / (math.sqrt(2) * w * math.sqrt(1 + r * r)))


def fig31():
    fig, (a, b) = plt.subplots(1, 2, figsize=(9.6, 4.1), gridspec_kw={"width_ratios": [1.5, 1]})
    rs = np.linspace(1.0, 2.0, 200)
    series = [(0.525, tr("3 ans", "3 years"), RED), (0.179, tr("6 ans", "6 years"), GOLD),
              (0.108, tr("adultes", "adults"), BLUE)]
    for w, lab, c in series:
        a.plot(rs, [100 * anp_correct(r, w) for r in rs], color=c, lw=2.2, label=f"{lab}  (w = {dec(w, 3)})")
    a.axhline(50, color=GREY, lw=0.8, ls=":")
    a.axhline(75, color=GREY, lw=0.8, ls=":")
    a.text(1.03, 46.5, tr("hasard", "chance"), ha="left", fontsize=8, color="#555")
    # infants: 8 vs 16 (ratio 2) yes, 8 vs 12 (1.5) no
    a.axvspan(1.45, 1.55, color=LIGHT, zorder=0)
    a.axvspan(1.95, 2.05, color=LIGHT, zorder=0)
    a.text(1.5, 97, tr("8 vs 12\nbébés de 6 mois :\néchec", "8 vs 12\n6-month-olds:\nfail"), ha="center", va="top", fontsize=7.5)
    a.text(1.96, 78, tr("8 vs 16\nbébés :\nréussite", "8 vs 16\ninfants:\nsucceed"), ha="right", va="top", fontsize=7.5)
    a.set_xlim(1.0, 2.05)
    a.set_ylim(45, 100)
    a.set_xlabel(tr("rapport des deux quantités (grand / petit)", "ratio of the two quantities (larger / smaller)"))
    a.set_ylabel(tr("% de réponses correctes (modèle)", "% correct (model)"))
    a.set_title(tr("Le sens du nombre suit une loi de rapport (Weber)", "The number sense follows a ratio law (Weber)"), loc="left")
    a.legend(frameon=False, loc="lower right", fontsize=8.5, bbox_to_anchor=(1.0, 0.1))
    ages = ["3", "4", "5", "6", tr("adultes", "adults")]
    ws = [0.525, 0.383, 0.229, 0.179, 0.108]
    b.bar(ages, ws, color=[RED, RED, GOLD, GOLD, BLUE], width=0.6)
    for i, w in enumerate(ws):
        b.text(i, w + 0.012, dec(w, 3), ha="center", fontsize=8.5)
    b.set_ylim(0, 0.62)
    b.set_xlabel(tr("âge (ans)", "age (years)"))
    b.set_ylabel(tr("fraction de Weber $w$ (plus petit = plus fin)", "Weber fraction $w$ (smaller = sharper)"))
    b.set_title(tr("La précision s'affine avec l'âge", "Acuity sharpens with age"), loc="left")
    fig.subplots_adjust(bottom=0.2, wspace=0.28)
    note(fig, tr("Courbes calculées ici : $P = 1 - \\mathrm{erfc}\\,(x)/2$, $x=(r-1)/(\\sqrt{2}\\,w\\sqrt{1+r^2})$, $r$ = rapport, avec les $w$ du tableau 5 de Halberda et Feigenson 2008 (modèle psychophysique) ; bébés : Xu et Spelke 2000.\nL'écart entre individus est grand à tout âge ; la précision culmine vers 30 ans (Halberda et al. 2012). Ce sont des moyennes : elles ne disent rien de Ramanujan.",
                 "Curves computed here: $P = 1 - \\mathrm{erfc}\\,(x)/2$, $x=(r-1)/(\\sqrt{2}\\,w\\sqrt{1+r^2})$, $r$ = ratio, with the $w$ of Table 5 in Halberda & Feigenson 2008 (psychophysics model); infants: Xu & Spelke 2000.\nIndividual differences are large at every age; acuity peaks near age 30 (Halberda et al. 2012). These are averages: they say nothing about Ramanujan."), y=-0.04)
    return fig


# ------------------------------------------------------------------ F32
def fig32():
    fig = plt.figure(figsize=(9.4, 4.4))
    t = fig.add_axes([0.03, 0.78, 0.94, 0.18])
    t.set_xlim(0, 100)
    t.set_ylim(0, 1)
    t.axis("off")
    boxes = [(0, 26, tr("1. Entraînement\n(règle cachée non dite)", "1. Training\n(hidden rule, not told)"), BLUE),
             (37, 26, tr("2. Huit heures de\nsommeil ou d'éveil", "2. Eight hours of\nsleep or wakefulness"), GOLD),
             (74, 26, tr("3. Nouveau test :\nla règle est-elle vue ?", "3. Retest:\nis the rule seen?"), GREEN)]
    for x, w, s, c in boxes:
        t.add_patch(Rectangle((x, 0.05), w, 0.85, fc=c, ec=c, alpha=0.9))
        t.text(x + w / 2, 0.48, s, ha="center", va="center", color="white", fontsize=9, fontweight="bold")
    for x in (28, 65):
        t.annotate("", xy=(x + 8, 0.48), xytext=(x, 0.48), arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.5))
    a = fig.add_axes([0.08, 0.14, 0.40, 0.52])
    labs = [tr("éveil\n(2 groupes)", "wake\n(2 groups)"), tr("sommeil", "sleep")]
    vals = [22.7, 59.1]
    bars = a.bar(labs, vals, color=[GREY, BLUE], width=0.55)
    for r, v, n in zip(bars, vals, ["5/22", "13/22"]):
        a.text(r.get_x() + r.get_width() / 2, v + 1.5, f"{dec(v)} %  ({n})", ha="center", fontsize=9.5, fontweight="bold")
    a.set_ylim(0, 75)
    a.set_ylabel(tr("% des sujets qui trouvent la règle", "% of subjects who find the rule"))
    a.set_title("Wagner et al. 2004 (Nature)", loc="left", fontsize=10)
    b = fig.add_axes([0.58, 0.14, 0.38, 0.52])
    b.axis("off")
    b.text(0, 0.95, "Cai et al. 2009 (PNAS)", fontsize=10, fontweight="bold", va="top")
    b.text(0, 0.78, tr("Sieste avec sommeil paradoxal (REM) :\namélioration de près de 40 % par rapport\nau matin, sur des problèmes d'association\nde mots dont les éléments avaient été\namorcés ; pas d'amélioration après repos\ncalme ni sommeil non-REM.",
                       "Nap containing REM sleep: improvement of\nalmost 40% over morning performance, on\nword-association problems whose elements\nhad been primed; no improvement after quiet\nrest or non-REM sleep."),
           fontsize=8.6, va="top", linespacing=1.4)
    b.text(0, 0.27, tr("Petits échantillons ; mécanisme discuté.\nUn effet moyen de groupe, pas une recette.",
                       "Small samples; mechanism debated.\nA group-average effect, not a recipe."),
           fontsize=8.2, va="top", color=RED, linespacing=1.4)
    fig.suptitle(tr("Dormir dessus : deux études sur le sommeil et la découverte", "Sleeping on it: two studies on sleep and discovery"),
                 fontsize=12, fontweight="bold", y=1.03)
    note(fig, tr("Sources : Wagner, Gais, Haider, Verleger et Born 2004 ; Cai, Mednick, Harrison, Kanady et Mednick 2009. Ces tâches de laboratoire ne sont pas des mathématiques de recherche.",
                 "Sources: Wagner, Gais, Haider, Verleger & Born 2004; Cai, Mednick, Harrison, Kanady & Mednick 2009. These laboratory tasks are not research mathematics."), y=-0.02)
    return fig


# ------------------------------------------------------------------ F33
def fig33():
    fig, (a, b) = plt.subplots(1, 2, figsize=(9.6, 4.0), gridspec_kw={"width_ratios": [1, 1.2]})
    labs = [tr("maître", "master"), tr("novice", "novice")]
    v = [93, 33]
    bars = a.bar(labs, v, color=[BLUE, GREY], width=0.5)
    for r, x in zip(bars, v):
        a.text(r.get_x() + r.get_width() / 2, x + 2, f"≈ {x} %", ha="center", fontsize=11, fontweight="bold")
    a.set_ylim(0, 112)
    a.set_ylabel(tr("% de pièces replacées (≈ 25 pièces)", "% of pieces replaced (≈ 25 pieces)"))
    a.set_title(tr("Positions de vraies parties", "Positions from real games"), loc="left", fontsize=10)
    a.text(0.5, -0.27, tr("positions au hasard : 3 à 4 pièces pour tout le monde\n(Chase et Simon ; effet débattu par Gobet et Simon 1996)",
                          "random positions: 3 to 4 pieces for everybody\n(Chase & Simon; effect debated by Gobet & Simon 1996)"),
           transform=a.transAxes, ha="center", fontsize=7.8, color="#555")
    doms = [tr("jeux", "games"), tr("musique", "music"), tr("sport", "sports"), tr("toutes", "overall"),
            tr("éducation", "education"), tr("professions", "professions")]
    vals = [26, 21, 18, 12, 4, 1]
    cols = [GOLD, GOLD, GOLD, BLUE, GREY, GREY]
    y = np.arange(len(doms))[::-1]
    b.barh(y, vals, color=cols, height=0.6)
    for yy, x, i in zip(y, vals, range(len(vals))):
        b.text(x + 0.5, yy, "< 1 %" if i == 5 else f"{x} %", va="center", fontsize=9.5, fontweight="bold")
    b.set_yticks(y)
    b.set_yticklabels(doms)
    b.set_xlim(0, 33)
    b.set_xlabel(tr("part de la variance de performance expliquée\npar la pratique délibérée", "share of performance variance explained\nby deliberate practice"))
    b.set_title(tr("La pratique compte, mais n'explique pas tout", "Practice matters, but does not explain everything"), loc="left", fontsize=10)
    fig.subplots_adjust(bottom=0.27, wspace=0.45)
    note(fig, tr("Sources : Simon et Chase 1973 (résumé de Chase et Simon 1973, chiffres de seconde main) ; Macnamara, Hambrick et Oswald 2014 (méta-analyse). Aucune de ces études ne porte sur Ramanujan.",
                 "Sources: Simon & Chase 1973 (summary of Chase & Simon 1973, secondhand figures); Macnamara, Hambrick & Oswald 2014 (meta-analysis). None of these studies concerns Ramanujan."), y=-0.03)
    return fig


FIGS = {
    "f30_brain_budget": fig30,
    "f31_number_sense": fig31,
    "f32_insight_timeline": fig32,
    "f33_expertise_chunks": fig33,
}

if __name__ == "__main__":
    import sys
    only = sys.argv[1:]
    for lang in ("fr", "en"):
        LANG = lang
        d = os.path.join(ROOT, lang, "figures")
        os.makedirs(d, exist_ok=True)
        for name, f in FIGS.items():
            if only and not any(o in name for o in only):
                continue
            fig = f()
            if os.environ.get("FIG_PREVIEW_DIR"):
                fig.savefig(os.path.join(os.environ["FIG_PREVIEW_DIR"], f"{lang}_{name}.png"), bbox_inches="tight", dpi=100)
            save(fig, os.path.join(d, name + ".svg"))
            print(lang, name)
