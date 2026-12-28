ACCEPT WITH NOTES

## 1. Verdict

`ACCEPT WITH NOTES`

*(Independent cross-family review at commit `bbf9885` of `xaviercallens/SocrateAI-Scientific-Agora-RamanujanNeuroSymbolic`, reviewer model: Google Gemini Carbon (High). Every Lean declaration, axiom ledger, certified/exact computation, literature attribution, and written proof—including both previously unreviewed Round 9 proofs, Propositions 15 and 17—is mathematically sound, and there are zero novelty overclaims. However, several concrete manuscript, bibliography, convention-disclosure, count, and metadata errors listed below should be corrected before depositing version 1.2 on Zenodo.)*

---

## 2. Findings

### Errors (`severity: error`)

1. **Literal `(title not checked here)` placeholder titles in three new `dualscale.bib` entries (two printed in the compiled Zenodo PDF, contradicting `"PDF read"` notes)**
   - **File and line:** `dualscale/refs/bib/dualscale.bib:1419-1443` (copied into `generated/refs.bib` and rendered in `main.pdf` References `[13]` on p. 28 and `[26]` on p. 29).
   - **Quoted sentence:**
     - `dualscale.bib:1421` (`FaulhuberPetersen2026`): `title  = {{arXiv:2611.06278} (title not checked here)},`
     - `dualscale.bib:1430-1432` (`Waldherr2010`): `title  = {{arXiv:1003.4433} (title not checked here)},` followed by `note   = {arXiv:1003.4433. PDF read on 28 December 2026 for Theorem 1.1: the coefficients of $\omega(q)$ at $40n+27$ and $40n+35$ are divisible by 5, the part modulo 5 of H12.}`
     - `dualscale.bib:1439-1441` (`BaruahBegum2019`): `title  = {{arXiv:1908.07741} (title not checked here)},` followed by `note   = {arXiv:1908.07741. PDF read on 28 December 2026, pp. 2--3, for the identity (1.9) of L. Wang ...}`
   - **What is wrong:** Three of the seven new bibliography entries replace the paper's actual title with `(title not checked here)`. Two of them (`[13]` and `[26]`) print that literal placeholder string in the compiled PDF bibliography. Moreover, claiming `PDF read on 28 December 2026` (or `Abstract read on 28 December 2026`) while printing `(title not checked here)` is self-contradictory, since the title appears at the top of page 1 and above the abstract on arXiv.
   - **Evidence:** `pdftotext docs/elenchus/autoresearch/paper_principles/main.pdf - | grep -n "title not checked"` outputs:
     ```
     2660:[13] M. Faulhuber and P. Petersen. arXiv:2611.06278 (title not checked here), 2026.
     2703:[26] M. Waldherr. arXiv:1003.4433 (title not checked here), 2010. arXiv:1003.4433. PDF
     ```
     Verified actual titles on arXiv:
     - `arXiv:2611.06278`: M. Faulhuber and P. Petersen, *"Uniqueness of the hexagonal lattice's universal optimality"* (2026).
     - `arXiv:1003.4433`: M. Waldherr, *"On certain explicit congruences for mock theta functions"* (*Proc. Amer. Math. Soc.* 139(3) (2011), 865–879).
     - `arXiv:1908.07741`: N. D. Baruah and N. M. Begum, *"Generating functions and congruences for some partition functions related to mock theta functions"* (*Int. J. Number Theory* 16(2) (2020), 423–446).
   - **Severity:** error

2. **Undisclosed non-standard $n = 0$ convention for $F_1(q)$ in `h45_complete`, without which the printed theorem is false at $m = 0$ for Ramanujan's seventh-order mock theta function $\mathcal{F}_1(q)$**
   - **File and line:** `docs/elenchus/autoresearch/paper_principles/main.tex:210-213, 222` (PDF Section 2, p. 5) and `docs/elenchus/autoresearch/REGISTER.md:19, 258`.
   - **Quoted sentence:** `"A third module, \nolinkurl{H45Complete.lean}, settles the kept statement H45 for every $m$: with $a_0(m)$, $a_1(m)$, $a_2(m)$ the coefficients of $q^m$ in three seventh-order mock theta functions, $a_0 \le a_1 \le a_2$, with equality and zeros exactly at the values printed below."` followed immediately by `\leaninput{h45}` (`theorem h45_complete (m : ℕ)`).
   - **What is wrong:** `main.tex` does not write out the series defining $a_0, a_1, a_2$ and omits a non-standard convention that `H45Complete.lean:15-18` and `hypothesis_h45/README.md:45-52` explicitly warn about: `H45.lean:61,70` starts the sum for $F_1(q) = \sum_{n \ge 0} q^{n^2}/(q^n;q)_n$ at $n = 0$ (adding $+1$ to Ramanujan's standard seventh-order mock theta function $\mathcal{F}_1(q) = \sum_{n \ge 1} q^{n^2}/(q^n;q)_n$, OEIS A053276), so `a1 0 = 1`. Under the standard definition of Ramanujan's $\mathcal{F}_0, \mathcal{F}_1, \mathcal{F}_2$ (OEIS A053275–A053277), the constant terms are $a_0(0) = 1$, $a_1(0) = 0$, $a_2(0) = 1$, so four clauses of `h45_complete` fail at $m = 0$: $a_0(0) \le a_1(0)$, $1 \le a_1(0)$, $0 \in \{m : a_0(m) = a_1(m)\}$, and $0 \in \{m : a_1(m) = a_2(m)\}$. `REGISTER.md:19, 258` similarly states `for every m` without noting the $F_1(0) = 1$ convention.
   - **Evidence:** `sed -n '14,19p' dualscale/lean/DualScale/Elenchus/Autoresearch/H45Complete.lean` outputs:
     ```
     and `a0 m`, `a1 m`, `a2 m` are the coefficients of `q^m`. Convention: the sum for `F1` starts at `n = 0` here, with
     the term 1. The usual definition starts at `n = 1`; the two differ by the constant term only (`a1_eq_sum_succ`,
     `a1_zero`). So every statement below at `m ≥ 1` is a statement on the usual `F1`, and the statements at `m = 0`
     depend on the convention: with the usual one, `a1 0 = 0 < a0 0 = a2 0 = 1`.
     ```
   - **Severity:** error

3. **Wrong count of audited `lean-niemeier` names (`169` instead of `228`) and singular `"its own ledger"` in Table 5 caption, contradicting Table 5's own rows (`201` names)**
   - **File and line:** `docs/elenchus/autoresearch/paper_principles/main.tex:764-765` and `docs/elenchus/autoresearch/paper_principles/build_paper.py:403, 491` (rendered in PDF Table 5 caption, p. 24).
   - **Quoted sentence:** `"The workflow \lean{lean-niemeier} builds the package and compares the axioms of its \NNiemeier{} audited names with its own ledger."` (renders as `"compares the axioms of its 169 audited names with its own ledger."`).
   - **What is wrong:** `.github/workflows/lean_niemeier.yml` checks **two** ledgers in `dualscale/lean-niemeier/` (`AXIOMS.txt` with 169 entries and `ROOT_DESIGN_AXIOMS.txt` with 59 entries), auditing **228** names in total. Because `build_paper.py:403` reads only `AXIOMS.txt`, Table 5's caption claims the entire package has `169` audited names while the six files listed immediately above that caption in Table 5 already sum to `73 + 25 + 34 + 10 + 36 + 23 = 201` theorems and lemmas.
   - **Evidence:** `.github/workflows/lean_niemeier.yml:103-116` runs `check_axioms.py` on both `AXIOMS.txt` and `ROOT_DESIGN_AXIOMS.txt`; running `python3 /mnt/data/xdev-cache/agora-wt/agy-review-journal-v12-out/check_step1_numbers.py` gives:
     ```
     lean-niemeier/AXIOMS.txt            : entries=169, no_ax= 1, stray=0, non_std=[]
     lean-niemeier/ROOT_DESIGN_AXIOMS.txt: entries= 59, no_ax= 0, stray=0, non_std=[]
     ```
   - **Severity:** error

4. **Stale module count (`"Of the ten modules added since"` instead of fourteen) and omission of `Round9Kernels.lean` in Section 13**
   - **File and line:** `docs/elenchus/autoresearch/paper_principles/main.tex:847-860` (PDF Section 13 "Who checked what" -> "Machines", p. 25).
   - **Quoted sentence:** `"The ten modules of version~0.1 were built on the author's workstation on 27 December 2026 ... Of the ten modules added since, the six of O2, O5, O6 and O10 and the two of O6b were built there with \lean{lake} ... \nolinkurl{GenocchiCoefficient.lean} and \nolinkurl{PrinciplesOpenItems.lean} were compiled there file by file ... The three modules of version~1.2 were built there by the session that wrote them..."`
   - **What is wrong:** Since version 0.1 (10 modules), **fourteen** modules have been added to `lean-autoresearch` (`10 + 14 = 24`), not ten (`6 + 2 + 2 = 10` was the version 1.1 delta). Furthermore, the 21st module in Table 4, `Round9Kernels.lean` (20 declarations, ledger `ROUND9_KERNELS_AXIOMS.txt`), is omitted from the workstation build account.
   - **Evidence:** `.github/workflows/lean_autoresearch.yml:154-160` (`MODULES` lists 24 modules: 10 from v0.1 + 10 from v1.0/v1.1 + `Round9Kernels` + 3 from v1.2).
   - **Severity:** error

5. **Two internal contradictions at the end of `round9.tex` (`"Nothing of round 9 is in Lean"` vs `Round9Kernels` in Table 4; `"made before round 9"` vs Section 13)**
   - **File and line:** `docs/elenchus/autoresearch/paper_principles/round9.tex:344-346` (included at `main.tex:706`, rendered in PDF Section 8.7, p. 21).
   - **Quoted sentence:** `"No second model family has read any of it: the reading recorded in Section~\ref{sec:verif} was made before round~9 and does not cover it. Nothing of round~9 is in Lean."`
   - **What is wrong:** (a) While Propositions 15 and 17 as complete theorems are not in Lean, `Round9Kernels.lean` (`# Round 9: the elementary steps of two hand proofs`, 20 theorems and lemmas, ledger `ROUND9_KERNELS_AXIOMS.txt`) **is** in Lean and is listed on the very next page in Section 10 / Table 4; (b) the reading currently recorded in Section 13 (`verification.json`, commit `673291a`, version 1.1, evening of 27 December 2026) was made **after** Round 9 was merged, not before Round 9 (only the version 0.1 reading at `f07b163` predated Round 9, though none of the prior readings covered `round9.tex`).
   - **Evidence:** `head -n 13 dualscale/lean/DualScale/Elenchus/Autoresearch/Round9Kernels.lean`, `grep Round9Kernels docs/elenchus/autoresearch/paper_principles/generated/tables.tex` (`\lean{Round9Kernels} & 20 & KERNELS & none & \lean{e4994cf06fd8} \\`), and `docs/elenchus/autoresearch/paper_principles/verification.json:1-6`.
   - **Severity:** error

6. **Wrong round attribution for `143` hypotheses and `23` correction rows (`"with round 9"` instead of `"with rounds 9 and 10"`), with Round 10 absent from Section 2's narrative**
   - **File and line:** `docs/elenchus/autoresearch/paper_principles/main.tex:180-183` (PDF Section 2 "The journal", p. 4).
   - **Quoted sentence:** `"The hypotheses H1 to H88 were gathered in a register, and a file of corrections says, for each refuted one and for one discarded one, what holds instead (with round~9 the register holds \NHyp{} hypotheses and the file \NCorr{} rows: \NCorrNew{} point to a statement with a new identifier, \NCorrNone{} say that nothing replaced it)."` (renders as `"(with round 9 the register holds 143 hypotheses and the file 23 rows: 8 point to a statement with a new identifier, 3 say that nothing replaced it)"`).
   - **What is wrong:** With Round 9 (`H89`–`H109`, 21 hypotheses, 2 false), the register held **109** hypotheses and **21** correction rows. The totals **143** hypotheses and **23** correction rows include **Round 10** (`H110`–`H143`, 34 hypotheses, 2 false `H134` and `H143`), which appears in Table 1 (p. 3) and in the Abstract (`143 statements in 10 rounds`) without ever being mentioned in Section 2.
   - **Evidence:** `python3 /mnt/data/xdev-cache/agora-wt/agy-review-journal-v12-out/check_step1_numbers.py` outputs:
     ```
     Round  8: all= 1 ... | cum_all= 88 cum_false=18
     Round  9: all=21 ... | cum_all=109 cum_false=20
     Round 10: all=34 ... | cum_all=143 cum_false=22
     ```
     (plus `H86` discarded = 19, 21, and 23 rows in `CORRECTIONS.md`).
   - **Severity:** error

7. **Internal and cross-document contradiction in `PRINCIPLES.md` on O3 (`Genocchi in Lean` listed as `Open` / `B` in three tables, and proved in Lean at line 422 and in `main.tex`)**
   - **File and line:** `docs/elenchus/autoresearch/programme/PRINCIPLES.md:75, 233, 398` (vs `PRINCIPLES.md:422` and `main.tex:494-502, 815-816`).
   - **Quoted sentence:**
     - `PRINCIPLES.md:75` (Summary table, Principle 3, `Open` column): `"Genocchi in Lean; a closed formula for the polynomials"`
     - `PRINCIPLES.md:233` (Section 3 table): `"| the coefficient of d₁^(2n−3)d₃ in d₂ₙ is the Genocchi number G₂ₙ₋₂ | B for n ≤ 9; a written proof for every n, read by nobody | P2b; the round-8 article |"`
     - `PRINCIPLES.md:398` ("The text's overview table, corrected", `Where it stops` column): `"Genocchi in every degree; no closed formula for the polynomials; no physics statement"`
   - **What is wrong:** `GenocchiCoefficient.lean` (`genocchi_coeff`, restated as `PrinciplesOpenItems.principle3_O3`) proves the Genocchi coefficient theorem in Lean for every $n \ge 2$ (standing `A`), as `PRINCIPLES.md:422` itself and `main.tex` Section 5 & Table 8 record. Leaving O3 marked `"Open"` and `"B for n ≤ 9; a written proof for every n, read by nobody"` in three earlier tables of `PRINCIPLES.md` contradicts both line 422 and `main.tex`.
   - **Evidence:** `grep -n "Genocchi" docs/elenchus/autoresearch/programme/PRINCIPLES.md` (lines 75, 233, 398, 417, 422) and `dualscale/lean/DualScale/Elenchus/Autoresearch/GenocchiCoefficient.lean` (`theorem genocchi_coeff (n : ℕ) (hn : 2 ≤ n)`).
   - **Severity:** error

8. **Stale hypothesis count (`88`), corrections count (`19`), and ledger count in `PRINCIPLES.md`**
   - **File and line:** `docs/elenchus/autoresearch/programme/PRINCIPLES.md:80, 341-342, 356-360, 430-440`.
   - **Quoted sentence:**
     - `PRINCIPLES.md:80`: `"| E2. Failures turned into boundaries | ... | 19 rows of CORRECTIONS |"`
     - `PRINCIPLES.md:341-342`: `"**E2. Failures kept as boundaries.** What the repository does: [../REGISTER.md](../REGISTER.md) (88 hypotheses) and [../CORRECTIONS.md](../CORRECTIONS.md) (19 rows, 8 replaced by a new statement)."`
     - `PRINCIPLES.md:356-360, 430-440`: Section E3 names only three ledgers (`ROUND5_AXIOMS.txt`, `ROUND8_AXIOMS.txt`, `OPEN_ITEMS_AXIOMS.txt`), while lines 430–440 enumerate a `"fourth ledger, JOURNAL_V1_AXIOMS.txt"`, `"a fifth, SPHERICAL_DESIGN_AXIOMS.txt"`, and `"two more ledgers, E8_SPHERICAL_DESIGN_AXIOMS.txt and H45_COMPLETE_AXIOMS.txt"`.
   - **What is wrong:** At commit `bbf9885` (revised 2026-12-28), `REGISTER.md` holds **143** hypotheses (not 88), `CORRECTIONS.md` holds **23** rows (not 19), and `lean-autoresearch` checks **eight** ledgers (including `ROUND9_KERNELS_AXIOMS.txt`, which is omitted in `PRINCIPLES.md`).
   - **Evidence:** `head -n 6 docs/elenchus/autoresearch/REGISTER.md` (`**143 hypotheses**`), `head -n 6 docs/elenchus/autoresearch/CORRECTIONS.md` (`22 statements are false and one (H86) ... 8 of these 23`), and `.github/workflows/lean_autoresearch.yml:27-30`.
   - **Severity:** error

9. **False claim in `PRINCIPLES.md` that the Poisson summation formula for the hexagonal lattice is a `Prop` in `IntuitionOpen.lean`**
   - **File and line:** `docs/elenchus/autoresearch/programme/PRINCIPLES.md:325`.
   - **Quoted sentence:** `"B, given the Poisson formula for the hexagonal lattice (L; a `Prop` in `IntuitionOpen.lean`); (2026-12-28) L: both are in the literature..."`
   - **What is wrong:** `IntuitionOpen.lean` contains no `Prop` definition for the Poisson summation formula; it defines only five `Prop`s (`JacobiSixSigned`, `HoneycombInequality`, `KagomeInequality`, `MordellEntrySeven`, `MordellEntryEight`), as `main.tex:727-730` accurately states (`"near 1 through the Poisson formula for that lattice (L, taken as known by the certificate and not stated in Lean)"`).
   - **Evidence:** `grep -n "def " dualscale/lean/DualScale/Elenchus/Autoresearch/IntuitionOpen.lean` outputs only `altTheta`, `conv`, `altTheta6`, `chi4`, `sigmaLeft`, `sigmaRight`, `jacobiSigned`, `JacobiSixSigned`, `triTheta`, `HoneycombInequality`, `KagomeInequality`, `phi10`, `psi10`, `mordellJ`, `MordellEntrySeven`, `MordellEntryEight`.
   - **Severity:** error

10. **Stale version 1.1 metadata in `zenodo.json` before Zenodo deposit**
    - **File and line:** `docs/elenchus/autoresearch/paper_principles/zenodo.json:10, 27`.
    - **Quoted sentence:** `"The search loop of a Lean 4 formalisation project around Ramanujan's work has frozen 109 statements in nine rounds (33 kept, 47 found in the literature, 20 refuted, 9 discarded) ... one workflow builds twenty modules, compares the axioms of their 547 theorems and lemmas with five ledgers ... six remain open, O6b reduced to the statement on E_8. Version 1.1 adds O6b to version 1.0."` and `"version": "1.1"`.
    - **What is wrong:** `zenodo.json` (which `zenodo_draft.py` uploads as the Zenodo record metadata) still holds version 1.1's version number, counts, and abstract instead of version 1.2's (`143` statements in `10` rounds, `24` modules, `737` declarations, `eight` ledgers, $E_8$ 7-design, Niemeier 3-designs, `H45Complete`, and `H68`/`H84`/`H85` known).
    - **Evidence:** `cat docs/elenchus/autoresearch/paper_principles/zenodo.json` vs `docs/elenchus/autoresearch/paper_principles/generated/facts.tex`.
    - **Severity:** error

---

### Imprecisions (`severity: imprecision`)

11. **Missing primary universal-optimality citation and abstract-vs-Theorem-1.2(B) gap in the attribution of `H85` to `FaulhuberPetersen2026`**
    - **File and line:** `docs/elenchus/autoresearch/paper_principles/main.tex:216-217, 732-734`, `docs/elenchus/autoresearch/programme/PRINCIPLES.md:325`, `docs/elenchus/autoresearch/REGISTER.md:261`, and `dualscale/refs/bib/dualscale.bib:1422`.
    - **Quoted sentence:** `main.tex:732-734`: `"H85 follows from the universal optimality of the hexagonal lattice among periodic configurations \cite{FaulhuberPetersen2026}, a preprint whose proof was not read here."` `dualscale.bib:1422`: `"Abstract read on 28 December 2026 (the proof was not read): the hexagonal lattice is the only periodic configuration that is universally optimal. H85 follows from it."`
    - **What is wrong:** (a) `arXiv:2611.06278` does not itself prove universal optimality of the hexagonal lattice among periodic configurations—its abstract states *"We build on a recent proof of the universal optimality of the planar hexagonal lattice"*, yet `main.tex`, `PRINCIPLES.md`, `REGISTER.md`, and `dualscale.bib` omit the primary 2026 universal-optimality preprint (mentioned anonymously in `open_hypotheses_review/README.md:26`); (b) the abstract statement quoted in `dualscale.bib:1422` (uniqueness of *universal* optimality: equality for *all* $\alpha > 0$ implies congruence to $\Lambda_2$) gives only weak inequality $\le$ everywhere and strict inequality $<$ at *some* $\alpha > 0$, whereas `H85` asserts **strict** inequality $2 a(p^3) + a(p^{12}) > 3 a(p^4)$ for **every** $p \in (0, 1)$, which relies on the stronger pointwise uniqueness result (Theorem 1.2(B): equality at even *one* $\alpha > 0$ forces congruence to $\Lambda_2$) in the unread body of `arXiv:2611.06278`.
    - **Evidence:** Verbatim abstract and Theorem 1.2 summary of `arXiv:2611.06278` via web search, compared with `docs/elenchus/autoresearch/hypotheses/H85.md:10` and `docs/elenchus/autoresearch/open_hypotheses_review/README.md:26`.
    - **Severity:** imprecision

12. **Page-number conflation (`"ten crank tables of page 61"` vs pages 179–180 of `Narosa1988`) in `Chan2005Cranks` / `H68`**
    - **File and line:** `dualscale/refs/bib/dualscale.bib:1408` (rendered in `main.pdf` Reference `[6]`, p. 28) and `docs/elenchus/autoresearch/REGISTER.md:259` (cf. `open_hypotheses_review/README.md:24`).
    - **Quoted sentence:** `dualscale.bib:1408`: `"PDF read on 28 December 2026 for Corollary 2.1.2: the ten crank tables of page 61 of the lost notebook are complete (with the member 214 added to one of them). Settles H68."`
    - **What is wrong:** In Ramanujan's *The Lost Notebook and Other Unpublished Papers* (`Narosa1988`), the **ten** crank tables proved complete by O.-Y. Chan (*Acta Arith.* 120 (2005), 107–143, Corollary 2.1.2, following Berndt–Chan–Chan–Liaw 2005) are on **pages 179–180**; **page 61** holds rougher draft versions of only **nine** tables (`p061-01`..`09`, missing Table 6 of 22 values modulo $a + 1 + a^{-1}$, as `hypotheses/H68.md:6,29` had observed). `H68` is indeed settled (`known`) as a subset of Chan's ten tables, but Chan's ten tables are on pp. 179–180, not p. 61.
    - **Evidence:** Web verification of O.-Y. Chan, *Acta Arith.* 120 (2005), 107–143 and Berndt–Chan–Chan–Liaw, *J. Combin. Theory Ser. A* 109 (2005), 91–120, cross-checked against `docs/elenchus/autoresearch/hypotheses/H68.md:6,29`.
    - **Severity:** imprecision

13. **Stale description of `\leaninput` box sources and `"the part of O6b"` in Section 1 of `main.tex`**
    - **File and line:** `docs/elenchus/autoresearch/paper_principles/main.tex:134-137` (PDF Section 1, p. 3).
    - **Quoted sentence:** `"The ruled boxes copy statements verbatim from \nolinkurl{Principles.lean} (namespace \lean{DualScale.Elenchus.Autoresearch.Principles}) and, for the five open statements settled since version~0.1 and the part of O6b, from \nolinkurl{PrinciplesOpenItems.lean} (namespace \nolinkurl{DualScale.Elenchus.Autoresearch.PrinciplesOpenItems})."`
    - **What is wrong:** In version 1.2 (`build_paper.py:103-105`), three ruled boxes (`\leaninput{h45}`, `\leaninput{seven}`, `\leaninput{e8}`) copy statements directly from `H45Complete.lean`, `SphericalDesignSeven.lean`, and `E8SphericalDesign.lean` (namespaces `H45`, `SphericalDesign`, and `E8SphericalDesign`), not from `Principles.lean` or `PrinciplesOpenItems.lean`; and all of O6b (both $A_2^k$ and $E_8$) is now settled.
    - **Evidence:** `sed -n '103,106p' docs/elenchus/autoresearch/paper_principles/build_paper.py`.
    - **Severity:** imprecision

14. **Omitted hypothesis `k ≥ 1` on `"the roots of A₂ᵏ are a 3-design"` in `PRINCIPLES.md`**
    - **File and line:** `docs/elenchus/autoresearch/programme/PRINCIPLES.md:298`.
    - **Quoted sentence:** `"| the roots of A₂ᵏ are a 3-design, and for k ≥ 2 not a 4-design | A (version 1.1 of the journal: `A2SphericalDesign.isSphericalDesign_three_unitRoots`, `not_isSphericalDesign_four_unitRoots`, `unitRoots_three_not_four`)"`
    - **What is wrong:** `isSphericalDesign_three_unitRoots` requires `1 ≤ k`; for `k = 0`, `unitRoots 0` is empty and is not a spherical design (the same omission was fixed in `zenodo.json` after v1.1 verification, `verification.json:35-38`, and avoided in `main.tex:681`, but remains in `PRINCIPLES.md:298`).
    - **Evidence:** `dualscale/lean/DualScale/Elenchus/Autoresearch/A2SphericalDesign.lean:18-28` (`isSphericalDesign_three_unitRoots_iff : IsSphericalDesign 3 (unitRoots k) ↔ 1 ≤ k`).
    - **Severity:** imprecision

15. **Doubled-coordinate theorems in `E8SphericalDesign.lean` described under standing `A` as usual-scale statements in `PRINCIPLES.md`**
    - **File and line:** `docs/elenchus/autoresearch/programme/PRINCIPLES.md:305`.
    - **Quoted sentence:** `"| (2026-12-28) the 240 roots of E₈, divided by √2, are a 7-design and not an 8-design; they are a t-design exactly when t ≤ 7; they generate the lattice E₈, and in the usual scale the Gram matrix of eight simple roots is the Cartan matrix of E₈ (determinant 1) | A | `E8SphericalDesign.isSphericalDesign_unitRoots_iff`, `unitRoots_seven_not_eight`, `latticeE8_eq_closure_rootsDoubled`, `det_gram_simpleRoots`."`
    - **What is wrong:** `latticeE8_eq_closure_rootsDoubled` (`E8SphericalDesign.lean:1196`) is proved on `rootsDoubled : Finset (Fin 8 → ℤ)` (doubled coordinates `v = 2x`, not the unit roots divided by `√2`), `gram_simpleRoots` (`line 1145`, omitted from the "Where" column) proves the Gram matrix is `(4 : ℤ) • CartanMatrix.E 8`, and `det_gram_simpleRoots` (`line 1151`) proves determinant `4 ^ 8`; `E8SphericalDesign.lean:47-48` explicitly notes that rescaling to `x = v / 2` (determinant `1`) `"is a reading in words, and no statement of this file is written in these coordinates"`.
    - **Evidence:** `sed -n '42,53p;1143,1154p;1195,1203p' dualscale/lean/DualScale/Elenchus/Autoresearch/E8SphericalDesign.lean`.
    - **Severity:** imprecision

16. **Misplaced `"exactly when"` equivalence in Table 5's summary of `RootDesign.lean`**
    - **File and line:** `docs/elenchus/autoresearch/paper_principles/build_paper.py:117-118` (rendered in `main.tex` Table 5, PDF p. 24).
    - **Quoted sentence:** `"Principle 4: the root sum of a lattice of the list is $2h$ times the form exactly when all its components have one Coxeter number $h$"`
    - **What is wrong:** Every lattice `r : RootfulNiemeierType` of the list of 23 *always* has one Coxeter number `h` across its components (`rootSum_lattice`, `RootDesign.lean:613`, has no `iff`); the equivalence (`rootSum_sumRootLattice_iff`, `RootDesign.lean:558`) is for an orthogonal sum of an arbitrary list `cs : List Component` of simply-laced ADE root lattices.
    - **Evidence:** `sed -n '558,563p;612,616p' dualscale/lean-niemeier/Niemeier/RootDesign.lean`.
    - **Severity:** imprecision

17. **Date mismatch (`28 December 2026` vs `27 December 2026`) for the `verification/thread_e8_h45` cross-family reading**
    - **File and line:** `docs/elenchus/autoresearch/paper_principles/main.tex:863-866` and `docs/elenchus/autoresearch/programme/PRINCIPLES.md:10-15`.
    - **Quoted sentence:** `main.tex:864-866`: `"was read by the same family through \lean{agy} on 28 December 2026, with the brief to refute it: verdict \emph{accept with notes} ... (\nolinkurl{verification/thread_e8_h45})."` `PRINCIPLES.md:10-14`: `"Revised again on 2026-12-28 ... A model of another family (agy, Gemini) read the Lean work of that day, verdict 'accept with notes' ([../verification/thread_e8_h45/](../verification/thread_e8_h45/))"`.
    - **What is wrong:** Both `verification/thread_e8_h45/REPORT.md` and `verification/thread_e8_h45/README.md` (as well as `hypothesis_h45/README.md:168`) record the date of that reading as **27 December 2026**.
    - **Evidence:** `head -n 4 docs/elenchus/autoresearch/verification/thread_e8_h45/REPORT.md` (`- **Date:** 2026-12-27`) and `head -n 1 docs/elenchus/autoresearch/verification/thread_e8_h45/README.md` (`(27 December 2026)`).
    - **Severity:** imprecision

18. **Stale verification/CI status and misplaced Summary-table entries in `PRINCIPLES.md` and `open_hypotheses_review/README.md`**
    - **File and line:** `docs/elenchus/autoresearch/programme/PRINCIPLES.md:6-7, 76, 81, 355-361, 414, 455` and `docs/elenchus/autoresearch/open_hypotheses_review/README.md:4-12`.
    - **Quoted sentence:**
      - `PRINCIPLES.md:355`: `"What exists: a second model family read the round-5 material (verification/round5/); nobody read rounds 6 to 8, nor the six files of the revision."` (cf. lines 6–7, 81, 414, 455: `"accepted by the Lean kernel on one machine and has been read by nobody but its producer"`, `"until that workflow has run on it, no other machine has compiled them"`).
      - `PRINCIPLES.md:76` (Summary table, Principle 4): places the Lean theorems on $E_8$ and Niemeier root designs inside column `L` (Literature) rather than `A (Lean)` and omits `A2SphericalDesign.lean` from `A (Lean)`.
      - `open_hypotheses_review/README.md:4-12`: `"The register itself is not changed ... Of the 88 hypotheses of rounds 1 to 8 (register on main, docs/elenchus/autoresearch/REGISTER.md), these are keep without a general proof: ... H68 ... H84, H85"`.
    - **What is wrong:** By commit `bbf9885`, the hosted `lean-autoresearch` runner has compiled and replayed all 24 modules (`ci_run.json`), cross-family reviews read v0.1, v1.0, and v1.1 (`verification_v01.json`, `verification_v10.json`, `verification.json`), and `REGISTER.md` on `main` holds 143 hypotheses with `H68`, `H84`, `H85` set to `known` and `H45` at level `L`. (Also note `main.tex:183` calls `\RustIds`—which includes `H84` and `H85`—`"the kept statements"` immediately after quoting v1.2's post-review counts.)
    - **Evidence:** `docs/elenchus/autoresearch/paper_principles/ci_run.json`, `docs/elenchus/autoresearch/paper_principles/verification.json`, and `docs/elenchus/autoresearch/REGISTER.md:5,19,127,169-170`.
    - **Severity:** imprecision

19. **Wrong table numbers in `paper_principles/README.md` (`Table 7` -> `Table 10`, `Table 4` -> `Table 6`) and stale ledger count (`five` -> `eight`) in `build_paper.py` docstring**
    - **File and line:** `docs/elenchus/autoresearch/paper_principles/README.md:7, 50` and `docs/elenchus/autoresearch/paper_principles/build_paper.py:8`.
    - **Quoted sentence:** `README.md:7`: `"`verification.json` records its verdict, its findings and what was done with each, and the PDF prints them (Table 7)."` `README.md:50`: `"a kept statement of Table 4 has a run that is not `ok`"`. `build_paper.py:8`: `"the five axiom ledgers of the workflow lean-autoresearch"`.
    - **What is wrong:** In the compiled 29-page PDF, `round9.tex` adds Tables 2 and 3, so the certified kept statements are **Table 6** (Table 4 lists the 24 Lean modules) and the cross-family findings are **Table 10** (Table 7 lists the four programs); `build_paper.py` checks eight ledgers, not five.
    - **Evidence:** `python3 /mnt/data/xdev-cache/agora-wt/agy-review-journal-v12-out/check_step6_text.py` (`Table 4`..`Table 10` captions in `paper_pdftotext.txt`).
    - **Severity:** imprecision

---

### Language, Clarity, and Typesetting Problems (`severity: style`)

20. **Title-page DOI loses all spaces inside `\nolinkurl{\PaperDOI}`**
    - **File and line:** `docs/elenchus/autoresearch/paper_principles/main.tex:54` and `docs/elenchus/autoresearch/paper_principles/paper.json:4` (rendered on PDF p. 1).
    - **Quoted sentence:** `\date{\PaperDate\quad (version \PaperVersion)\\ \small DOI \nolinkurl{\PaperDOI}}` with `"doi": "10.5281/zenodo.25681687 (concept; version 1.2 not deposited)"`, rendering on page 1 as:
      `DOI 10.5281/zenodo.25681687(concept;version1.2notdeposited)`
    - **What is wrong:** `\nolinkurl` strips spaces by default, gluing `(concept;version1.2notdeposited)` onto the DOI on the title page. Only the DOI proper should be inside `\nolinkurl{...}`, with the parenthetical note set in normal text.
    - **Evidence:** `sed -n '8,10p' /mnt/data/xdev-cache/agora-wt/agy-review-journal-v12-out/paper_pdftotext.txt`.
    - **Severity:** style

21. **Broken/ungrammatical template interpolation in `\VSentence` and antecedent-free 20-line wall of `PASS:` boilerplate in `\CISentence` (Section 13)**
    - **File and line:** `docs/elenchus/autoresearch/paper_principles/verification.json:5`, `docs/elenchus/autoresearch/paper_principles/build_paper.py:438-463`, and `docs/elenchus/autoresearch/paper_principles/main.tex:860, 863` (rendered on PDF pp. 25–26).
    - **Quoted sentence:**
      - `\VSentence` (PDF p. 26): `"On 27 December 2026 a model of another family (...) read version 1.1 of this text, the part it adds to version 1.0 (open item O6b); version 1.0 was read at commit 9d0f9f1 (14 findings, all handled; record verification_v10.json) and version 0.1 at commit f07b163 (13 findings; record verification_v01.json) and the files it quotes at commit 673291a (...): verdict PASS WITH NOTES, 6 findings."`
      - `main.tex:859-860` + `\CISentence` (PDF pp. 25–26): `"...every unchanged copy accepted (the evidence folders open_item_o6b_e8 and hypothesis_h45). It ran on a GitHub-hosted runner on commit 67a1dad ... and the 8 lines PASS: 68 entries, identical to the ledger; 68 with no axiom other than propext, Classical.choice, Quot.sound; 0 with no axiom, [repeated 7 more times inline]..."`
    - **What is wrong:** Because two semicolon-separated historical clauses were stuffed into `verification.json`'s `"text_state"` field, `build_paper.py` glues `"and the files it quotes at commit 673291a"` onto `"version 0.1 at commit f07b163"`, producing a garbled sentence. Just above it, `\CISentence` starts with `"It ran..."` with no grammatical antecedent for `"It"` (the workflow `lean-autoresearch` was not named in that paragraph) and dumps eight nearly identical 125-character `PASS:` strings inline in prose.
    - **Evidence:** `sed -n '2509,2555p' /mnt/data/xdev-cache/agora-wt/agy-review-journal-v12-out/paper_pdftotext.txt`.
    - **Severity:** style

22. **Out-of-order floating Table 7 (lands in Section 13 after Tables 8 and 9) and raw ASCII math/quotes in Table 2 and Table 10**
    - **File and line:** `docs/elenchus/autoresearch/paper_principles/main.tex:790-796`, `docs/elenchus/autoresearch/paper_principles/round9_facts.py:175-182`, and `docs/elenchus/autoresearch/paper_principles/verification.json:36-38` (rendered on PDF pp. 15, 24–27).
    - **Quoted sentence:**
      - Table order in PDF: `Table 6` (p. 24) $\to$ `Table 8` (p. 24–25) $\to$ `Table 9` (p. 25) $\to$ `Table 7` (p. 26, splitting a sentence of Section 13) $\to$ `Table 10` (p. 26–27).
      - Table 2 (p. 15): raw ASCII strings `psi_0`, `phi_1`, `phi_0(-q)/phi(-q)`, `’triad graph’`, `X^(5,13)`, `’Deep Burn’`, `’S12’`, `eta(2z)^4 eta(4z)^4`, `Z^6`, `10^7`, `Z[sqrt(-2)]`, `Q(sqrt(-7))` (and `A2^k`, `k >= 1`, `k >= 2` in Table 10, p. 27; also `round9.tex:242,253` writes $\prod_p g_p(p^{-\sigma})$ and $\prod_p g_p(p^{-s})$ without the subscript $p \equiv 3\,(4)$ from line 237).
    - **What is wrong:** Mixing `\begin{table}[h]` (Table 7 in Section 11) with non-floating `\begin{longtable}` (Tables 8 and 9 in Section 12) causes Table 7 to float past all of Section 12 into Section 13; and escaping raw Markdown/ASCII titles with `tex()` without formatting math or opening single quotes leaves raw ASCII syntax and backwards apostrophes `’Deep Burn’` in publication tables.
    - **Evidence:** `python3 /mnt/data/xdev-cache/agora-wt/agy-review-journal-v12-out/check_step6_text.py` (Sections 2 and 3 of output).
    - **Severity:** style

---

## 3. What was checked and how

1. **Build and builder controls (Step 0):**
   - Verified worktree commit `bbf9885` and clean status (`git status --short`).
   - Built the PDF under resource rules (`taskset -c 2,3 nice -n 19 python3 docs/elenchus/autoresearch/paper_principles/build_paper.py` $\to$ `BUILD OK`, 29 pages, 0 overfull boxes), extracted all 2,687 lines of PDF text with `pdftotext` (`OUT/paper_pdftotext.txt`), and ran `test_build_paper.py` (`27 of 27 controls pass`).
2. **Every stated number in `main.tex`, `round9.tex`, `PRINCIPLES.md`, `REGISTER.md`, and `open_hypotheses_review/README.md` (Step 1):**
   - Wrote and executed `OUT/check_step1_numbers.py` and `OUT/check_step1_remaining.py`:
     - Audited all 143 `results/H*.json` files (`42 keep, 65 known, 22 false, 14 discard`), per-round and cumulative totals across Rounds 1–10, and all 23 rows of `CORRECTIONS.md` (`8` new IDs, `3` no correction).
     - Parsed all 8 `lean-autoresearch` ledgers (`68 + 175 + 145 + 56 + 105 + 20 + 125 + 43 = 737` entries, all using at most `{propext, Classical.choice, Quot.sound}`, 4 zero-axiom entries in `E8_SPHERICAL_DESIGN_AXIOMS.txt`) and both `lean-niemeier` ledgers (`AXIOMS.txt`: 169 entries; `ROOT_DESIGN_AXIOMS.txt`: 59 entries) with `dualscale/lean-niemeier/check_axioms.py`.
     - Verified per-module theorem/lemma counts in Table 4 (24 modules), Table 5 (6 `lean-niemeier` files), and `REGISTER.md`, plus `Principles.lean` (`30 = 14 restated + 16 new, 4 mutants`).
     - Verified `ci_run.json` (run `52263753377` on `67a1dad`, `11 min 56 s` job duration, 24 build lines, 8 `PASS` lines), `catalan_involution_output.txt`, `involution_tower_output.txt` (`nmax = 18`), `explore_mordell5_output.txt` (8 points, max diff `9.036e-125`), `o1_check_output.txt` (5 points, bound `1.3e-86`), Rust `OUTPUT.jsonl` / `OUTPUT.meta.json` (6 checks, `1084` s, Loeschian sieve to $10^9$), `audit_lean.py` (22 comment matches), `open_hypotheses_review/outputs/*` (`H12`, `H14`, `H42` counts and ratios), `hypothesis_h45/outputs/mutants_output.jsonl` (`1` baseline + `25` refused mutants), and all Round 9 mathematical constants, recurrences (`H88`, `H89`, Gordon–McIntosh $r=2/5, \alpha=10t$ change of variable, $|PGL_2(\mathbb{F}_{13})|=2184$, 167 odd primes $< 1000$, Apéry numbers, `ABABABABABAC` series).
3. **Every Lean name and statement/hypothesis description (Step 2):**
   - Wrote and executed `OUT/check_step2_lean_names.py` and `OUT/dump_remaining_lean_sigs.py` across all 162 `.lean` files in `dualscale/lean` and `dualscale/lean-niemeier` (excluding `.lake/`, `lake-packages/`, `verify_*.lean`), confirming every one of the 75 `\lean{}` identifiers in TeX and 260 Lean code spans in Markdown exists, and read the full Lean sources of `Principles.lean`, `PrinciplesOpenItems.lean`, `SphericalDesign.lean`, `SphericalDesignSeven.lean`, `A2SphericalDesign.lean`, `E8SphericalDesign.lean`, `H45.lean`, `H45Complete.lean`, `RootDesign.lean`, `RootDesignSpherical.lean`, `Complete.lean`, `IntuitionOpen.lean`, `CatalanInvolution.lean`, `H65.lean`, `H88Checks.lean`, and `Round9Kernels.lean` to compare hypotheses, conventions, and conclusions sentence by sentence.
4. **Citations and mathematical reductions (Step 3):**
   - Verified all 28 BibTeX entries in `generated/refs.bib` (`main.pdf` `[1]`–`[28]`) plus `BaruahBegum2019` and L. Wang (*J. Number Theory* 175 (2017), 51–65) via web search; verified equal-density Gaussian energy scaling for `H84` and `H85` by brute-force lattice summation in `OUT/check_h84_h85_scaling.py` (agreement to `< 7e-15`), inspected `omega_dissection.py` (`H12` mod 5 and mod 11), and verified the rank-crank symmetry reduction at $m = -1$ for `H42` ($m = 0$).
5. **Cross-document consistency, overclaims, written proofs, and PDF language/clarity (Steps 4–6):**
   - Ran `OUT/check_step4_step5.py`, `OUT/check_prop17.py`, and `OUT/check_step6_text.py`; checked all 16 written proofs in `main.tex` and `round9.tex` line by line (confirming Propositions 15 and 17 in `round9.tex` are mathematically valid); audited statuses, levels, open items, novelty disclaimers, and `zenodo.json`; and inspected all 29 pages of `paper_pdftotext.txt`.

---

## 4. Not checked

- **`lake build` and `leanchecker` execution:** Not run locally, per the review rule (`"Do not run lake build (the hosted runs already did); reading Lean sources and grep are enough"`). Note also that `leanchecker --fresh` (replaying Mathlib itself) has never been run, as the paper discloses.
- **Excluded repository paths:** Per the rules, `lean4/verify_*.lean`, `dualscale/lean/DualScale/Discovery/verify_*.lean`, `.lake/`, `lake-packages/`, `inputs/`, `input/`, `data/`, and `*.log` were not read.
- **Full-text PDFs of paywalled books/articles and unread preprint bodies:** While **every** cited title, author list, venue, year, and arXiv ID across `generated/refs.bib`, `BaruahBegum2019`, and `Wang 2017` was checked via web search, full-text page/equation inspection could not be performed directly on the paywalled/monograph volumes (`AndrewsBerndtV`, `GordonMcIntosh2003`, `Watson1937`, `ConwaySloane1988`, `Narosa1988`, `Venkov2001`, `Venkov1978`, `Niemeier1973`, `Schur1917`, `McIntosh2012HK` p. 948—the latter checked indirectly via `o1_check.py`'s 100-digit interval check and change-of-variables derivation) or on the full proof body of `FaulhuberPetersen2026` (`arXiv:2611.06278`) and `Chan2005Cranks` (*Acta Arith.* 120 (2005), 107–143), which were checked via published abstracts/theorem summaries.
- **Round 10 (`H110`–`H143`) scripts and hypothesis bodies:** Only their status/count entries in `results/H110.json`–`H143.json`, `REGISTER.md`, `CORRECTIONS.md`, and Table 1 of `main.tex` were checked, as Round 10 is not otherwise discussed in the reviewed texts.
