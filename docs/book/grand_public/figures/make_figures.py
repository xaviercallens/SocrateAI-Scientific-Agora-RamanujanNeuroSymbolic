"""Figures du livre « À la recherche du théorème oublié ? ». Lancer depuis ce dossier : python make_figures.py
Écrit des PDF vectoriels (sauf la carte de couleurs, en PNG). Tout est calculé ici, rien n'est simulé,
sauf mention contraire dans la légende de la figure."""
import math, os, sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "code"))
from series import mul, inv, prod, classes, dissection   # noqa: E402

BLEU, ORANGE, AQUA = "#257de0", "#f47230", "#00b894"       # palette validée, ordre fixe
ENCRE, GRIS = "#191919", "#666666"
plt.rcParams.update({"font.family": "serif", "font.size": 8, "axes.edgecolor": GRIS, "axes.labelcolor": ENCRE,
                     "xtick.color": GRIS, "ytick.color": GRIS, "axes.spines.top": False,
                     "axes.spines.right": False, "axes.grid": True, "grid.color": "#e6e6e6",
                     "grid.linewidth": 0.5, "lines.linewidth": 1.4, "savefig.bbox": "tight"})
W = 4.3                                                       # largeur en pouces (page A5)


def sauver(nom):
    plt.savefig(nom)
    plt.close()
    print("écrit", nom)


# 1. Les trois piles de u -------------------------------------------------------------------------
N = 60
u = mul(prod(classes(5, (1, 4), N), N), prod(classes(5, (2, 3), N), N, -1), N)
fig, ax = plt.subplots(figsize=(W, 1.9))
for r, c, nom in ((0, BLEU, "pile 0"), (1, ORANGE, "pile 1"), (2, AQUA, "pile 2")):
    n = np.arange(r, N, 3)
    v = np.array(u[r::3])
    ax.vlines(n, 0, v, color=c, linewidth=1.6)
    ax.plot(n, v, "o", color=c, markersize=3.2, markeredgecolor="white", markeredgewidth=0.6, label=nom)
ax.axhline(0, color=GRIS, linewidth=0.6)
ax.set_xlabel("rang $n$ du coefficient de $u(q)$")
ax.set_ylabel("coefficient")
ax.legend(ncol=3, frameon=False, loc="upper left", fontsize=7)
sauver("fig_piles.pdf")

# 2. La fraction continue dans le disque : couleur = argument, clarté = module -----------------------
n_px = 520
t = np.linspace(-1, 1, n_px)
X, Y = np.meshgrid(t, t)
Q = X + 1j * Y
dans = np.abs(Q) < 0.985
Qd = np.where(dans, Q, 0)
num = np.ones_like(Qd)
den = np.ones_like(Qd)
p = np.ones_like(Qd)
for k in range(1, 400):
    p = p * Qd
    if k % 5 in (1, 4):
        num = num * (1 - p)
    elif k % 5 in (2, 3):
        den = den * (1 - p)
R = np.where(dans, num / den, 0)                      # u = H/G (sans le facteur q^{1/5}, pour éviter la coupure)
teinte = (np.angle(R) / (2 * np.pi)) % 1
mod = np.abs(R)
clarte = 0.5 + 0.35 * np.tanh(np.log(mod + 1e-12))
import colorsys
rgb = np.zeros(Q.shape + (3,))
for i in range(n_px):
    for j in range(n_px):
        rgb[i, j] = colorsys.hls_to_rgb(teinte[i, j], clarte[i, j], 0.55) if dans[i, j] else (1, 1, 1)
fig, ax = plt.subplots(figsize=(2.9, 2.9))
ax.imshow(rgb, extent=(-1, 1, -1, 1), origin="lower")
ax.set_xticks([-1, 0, 1]); ax.set_yticks([-1, 0, 1]); ax.grid(False)
ax.set_xlabel("Re $q$"); ax.set_ylabel("Im $q$")
plt.savefig("fig_disque.png", dpi=220)
plt.close()
print("écrit fig_disque.png")

# 3. Les hexagones durs : densités des sous-réseaux en fonction de l'activité z ------------------------
def pq(x, a, m, K=400):                                    # prod_{n>=0} (1 - x^(a + m n))
    r = 1.0
    for k in range(K):
        e = a + m * k
        r *= 1 - x ** e
        if x ** e < 1e-17:
            break
    return r

def f(x, a, b):                                            # f(-x^a, -x^b) = (x^a, x^b, x^(a+b); x^(a+b))
    return pq(x, a, a + b) * pq(x, b, a + b) * pq(x, a + b, a + b)

xs = np.concatenate([np.geomspace(2e-4, 0.05, 80), np.linspace(0.05, 0.985, 200)])
z, r1, r2 = [], [], []
for x in xs:
    G = 1 / (pq(x, 1, 5) * pq(x, 4, 5))
    H = 1 / (pq(x, 2, 5) * pq(x, 3, 5))
    Q3 = pq(x ** 3, 1, 1)
    z.append(G ** 5 / (x * H ** 5))
    r1.append(f(x, 1, 4) * (f(x, 2, 3) + x ** 2 * f(x, 9, 36)) / Q3 ** 2)
    r2.append(x ** 2 * f(x, 1, 4) * f(x, 9, 36) / Q3 ** 2)
phi5 = ((1 + 5 ** 0.5) / 2) ** 5
fig, ax = plt.subplots(figsize=(W, 2.2))
ax.plot(z, r1, color=BLEU)
ax.plot(z, r2, color=ORANGE)
ax.axvline(phi5, color=GRIS, linewidth=0.8, linestyle=(0, (3, 2)))
ax.set_xscale("log")
ax.set_xlim(phi5 * 0.9, 3000)
ax.set_xlabel("activité $z$ (échelle logarithmique)")
ax.set_ylabel("densité par site")
ax.text(60, r1[np.argmin(np.abs(np.array(z) - 60))] - 0.09, "$\\rho_1$ : la couleur occupée", color=ENCRE, fontsize=7)
ax.text(25, 0.06, "$\\rho_2=\\rho_3$ : les deux autres", color=ENCRE, fontsize=7)
ax.text(phi5 * 1.06, 0.86, "$z_c=\\varphi^5\\approx 11{,}09$", color=GRIS, fontsize=7)
sauver("fig_hexagones.pdf")

# 4. Les empilements : l'excès d'énergie D_s(x), coincé entre le cubique et l'hexagonal -----------------
def rho(mot, k):
    L = len(mot)
    return sum(mot[i] == mot[(i + k) % L] for i in range(L)) / L

def Ds(mot, x):
    return sum((rho(mot, k) - (k % 3 == 0)) * x ** (k * k) for k in range(1, 60))

xx = np.linspace(0.01, 0.97, 200)
fig, ax = plt.subplots(figsize=(W, 2.3))
haut = np.array([Ds("AB", x) for x in xx])
for mot, nom, c in (("ABAC", "4H (dhcp)", ORANGE), ("ABCACB", "6H", AQUA)):
    ax.plot(xx, [Ds(mot, x) / h for x, h in zip(xx, haut)], color=c)
    ax.text(0.98, Ds(mot, 0.97) / Ds("AB", 0.97), " " + nom, color=ENCRE, fontsize=7, va="center")
ax.axhline(1, color=BLEU, linewidth=1.4)
ax.axhline(0, color=BLEU, linewidth=1.4)
ax.text(0.02, 1.04, "hexagonal AB (le plus haut)", fontsize=7, color=ENCRE)
ax.text(0.02, 0.04, "cubique ABC (le plus bas)", fontsize=7, color=ENCRE)
ax.set_ylim(-0.08, 1.15)
ax.set_xlim(0, 1.12)
ax.set_xlabel("échelle $x=e^{-\\alpha h^2}$ (à gauche : interaction courte ; à droite : longue)")
ax.set_ylabel("excès d'énergie / celui de AB")
sauver("fig_empilements.pdf")

# 5. K3 : la taille des c(D), et ceux que 3 divise -------------------------------------------------------
L = 1202
def th3(M):
    t = [0] * M; s = 0
    while s * s < M:
        t[s * s] += 1 if s == 0 else 2; s += 1
    return t
def th4(M):
    return [c * (-1) ** int(round(n ** 0.5)) if c else 0 for n, c in enumerate(th3(M))]
def psi(M):
    t = [0] * M; k = 0
    while k * (k + 1) // 2 < M:
        t[k * (k + 1) // 2] += 1; k += 1
    return t
def dil(a, d, M):
    b = [0] * M
    for i, v in enumerate(a):
        if i * d < M:
            b[i * d] = v
    return b
h = L // 2 + 2
ps = psi(L // 4 + 2)
A1 = mul(th3(L), dil(inv(mul(ps, ps, len(ps)), len(ps)), 4, L), L)
A2 = mul(th3(L), dil(inv(mul(th3(h), th3(h), h), h), 2, L), L)
A3 = mul(th4(L), dil(inv(mul(th4(h), th4(h), h), h), 2, L), L)
F = [A1[i] + 4 * (A2[i - 1] + A3[i - 1] if i else 0) for i in range(L)]
def v3(n):
    k = 0
    while n % 3 == 0:
        n //= 3; k += 1
    return k
Dmax = 240
fig, ax = plt.subplots(figsize=(W, 2.2))
for r, c, nom in ((1, BLEU, "$D\\equiv1$ (mod 3) : au moins $3^2$ (prouvé : 18 divise)"),
                  (0, ORANGE, "$D\\equiv0$ : $3^0$ exactement quand $D=3m^2$"), (2, AQUA, "$D\\equiv2$")):
    d = [D for D in range(1, Dmax) if D % 3 == r and D % 4 in (0, 3)]
    ax.plot(d, [min(v3(2 * F[D + 1]), 7) for D in d], "o", color=c, markersize=3.4,
            markeredgecolor="white", markeredgewidth=0.5, label=nom)
ax.set_xlabel("$D=4n-r^2$ (les $c(D)$ non nuls : $D\\equiv0,3$ mod 4)")
ax.set_ylabel("puissance de 3 dans $c(D)$")
ax.set_ylim(-0.4, 8.6)
ax.legend(frameon=False, fontsize=6.5, loc="upper left", markerscale=1.2)
sauver("fig_k3.pdf")

# 6. Le journal de bord : commits par jour (dépôt, branche main) -------------------------------------------
dates, nb = [], []
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "commits_par_jour.txt"), encoding="utf-8-sig") as fh:
    for ligne in fh:
        if ligne.strip():
            d, k = ligne.split()
            dates.append(np.datetime64(d)); nb.append(int(k))
fig, ax = plt.subplots(figsize=(W, 1.9))
ax.bar(dates, nb, width=1.6, color=BLEU)
ax.set_ylabel("commits par jour")
ax.set_xlim(np.datetime64("2026-08-01"), np.datetime64("2027-01-05"))
ax.set_xticks([np.datetime64(m) for m in ("2026-08-01", "2026-09-01", "2026-10-01", "2026-11-01",
                                           "2026-12-01", "2027-01-01")])
ax.set_xticklabels(["août", "sept.", "oct.", "nov.", "déc.", "janv."])
ax.annotate("le silence :\n91 jours sans commit", xy=(np.datetime64("2026-10-05"), 2), ha="center",
            fontsize=7, color=ENCRE)
sauver("fig_journal.pdf")

# 7. Le registre : ce que sont devenues 170 hypothèses ------------------------------------------------------
cat = ["retenues\n(keep)", "connues\n(known)", "fausses\n(false)", "écartées\n(discard)", "non\nconcluantes"]
val = [47, 74, 29, 17, 3]
fig, ax = plt.subplots(figsize=(W, 1.9))
b = ax.bar(cat, val, color=BLEU, width=0.6)
for rect, v in zip(b, val):
    ax.text(rect.get_x() + rect.get_width() / 2, v + 1.5, str(v), ha="center", fontsize=7, color=ENCRE)
ax.set_ylabel("hypothèses")
ax.set_ylim(0, 85)
ax.grid(axis="x", visible=False)
sauver("fig_registre.pdf")
