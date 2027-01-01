"""Figures de la troisième version du livre (miroir, dur et mou, cahier perdu, registre, frise).
Lancer depuis ce dossier : python make_figures2.py. Toutes les données sont réelles :
- miroir : sommes thêta des réseaux cfc et cc, calculées ici ;
- dur et mou : miroir_fgh.json, copie de results_fgh.json du tour 17 (PR #53) ;
- cahier perdu : cahier_perdu_registre.md, copie de LEDGER_SUMMARY.md ;
- registre : registre_tours.csv, statut et tour des 180 fichiers results/H*.json (branche du tour 17) ;
- u_n : coefficients exacts de la fraction de Rogers--Ramanujan, calculés ici."""
import csv, json, math, os, re, sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, "..", "code"))
from series import mul, prod, classes  # noqa: E402

BLEU, ORANGE, AQUA, JAUNE, MAGENTA = "#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac"
ENCRE, GRIS = "#191919", "#666666"
plt.rcParams.update({"font.family": "serif", "font.size": 8, "axes.edgecolor": GRIS, "axes.labelcolor": ENCRE,
                     "xtick.color": GRIS, "ytick.color": GRIS, "axes.spines.top": False,
                     "axes.spines.right": False, "axes.grid": True, "grid.color": "#e6e6e6",
                     "grid.linewidth": 0.5, "lines.linewidth": 1.4, "savefig.bbox": "tight"})
W = 4.3


def sauver(nom):
    plt.savefig(os.path.join(ICI, nom))
    plt.close()
    print("écrit", nom)


# 1. Le miroir : theta_cfc(s) - theta_cc(s), réseaux de covolume 1 ------------------------------------------
def points(base, R=7):
    r = np.arange(-R, R + 1)
    a, b, c = np.meshgrid(r, r, r, indexing="ij")
    coef = np.stack([a.ravel(), b.ravel(), c.ravel()], axis=1)
    v = coef @ np.array(base, dtype=float)
    return np.sum(v * v, axis=1)

cfc = points(np.array([[0, 1, 1], [1, 0, 1], [1, 1, 0]]) * 2 ** (-1 / 3))   # covolume 2 -> 1
cc = points(np.array([[-1, 1, 1], [1, -1, 1], [1, 1, -1]]) * 4 ** (-1 / 3))  # covolume 4 -> 1
s = np.geomspace(0.25, 4, 300)
theta = lambda n2, t: np.exp(-math.pi * t * n2).sum()
D = np.array([theta(cfc, t) - theta(cc, t) for t in s])
fig, ax = plt.subplots(figsize=(W, 2.2))
ax.plot(s, D * s ** 0.75, color=BLEU)
ax.axhline(0, color=GRIS, linewidth=0.7)
ax.axvline(1, color=GRIS, linewidth=0.8, linestyle=(0, (3, 2)))
ax.set_xscale("log")
ax.set_xticks([0.25, 0.5, 1, 2, 4]); ax.set_xticklabels(["1/4", "1/2", "1", "2", "4"]); ax.minorticks_off()
ax.set_xlabel("échelle $s$ (le miroir échange $s$ et $1/s$)")
ax.set_ylabel("$s^{3/4}\\,(\\theta_{\\mathrm{cfc}}-\\theta_{\\mathrm{cc}})$")
i = np.argmin(np.abs(s - 0.4)); j = np.argmin(np.abs(s - 2.5))
ax.text(0.26, -0.0009, "à gauche, le cubique\ncentré est le plus bas", fontsize=7, color=ENCRE)
ax.text(1.12, 0.00055, "à droite, le cubique à faces\ncentrées est le plus bas", fontsize=7, color=ENCRE)
ax.text(1.05, ax.get_ylim()[1] * 0.85, "point fixe $s=1$", fontsize=7, color=GRIS)
sauver("fig_miroir.pdf")
print("controle miroir : D(1) =", theta(cfc, 1) - theta(cc, 1))

# 2. Le dur et le mou : Riesz (H177) et Yukawa (H178), deux panneaux --------------------------------------------
fgh = json.load(open(os.path.join(ICI, "miroir_fgh.json"), encoding="utf-8"))
M = fgh["F"]["M"]
p = [2 * float(z) for z in M]
mv = [M[z] / fgh["F"]["scale"] for z in M]
G = fgh["G"]["values"]
k = [float(x) for x in G]
gv = [G[x] * 1e5 for x in G]
fig, (a1, a2) = plt.subplots(1, 2, figsize=(W, 2.1))
a1.plot(p, mv, "-o", color=ORANGE, markersize=3.6, markeredgecolor="white", markeredgewidth=0.6)
a1.axhline(0, color=GRIS, linewidth=0.7)
a1.axvline(1.5, color=GRIS, linewidth=0.8, linestyle=(0, (3, 2)))
a1.set_xscale("log"); a1.set_xticks([0.2, 0.5, 1.5, 3, 12]); a1.set_xticklabels(["0,2", "0,5", "1,5", "3", "12"]); a1.minorticks_off()
a1.annotate("Coulomb", xy=(1, mv[p.index(1.0)]), xytext=(0.25, -6), fontsize=6.5, color=ENCRE, arrowprops=dict(arrowstyle="-", color=GRIS, linewidth=0.5))
a1.set_xlabel("exposant $p$ de $1/r^p$")
a1.set_ylabel("$E_{\\mathrm{cfc}}-E_{\\mathrm{cc}}$ (relatif)")
a1.set_title("Riesz : équilibre en $p=3/2$", fontsize=7.5, color=ENCRE)
a1.text(0.22, -10.5, "à gauche, mou :\ncc gagne", fontsize=6.5); a1.text(1.7, -4, "à droite,\ndur :\ncfc gagne", fontsize=6.5)
a2.plot(k, gv, "-o", color=AQUA, markersize=3.6, markeredgecolor="white", markeredgewidth=0.6)
a2.axhline(0, color=GRIS, linewidth=0.7)
a2.axvline(fgh["G"]["kappa_star_a"], color=GRIS, linewidth=0.8, linestyle=(0, (3, 2)))
a2.set_xlabel("écrantage $\\kappa a$")
a2.set_ylabel("$E_{\\mathrm{cfc}}-E_{\\mathrm{cc}}$ ($10^{-5}$)")
a2.set_title("Yukawa : équilibre en $\\kappa a=1{,}066$", fontsize=7.5, color=ENCRE)
fig.tight_layout(w_pad=1.2)
sauver("fig_dur_mou.pdf")

# 3. Le cahier perdu, page par page : vérifié / non vérifié / désaccord ---------------------------------------------
pages, ver, mis, nc = [], [], [], []
for ligne in open(os.path.join(ICI, "cahier_perdu_registre.md"), encoding="utf-8-sig"):
    m = re.match(r"\|\s*(\d+)\s*\|.*\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*$", ligne)
    if m:
        pages.append(int(m.group(1))); ver.append(int(m.group(2))); mis.append(int(m.group(3))); nc.append(int(m.group(4)))
pages = np.array(pages); ver = np.array(ver); mis = np.array(mis); nc = np.array(nc)
fig, ax = plt.subplots(figsize=(W, 2.2))
ax.bar(pages, ver, width=0.85, color=BLEU, label=f"vérifiée (60 coefficients exacts) : {ver.sum()}")
ax.bar(pages, nc, bottom=ver, width=0.85, color="#c9c9c9", label=f"non vérifiable en série : {nc.sum()}")
ax.bar(pages, mis, bottom=ver + nc, width=0.85, color=ORANGE, label=f"désaccord : {mis.sum()}")
ax.set_xlabel("page du cahier perdu")
ax.set_ylabel("énoncés lus")
ax.set_xlim(0, 134)
ax.legend(frameon=False, fontsize=6.5, loc="lower center", bbox_to_anchor=(0.5, 1.0), ncol=3)
ax.grid(axis="x", visible=False)
sauver("fig_cahier_perdu.pdf")
print("cahier perdu :", len(pages), "pages", ver.sum(), mis.sum(), nc.sum())

# 4. Le registre, tour par tour ------------------------------------------------------------------------------------
ordre = ["keep", "known", "false", "discard", "inconclusive"]
noms = {"keep": "retenue", "known": "connue", "false": "fausse", "discard": "écartée", "inconclusive": "non concluante"}
coul = {"keep": BLEU, "known": AQUA, "false": ORANGE, "discard": "#9a9a9a", "inconclusive": JAUNE}
compte = {}
for r in csv.DictReader(open(os.path.join(ICI, "registre_tours.csv"), encoding="utf-8-sig")):
    m = re.match(r"\s*(\d+)", r["round"] or "")
    t = int(m.group(1)) if m else None
    if t is None:
        num = int(re.sub(r"\D", "", r["id"]))
        t = 1 if num <= 20 else None
    if t is None:
        continue
    compte.setdefault(t, {}).setdefault(r["status"], 0)
    compte[t][r["status"]] += 1
tours = sorted(compte)
fig, ax = plt.subplots(figsize=(W, 2.2))
bas = np.zeros(len(tours))
for st in ordre:
    v = np.array([compte[t].get(st, 0) for t in tours])
    ax.bar(tours, v, bottom=bas, width=0.75, color=coul[st], label=noms[st], edgecolor="white", linewidth=0.5)
    bas += v
ax.set_xticks(tours)
ax.set_xlabel("tour de la boucle (tour 1 : août ; tour 17 : 31 décembre)"); ax.set_ylim(0, 46)
ax.set_ylabel("hypothèses")
ax.legend(frameon=False, fontsize=6.5, ncol=3, loc="upper left")
ax.grid(axis="x", visible=False)
sauver("fig_tours.pdf")
print("registre :", int(sum(sum(c.values()) for c in compte.values())), "hypothèses placées dans un tour")

# 5. La table de Ramanujan, page 49 : u_n pour n <= 100, et la case 98 --------------------------------------------
N = 105
u = mul(prod(classes(5, (1, 4), N), N), prod(classes(5, (2, 3), N), N, -1), N)
assert u[98] == -58
n = np.arange(1, 101)
v = np.array(u[1:101])
fig, ax = plt.subplots(figsize=(W, 2.0))
ax.vlines(n, 0, v, color=BLEU, linewidth=1.1)
ax.plot([98], [-59], "o", color=ORANGE, markersize=5, markeredgecolor="white", markeredgewidth=0.6)
ax.annotate("$u_{98}$ : l'encre dit $-59$,\nle calcul exact $-58$", xy=(98, -59), xytext=(30, -680),
            fontsize=7, color=ENCRE, arrowprops=dict(arrowstyle="-", color=GRIS, linewidth=0.6))
ax.axhline(0, color=GRIS, linewidth=0.6)
ax.set_xlabel("rang $n$")
ax.set_ylabel("$u_n$")
sauver("fig_table_p49.pdf")

# 5 bis. Les heures du travail : heure de chaque commit (branche principale et tour 17) -------------------------------
heures = [int(l.split()[1]) for l in open(os.path.join(ICI, "heures_commits.txt"), encoding="utf-8-sig") if l.strip()]
cpt = np.bincount(heures, minlength=24)
fig, ax = plt.subplots(figsize=(W, 1.9))
ax.axvspan(-0.5, 6.5, color="#eef1f8", zorder=0); ax.axvspan(21.5, 23.5, color="#eef1f8", zorder=0)
ax.bar(np.arange(24), cpt, width=0.8, color=BLEU, zorder=2)
ax.set_xticks(range(0, 24, 3)); ax.set_xticklabels([f"{h} h" for h in range(0, 24, 3)])
ax.set_xlim(-0.5, 23.5)
ax.set_ylabel("commits")
ax.text(2.6, cpt.max() * 0.85, "la nuit", fontsize=7, color=GRIS, ha="center")
ax.grid(axis="x", visible=False)
sauver("fig_heures.pdf")
print("commits :", len(heures), "dont entre 22 h et 7 h :", int(cpt[22:].sum() + cpt[:7].sum()))

# 6. La frise : de Kumbakonam au dépôt ------------------------------------------------------------------------------
ev = [(1887, "naissance\n(Erode)"), (1904, "bourse perdue"), (1909, "mariage\n(Janaki)"), (1913, "lettre\nà Hardy"),
      (1914, "Cambridge"), (1918, "Royal\nSociety"), (1920, "mort ;\ndernière lettre"), (1940, "Apologie\nde Hardy"),
      (1976, "cahier perdu\nretrouvé"), (1980, "Baxter :\nhexagones"), (1988, "fac-similé\nNarosa"),
      (2002, "Zwegers :\nfausses thêta"), (2026, "ce livre")]
fig, ax = plt.subplots(figsize=(W, 2.3))
ax.axhline(0, color=GRIS, linewidth=1)

def X(an):                      # axe dilaté pour la vie de Ramanujan, comprimé ensuite
    return (an - 1885) * 1.5 if an <= 1922 else 55.5 + (an - 1922) * 0.5
niv = [0.7, -0.7, 0.7, -1.5, 1.5, -0.7, 0.7, -0.7, 0.7, -0.7, 1.5, -1.5, 0.7]
for i, (an, txt) in enumerate(ev):
    hcl = niv[i]
    c = BLEU if an <= 1920 else (ORANGE if an == 2026 else AQUA)
    ax.plot([X(an)], [0], "o", color=c, markersize=4.2, markeredgecolor="white", markeredgewidth=0.6, zorder=3)
    ax.plot([X(an), X(an)], [0, hcl - 0.3 * (1 if hcl > 0 else -1)], color=GRIS, linewidth=0.5)
    ax.text(X(an), hcl, f"{an}\n{txt}", ha="center", va="center", fontsize=5.6, color=ENCRE)
ax.text(X(1922) + 0.5, 0.12, "//", fontsize=7, color=GRIS, ha="center")
ax.text(X(1885), 1.85, "1885--1922 : échelle dilatée", ha="left", fontsize=6, color=GRIS)
ax.set_xlim(-3, 112); ax.set_ylim(-2.0, 2.0)
ax.axis("off")
sauver("fig_frise.pdf")
