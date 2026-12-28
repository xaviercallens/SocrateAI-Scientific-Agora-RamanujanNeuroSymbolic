ACCEPT WITH NOTES

## 1. Verdict

`ACCEPT WITH NOTES`

(Independent cross-family review of commit `607f3bc` on branch `docs/h45-dossier-round10` against `main` `295c771`; reviewer model family: Google Gemini, `Gemini Carbon (High)` via `agy`; producer: Claude, Anthropic. Every Lean declaration, axiom ledger, main theorem, and written proof—both for `H45` in `DOSSIER.md` / `c09_mock.tex` and for the cubic/hexagonal stacking inequalities in `c09b_empilements.tex`—is mathematically valid, `build_book.py --root .` finishes with `0 problem(s)`, and there are zero novelty overclaims. However, we found four concrete errors—an incomplete equality condition in `c09b_empilements.tex`, a missing `m ≥ 1` hypothesis on the `E8` charged sum `B(m)`, stale statements in `hypothesis_h45/README.md` contradicting CI and `REGISTER.md`, and a missing bibliography `note` on `Hickerson1988b` violating Chapter 1's reading rule—plus a direct answer from Bringmann–Kane (2010) to Question 1 of `DOSSIER.md`, several localized imprecisions, and one ungrammatical English-to-French calque that should be fixed before sending the dossier and publishing v1.1 of the book.)

---

## 2. Findings

1. **`docs/book/parcours/chapitres/c09b_empilements.tex`, lines 32–38**
   - **Quoted sentence:** `"Soient $s$ un mot cyclique quelconque sur $\{A,B,C\}$ et $0<x<1$. Alors \[ \sum_{k\ge1}\bigl(\rho_k(s)-[3\mid k]\bigr)\,x^{k^2}\;\ge\;0, \] avec égalité exactement quand $s$ est une répétition de $ABC$ ou de $ACB$. Si de plus deux couches voisines sont toujours dans des positions différentes, alors $\sum_{k\ge1}\bigl(\rho_k(s)-[2\mid k]\bigr)\,x^{k^2}\le0$, avec égalité exactement pour la répétition de $AB$."`
   - **What is wrong:** Because `s` is declared as an arbitrary cyclic word over `{A, B, C}` (not quotiented by `S_3` letter permutations—as shown by distinguishing `ABC` and `ACB` in the first sentence), `"avec égalité exactement pour la répétition de AB"` in the second sentence is **false**: equality (`= 0`) also holds for every repetition of **`BC`** or **`AC`** (e.g. `BC`, `ACAC`, `BCBC`), which are cyclic words over `{A, B, C}` whose neighboring layers always differ (`\rho_1(s) = 0`) and which satisfy `\rho_k(s) = [2 \mid k]` for all `k` (matching the proof's own conclusion `s_{i+2} = s_i` on line 70). Also `"la répétition"` (singular) should be `"une répétition de AB, de BC ou de AC"` (since `AB`, `ABAB`, `ABABAB`, ... have distinct periods/lengths `2, 4, 6, ...`).
   - **Evidence:** `python3 -I /mnt/data/xdev-cache/agora-wt/agy-review-h45-book-out/step5_check_c09b.py` (`step5_output.json`): among all cyclic words of length `1 ≤ L ≤ 10` over `{A, B, C}` with `\rho_1(s) = 0`, 15 minimal cyclic rotations evaluate to `0`: `["AB", "AC", "BC", "ABAB", "ACAC", "BCBC", "ABABAB", "ACACAC", "BCBCBC", "ABABABAB", "ACACACAC", "BCBCBCBC", "ABABABABAB", "ACACACACAC", "BCBCBCBCBC"]` (10 counterexamples to `AB`-only).
   - **Severity:** error

2. **`docs/book/parcours/chapitres/c09b_empilements.tex`, lines 100–106**
   - **Quoted sentence:** `"Avec la racine $v=(1,1,0,\dots,0)$, posons $B(m)=\sum_{x\in E_8,\ \|x\|^2=2m}(-1)^{\ps xv}$. Par énumération de $E_8$ pour $m\le10$, puis par les séries thêta pour $m\le2000$ (\TourDixCasEhuit{} cas en tout), \[ B(m)=16\,\sigma_3(m)-288\,\sigma_3(m/2)+512\,\sigma_3(m/4), \] où $\sigma_3(n)$ est la somme des cubes des diviseurs de $n$ (et $0$ si $n$ n'est pas entier) (H119). Pour tout $m$, cela découlerait de l'absence de forme parabolique de poids 4 pour $\Gamma_0(4)$..."`
   - **What is wrong:** The condition **`m ≥ 1`** is omitted throughout (`m ≤ 10`, `m ≤ 2000`, `Pour tout m`). At `m = 0`, `x = 0` is the unique vector of norm `0` in `E_8`, so `B(0) = (-1)^0 = 1`, whereas `\sigma_3(0)` is undefined (every integer divides `0`) or `0` (giving `0 ≠ 1`). Moreover, `\TourDixCasEhuit = 2 010` (`10 + 2000`) counts `1 ≤ m ≤ 10` plus `1 ≤ m ≤ 2000`, which `H119.json` line 20 explicitly restricts to `"1 <= m <= 10"`.
   - **Evidence:** `python3 -I /mnt/data/xdev-cache/agora-wt/agy-review-h45-book-out/step5_check_c09b.py` (`step5_output.json`): direct enumeration of `E_8` gives `B(0..5) = [1, 16, -144, 448, -912, 2016]`, agreeing with `16 σ_3(m) - 288 σ_3(m/2) + 512 σ_3(m/4)` for `1 ≤ m ≤ 5` and disagreeing at `m = 0`; `docs/elenchus/autoresearch/results/H119.json` line 20 (`"for 1 <= m <= 10"`).
   - **Severity:** error

3. **`docs/elenchus/autoresearch/hypothesis_h45/README.md`, lines 154–156 (and line 166)**
   - **Quoted sentence:** `"- The workflow `lean-autoresearch` does not build the new file: adding it is a change to a file of the main branch, left to the integration.\n- The register row of H45 and the note `deep/H45.md` still say that the lists are not in Lean."`
   - **What is wrong:** `hypothesis_h45/README.md` (which commit `607f3bc` edited on lines 103–105 and which `DOSSIER.md` line 144 cites as `"README.md (the full account)"`) directly contradicts `DOSSIER.md`, the book, `REGISTER.md`, `deep/H45.md`, and CI:
     1. `.github/workflows/lean_autoresearch.yml` (line 17) **does** build `H45Complete.lean` (as stated in `DOSSIER.md` line 86, `c09_mock.tex` line 111, `c10_verification.tex` line 32, and `deep/H45.md` line 40).
     2. Both `docs/elenchus/autoresearch/REGISTER.md` (lines 16, 125, 258) and `docs/elenchus/autoresearch/deep/H45.md` (line 5 and Section 7, lines 30–41) **have already been updated** to state that the lists of equalities and zeros are proved in Lean (`H45Complete.lean`). (In addition, the `## Files` table on line 166 lists the scripts of the folder without `DOSSIER.md` or `rank_check.py`.)
   - **Evidence:** `grep -n "H45Complete" .github/workflows/lean_autoresearch.yml docs/elenchus/autoresearch/REGISTER.md docs/elenchus/autoresearch/deep/H45.md` returns matches at `lean_autoresearch.yml:17,45,107,183,246`, `REGISTER.md:16,125,258`, and `deep/H45.md:31`.
   - **Severity:** error

4. **`docs/book/parcours/chapitres/c01_parcours.tex`, lines 54–55 vs `c09_mock.tex`, lines 36–38 and `dualscale/refs/bib/dualscale.bib`, line 780**
   - **Quoted sentence:** `c01_parcours.tex` lines 54–55: `"Quand une référence de la bibliographie porte une note, celle-ci dit si le texte a été ouvert pour ce travail ; une référence sans note ne l'a pas été."` vs `c09_mock.tex` lines 36–38: `"Une seconde recherche, le 28 décembre 2026 ... a lu en partie l'article de Hickerson sur l'ordre 7 \citep{Hickerson1988b}"`.
   - **What is wrong:** In `dualscale/refs/bib/dualscale.bib` (line 780) and the compiled book bibliography (`main.pdf` p. 40, reference `[7]`), `Hickerson1988b` has **no `note` field**. By the explicit reading rule in Chapter 1 (`"une référence sans note ne l'a pas été"`), this tells the reader that Hickerson (1988) was **not opened**, contradicting Chapter 9 (`"a lu en partie l'article de Hickerson"`) and `DOSSIER.md` line 106 (`"scan, pp. 661–663 and 675–677"`).
   - **Evidence:** `pdftotext docs/book/parcours/main.pdf - | grep -A 2 "\[7\] D. Hickerson"` prints `[7] D. Hickerson. On the seventh order mock theta functions. Invent. Math., 94 :661–677, 1988.` with no note.
   - **Severity:** error

5. **`docs/book/parcours/chapitres/c09b_empilements.tex`, lines 93–94**
   - **Quoted sentence:** `"Le résultat publié le plus proche est celui de Bétermin et Petrache \citep{BeterminPetrache2017} ; s'il contient l'énoncé ci-dessus n'a pas été établi."`
   - **What is wrong:** Ungrammatical English-to-French syntactic calque (*"whether it contains the statement above has not been established"*). In French, an indirect interrogative clause introduced by `si` (`s'il contient...`) cannot serve directly as the grammatical subject of a verb (`*s'il contient ... n'a pas été établi`). Write e.g. `"il n'a pas été établi s'il contient l'énoncé ci-dessus"` or `"on n'a pas établi s'il contient l'énoncé ci-dessus"`.
   - **Evidence:** Standard French grammar (an indirect interrogative clause introduced by *si* requires an impersonal *il* or an explicit governing noun/verb such as *la question de savoir si...*).
   - **Severity:** error

6. **`docs/elenchus/autoresearch/hypothesis_h45/DOSSIER.md`, lines 118–124 and 137–138 (also `c09_mock.tex` lines 41–42 and `c11_ouvert.tex` lines 29–31)**
   - **Quoted sentence:** `"Not read (a human reader is asked to check the first three): ... Bringmann and Kane, *Inequalities for differences of Dyson's rank for all odd moduli*, Math. Res. Lett. 17 (2010), on signs of `N(a, 7, n) − N(b, 7, n)` ... Parts 2–5, the complete finite description, were not found."` (and Question 1, lines 137–138: `"Is the statement, or the rank form `N(0,7,7m) ≥ N(2,7,7m)` with its zero set, known (in Andrews 1985 or 2009, in Bringmann–Kane 2010, or elsewhere)?"`).
   - **What is wrong / prior art found:** Bringmann and Kane (2010) is openly accessible on K. Bringmann's University of Cologne homepage (`http://www.mi.uni-koeln.de/Bringmann/rankinequalitiesMRL.pdf`) and **already proves the Dyson-rank form of Parts 4 and 5** (via the circle method and Magma/Maple checks, without citing Hickerson's 1988 seventh-order paper or elementary `q`-series):
     - **Theorem 1.1(2) (p. 10003) and Appendix Table 2 (p. 10014):** For `(a, b, d) = (0, 2, 0)` (and `(0, 3, 0)`), `N(0, 7, 7m) − N(2, 7, 7m) > 0` holds for all `n = 7m` except `n ∈ {14, 42}`, i.e. **`m ∈ {2, 6}`** (where equality holds: **Part 4**).
     - **Theorem 1.1(2) and Appendix Table 2:** For `(a, b, d) = (2, 3, 6)` (`n = 7m − 1`, `m ≥ 1`) and `(1, 2, 2)` (`n = 7m + 2`, `m ≥ 0`), `N(2, 7, 7m − 1) − N(3, 7, 7m − 1) > 0` and `N(1, 7, 7m + 2) − N(2, 7, 7m + 2) > 0` hold with **no exceptions** (omitted from Table 2 because their exception sets are empty: **Part 5**).
     - By contrast, Bringmann and Kane (2010) only compare `N(a, 7, n)` vs `N(b, 7, n)` at the **same** `n`; **Parts 1, 2, and 3** (`a0(m) ≤ a1(m) ≤ a2(m)` comparing rank differences across `7m`, `7m − 1`, and `7m + 2`, and the equality sets `{1, 3, 5, 7, 11}` and `{1, 3, 4, 7, 9, 13}`) do **not** appear in Bringmann–Kane (2010) or anywhere else found. Updating `DOSSIER.md` and the book with this citation answers Question 1 for Bringmann–Kane (2010) and highlights that `H45` gives a 5-line elementary / Lean proof of `{14, 42}` where Bringmann–Kane used the circle method + Magma/Maple.
   - **Evidence:** `curl -fsSL "http://www.mi.uni-koeln.de/Bringmann/rankinequalitiesMRL.pdf"` (`/mnt/data/xdev-cache/agora-wt/agy-review-h45-book-out/lit/rankinequalitiesMRL.txt`, Theorem 1.1(2) on p. 10003 and Table 2 on p. 10014: `(0, 2, 0) -> {14, 42}`).
   - **Severity:** imprecision

7. **`docs/elenchus/autoresearch/hypothesis_h45/DOSSIER.md`, line 111**
   - **Quoted sentence:** `"| OEIS A053275–A053277 | pages | First terms; A053275 recalls the rank form of `F0`. Nothing on order or zeros. |"`
   - **What is wrong:**
     1. Not only `A053275`, but **all three** OEIS entries (`A053275`, `A053276`, `A053277`, all authored by Dean Hickerson on Dec 19, 1999) explicitly state Hickerson's Dyson-rank difference formula in their `%F` lines (`7n` ranks `0` vs `2` mod `7`; `7n-1` ranks `2` vs `3` mod `7`; `7n+2` ranks `1` vs `2` mod `7`).
     2. All three OEIS entries also display the explicit leading-term asymptotics `a(n) ~ sin(k*Pi/7) * exp(Pi*sqrt(2*n/21)) / sqrt(7*n/2)` for `k = 1, 2, 3` (added by Vaclav Kotesovec, Jun 15, 2019), differing only by `sin(π/7) < sin(2π/7) < sin(3π/7)` (giving limiting ratios `sin(π/7)/sin(3π/7) ≈ 0.4450` and `sin(2π/7)/sin(3π/7) ≈ 0.8019`, which directly explain the `m = 3000` empirical ratios `0.4439` and `0.7990` on line 108).
   - **Evidence:** `curl -fsSL "https://oeis.org/search?q=id:A053275%7Cid:A053276%7Cid:A053277&fmt=text"` (saved to `/mnt/data/xdev-cache/agora-wt/agy-review-h45-book-out/oeis_A053275_7.txt`).
   - **Severity:** imprecision

8. **`docs/elenchus/autoresearch/hypothesis_h45/DOSSIER.md`, lines 52–54**
   - **Quoted sentence:** `"Hence `F1 − F0 = Σ_{n≥1} q^(n²+n) / (q^(n+1); q)_n` and, up to the constant term, `F2 − F1 = Σ_{n≥1} q^(n²+n) / (q^(n+2); q)_n`."`
   - **What is wrong:** Section 1 (line 12) defines `F1(q) = Σ_{n≥1} q^(n²) / (q^n; q)_n` (constant term `0`), while `F0(q)` and `F2(q)` have constant term `1`. Under Section 1's definition of `F1`, **`F1 − F0` also differs by a constant term** (`[q^0](F1 − F0) = −1 ≠ 0`, whereas `Σ_{n≥1} q^(n²+n) / (q^(n+1); q)_n` has constant term `0`). Conversely, under the Lean file's convention (`F1` starting at `n = 0` with constant term `1`), **neither** `F1 − F0` **nor** `F2 − F1` has a constant-term discrepancy (`[q^0](F2 − F1_lean) = 1 − 1 = 0`). Qualifying only `F2 − F1` with `"up to the constant term"` is inconsistent at `q^0` (though both hold for all `m ≥ 1`, so the proof for `m ≥ 1` is valid).
   - **Evidence:** `python3 -I /mnt/data/xdev-cache/agora-wt/agy-review-h45-book-out/step1_check_dossier.py` (`step1_output.json`): `a1(0) - a0(0) = -1`, `a2(0) - a1(0) = +1`, `a1_lean(0) - a0(0) = 0`, `a2(0) - a1_lean(0) = 0`.
   - **Severity:** imprecision

9. **`docs/elenchus/autoresearch/hypothesis_h45/DOSSIER.md`, line 43**
   - **Quoted sentence:** `"Through them, the statement says for instance `N(0, 7, 14) = N(2, 7, 14)` and `N(0, 7, 42) = N(2, 7, 42)`, and part 1 compares rank counts at `7m` and `7m − 1`."`
   - **What is wrong:** Part 1 (line 17) is `a0(m) ≤ a1(m) ≤ a2(m)`, which through lines 36–38 compares rank differences at `7m`, `7m − 1`, **and `7m + 2`**, not only `7m` and `7m − 1`.
   - **Evidence:** `DOSSIER.md` lines 17 and 36–38 (`a2(m) = N(1, 7, 7m + 2) − N(2, 7, 7m + 2)`).
   - **Severity:** imprecision

10. **`docs/book/parcours/chapitres/c01_parcours.tex`, lines 47–62 vs `docs/book/parcours/main.tex`, line 56**
    - **Quoted sentence:** `"On y trouve quatre sortes d'affirmations, et il vaut mieux ne pas les confondre."` (listing only `Théorème, proposition, lemme.`, `Énoncé classique (non formalisé ici).`, `Calcul exact.`, and `Ce qui manque.`).
    - **What is wrong:** Commit `607f3bc` added a fifth environment `\newtheorem{papier}[theoreme]{Énoncé démontré sur le papier (pas en Lean)}` in `main.tex` line 56 (used in Chapter 10, `c09b_empilements.tex`), without updating `Comment lire ce livre` in Chapter 1 to include it.
    - **Evidence:** `docs/book/parcours/main.tex` line 56 vs `docs/book/parcours/chapitres/c01_parcours.tex` lines 47–62.
    - **Severity:** imprecision

11. **`docs/book/parcours/zenodo.json`, lines 12 and 27**
    - **Quoted sentence:** `"Un parcours en onze chapitres ... Deux détours : les 240 racines de E_8 ... ; trois fonctions mock thêta d'ordre 7 ..."` and `"version": "1.0"`.
    - **What is wrong:** With the addition of `c09b_empilements.tex` (`Chapitre 10 : Troisième détour : empiler des couches`), the book now has **twelve** chapters (`1`–`12` in the Table of Contents, plus Appendices `A` and `B`) and **three** detours (`c01_parcours.tex` lines 13 and 40 were updated to `"trois détours"`, while `zenodo.json` still describes v1.0). (Also line 12 says `"modulo 691 et au-delà"`, whereas Chapter 2 of the book only covers `modulo 691`.)
    - **Evidence:** `docs/book/parcours/zenodo.json` lines 12, 27 vs `pdftotext docs/book/parcours/main.pdf -` Table of Contents (pp. ii–iii, Chapters 1–12).
    - **Severity:** imprecision

12. **`docs/book/parcours/chapitres/c09b_empilements.tex`, lines 80–89**
    - **Quoted sentence:** `"pour les \TourDixClassesTrois{} classes de mots de longueur au plus 10 sur trois lettres..."`, `"le nombre de paires d'atomes à distance donnée suit une formule où intervient $\rho_k(s)$, vérifiée dans \TourDixPaires{} cas ; le couplage entre couches devient la fonction thêta cubique $b(q)=\prod_j(1-q^j)^3/(1-q^{3j})$..."`, and `"parmi \TourDixClassesQuatre{} classes de mots"`.
    - **What is wrong:** Two minor imprecisions in `\section{Ce que la machine a vérifié}`:
      1. `"classes de mots"` is never defined: `888` and `2 000` are specifically the numbers of **`(L, \rho_0, \dots, \rho_{L-1})` autocorrelation classes** per length `1 ≤ L ≤ 10` (`859` distinct infinite-sequence autocorrelation functions for 3 letters), not cyclic words or `S_k`-renaming classes.
      2. For `H131`, the machine check (`1 159` cases) only tested 6 specific words and `e ≤ 60` (`H131.json` line 25: `"Not shown by computation: all e, all words (a class-counting argument gives them, not machine-checked)"`), whereas `"devient la fonction thêta cubique ... Le même énoncé ordonne alors..."` states the general reduction without mentioning that all-words/all-`e` relies on an unformalized hand argument plus Borwein–Borwein's identity.
    - **Evidence:** `H131.json` line 25, `H132.json` line 44, `H135.json` line 42, and `step5_check_c09b.py` (`autocorr_classes_3_with_L = 888`, `autocorr_classes_4_with_L = 2000`).
    - **Severity:** imprecision

13. **`docs/book/parcours/chapitres/c09b_empilements.tex`, lines 4–5 and 7**
    - **Quoted sentence:** `"... qui calcule en nombres flottants des sommes de réseaux avec des charges et des énergies d'empilement ... que ce laboratoire avait obtenus en flottants."`
    - **What is wrong:** Awkward phrasing and ambiguous coordination in French: `"en nombres flottants"` is a calque of *"in floating-point numbers"* (idiomatic French: `"en virgule flottante"` or `"en arithmétique flottante"`), and `"des sommes de réseaux avec des charges et des énergies d'empilement"` grammatically attaches `"et des énergies d'empilement"` to `"avec"` rather than to `"calcule"` (clearer: `"qui calcule, en virgule flottante, des sommes sur des réseaux avec charges ainsi que des énergies d'empilement"`).
    - **Evidence:** French mathematical usage (`virgule flottante`) and syntactic grouping of `avec [A] et [B]`.
    - **Severity:** style

14. **`docs/book/parcours/chapitres/c09b_empilements.tex`, lines 86–87**
    - **Quoted sentence:** `"Le même énoncé ordonne alors les empilements rhomboédrique $ABC$ et de Bernal $AB$."`
    - **What is wrong:** Asymmetric coordination of a singular adjective (`rhomboédrique`) and a prepositional complement (`de Bernal`) under plural `"les empilements"`. More natural French: `"l'empilement rhomboédrique $ABC$ et l'empilement de Bernal $AB$"`.
    - **Evidence:** `c09b_empilements.tex` lines 86–87.
    - **Severity:** style

15. **`docs/book/parcours/chapitres/c09_mock.tex`, lines 36–39**
    - **Quoted sentence:** `"Une seconde recherche, le 28 décembre 2026, faite pour un dossier destiné à un lecteur humain (\code{hypothesis\_h45/DOSSIER.md} dans le dépôt), a lu en partie l'article de Hickerson sur l'ordre 7 \citep{Hickerson1988b}, celui de Garvan de 2019 et les notices de zbMATH : rien non plus. Elle a trouvé une autre lecture des trois fonctions..."`
    - **What is wrong:** Awkward personification of `"Une seconde recherche"` as the subject of `"a lu"` (`*une recherche a lu l'article`). Better French: `"Lors d'une seconde recherche, le 28 décembre 2026 ..., on a lu en partie l'article de Hickerson..."`.
    - **Evidence:** `c09_mock.tex` lines 36–39.
    - **Severity:** style

16. **`docs/book/parcours/main.tex`, line 106 (with `dualscale/refs/bib/dualscale.bib` line 83, rendered in `main.pdf` pp. 40–41)**
    - **Quoted sentence:** `"[2] L. Bétermin and M. Petrache. Dimension reduction techniques for the minimization of theta functions on lattices. J. Math. Phys., 58, 2017. arXiv :1607.08716. Pages 1 to 3, 13, 17 and 19 of the arXiv version were read on 27 December 2026 (H103)."`
    - **What is wrong:** Because `main.tex` uses `\bibliographystyle{plainnat}` directly on `dualscale.bib`, the newly cited reference `[2]` (along with `[6], [8], [9], [10], [13], [14], [15]`) prints English editorial notes (`"Pages 1 to 3 ... were read..."`) and English BibTeX connectors (`and`, `editor`, `pages`, `volume ... of`) inside a French book (whereas `[12]` from `parcours.bib` has its note in French: `"Lu en entier le 27 décembre 2026..."`).
    - **Evidence:** `pdftotext docs/book/parcours/main.pdf - | tail -n 60`.
    - **Severity:** style

---

## 3. What was checked and how

1. **Step 1 (`DOSSIER.md` numbers, lists, first values, and independent recomputation):**
   - Wrote and ran `/mnt/data/xdev-cache/agora-wt/agy-review-h45-book-out/step1_check_dossier.py` (`step1_output.json`), computing `a0(m)`, `a1(m)` (both `n ≥ 1` and Lean `n ≥ 0`), and `a2(m)` up to `m = 200` by two independent methods (memoized interval-partition recursion and explicit Pochhammer polynomial inversion modulo `q^(M+1)`) and up to `m = 3000` by polynomial inversion.
   - Confirmed both methods agree identically for `0 ≤ m ≤ 200`, verified parts 1–5 of Section 1 on `1 ≤ m ≤ 200` and `1 ≤ m ≤ 3000`, `m = 0` values, first values `m = 0..12`, difference series `F1 − F0` and `F2 − F1` (catching Finding 8 at `q^0`), semigroup complement lists `{1, 2, 5}` and `{1, 2, 3, 6, 7, 11}`, ratios at `m = 3000` (`0.4439`, `0.7990`), and all counts in `RESULTS.md` and `outputs/` (`43` theorems/lemmas in `H45_COMPLETE_AXIOMS.txt`, `25` refused mutants + `1` control in `mutants_output.jsonl`, `20` OEIS terms, `m = 2000` and `m = 80` windows in `h45_exact_output.jsonl`, Lean `v4.34.0-rc2`).
2. **Step 2 (Dyson rank form, Hickerson 1988 Theorem 5.0, and OEIS `A053275`–`A053277`):**
   - Wrote and ran `/mnt/data/xdev-cache/agora-wt/agy-review-h45-book-out/step2_rank_check.py` (`step2_output.json`), computing `N(r, 7, n)` purely combinatorially without `R(z; q)`: (a) direct enumeration of all partitions up to `n = 60` (`p(60) = 966,467`), computing `largest_part − num_parts (mod 7)` on every partition; (b) combinatorial largest-part-minus-length DP up to `n = 422` (`m = 60`). Both agree on `0 ≤ n ≤ 60` and confirm all three rank identities for `0 ≤ m ≤ 60` (`m ≥ 1` for `a1`), including `N(0, 7, 14) = N(2, 7, 14) = 19` and `N(0, 7, 42) = N(2, 7, 42) = 7596`.
   - Downloaded and read the GDZ journal scan of Hickerson, *Invent. Math.* 94 (1988), pp. 661–662 and 675–677 (`hickerson_p661.jpg`–`hickerson_p677.jpg`), confirming definitions `(0.5)`–`(0.7)` and Theorem 5.0 (`F0 = R_{0,2}(0,7) = R_{0,3}(0,7)`, `F1 = q R_{2,3}(6,7)`, `F2 = R_{1,2}(2,7)`).
   - Fetched official plain-text OEIS records `A053275`–`A053277` (`oeis_A053275_7.txt`); found Finding 7.
3. **Step 3 (Mathematical proof in `DOSSIER.md` & `c09_mock.tex`, and Lean audit):**
   - Checked every algebraic identity, support condition, and numerical-semigroup case in `DOSSIER.md` Section 2 and `c09_mock.tex` Section 3 (in `c09_mock.tex`, `F1` starts at `n = 0` on line 7, so both difference identities hold even at `m = 0`).
   - Read `H45.lean` (201 lines), `H45Complete.lean` (462 lines), `H45CompleteAudit.lean`, `H45_COMPLETE_AXIOMS.txt`, and `dualscale/ci/h45_complete_audit.py` in full; verified every named declaration exists, `h45_complete` matches `DOSSIER.md` lines 73–77 verbatim, `P, Q, T0, T1, T2, a0, a1, a2` and `m = 0` conventions (`a1_zero`, `a1_eq_sum_succ`) are accurately described (`P 0` is never referenced), and ran `h45_complete_audit.py --check`, `check_axioms.py`, and `grep` for forbidden keywords (`sorry`, `admit`, `axiom`, `native_decide`, `unsafe`, `extern`, `implemented_by`): `PASS`, 43 entries, standard axioms only.
4. **Step 4 (Literature table and independent prior-art search):**
   - Verified reachable sources in `DOSSIER.md` Section 4 (`step4_inspect_lit.py`, `step4b_rank_lit.py`, `lit/`): Hickerson (1988) scan; Garvan `arXiv:1907.04803` full text (`f0(25n+8) = f2(n)`); Andersen–Anderson `arXiv:2509.02777` full text (Theorem 1.3); Sharma (2025) metadata/abstract; OEIS `A053275`–`A053277`; zbMATH Open API query `"seventh order mock theta"` (confirmed 17 records, 11 open reviews + 6 license-hidden); Andrews–Dixit–Yee `arXiv:1502.06860` & Ballantine et al. `arXiv:2202.03329` full texts; GitHub `Skyelabz210/Theory-of-the-One` `formal/universal/MockThetaSeventh.lean` (182 lines, `f1_summand_eq_f2_shift`, no inequality or zeros).
   - Searched arXiv, zbMATH, author homepages, and the web for `a0 ≤ a1 ≤ a2`, equality sets, zeros `{2, 6}`, and `N(0, 7, 7m) ≥ N(2, 7, 7m)`: downloaded Garvan (1988 `urbana.pdf`), Bringmann–Pandey (`arXiv:2308.02327`), and Bringmann–Kane (2010 `rankinequalitiesMRL.pdf`), discovering Finding 6 (Parts 4 & 5 in rank form are in Bringmann–Kane 2010 Theorem 1.1(2) & Table 2; Parts 1–3 were not found anywhere).
5. **Step 5 (Book build, `c09b_empilements.tex` proof & numerical test, `E8` enumeration, `H1xx.json`):**
   - Ran `taskset -c 2,3 nice -n 19 python3 -I docs/book/parcours/build_book.py --root .` (`build_book: 0 problem(s)`) and read `pdftotext docs/book/parcours/main.pdf` (`book_main.txt`, 41 pages). Confirmed `git status --short` remained empty.
   - Checked the hand proof of `pa:empilement` step by step and tested it numerically across all `88,572` words of length `1 ≤ L ≤ 10` on `{A, B, C}` (`step5_check_c09b.py`, `step5_output.json`), catching Finding 1 (`BC`, `AC` equality cases); enumerated `E_8` vectors of norm `2m` for `0 ≤ m ≤ 5`, confirming `B(m)` for `1 ≤ m ≤ 5` and catching Finding 2 (`m = 0`); verified all Round 10 counts against `H110.json`–`H143.json`.
6. **Steps 6 & 7 (Overclaims, cross-document consistency, and French language):**
   - Compared `DOSSIER.md`, all changed/new book files, `ZENODO.md`, `zenodo.json`, `dualscale.bib`, `parcours.bib`, `hypothesis_h45/README.md`, `deep/H45.md`, `REGISTER.md`, and `.github/workflows/lean_autoresearch.yml` (Findings 3, 4, 10, 11, 12).
   - Reviewed French grammar, syntax, and style across all new and changed `.tex` files and the rendered PDF bibliography (Findings 5, 13, 14, 15, 16).

---

## 4. Not checked

- `lake build` and live Lean compilation/mutant re-execution (not run, per the prompt's resource rule: *"Do not run `lake build`; reading Lean sources and `grep` are enough"*).
- Paywalled or HTTP-403 full texts that could not be fetched openly without bypassing access restrictions: Shruti Sharma (2025) full PDF on `ias.ac.in` (HTTP 403; verified via metadata/abstract), G. E. Andrews (1985, *LMS Lecture Notes* 103), G. E. Andrews (1986, *Trans. AMS* 293, HTTP 403; zbMATH review read), F. G. Garvan (1988, *Trans. AMS* 305, HTTP 403; zbMATH review read), G. E. Andrews (2009, *Acta Math. Sin.* 25), G. E. Andrews (2014, *Ann. Comb.* 18), A. Selberg (1938), Andrews–Berndt *Ramanujan's Lost Notebook, Part V*, pages 664–674 of Hickerson (1988) (pp. 661–662 and 675–677 were read from GDZ scans), and the 6 license-restricted review texts among the 17 zbMATH records.
- Unchanged chapters of the book (`c02_tau.tex`–`c08_e8.tex` and `c12_annexes.tex`) beyond automated `build_book.py` checks and bibliography cross-checks, and files outside the review brief (`paper_principles/`, `paper_round8/`).
