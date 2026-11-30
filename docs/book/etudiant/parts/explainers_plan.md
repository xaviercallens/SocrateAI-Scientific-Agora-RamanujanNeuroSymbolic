# Insertion plan for the explainers

Rule: each explainer is inserted at the END of the section whose heading is given (immediately
before the next heading or before the `---` that closes the chapter). Several explainers on the
same line are inserted in the order listed. English headings are those of `en/main.md`; French
headings those of `fr/main.md`. Explainers are `###` headings, so they sit inside the chapter.

## Order, figures and files

| # | Explainer (EN title) | Insert at end of (EN heading) | FR heading | Figures (book number, file) |
|---|---|---|---|---|
| 1 | Can empty space push two plates together? | `### 3.1 Vacuum energy and the Casimir effect` | `### 3.1 L'énergie du vide et l'effet Casimir` | Fig. 10, `figures/f16_casimir_force.svg` |
| 2 | Why 26 and 10, and what does that prove? | `### 3.3 Why 26, why 10` | `### 3.3 Pourquoi 26, pourquoi 10` | none |
| 3 | How large is p(300), and how good was the 1918 formula? | `## Chapter 4 — Partitions: counting the infinite` (end of chapter) | `## Chapitre 4 — Les partitions : compter l'infini` | Fig. 11, `f10_partitions_scale.svg` |
| 4 | Congruences you can see, and the crank | same, after 3 | same | Fig. 12 `f20_congruences_mod5.svg`; Fig. 13 `f17_crank_mod5.svg` |
| 5 | A black hole in numbers: 3 km, 9 mm | `### 5.1 The riddle` | `### 5.1 L'énigme` | none (table) |
| 6 | How many states does a black hole hide? | same, after 5 | same | Fig. 14 `f14_entropy_real.svg` |
| 7 | Why the same formula counts partitions and states of black holes | `### 5.2 The Cardy formula is the Hardy–Ramanujan formula` | `### 5.2 La formule de Cardy est la formule de Hardy–Ramanujan` | reuses Fig. 11 (no new figure) |
| 8 | The 2.7 K sky and the number zeta(4) | `### 5.4 The black holes of the sky: temperature and evaporation` | `### 5.4 Les trous noirs du ciel : température et évaporation` | Fig. 15 `f15_cmb_planck.svg`; Fig. 16 `images/cmb.jpg` |
| 9 | Are real black holes hotter or colder than the sky? | same, after 8 | same | Fig. 17 `f13_hawking_real.svg` |
| 10 | What the telescopes and the detectors show | same, after 9 (before `### 5.5`) | same | Fig. 18 `images/m87.jpg`; Fig. 19 `images/sgra.jpg`; Fig. 20 `images/gw150914.jpg` |
| 11 | Does tau(p) keep inside Deligne's bound? | `## Chapter 6 — η, Δ, τ and the number 24` (end of chapter, after Exercise 6.2) | `## Chapitre 6 — η, Δ, τ et le nombre 24` | Fig. 21 `f11_tau_deligne.svg` |
| 12 | Why Ramanujan's series for pi is so fast | same, after 11 | same | Fig. 22 `f12_pi_series_speed.svg` |
| 13 | Rogers–Ramanujan seen in numbers, and the gas of hard hexagons | `## Chapter 7 — Rogers–Ramanujan: from the continued fraction to hard hexagons` (end, after Exercise 7.2) | `## Chapitre 7 — Rogers–Ramanujan : de la fraction continue aux hexagones durs` | Fig. 23 `f19_rogers_ramanujan.svg` |
| 14 | How fast do the coefficients of a mock theta function grow? | `## Chapter 8 — The last letter: mock theta functions and quantum black holes` (end, after Exercise 8.1) | `## Chapitre 8 — La dernière lettre : fonctions thêta simulées et trous noirs quantiques` | Fig. 24 `f18_mock_theta_growth.svg` |
| 15 | How to read a page of the lost notebook, and the ledger | `## Chapter 9 — The letters on the test bench: what the audit found` (end, after "Overall state") | `## Chapitre 9 — Les lettres au banc d'essai : ce que l'audit a trouvé` | Fig. 25 `images/trinity.jpg`; Fig. 26 `f23_notebook_page.svg`; Fig. 27 `f22_ledger_summary.svg` |
| 16 | One thread through the whole book | `## Chapter 10 — Map of the results` (end, after the "To check for yourself" line) | `## Chapitre 10 — Carte des résultats` | Fig. 28 `f21_concept_map.svg` |

Figure numbers 10 to 28 follow the order of appearance of the NEW figures. The nine existing
figures keep numbers 1 to 9, so the printed order is not strictly increasing (new Fig. 10 is in
3.1, before existing Figs. 4 to 9). Either accept this, or renumber all figures in reading order, 1 to 28 (then update the captions and every "Figure N" in the text, notably "Figure 11" in explainer 7 and "Figure 26" in explainer 15, which refer to figures of the same file).

## Figure specifications (the figure agent should match these names)

File names are fixed here; if `figures_manifest.json` uses other names, the paths in the two
explainer files must be changed to match. SVG for plots (in `figures/`, both languages, like the
existing ones), JPG for photographs (in `images/`).

| File | What it must show (all values recomputed; nothing drawn from memory) |
|---|---|
| `f10_partitions_scale.svg` | Left: $\log_{10}p(n)$ for $n\le1000$ with the 1918 formula; mark $p(300)=9253082936723602$. Right: absolute error of Rademacher's series with 1, 2, 3, 5 terms at $n=100,200,300$ (values in explainer 3). |
| `f11_tau_deligne.svg` | $\tau(p)/(2p^{11/2})$ for the 430 primes $p\le3000$, band $\pm1$; max 0.959 at $p=103$. |
| `f12_pi_series_speed.svg` | Correct digits of $\pi$ against number of terms: Leibniz (3 digits at 1000 terms), Ramanujan 1914 (7.98 digits/term), Chudnovsky (14.18 digits/term). |
| `f13_hawking_real.svg` | $T_H(M)$ log-log, marks: Moon, Earth, Sun, 62 $M_\odot$ (GW150914 remnant), Sgr A* ($4.0\times10^6\,M_\odot$), M87* ($6.5\times10^9\,M_\odot$); horizontal line $T=2.7255$ K; crossing at $4.5\times10^{22}$ kg. |
| `f14_entropy_real.svg` | $S/k_B=4\pi GM^2/(\hbar c)$ log-log (slope 2), same marks as f13 (values in explainer 6). |
| `f15_cmb_planck.svg` | Planck brightness at 2.7255 K vs frequency, peak 160 GHz, area shaded; label $\int x^3/(e^x-1)\,dx=\pi^4/15$. |
| `f16_casimir_force.svg` | $P=\pi^2\hbar c/(240 d^4)$ for $d$ from 10 nm to 10 µm, log-log, slope $-4$; shaded ranges 0.6–6 µm (Lamoreaux 1997) and 0.1–0.9 µm (Mohideen–Roy 1998). No invented data points. |
| `f17_crank_mod5.svg` | Left: histogram of the crank of the 30 partitions of 9 (values $-9..9$; counts listed below). Right: residues mod 5, five bars of height 6. |
| `f18_mock_theta_growth.svg` | $|a(n)|$ of $f(q)$ for $n\le200$ (log axis, colour by sign), the Dragonette–Andrews formula, and $\sqrt{p(n)}$. |
| `f19_rogers_ramanujan.svg` | Left: counts of partitions with parts differing by $\ge2$ and into parts $\equiv\pm1$ (5), $n\le100$ (identical, 74040 at $n=100$). Right: partial sums of $\sum q^{n^2}/(q;q)_n$ at $q=0.5$ toward 2.172668750849663656. |
| `f20_congruences_mod5.svg` | Grid of $p(n)\bmod5$, $n=0..99$, rows of five; column $n\equiv4$ all zero. |
| `f21_concept_map.svg` | Concept map: $q$-counting -> partitions, $\eta$ -> modular forms, 24 -> $\Delta,\tau$; Bernoulli -> $\zeta(-1),\zeta(-3)$ -> Casimir, string zero-point; modular invariance -> Cardy -> entropy; $\zeta(4)$ -> radiation; RR and mock theta as side branches. Solid arrows for tagged statements, dashed for interpretations. |
| `f22_ledger_summary.svg` | Bar or waffle of 1514 ledger entries: 812 verified, 35 mismatches (26 slips, 9 open), 667 not power-series identities. |
| `f23_notebook_page.svg` | One annotated notebook page (suggest page 58, the crank page, as in Appendix F.3): photo crop, callouts transcription -> ledger id -> 60-term test -> Lean theorem. |
| `images/cmb.jpg`, `m87.jpg`, `sgra.jpg`, `gw150914.jpg`, `trinity.jpg` | Public images; credit and licence in the figure manifest; the captions say "credit in the file's metadata", replace by the actual credit line. |

Crank counts for the 30 partitions of 9, by crank value from $-9$ to $9$: $-9{:}1$, $-7{:}1$, $-6{:}1$, $-5{:}2$, $-4{:}1$, $-3{:}3$, $-2{:}2$, $-1{:}3$, $0{:}2$, $1{:}3$, $2{:}2$, $3{:}3$, $4{:}1$, $5{:}2$, $6{:}1$, $7{:}1$, $9{:}1$ (value $\pm8$ does not occur; sum 30; computed).

Images prepared by the plan but not used by an explainer: `ramanujan_1913`, `hardy`, `kumbakonam`, `namakkal` (for Chapter 1 and the Prelude; the integrator decides).

## Markers for the integrator

`<!-- LEAN-NEW -->` appears in explainers 4 (congruence mod 5, `PartitionMod5`), 7 (Cardy; only if relevant),
13 (Rogers–Ramanujan theorem) and 15 (residue tables of p(n), `PartitionResidues`, notebook pages 87-89).
Replace each by one or two sentences naming the new theorems, with the tag and what is not claimed, and
adjust the sentence just before the marker ("is not covered by the Lean statements above"). Update
Chapter 11 projects 3 to 5 and Appendix F.4 accordingly.

## Bibliography keys to add to `dualscale/refs/bib/dualscale.bib` (cited in words, no key yet)

Lamoreaux 1997 (PRL 78, 5); Mohideen and Roy 1998 (PRL 81, 4549); Fixsen and Mather 2002 (ApJ 581, 817);
Fixsen et al. 1996 (ApJ 473, 576); EHT Collaboration 2019 (ApJL 875, L1) and 2022 (ApJL 930, L12);
Abbott et al. (LIGO and Virgo) 2016 (PRL 116, 061102); Isi, Farr, Giesler, Scheel, Teukolsky 2021
(PRL 127, 011103); Dyson 1944; Andrews and Garvan 1988 (key `AndrewsGarvan1988` already cited in
MATHEMATICS.md); Dragonette 1952; Andrews 1966; Barnet-Lamb, Geraghty, Harris, Taylor 2011; Borwein and Borwein 1987;
Chudnovsky and Chudnovsky 1988; Rogers 1894; Schur 1917; Mordell 1917. Bibliographic details here are from
memory and must be confirmed before they go into the bib file (rule R4).
