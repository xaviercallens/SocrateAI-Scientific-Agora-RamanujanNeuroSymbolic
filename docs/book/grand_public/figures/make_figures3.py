"""Figures de la quatrième version : la carte aux trésors intellectuels, les hexagones durs (simulation),
le schéma des empilements, le chemin de Bain (deux gaussiennes) et le miroir de la double échelle.
Lancer depuis ce dossier : python make_figures3.py (moins d'une minute).
- La carte est un dessin, pas une mesure.
- Les hexagones durs sont une simulation de Monte-Carlo, donnée comme illustration.
- Le chemin de Bain est calculé ici en double précision (sommes thêta d'un réseau et de son dual)."""
import math, os, random
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Polygon, RegularPolygon

ICI = os.path.dirname(os.path.abspath(__file__))
BLEU, ORANGE, AQUA, JAUNE = "#257de0", "#f47230", "#00b894", "#f2a600"
ENCRE, GRIS = "#191919", "#666666"
MARINE, OCRE, VERT, ROUGE = "#253c6e", "#b06c1c", "#1e7846", "#a02828"
plt.rcParams.update({"font.family": "serif", "font.size": 8, "axes.edgecolor": GRIS, "axes.labelcolor": ENCRE,
                     "xtick.color": GRIS, "ytick.color": GRIS, "axes.spines.top": False,
                     "axes.spines.right": False, "savefig.bbox": "tight"})
W = 4.3


def sauver(nom, **kw):
    plt.savefig(os.path.join(ICI, nom), **kw)
    if os.environ.get("APERCU"):                     # aperçus PNG pour la relecture, hors du dépôt
        plt.savefig(os.path.join(os.environ["APERCU"], nom.replace(".pdf", ".png")), dpi=110, **kw)
    plt.close()
    print("écrit", nom)


# 1. La carte aux trésors intellectuels -------------------------------------------------------------------------
def spline(pts, n=24):
    """Courbe de Catmull-Rom passant par les points."""
    p = [pts[0]] + list(pts) + [pts[-1]]
    out = []
    for i in range(1, len(p) - 2):
        p0, p1, p2, p3 = (np.array(q, float) for q in p[i - 1:i + 3])
        for t in np.linspace(0, 1, n, endpoint=False):
            out.append(0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t ** 2
                              + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3))
    out.append(np.array(pts[-1], float))
    return np.array(out)

etapes = [  # x, y, couleur, titre, sous-titre, (x, y, alignement) de l'étiquette
    (1.5, 11.9, OCRE, "Kumbakonam, 1887", "une ardoise, des cahiers", (1.9, 12.78, "center")),
    (5.0, 12.3, OCRE, "Madras, 1913", "la lettre à Hardy", (5.0, 11.82, "center")),
    (8.3, 11.9, MARINE, "Cambridge, 1976", "le carton : le cahier perdu", (8.0, 12.78, "center")),
    (8.0, 9.5, ROUGE, "Août 2026", "la mer des Hallucinations", (7.9, 9.02, "center")),
    (4.3, 8.9, MARINE, "Septembre", "l'école de Navier–Stokes\n(Elenchus, 39 leçons)", (4.3, 10.12, "center")),
    (1.3, 7.7, GRIS, "Le silence", "91 jours ; tenir", (1.75, 7.78, "left")),
    (3.2, 5.9, VERT, "Novembre", "cinq règles ;\n133 pages relues", (3.2, 5.42, "center")),
    (6.7, 6.6, MARINE, "Décembre", "Namagiri propose,\nHardy vérifie, Lean juge", (6.7, 7.72, "center")),
    (8.4, 4.4, ROUGE, "29 décembre", "LE COFFRE : la fraction\ncoupée en trois", (8.25, 3.82, "center")),
    (5.5, 3.3, OCRE, "30 décembre", "cinq pièces,\nun fil : le chiffre 3", (5.6, 2.82, "center")),
    (2.4, 2.95, MARINE, "31 décembre", "le détroit du Miroir :\nle dur et le mou", (2.4, 4.08, "center")),
    (5.3, 1.35, VERT, "Terres à explorer", "frustration optimale · double échelle\nréseau de Leech · le ciel", (5.65, 1.62, "left")),
]
fig, ax = plt.subplots(figsize=(4.75, 6.75))
fig.patch.set_facecolor("#f6eedb")
ax.set_facecolor("#f6eedb")
rng = np.random.default_rng(7)
# le cadre
ax.add_patch(plt.Rectangle((0.15, 0.15), 9.7, 13.7, fill=False, edgecolor=OCRE, linewidth=1.6))
ax.add_patch(plt.Rectangle((0.3, 0.3), 9.4, 13.4, fill=False, edgecolor=OCRE, linewidth=0.5))
# la mer des hallucinations : des vagues
for k in range(7):
    x0 = 6.5 + rng.uniform(0, 2.3); y0 = 10.1 + rng.uniform(0, 1.2)
    xs = np.linspace(x0, x0 + 0.7, 30)
    ax.plot(xs, y0 + 0.06 * np.sin((xs - x0) * 18), color="#8aa0c8", linewidth=0.7)
# les montagnes de Navier-Stokes
for (mx, my, mh) in ((2.75, 10.55, 0.5), (3.3, 10.5, 0.7), (5.4, 10.5, 0.55), (5.95, 10.55, 0.45)):
    ax.add_patch(Polygon([(mx - 0.33, my), (mx, my + mh), (mx + 0.33, my)], closed=True, facecolor="#e9dcc0",
                         edgecolor=MARINE, linewidth=0.7))
# le désert du silence : des points
ax.scatter(rng.uniform(0.6, 2.6, 60), rng.uniform(8.5, 9.6, 60), s=1.2, color="#b9a57a")
# les forêts de novembre
for (tx, ty) in ((2.3, 6.75), (2.7, 6.95), (4.0, 6.8), (4.35, 6.6)):
    ax.add_patch(Polygon([(tx - 0.13, ty), (tx, ty + 0.36), (tx + 0.13, ty)], closed=True, facecolor="#cfe3d2",
                         edgecolor=VERT, linewidth=0.6))
# le chemin
ch = spline([(e[0], e[1]) for e in etapes])
ax.plot(ch[:, 0], ch[:, 1], color=ROUGE, linewidth=1.3, linestyle=(0, (4, 3)), zorder=2)
for i, (x, y, c, titre, sous, (lx, ly, ha)) in enumerate(etapes):
    if titre == "29 décembre":
        ax.plot([x - 0.22, x + 0.22], [y - 0.22, y + 0.22], color=ROUGE, linewidth=2.6, zorder=4)
        ax.plot([x - 0.22, x + 0.22], [y + 0.22, y - 0.22], color=ROUGE, linewidth=2.6, zorder=4)
    else:
        ax.add_patch(Circle((x, y), 0.17, facecolor=c, edgecolor="#f6eedb", linewidth=1.2, zorder=4))
        ax.text(x, y - 0.01, str(i + 1), ha="center", va="center", fontsize=5.2, color="white", zorder=5,
                fontweight="bold")
    fond = dict(facecolor="#f6eedb", edgecolor="none", pad=0.6, alpha=0.85)
    ax.text(lx, ly, titre, ha=ha, va="center", fontsize=7.0, color=ENCRE, fontweight="bold", zorder=6, bbox=fond)
    ax.text(lx, ly - 0.2, sous, ha=ha, va="top", fontsize=5.6, color=ENCRE, style="italic", linespacing=1.15,
            zorder=6, bbox=fond)
ax.annotate("", xy=(9.45, 0.55), xytext=(8.9, 0.55), arrowprops=dict(arrowstyle="->", color=ROUGE, linewidth=1.2))
ax.text(8.85, 0.55, "la chasse continue", ha="right", va="center", fontsize=5.6, color=ROUGE, style="italic")
# la rose des vents : un hexagone et ses trois sous-réseaux
cx, cy = 1.25, 1.2
ax.add_patch(RegularPolygon((cx, cy), 6, radius=0.62, orientation=math.pi / 6, facecolor="none", edgecolor=MARINE,
                            linewidth=1.1))
for ang, c in ((90, MARINE), (210, OCRE), (330, VERT)):
    ax.add_patch(Circle((cx + 0.33 * math.cos(math.radians(ang)), cy + 0.33 * math.sin(math.radians(ang))), 0.08,
                        color=c))
ax.text(cx, cy + 0.82, "N", ha="center", va="center", fontsize=6, color=MARINE)
ax.plot([cx, cx], [cy + 0.62, cy + 0.74], color=MARINE, linewidth=0.8)
# le titre
ax.text(5.0, 13.45, "LA CARTE AUX TRÉSORS INTELLECTUELS", ha="center", va="center", fontsize=8.6, color=MARINE,
        fontweight="bold")
ax.text(1.25, 0.42, "le chiffre 3", ha="center", fontsize=5.2, color=GRIS, style="italic")
ax.set_xlim(0, 10); ax.set_ylim(0, 14)
ax.set_aspect("equal"); ax.axis("off")
sauver("fig_carte_tresor.pdf", facecolor=fig.get_facecolor())

# 2. Les hexagones durs : simulation de Monte-Carlo (illustration) -----------------------------------------------
def hexagones(L, z, balayages, graine, depart=None):
    r = random.Random(graine)
    occ = [[0] * L for _ in range(L)]
    if depart == "ordonne":
        for i in range(L):
            for j in range(L):
                occ[i][j] = 1 if (i + 2 * j) % 3 == 0 else 0
    vois = ((1, 0), (-1, 0), (0, 1), (0, -1), (1, -1), (-1, 1))
    for _ in range(balayages * L * L):
        i = r.randrange(L); j = r.randrange(L)
        if occ[i][j]:
            if r.random() < 1.0 / z:
                occ[i][j] = 0
        elif all(not occ[(i + a) % L][(j + b) % L] for a, b in vois) and r.random() < z:
            occ[i][j] = 1
    return occ

L = 24
fig, axes = plt.subplots(1, 2, figsize=(W, 2.25))
coul = (BLEU, ORANGE, AQUA)
for ax, (z, dep, titre) in zip(axes, ((2.0, None, "activité $z=2$ : fluide"),
                                      (40.0, "ordonne", "activité $z=40$ : une couleur gagne"))):
    occ = hexagones(L, z, 400, 11, dep)
    compte = [0, 0, 0]
    for i in range(L):
        for j in range(L):
            x = i + 0.5 * j; y = j * math.sqrt(3) / 2
            ax.plot([x], [y], ".", color="#d6d6d6", markersize=1.2, zorder=1)
            if occ[i][j]:
                c = (i + 2 * j) % 3
                compte[c] += 1
                ax.add_patch(RegularPolygon((x, y), 6, radius=0.56, facecolor=coul[c], edgecolor="white",
                                            linewidth=0.3, zorder=2))
    ax.set_title(titre, fontsize=7.5, color=ENCRE)
    ax.text(0.5, -0.06, "particules par couleur : %d, %d, %d" % tuple(compte), transform=ax.transAxes, ha="center",
            fontsize=6.5, color=ENCRE)
    ax.set_xlim(-1, L * 1.5); ax.set_ylim(-1, L * math.sqrt(3) / 2)
    ax.set_aspect("equal"); ax.axis("off")
    print("hexagones z =", z, "comptes", compte)
fig.tight_layout(w_pad=0.5)
sauver("fig_hexagones_durs.pdf")

# 3. Les empilements : cubique ABC et hexagonal AB, vus de côté ----------------------------------------------------
fig, axes = plt.subplots(1, 2, figsize=(W, 2.2))
dec = {"A": 0.0, "B": 1 / 3, "C": 2 / 3}
cl = {"A": BLEU, "B": ORANGE, "C": AQUA}
for ax, (mot, titre) in zip(axes, (("ABCABC", "cubique : ABCABC…\n(le plus bas)"), ("ABABAB", "hexagonal : ABAB…\n(le plus haut)"))):
    for k, lettre in enumerate(mot):
        for m in range(-1, 6):
            x = m + dec[lettre]
            if -0.2 <= x <= 4.9:
                ax.add_patch(Circle((x, k * 0.82), 0.37, facecolor=cl[lettre], edgecolor="white", linewidth=0.6))
        ax.text(-0.95, k * 0.82, lettre, ha="center", va="center", fontsize=8, color=ENCRE, fontweight="bold")
    ax.set_title(titre, fontsize=7.5, color=ENCRE)
    ax.set_xlim(-1.3, 5.4); ax.set_ylim(-0.6, 4.7)
    ax.set_aspect("equal"); ax.axis("off")
fig.tight_layout(w_pad=0.8)
sauver("fig_empilements_schema.pdf")

# 4. Le chemin de Bain : deux gaussiennes au point autodual -----------------------------------------------------------
def normes(base, R=5):
    r = np.arange(-R, R + 1)
    a, b, c = np.meshgrid(r, r, r, indexing="ij")
    k = np.stack([a.ravel(), b.ravel(), c.ravel()], axis=1)
    k = k[np.any(k != 0, axis=1)]
    v = k @ base
    return np.sum(v * v, axis=1)

def energie(t, a):
    """(theta_L(a) - 1) + (theta_L*(a) - 1) pour le réseau tétragonal centré de rapport axial t, covolume 1."""
    c0 = (2.0 / t) ** (1.0 / 3.0)
    B = np.array([[c0, 0, 0], [0, c0, 0], [c0 / 2, c0 / 2, t * c0 / 2]])
    Bd = np.linalg.inv(B).T
    return np.exp(-math.pi * a * normes(B)).sum() + np.exp(-math.pi * a * normes(Bd)).sum()

ts = np.linspace(1.0, math.sqrt(2), 121)
tm = 2 ** 0.25
fig, ax = plt.subplots(figsize=(W, 2.2))
for a, c, nom in ((6.0, ORANGE, "$a=6$"), (10.7445, GRIS, "$a=a_c\\approx10{,}74$"), (16.0, BLEU, "$a=16$")):
    e = np.array([energie(t, a) for t in ts])
    ref = energie(1.0, a)
    ax.plot(ts, e / ref, color=c, label=nom)
    print("Bain a=%g : E(mcc)/E(cc) = %.6f, E(cfc)/E(cc) = %.6f, minimum en t = %.4f"
          % (a, energie(tm, a) / ref, energie(math.sqrt(2), a) / ref, ts[np.argmin(e)]))
ax.axvline(tm, color=GRIS, linewidth=0.8, linestyle=(0, (3, 2)))
ax.set_xticks([1, tm, math.sqrt(2)]); ax.set_xticklabels(["1\ncubique centré", "$2^{1/4}$\nm.c.c.", "$\\sqrt{2}$\nfaces centrées"])
ax.set_xlabel("rapport axial $c/a$ (le chemin de Bain)")
ax.set_ylabel("énergie / celle du cubique centré")
ax.grid(True, color="#e6e6e6", linewidth=0.5)
ax.legend(frameon=False, fontsize=6.8, title="rapport des largeurs", title_fontsize=6.5)
sauver("fig_bain.pdf")

# 5. La double échelle : le nombre d'onde effectif et son miroir ------------------------------------------------------
k = np.geomspace(0.05, 20, 300)
fig, ax = plt.subplots(figsize=(W, 2.0))
ax.plot(k, k / (1 + k ** 2), color=BLEU)
ax.plot(k, k, color=GRIS, linewidth=0.8, linestyle=(0, (3, 2)))
ax.axvline(1, color=GRIS, linewidth=0.8, linestyle=(0, (3, 2)))
ax.set_xscale("log"); ax.set_ylim(0, 0.75)
ax.set_xticks([0.1, 1, 10]); ax.set_xticklabels(["0,1", "1", "10"]); ax.minorticks_off()
ax.set_xlabel("nombre d'onde $k$ (en unités de $1/\\sqrt{\\alpha'}$)")
ax.set_ylabel("$k_{\\mathrm{eff}}=k/(1+\\alpha' k^2)$")
ax.text(0.06, 0.2, "sans coupure : $k$", fontsize=6.8, color=GRIS, rotation=38)
ax.text(1.08, 0.66, "maximum : $1/(2\\sqrt{\\alpha'})$", fontsize=6.8, color=ENCRE)
ax.text(2.6, 0.38, "le petit et le grand\nont le même $k_{\\mathrm{eff}}$", fontsize=6.8, color=ENCRE)
ax.grid(True, color="#e6e6e6", linewidth=0.5)
sauver("fig_double_echelle.pdf")
assert abs(0.3 / (1 + 0.09) - (1 / 0.3) / (1 + (1 / 0.3) ** 2)) < 1e-12   # k_eff(k) = k_eff(1/k)
