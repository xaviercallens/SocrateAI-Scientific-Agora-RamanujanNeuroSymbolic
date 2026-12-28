ACCEPT WITH NOTES

# Cross-Model Pre-Publication Review Report (Commit `bbf9885`)

- **Reviewer:** Antigravity (`Gemini Carbon (High)`, Google DeepMind model family; independent of producer Claude / Anthropic).
- **Reviewed commit:** `bbf9885` on `main` (`xaviercallens/SocrateAI-Scientific-Agora-RamanujanNeuroSymbolic`), worktree untouched (`git status --short` empty).
- **Verdict rationale:** Every mathematical theorem, worked calculation, Lean 4 formal statement (101 cited declarations across both Lean packages, zero `sorry`, zero custom axioms), and exact/interval numerical result checked across the four texts holds under independent recomputation, and the version 0.2 restriction of the `paper_round8` register to `H01–H88` (rounds 1–8) with 28 December 2026 statuses (`19 keep [7 L, 6 C, 6 F], 45 known, 18 false, 6 discard`) is correctly stated in `paper_round8/main.tex` (lines 100–108) and implemented in `build_paper.py` (`MAX_ROUND8_NUMBER = 88`). However, concrete factual, provenance, bibliographic, and editorial defects—listed below with exact file/line references and reproducible evidence—should be fixed before Zenodo publication.

---

## Findings

1. **`docs/book/parcours/parcours.bib` line 3 (also `docs/elenchus/autoresearch/hypothesis_h45/README.md` line 91; rendered in `docs/book/parcours/main.pdf` p. 37, `[10]`)**
   - **Sentence quoted:** `author = {N. Sharma},` (rendered PDF p. 37: *"[10] N. Sharma. A new class of partitions for seventh-order mock theta functions. Proc. Indian Acad. Sci. Math. Sci., 135, 2025. Article 21."*)
   - **What is wrong:** Wrong author initial. The sole author of *"A new class of partitions for seventh-order mock theta functions"*, *Proc. Indian Acad. Sci. (Math. Sci.)* **135**, Article 21 (2025), DOI `10.1007/s12044-025-00834-5`, is **Shruti Sharma (`S. Sharma`)**, not `N. Sharma`.
   - **Evidence:** `sed -n '1,9p' docs/book/parcours/parcours.bib` prints `author = {N. Sharma},`; publisher metadata for DOI `10.1007/s12044-025-00834-5` (*Indian Academy of Sciences*, `ias.ac.in/describe/article/pmsc/135/0021`, Punjabi University) lists sole author **Shruti Sharma**.
   - **Severity:** `error`

2. **`docs/book/parcours/build_book.py` lines 328 & 369–373, and `docs/book/parcours/chapitres/c00_titre.tex` line 54 (rendered in `docs/book/parcours/main.pdf` p. ii)**
   - **Sentence quoted:** `Ce livre a été construit à partir de \EtatDepot{} ;` (rendered PDF p. ii: *"Ce livre a été construit à partir de le commit bbf9885 et des fichiers qui ne sont pas encore enregistrés dans git ;"*)
   - **What is wrong:**
     1. Self-dirtying provenance check: `build_book.py` creates `docs/book/parcours/generated/` at line 328 and writes generated files into it *before* running `git status --porcelain` at line 369, while `.gitignore` does not ignore `docs/book/parcours/generated/`. Consequently, even on a completely clean git worktree at `bbf9885`, `dirty` is always `True` and the compiled PDF falsely asserts that uncommitted files were present.
     2. French grammar bug: `à partir de \EtatDepot{}` concatenated with `le commit ...` produces ungrammatical *"à partir de le commit"* instead of *"à partir du commit"*.
   - **Evidence:** On a clean worktree (`git status --short` empty), running `taskset -c 2,3 nice -n 19 python3 -I docs/book/parcours/build_book.py --root .` produces `generated/facts.tex` line 20:
     `\newcommand{\EtatDepot}{le commit \texttt{bbf9885} et des fichiers qui ne sont pas encore enregistrés dans git}`.
   - **Severity:** `error`

3. **`docs/book/parcours/chapitres/c00_titre.tex` lines 60–61 (rendered in `docs/book/parcours/main.pdf` p. ii)**
   - **Sentence quoted:** `Sources de ce livre : dossier \nolinkurl{docs/book/parcours} du dépôt ; il se reconstruit par \code{python3 build\_book.py --root .}`
   - **What is wrong:** The printed reproduction command `python3 build_book.py --root .` fails from every working directory: from the repository root `build_book.py` is not in `.` (it requires `python3 docs/book/parcours/build_book.py --root .`), and from `docs/book/parcours/` passing `--root .` resolves `root` to `docs/book/parcours` instead of the repository root (requiring `--root ../../..`).
   - **Evidence:** `python3 build_book.py --root .` at repository root exits with `python3: can't open file '.../build_book.py': [Errno 2] No such file or directory`; `(cd docs/book/parcours && python3 build_book.py --root .)` fails with `FileNotFoundError` on `dualscale/...` (`build_book.py` lines 567–575).
   - **Severity:** `error`

4. **`docs/elenchus/autoresearch/paper_round8/main.tex` lines 562–563 (Section 7)**
   - **Sentence quoted:** `\textbf{No continuous-integration workflow compiles these files}, no independent kernel replay was run, and no mutant of a statement was tested.`
   - **What is wrong:** This v0.1 sentence is false at commit `bbf9885` (version 0.2, dated `28 December 2026`). `.github/workflows/lean_autoresearch.yml` compiles **5 of the 6** Lean files listed in Table 10 (`H61Full.lean`, `H61Coefficients.lean`, `H88Checks.lean`, `ThreeTierChecks.lean`, `ThreeTierChecks2.lean`; only `IntuitionOpen.lean` is absent from `MODULES`), checks their `#print axioms` output against `ROUND8_AXIOMS.txt`, and replays those 5 modules with `lake env leanchecker -v` (passing on GitHub Actions in `docs/elenchus/autoresearch/paper_principles/ci_run.json`, run `52263753377`). Mutants/controls of statements from these files were also tested and refuted in Lean (`g_recurrence_control`, `even_c_control`, `jacobiSigned_control`, `CatalanInvolution.d6_mutant`, `Principles.descent_eight_mutant`, `Principles.threshold_three_mutant`).
   - **Evidence:** `grep -n "H61Full\|H61Coefficients\|H88Checks\|ThreeTierChecks\|ROUND8_AXIOMS\|leanchecker" .github/workflows/lean_autoresearch.yml` shows lines 202–207 (`MODULES`), line 229 (`check_axioms.py ... ROUND8_AXIOMS.txt`), and line 245 (`lake env leanchecker -v $MODULES`); `cat docs/elenchus/autoresearch/paper_principles/ci_run.json` shows `"conclusion": "success"` for job `52263753377`.
   - **Severity:** `error`

5. **`docs/elenchus/autoresearch/paper_round8/main.tex` lines 74–75, 79, 242–244, 304, 319–320, 469–470, 569–574 (and `docs/elenchus/autoresearch/register/make_register.py` line 66 / `REGISTER.md` line 19)**
   - **Sentence quoted:**
     - `main.tex` lines 319–320: `It is stated here as a question: \emph{is $E_{2n}$ in $\Z[d_1, d_3, \dots, d_{2n-1}]$ for every $n$?} It holds for $n \le \TowerHalf$.`
     - `main.tex` lines 569–571: `\item \textbf{H61.} The tower beyond degree~8 in Lean; integrality of $E_{2n}$ for all $n$; the link between $D$ and the Euler expansion of Ramanujan's function. Proposition~\ref{prop:genocchi} has a written proof that nobody has read.`
     - `main.tex` lines 469–470 & 573–574: `So the comparison of $J$ with the classical correction term is owed.` / `Observation~\ref{obs:p1} is uncertified, and the comparison of its integral with \cite{Watson1937,GordonMcIntosh2003} is owed.`
   - **What is wrong:** Version 0.2 updated the register counts and literature statuses to `28 December 2026`, but left v0.1 open-problem assertions in the prose, abstract, and Section 8 ("What is not proved") that contradict `PRINCIPLES.md` and CI-verified Lean files already committed on 27 December 2026:
     1. Integrality of the universal tower polynomials $E_{2n} \in \mathbb{Z}[d_1, d_3, \dots, d_{2n-1}]$ for **every** $n$ is already proved in Lean (`OddDeterminationChecks.O2`, compiled in `lean_autoresearch.yml` and audited in `OPEN_ITEMS_AXIOMS.txt`), so $E_{10}$ is no longer outside Lean and integrality for all $n$ is no longer an open question (`REGISTER.md` line 19 also still says *"for formal power series, degrees 2..8"*).
     2. Proposition 5 (`prop:genocchi`, the Genocchi coefficient $G_{2n-2}$ for every $n \ge 2$) is already proved in Lean (`GenocchiCoefficient.genocchi_coeff`, compiled in `lean_autoresearch.yml` and audited in `JOURNAL_V1_AXIOMS.txt`).
     3. The integral $J(t)$ of Observation 10 (`obs:p1`) was already compared on 27 December 2026 with the Gordon–McIntosh transformation law restated in McIntosh (*Canad. J. Math.* **64** (2012), Section 4, p. 948) via the exact change of variables $\alpha = 10t, r = 2/5$, and certified in 100-digit interval arithmetic at five fresh points (`docs/elenchus/autoresearch/programme/o1_mordell/README.md`, `PRINCIPLES.md` line 416).
   - **Evidence:** `grep -n "theorem O2" dualscale/lean/DualScale/Elenchus/Autoresearch/OddDeterminationChecks.lean` (`87:theorem O2 :`); `grep -n "theorem genocchi_coeff" dualscale/lean/DualScale/Elenchus/Autoresearch/GenocchiCoefficient.lean` (`416:theorem genocchi_coeff`); and `docs/elenchus/autoresearch/programme/PRINCIPLES.md` lines 406, 415–416.
   - **Severity:** `error`

6. **`docs/elenchus/autoresearch/paper_round8/zenodo.json` lines 12 & 29**
   - **Sentence quoted:** Line 12: `"(4) a second computation of eight kept statements by a program in Rust"` and Line 29: `"version": "0.1",`
   - **What is wrong:** `paper_round8/zenodo.json` was not updated for version 0.2: `"version"` is still `"0.1"`, the description still calls all eight Rust-checked hypotheses `"eight kept statements"` (whereas H84 and H85 became `known` in v0.2, as updated in `main.tex` lines 80 and 516–517), omits the v0.2 restriction to `H01–H88` and the `H45Complete.lean` update, and repeats the stale v0.1 Genocchi/Mordell sentences.
   - **Evidence:** `sed -n '12p;29p' docs/elenchus/autoresearch/paper_round8/zenodo.json` vs `sed -n '80p;103,108p;516,517p' docs/elenchus/autoresearch/paper_round8/main.tex`.
   - **Severity:** `error`

7. **`docs/book/parcours/chapitres/c01_parcours.tex` lines 54–55, `docs/book/parcours/build_book.py` line 502, and `dualscale/refs/bib/dualscale.bib` lines 119–126 (rendered in `docs/book/parcours/main.pdf` p. 2 & pp. 37–38)**
   - **Sentence quoted:** `c01_parcours.tex` lines 54–55: `La bibliographie dit, pour chaque référence, si le texte a été ouvert pour ce travail ou non ; le plus souvent il ne l'a pas été.` and rendered PDF p. 37 `[3]`: *"P. Deligne. La conjecture de weil. i. Publ. Math. IH / ’ES, 43 :273–307, 1974."*
   - **What is wrong:**
     1. False universal claim (`"pour chaque référence"`): **6 of the 14** bibliography entries in `docs/book/parcours/main.pdf` (`[1] Andrews 1986`, `[2] Conway–Sloane 1988`, `[3] Deligne 1974`, `[5] Hickerson 1988`, `[9] Ramanujan 1916`, `[14] Watson 1936`) contain no note at all about whether the text was opened.
     2. Broken LaTeX escape and casing in `[3] Deligne1974`: `dualscale.bib` line 122 has `journal = {Publ. Math. IH\\'{E}S}`, where the double backslash `\\` forces a literal line break in the PDF right after `IH` followed by `’ES` on the next line; and `title = {La conjecture de Weil. I}` is unbraced, so `plainnat` lowercases it to *"La conjecture de weil. i."* (`build_book.py` line 502 concatenates `dualscale.bib` raw instead of bracing titles as `build_paper.py` line 77 does).
   - **Evidence:** `pdftotext /mnt/data/xdev-cache/agora-wt/agy-review-r8-book-out/book_parcours.pdf - | tail -n 80` shows `[1], [2], [3], [5], [9], [14]` with no notes and `[3]` broken across two lines (`Publ. Math. IH` / `’ES`, `La conjecture de weil. i.`); `sed -n '119,126p' dualscale/refs/bib/dualscale.bib`.
   - **Severity:** `error`

8. **`dualscale/refs/bib/dualscale.bib` lines 1429–1434, `docs/elenchus/autoresearch/paper_round8/main.tex` line 105 & Ref `[4]`, and `dualscale/rust/elenchus_checks/README.md` line 7**
   - **Sentence quoted:** `dualscale.bib` lines 1431–1433 (rendered as Ref `[4]` of `paper_round8`): `title = {{arXiv:2611.06278} (title not checked here)},` and `note = {arXiv:2611.06278, a preprint. Abstract read on 28 December 2026 (the proof was not read): the hexagonal lattice is the only periodic configuration that is universally optimal. H85 follows from it.}`
   - **What is wrong:**
     1. Placeholder title in a publication-facing bibliography: the actual title of `arXiv:2611.06278` (M. Faulhuber and P. Petersen, Nov 2026) is *"Uniqueness of the hexagonal lattice's universal optimality"*, not `arXiv:2611.06278 (title not checked here)`.
     2. Unverified logical step from the quoted abstract alone: H85 (`IntuitionOpen.KagomeInequality`) asserts the **strict** inequality $2a(p^3) + a(p^{12}) > 3a(p^4)$ **for every** $p \in (0, 1)$. Non-strict $\ge$ for every $p \in (0, 1)$ comes from universal optimality of the hexagonal lattice (an earlier 2026 preprint not cited in `paper_round8`); uniqueness of *simultaneous* universal optimality across all Gaussian scales (all that the abstract of `arXiv:2611.06278` states, via large-scale asymptotic decay) logically implies strict inequality at *some* scale $p \in (0, 1)$, not automatically at *every* $p \in (0, 1)$ (counterexample for finite Dirichlet polynomials: $g(\alpha) = e^{-\alpha}(e^{-\alpha} - 1/2)^2 \ge 0$ for all $\alpha > 0$ with $g(\alpha) > 0$ as $\alpha \to \infty$, yet $g(\ln 2) = 0$). Pointwise strictness for every $p \in (0, 1)$ requires verifying an internal theorem of the paper (`c11_ouvert.tex` line 38 is slightly more cautious, writing *"conséquence de prépublications de 2026"*).
   - **Evidence:** `sed -n '1429,1434p' dualscale/refs/bib/dualscale.bib`; `sed -n '80,86p' dualscale/lean/DualScale/Elenchus/Autoresearch/IntuitionOpen.lean`; arXiv abstract metadata for `arXiv:2611.06278`.
   - **Severity:** `imprecision`

9. **`docs/book/parcours/chapitres/c10_verification.tex` lines 30–31 (rendered in `docs/book/parcours/main.pdf` p. 30)**
   - **Sentence quoted:** `Pour le fil, une seconde construction complète a été faite avec \code{lake build} et le fichier de projet du paquet, hors réseau : \FilLakeJobs{} tâches, dont \FilLakeModules{} modules recompilés` (rendered PDF p. 30: *"une seconde construction complète a été faite avec lake build ... : 19 598 tâches, dont 0 modules recompilés"*)
   - **What is wrong:**
     1. Overstated phrasing: in `docs/elenchus/autoresearch/thread_tau_designs/outputs/lake_route.jsonl` (`lake_build_output.txt`), `modules_built` is `[]` (`0`) because all `.olean` artifacts were already cached (`Replayed` log lines only, zero modules compiled from source). Calling a cached zero-recompilation `lake build` check *"une seconde construction complète"* overstates what ran.
     2. French number agreement: in French, `0` takes the singular (*"0 module recompilé"*, not *"0 modules recompilés"*).
   - **Evidence:** `sed -n '1p' docs/elenchus/autoresearch/thread_tau_designs/outputs/lake_route.jsonl` shows `"jobs": 19598, "modules_built": []`.
   - **Severity:** `imprecision`

10. **`docs/elenchus/autoresearch/programme/PRINCIPLES.md` lines 60, 220, 319–320, 382 vs lines 415 & 433 and `REGISTER.md`**
    - **Sentence quoted:**
      - Lines 319–320: `**E2. Failures kept as boundaries.** What the repository does: [../REGISTER.md](../REGISTER.md) (88 hypotheses) and [../CORRECTIONS.md](../CORRECTIONS.md) (19 rows, 8 replaced by a new statement).`
      - Line 60 / Line 220 / Line 382: `Genocchi in Lean` (under "What is missing") / `B for n ≤ 9; a written proof for every n, read by nobody` / `Where it stops: Genocchi in every degree`.
    - **What is wrong:** Internal self-contradictions in `PRINCIPLES.md` (which was revised on `2026-12-28`):
      1. Lines 319–320 state that `../REGISTER.md` has `88 hypotheses` and `../CORRECTIONS.md` has `19 rows`, whereas at `bbf9885` `REGISTER.md` has `143` hypotheses and `CORRECTIONS.md` has `23` rows.
      2. Lines 60, 220, and 382 still classify the Genocchi coefficient theorem (`O3`) as unproved in Lean, contradicting lines 415 and 433 of the same file (`GenocchiCoefficient.genocchi_coeff`, Tier A in `JOURNAL_V1_AXIOMS.txt`).
    - **Evidence:** `head -n 6 docs/elenchus/autoresearch/REGISTER.md` (`143 hypotheses`); `grep -c '^| H' docs/elenchus/autoresearch/CORRECTIONS.md` (`23`); `sed -n '60p;220p;319,320p;382p;415p' docs/elenchus/autoresearch/programme/PRINCIPLES.md`.
    - **Severity:** `imprecision`

11. **`docs/elenchus/autoresearch/deep/H45.md` lines 34–35 (new Section 7)**
    - **Sentence quoted:** `` `dualscale/lean/DualScale/Elenchus/Autoresearch/H45Complete.lean` proves, for every m, on the objects of `H45.lean` unchanged: - `a1_sub_a0`, `a2_sub_a1`: a1 - a0 and a2 - a1 are the coefficients of D1 and D2 of section 3; ``
    - **What is wrong:** While `a1_sub_a0` (line 125) and `h45_complete` (line 369) are proved for every `m : ℕ`, `a2_sub_a1` (line 136) is stated and proved only for `j + 1` ($m \ge 1$), not *"for every m"* (at $m = 0$, $a_2(0) - a_1(0) = 1 - 1 = 0$ because the $n = 0$ constant term $1$ cancels before $D_2$ starts at $n = 1$).
    - **Evidence:** `sed -n '125,139p' dualscale/lean/DualScale/Elenchus/Autoresearch/H45Complete.lean` shows `theorem a2_sub_a1 (j : ℕ) : (a2 (j + 1) : ℤ) - a1 (j + 1) = ...`.
    - **Severity:** `imprecision`

12. **`docs/elenchus/autoresearch/deep/H45.md` line 14 (and `docs/elenchus/autoresearch/results/H45.json` lines 74–75)**
    - **Sentence quoted:** `Six sharper or reversed claims all fail on data, as they should: reversed ordering, a2 <= a1 + 1, a1 <= a0 + 1, a2(n) <= a1(n-1), a1(n) <= a0(n) + a0(n-1), plus the round-1 controls. The one "strict from n = 12" claim holds, and the proof explains it.`
    - **What is wrong:** `experiments/h45_deep.py` lines 71–78 defines a 6-entry dictionary `pert` containing **5** refuted perturbations (`all_fail_as_expected` is checked on all 6 `True` booleans, including the positive check `"strict_a0<a1_from_n=12": strict_01_from_12 == []`, which *holds* rather than failing). Also, *"strict from n = 12"* applies only to $a_0(n) < a_1(n)$, since $a_1(13) = a_2(13) = 4$.
    - **Evidence:** `sed -n '68,83p' docs/elenchus/autoresearch/experiments/h45_deep.py`.
    - **Severity:** `imprecision`

13. **`docs/book/parcours/chapitres/c11_ouvert.tex` line 44, and `docs/elenchus/autoresearch/register/make_register.py` line 61 (`paper_round8` Table 2 row H14)**
    - **Sentence quoted:** `c11_ouvert.tex` line 44: `les congruences de H14 sur le genre elliptique de K3 (jusqu'à $D = 10^5$)` and `make_register.py` line 61: `"H14": "finite range (D < 100000)",`
    - **What is wrong:** Boundary imprecision by 4 discriminants: `open_hypotheses_review/outputs/h14_D_below_100000_output.txt` (`N = 25000`, giving $4N - 4 = 99996$) tested $0 < D < 99996$ (as accurately recorded in `results/H14.json`), leaving $D \in \{99996, 99999, 100000\}$ outside the tested range.
    - **Evidence:** `head -n 3 docs/elenchus/autoresearch/open_hypotheses_review/outputs/h14_D_below_100000_output.txt` prints `range: 0 < D < 99996 (N = 25000)`.
    - **Severity:** `imprecision`

14. **`docs/elenchus/autoresearch/register/make_register.py` line 121 (`paper_round8` Table 3 row H21)**
    - **Sentence quoted:** `H21 | Control, expected false: no congruence of that shape for the primes 11 to 61. | results/H21.json; H21.lean | the negative statement is what holds`
    - **What is wrong:** Pairing `results/H21.json; H21.lean` without qualification for *"primes 11 to 61"* overstates the Lean scope: `H21.lean` proves `noCongruence_l` only for the **7 primes 11 to 31** (`11, 13, 17, 19, 23, 29, 31`), whereas primes `37..61` are checked only in Python (`results/H21.json`).
    - **Evidence:** `sed -n '1,6p;191,214p' dualscale/lean/DualScale/Elenchus/Autoresearch/H21.lean`.
    - **Severity:** `imprecision`

15. **`docs/book/parcours/chapitres/c08_e8.tex` lines 14–15 (rendered in `docs/book/parcours/main.pdf` p. 25)**
    - **Sentence quoted:** `Le fichier démontre aussi que huit racines simples engendrent le réseau, avec pour matrice de Gram la matrice de Cartan $E_8$ de Mathlib.`
    - **What is wrong:** As documented in `E8SphericalDesign.lean` line 1075 (`/-! ## Eight roots in the lattice with the E₈ Cartan matrix`), Lean proves that the eight chosen vectors lie in `rootsDoubled`, generate `latticeE8` over $\mathbb{Z}$, and have Gram matrix `4 • CartanMatrix.E 8` in doubled coordinates; it does not formalize a positive/simple-root base predicate showing they are *simple roots* of the root system.
    - **Evidence:** `sed -n '1075,1125p' dualscale/lean/DualScale/Elenchus/Autoresearch/E8SphericalDesign.lean`.
    - **Severity:** `imprecision`

16. **`dualscale/rust/elenchus_checks/README.md` line 21 (`dualscale/rust/elenchus_checks/make_readme.py` line 113 vs line 171)**
    - **Sentence quoted:** `Wall time 1084.27 s, largest resident memory 480 MiB, exit code 0.`
    - **What is wrong:** `OUTPUT.meta.json` has `"max_rss_kb": 492268`, which is $492268 / 1024 = 480.73\text{ MiB}$ (`481 MiB` rounded). `make_readme.py` truncates via integer division `// 1024` on line 113 (`480 MiB`) while rounding via `round(... / 1024)` on line 171 (`34 MiB` for `34752 / 1024 = 33.94 MiB`).
    - **Evidence:** `cat dualscale/rust/elenchus_checks/OUTPUT.meta.json` (`"max_rss_kb": 492268`) and `sed -n '113p;171p' dualscale/rust/elenchus_checks/make_readme.py`.
    - **Severity:** `imprecision`

17. **`docs/book/parcours/main.tex` line 105, `chapitres/c11_ouvert.tex` lines 38 & 48, and `build_book.py` line 502 (rendered in `docs/book/parcours/main.pdf` pp. 33, 37–38) — French publication quality**
    - **Sentence quoted:**
      - Rendered PDF pp. 37–38 (`[4], [6], [7], [8], [11], [12], [13]`): *"The paper that introduced spherical designs; cited for the definition. Not opened here..."*, *"Cited only for the list of the 23 root systems. Not opened here: the list is taken from the secondary sources BalakrishnanCraigOno2020 and ManningCoe2023..."*, *"293 :113–134"*, *"doi : 10.1007/BF03187604"*, *"arXiv :1111.0772v2"*.
      - Rendered PDF p. 33 (`c11_ouvert.tex` lines 38 & 48): *"arXiv :2306.16266"* and *"formes modulaires fictives"*.
    - **What is wrong:**
      1. Language & raw BibTeX keys in a French monograph: 7 of the 8 bibliography notes printed on pp. 37–38 are in English (copied verbatim from `dualscale.bib`), and 4 print raw internal BibTeX keys (`BalakrishnanCraigOno2020`, `ManningCoe2023`, `Venkov2001`, `Nossek2013`), two of which do not exist in the book's bibliography.
      2. French `polyglossia` colon-spacing artifacts: high punctuation spacing inserts spaces inside `arXiv :2306.16266` (`c11_ouvert.tex` line 38, not wrapped in `\code{}` or `\nolinkurl{}`) and throughout `plainnat` volume-page ranges, DOIs, and arXiv identifiers (`293 :113–134`, `43 :273–307`, `doi : 10.1007/...`, `arXiv :1111.0772v2`).
      3. Terminological drift: Chapters 1 and 9 render *mock theta functions* as *"fausses fonctions thêta"* (which in specialized French number theory risks confusion with Rogers' *false theta functions*; Zagier's Bourbaki exposé uses *fonctions mock thêta*), whereas Chapter 11 line 48 switches to *"formes modulaires fictives"* for *mock modular forms*.
    - **Evidence:** `pdftotext /mnt/data/xdev-cache/agora-wt/agy-review-r8-book-out/book_parcours.pdf - | grep -n "arXiv :\|doi :\|Not opened here\|formes modulaires fictives"`.
    - **Severity:** `style`

---

## What Was Checked and How

All reviewer scripts and raw outputs are saved in `/mnt/data/xdev-cache/agora-wt/agy-review-r8-book-out/` (`OUT`), with zero tracked or untracked modifications left in the repository worktree.

1. **Clean Builds & Full PDF Reading (`OUT/paper_round8.pdf`, `OUT/paper_round8.txt`, `OUT/book_parcours.pdf`, `OUT/book_parcours.txt`):**
   - Built `paper_round8` sequentially under `taskset -c 2,3 nice -n 19 python3 docs/elenchus/autoresearch/paper_round8/build_paper.py` (`BUILD OK`, 14 pages, clean `pdflatex`/`bibtex`).
   - Built `book/parcours` sequentially under `taskset -c 2,3 nice -n 19 python3 -I docs/book/parcours/build_book.py --root .` (`build_book: 0 problem(s)`, 42 pages, clean `xelatex`/`bibtex`).
   - Extracted and read full rendered PDF texts of both builds (`paper_round8.txt`, `book_parcours.txt`) plus `docs/elenchus/autoresearch/deep/H45.md` and `dualscale/rust/elenchus_checks/README.md`.

2. **Step 1 — Every Number Against Its Source (`OUT/step1_check_numbers.py`, `OUT/step1_deep_audit.py`, `OUT/step1_numbers_report.json`, `OUT/step1_h_results_summary.json`):**
   - Verified 143 automated assertions across `REGISTER.md`, all `docs/elenchus/autoresearch/results/H*.json` (`H01–H143` and restricted `H01–H88`), `CORRECTIONS.md`, all 10 `*_AXIOMS.txt` ledgers (`ROUND5`, `ROUND8`, `OPEN_ITEMS`, `JOURNAL_V1`, `SPHERICAL_DESIGN`, `ROUND9_KERNELS`, `E8_SPHERICAL_DESIGN`, `H45_COMPLETE`, `dualscale/lean-niemeier/AXIOMS.txt`, `ROOT_DESIGN_AXIOMS.txt`), `dualscale/rust/elenchus_checks/OUTPUT.jsonl`, `OUTPUT.meta.json`, `PROBE_OUTPUT.jsonl`, `NORM_SQUARES_OUTPUT.jsonl`, `NORM_SQUARES_OUTPUT.meta.json`, `paper_principles/ci_run.json` (both HEAD run `52263753377` and commit `ae59378` run `52250582660`), `explore_mordell5_output.txt`, `involution_tower_output.txt`, `open_hypotheses_review/outputs/*`, and the three evidence folders (`thread_tau_designs`, `open_item_o6b_e8`, `hypothesis_h45`, including all `37 + 46 + 26` mutant/control exit codes and SHA-256 prefixes).
   - Verified byte-for-byte that `make_readme.py` regenerates `dualscale/rust/elenchus_checks/README.md` from the committed `.jsonl`/`.meta.json` files.
   - Confirmed that `H01–H88` corresponds *exactly* to rounds 1–8 (`88` hypotheses: `19 keep [7 L, 6 C, 6 F], 45 known, 18 false, 6 discard`; rounds 6–8 = `H77–H88` = `12`; `19` corrections rows in `H01–H88` with `8` new IDs and `3` unreplaced), while rounds 9–11 account for `H89–H143`.

3. **Step 2 — Every Cited Lean Declaration & Hypothesis (`OUT/step2_extract_lean_context.py`, `OUT/step2_lean_declarations.json`):**
   - Extracted and read all **101** cited Lean declarations together with their enclosing `section`/`variable` hypotheses, custom structures, and definitions across `dualscale/lean/` (`H61Full`, `H61Coefficients`, `H88Checks`, `ThreeTierChecks`, `ThreeTierChecks2`, `IntuitionOpen`, `IntuitionChecks`, `SphericalDesign`, `SphericalDesignSeven`, `E8SphericalDesign`, `A2SphericalDesign`, `H45`, `H45Complete`, `H21`, `H14`, `H42`, `H27Carlitz`, `LevelTwoTrace`, `H65`, `RealZeroIntervals`, `OddDeterminationChecks`, `GenocchiCoefficient`) and `dualscale/lean-niemeier/` (`TauCongruences`, `Tau691`, `Tau691Unconditional`, `Bridge`, `Rootful`, `RootSystems`, `RootDesign`, `RootDesignSpherical`).
   - Verified zero missing names, zero `sorry`/`admit` in cited modules, standard axioms only (`propext`, `Classical.choice`, `Quot.sound`) in all ledgers, non-vacuity of definitions (`SphericalDesign.IsSphericalDesign` uses Mathlib's `Measure.sphere` Hausdorff surface measure; `CartanRootSystem` is instantiated by all 23 Niemeier root systems; `H45.lean` and `H45Complete.lean` share identical `F0, F1, F2, a0, a1, a2` definitions with the $n=0$ convention explicitly documented in `a1_eq_sum_succ`).

4. **Step 3 — Independent Pure-Python Exact Recomputations (`OUT/step3_recompute_math.py`, `OUT/step3b_rust_math.py`, `OUT/step3_math_report.json`):**
   - Wrote standalone Python scripts using only the standard library (`fractions.Fraction`, exact big integers) and independently verified all 22 mathematical suites (`0` failures):
     - Euler pentagonal series $= \prod_{n \ge 1}(1-q^n)$ to $q^{200}$; $\tau(1..10)$; $1728\Delta = E_4^3 - E_6^2$ and $691 E_{12} = 441 E_4^3 + 250 E_6^2$ to $q^{200}$; Ramanujan's congruence $\tau(n) \equiv \sigma_{11}(n) \pmod{691}$ for all $1 \le n \le 200$; $B_{12} = -691/2730$; Leech shells mod $65520$ and $r_{\Lambda_{24}}(4) = 196560$.
     - Cartan reflection-closure root systems ($A_1, A_2, A_3, D_4, D_5$), identity $\sum_{\alpha \in \Phi}\langle x,\alpha\rangle^2 = 2h\,B(x,x)$ across 325 test vectors, and Remark 5.2 witnesses ($\mathbb{Z}^2$ axes; unequal lengths).
     - All 23 rootful Niemeier root systems (rank sum $24$, uniform $h$ across components, 18 distinct $h$, $|R| = 24h$, $196560 - 576h > 0$ for $1 \le h \le 46$, spherical 3-design moments, and explicit non-4-design failure against $\frac{3}{24\cdot 26}|R| = \frac{3}{26}|R|$).
     - Remark 6.7 (`594` vs maximum `242` in dimension 9; degree-4 single-component spherical 4-design classification $\{A_1, A_2, D_4, E_6, E_7, E_8\}$ among $A_n, D_n, E_6, E_7, E_8$).
     - $E_8$ 240 roots, inner-product distribution `{-2: 1, -1: 56, 0: 126, 1: 56, 2: 1}`, identities $P_2 = 240 p_2$, $P_4 = 576 p_2^2$, $P_6 = 1920 p_2^3$, unit-sphere even moments $30, 9, 15/4$ matching sphere averages $1/8, 3/64, 15/512$, and 8th-moment witnesses $P_8(e_1+e_2) = 9984$ and $P_8(1,1,0,\dots,0)/\text{norm} \mapsto 7464$ vs radial target $7680$ ($105/4096 \cdot 240 \cdot 16^4 / 128 = 7680$).
     - $A_2$ 5-design / non-6-design and $A_2^k$ ($k \ge 2$) 3-design / non-4-design.
     - H45 seventh-order mock theta functions $\mathcal{F}_0, \mathcal{F}_1, \mathcal{F}_2$ recomputed up to $m = 200$ by two independent exact methods (direct $q$-series expansion and difference series $D_1, D_2$), confirming $0 \le a_0(m) \le a_1(m) \le a_2(m)$ for all $0 \le m \le 200$, zeros $\{m \le 200 : a_0(m) = 0\} = \{2, 6\}$, equality sets $\{m \le 200 : a_0(m) = a_1(m)\} = \{0, 1, 3, 5, 7, 11\}$ and $\{m \le 200 : a_1(m) = a_2(m)\} = \{0, 1, 3, 4, 7, 9, 13\}$, first strict index $m = 14$, and numerical semigroup gap checks.
     - H61 involution tower $E_2 \dots E_{18}$ in exact rational arithmetic (all integral, matching `H61Coefficients.lean`, Table 4, and Genocchi numbers $G_{2n-2}$); H88 $g_0 \dots g_8$ and $c_0 \dots c_8$ and Zwegers Prop. 4.13 constants; H83(b) alternating $\mathbb{Z}^6$ theta series to $n = 200$; H76/H107/H108/H109 norm-square DP up to $n = 5000$ and Proposition 11 (`79` needs `19` for $c \ge 11$).

5. **Step 4 — Citations:**
   - Checked all 11 bibliography items of `paper_round8`, all 14 bibliography items of `book/parcours`, `dualscale/lean-niemeier/lake-manifest.json` (`TauCeti` commit `d91980bdc255e6e50506be147ad9bcb88eb9fcc0`), OEIS `A053275–A053277`, and inline arXiv/DOI citations via repository sources and web/arXiv/DOI metadata queries.

6. **Steps 5 & 6 — Cross-Document Consistency, Overclaims, and French Language:**
   - Cross-checked `book/parcours`, `paper_round8` (`main.tex` & `zenodo.json`), `REGISTER.md`, `CORRECTIONS.md`, `PRINCIPLES.md`, `programme/o1_mordell/README.md`, `deep/H45.md`, and `dualscale/rust/elenchus_checks/README.md`.
   - Audited every occurrence of *"prouvé"*, *"démontré"*, *"théorème"*, *"nouveau"*, *"certifié"*, and *"calcul"* in `book/parcours` and `paper_round8` (finding strong epistemic discipline overall, except the stale/overstated sentences reported in Findings 2, 4, 5, 7, 8, 9, 11, 14, 15) and scanned `book_parcours.txt` for French grammatical and typographic defects (Findings 2, 7, 9, 17).

---

## Not Checked

1. **Local `lake build` and Lean mutant execution:** Per the review rules (*"Do not run `lake build` (the hosted runs already did); reading Lean sources and `grep` are enough"*), Lean files and mutant copies were not recompiled locally; CI run metadata (`ci_run.json`), `#print axioms` ledgers, SHA-256 hashes, and Lean source declarations/hypotheses were audited instead. Tactic proof bodies of unmodified modules and internal tactic proofs inside external `TauCeti` (`d91980bd`) were not line-by-line hand-replayed.
2. **Full-range Rust & multi-minute interval runs:** `dualscale/rust/elenchus_checks` was not recompiled or re-run at `10^9` (`~18 min` on 8 cores), and `experiments/h88.py` / `explore_mordell5.py` / `o1_check.py` were not re-executed; instead, exact small-range Python recomputations ($n \le 5000$ for H76/H107–H109, $n \le 200$ for H83(b) and H45, $2n \le 18$ for H61, symbolic constants/recurrences for H88 & Zwegers Prop. 4.13) and `make_readme.py` output equivalence were verified.
3. **Paywalled or unindexed full texts not directly opened by the reviewer:**
   - `Watson1937` (*Proc. London Math. Soc.* (2) **42**, 274–304), `GordonMcIntosh2003` (*Ramanujan J.* **7**, 193–222), `GordonMcIntosh2012` (*Ramanujan J.* **27**, 225–249), and `L. Wang 2017` (*J. Number Theory* **175**, identity (1.9), verified indirectly via `Baruah–Begum 2019` `arXiv:1908.07741`).
   - `Chan2005Cranks` (*Acta Arith.* **120** (2005), 107–143): bibliographic metadata and abstract confirming resolution of Ramanujan's conjecture on the ten crank tables of page 61 were verified, but internal numbering (`Corollary 2.1.2`) and the specific `214` entry in the paywalled PDF were not opened.
   - `FaulhuberPetersen2026` (`arXiv:2611.06278`): title, authors, and abstract were verified, but the full PDF proof body was not read (hence Finding 8(2) on pointwise strictness for every $p \in (0,1)$).
   - `Venkov1978` (*Trudy Mat. Inst. Steklov.* **148**), `Venkov2001` (*Monogr. Enseign. Math.* **37**, pp. 10–86; Théorème 3.2 verified via `Nossek2013` `arXiv:1111.0772v2` Theorem 2.2), `Andrews1986Fifth` (*Trans. Amer. Math. Soc.* **293**, 113–134), `Hickerson1988b` (*Invent. Math.* **94**, 661–677), and `Selberg 1938` (attributed via `Hickerson1988b`).
   - Internal Lean declaration names cited in Chapter 11.4 inside external GitHub repositories (`e8Set_isSphericalDesign_seven` in `google-deepmind/formal-papers-2022`, `SphericalDesign.lean` in `cslib-community/cslib-frontier`, `CBirkbeck/LeanBridge`, and commits of `faenuhr/TauCeti` after `d91980bd`): repository existence and scope were confirmed via web search, while unindexed internal Lean identifier names inside those third-party repos could not be grepped directly.
