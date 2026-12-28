# Ramanujan Neuro-Symbolic Mathematics: Dual-Scale Geometry & $K3 \times T^2$ (release v4.2; Elenchus Canon v3.3)

Welcome to the **Ramanujan Neuro-Symbolic Mathematics** pipeline (`SocrateAI-Scientific-RajMathRecovery`). This repository implements an auditable neuro-symbolic verification program connecting Srinivasa Ramanujan's complete mathematical works ($q$-series, partitions, continued fractions, mock modular forms, $\tau(n)$, $1/\pi$ series, Ramanujan sums, highly composite numbers), $K3 \times T^2$ dual-scale geometry, and regularized hydrodynamic models under strict Lean 4.33.1 kernel verification, ChromaDB RAG grounding, and the **Socratic Elenchus** prover–skeptic–negative-control methodology.

---

## Status at a glance (27 December 2026)

- **Latest release:** [v4.2](https://github.com/xaviercallens/SocrateAI-Scientific-Agora-RamanujanNeuroSymbolic/releases/tag/v4.2) (27 December 2026). The sections from "Epistemic Protocol" to "Verification Commands" below describe the state at v3.3 (27 November 2026) and are kept as they were; what came after is in ["Since v3.3"](#since-v33-releases-v34-to-v42) and the sections that follow it.
- **Pull request [#13](https://github.com/xaviercallens/SocrateAI-Scientific-Agora-RamanujanNeuroSymbolic/pull/13)**, merged into `main` on 27 December 2026 (release v4.2): Ramanujan's τ congruences modulo 27, 25, 49 and 125, zeros of Niemeier lattice sums, autoresearch rounds 5 to 8, five proofs (H61, H62, H65, H71, H76) and the five principles made precise.
- **Who wrote this:** the mathematics, the Lean files and the documents of the releases after v3.3 were written by AI agents working for the owner. **No human mathematician has reviewed them.** A Lean theorem is checked by the kernel for the statement it states and for nothing else. **No claim of novelty is made** anywhere in this repository; where a literature check was done, it found the results known or could not conclude.
- **Not proved**, among the things the documents talk about: τ(n) modulo 2¹¹; Niemeier's classification (the list of 24 is complete only under an explicit hypothesis); any zero of the lattice sum of A₂¹²; the converse half of H76; that the coefficients forced by the law of H61 are integral in every degree (the law itself is in Lean since round 6, [H61Full.lean](dualscale/lean/DualScale/Elenchus/Autoresearch/H61Full.lean)); the asymptotic expansion behind H87 and H88. Each document has its own "what is not proved" section.
- **Register of the 88 hypotheses of the search loop** (27 December 2026), by status and level of evidence, and what replaced each refuted one: [REGISTER.md](docs/elenchus/autoresearch/REGISTER.md), [CORRECTIONS.md](docs/elenchus/autoresearch/CORRECTIONS.md). See [the section below](#register-of-the-88-hypotheses-and-round-8-27-december-2026).

---

## Epistemic Protocol (Tiers A, B, L, C, X)

Every mathematical assertion, database entry, and theorem in this repository carries one of **five explicit epistemic tiers**, enforced by [docs/v3_paper/main.tex](docs/v3_paper/main.tex), [docs/RAMANUJAN_LEAN4_ELENCHUS_ROADMAP.md](docs/RAMANUJAN_LEAN4_ELENCHUS_ROADMAP.md), and [dualscale/ci/audit_lean.py](dualscale/ci/audit_lean.py):

| Tier | Classification | Admission Criterion |
|---|---|---|
| **Tier A** | Machine-checked | Lean 4 proof with `#print axioms` strictly within `{propext, Classical.choice, Quot.sound}` ($\subseteq \{\texttt{propext}\}$ for all **591** live kernel theorems); zero `sorry`, zero custom `axiom`, zero vacuity. |
| **Tier B** | Established literature / Catalog match | Peer-reviewed theorem cited in `dualscale/refs/bib/dualscale.bib`, or exact 30-term $\mathbb{Q}[[q]]$ classical catalog match (mock theta functions, Rogers–Ramanujan $G(q)$). |
| **Tier L** | Literature hypothesis parameter | Established external theorem (e.g., Aubin–Lions compactness, Rademacher asymptotics, Sturm bound, Jacobi Triple Product) passed explicitly as a theorem hypothesis parameter rather than declared as a global `axiom`. |
| **Tier C** | Conjecture / Open heuristic | Automated search candidates, unverified manuscript transcriptions (`TRANSCRIBED_OPEN`), or open conditional targets (e.g., Hypothesis U, `FractureConjecture`). |
| **Tier X** | Falsified / Quarantined | Explicitly refuted conjectures (M2 spectral gap, M3 CFM elliptic angle, 14 Campaign v2 OCR typos) or quarantined mock-proxy checks (legacy $S_{12}$ moduli-map reclassification). |

### Strict CI Rules (R1–R5)

Continuous integration ([.github/workflows/dualscale_ci.yml](.github/workflows/dualscale_ci.yml)) enforces five automated epistemic gates:

- **Rule R1 (No Custom Axioms):** Global `axiom` declarations are prohibited in active `.lean` files (`audit_lean.py`, `mathesis_gate.py`).
- **Rule R2 (Tracked `sorry`):** Any `sorry` marks a target OPEN (never Tier A) and fails the R1–R3 CI gate (`0` `sorry` in the active tree).
- **Rule R3 (Anti-Vacuity):** Prohibits `Prop := True`, `:= by trivial`, reflexive `x = x := by rfl`, core type shadowing (`def Real := Float`), pinned physical constants (`alpha_prime := 1`), and zero-stub operators (`:= 0`).
- **Rule R4 (Citation Audit):** [dualscale/ci/audit_citations.py](dualscale/ci/audit_citations.py) verifies that all citations in `docs/v3_paper` and `docs/v2.1_paper` resolve in [dualscale/refs/bib/dualscale.bib](dualscale/refs/bib/dualscale.bib) with **0 unused bibliography entries**.
- **Rule R5 (Exact Certificates):** `run_certificates.py` and `verify_qseries.py` enforce exact-arithmetic agreement over $\mathbb{Z}/\mathbb{Q}$ between JSON certificates, CSV ledgers, and Lean 4 kernel theorems.

---

## Campaign v2 + Wave 4 Exact Verification Truth

Campaign v2 and Wave 4 regenerated the entire Ramanujan manuscript extraction and formalization pipeline in exact $\mathbb{Z}/\mathbb{Q}$ arithmetic with live Lean 4.33.1 kernel verification:

- **Complete Manuscript Corpus:** **839 / 839** pages processed with **0** extraction errors (133 Narosa 1988 *Lost Notebook* facsimile sheets, 8 Ramanujan letters from Ono, and 698 pages of Notebooks 1–3).
- **Structured Database (`namagiri.db`):** **2,458** rows (**70** Tier A verified occurrences, **10** Tier B exact classical catalog matches for 3rd/5th/6th-order mock theta functions and Rogers–Ramanujan $G(q)$, **2,378** Tier C `TRANSCRIBED_OPEN` entries, **0** vacuous rows).
- **Unique Dedekind $\eta$-Quotients:** **54** unique exact $\eta$-quotients verified in 30-term $\mathbb{Q}[[q]]$ arithmetic (25 satisfying Ono's Theorem 1.64 congruences on $\Gamma_0(N)$, 37 with non-negative Fourier coefficients, 17 alternating-sign indices).
- **Live Zero-Custom-Axiom Lean 4.33.1 Kernel Theorems:** **591** live theorems verified with `#print axioms` $\subseteq \{\texttt{propext}\}$ via `lean` v4.33.1 + `mathesis_gate.py`:
  - `dualscale/lean/DualScale/Discovery/CampaignV2Verified.lean`: **275** theorems covering all 54 unique $\eta$-quotients (weight, $c_{\text{eff}}(0)$, $E_0$, Ono congruences, 12-term $q$-series) and 5 unmerged finite-order $q^{15}$ Ramanujan `LHS = RHS` identities.
  - `dualscale/lean/DualScale/Discovery/AllNAndPropositionsVerified.lean`: **63** exported theorems covering universal $\forall n$ proofs (`eq_d6899de389_all_n`, `eq_c23aa45585_all_n`) and conditional JTP lifts (`eq_d6899de389_eta_all_n_of_jtp`, `eq_c23aa45585_eta_all_n_of_jtp`), universal $\forall\text{len}$ unmerged Dedekind factorization proofs (`eq_460927b577_all_len`, `eq_2847c49f95_all_len`), exact level-12 weight-1 Nebentypus $\chi(d)=(-3/d)$ compatibility and Sturm-bound conditional upgrade $B(\Gamma_0(12),1)=2<15$ (`eq_0722eebfe8_all_n_conditional`), universal `EtaQuot` algebra, live RAMA Deep Burn kernel invariants (`deepBurn_ceff_cusp0`, `deepBurn_weight`, `deepBurn_E0`, `deepBurn_ono_false`, `deepBurn_prefix_10`, `deepBurn_has_negative_coeff`), `sym2_recurrence_int`, exact `QPos` T-duality, and certified refutations.
  - `dualscale/lean/DualScale/Discovery/RamanujanElenchusCanon.lean`: **253** theorems (including **20** executable `neg_ctrl_*` Elenchus negative controls) across 8 core Ramanujan domains: universal Euler Odd=Distinct partition theorem (`∀ n`, `∀ len`) & pentagonal recurrence, Ramanujan mod 5/7/11 partition congruences & conditional generating lifts, Ramanujan $\tau(n)$ (`Δ(q)/q`, multiplicativity, Hecke recurrences, $\bmod 691$, Deligne bounds), universal prime Ramanujan sums $c_p(n)$, universal Euler–Wallis continued-fraction determinants & Rogers–Ramanujan $R(q)/G(q)/H(q)$, 3rd-order mock theta functions ($f, \phi, \psi$ + Watson/Ramanujan identities), universal minimality of Taxicab `1729` & first 10 Highly Composite Numbers, and Ramanujan's 1914 $1/\pi$ 14/15-digit rational brackets + universal `< 10^{-7}` term-ratio convergence bound.
- **Auto-Refuted OCR Typos:** **14** OCR-corrupted equations (`typo01`–`typo14`) automatically refuted by exact coefficient mismatch in $\mathbb{Q}[[q]]$ and live-verified in the Lean 4.33.1 kernel.
- **Multi-Collection ChromaDB RAG Corpus (`data/chromadb/`):** **6,706** indexed vector chunks across three persistent collections (`src/literature/chroma_kb.py`):
  - `ramanujan_literature_v1` (**3,870** chunks): **44** curated arXiv papers across 8 pillars (`docs/literature/corpus_manifest.json`).
  - `ramanujan_primary_works_v1` (**2,732** chunks): Andrews & Berndt *Ramanujan's Lost Notebook* Parts I–IV (1,730 pages) + Campaign v2 839-page DB primary records.
  - `rama_repo_artifacts` (**104** chunks): v3.2 paper, BibTeX, literature review, Elenchus roadmap, and validation ledgers.

---

## Milestones & Honest Epistemic Status

| Milestone | Scope | Current Status |
|---|---|---|
| **M1** | Conjectural Dictionary (Conjectures 1–5) | **Scaffolded (R1–R3 clean)** — formalized with explicit hypothesis parameters; no global `axiom` or `sorry`. |
| **M2** | Triad Circulant Spectral Gap | **FALSIFIED (`FAIL` / Tier X)** — tested circulants ($p \in \{2,3,5\}$, nominal $k \in \{3,4,6\}$, actual regularity $2k \in \{6,8,12\}$) violate Alon–Boppana ($\lambda_2 > 2\sqrt{k-1}$). Exact squared-integer refutations kernel-proved in `AllNAndPropositionsVerified.lean`. |
| **M3** | CFM Elliptic-Angle Proxy | **FALSIFIED (`FAIL` / Tier X)** — Constantin–Fefferman–Majda Lipschitz constant $\frac{4}{3}\pi$ strictly mismatches the elliptic proxy $\frac{16}{9}\pi$ (gap $\frac{4}{9}\pi \neq 0$). Kernel-proved in `AllNAndPropositionsVerified.lean` and `DualScale/CFM/Basic.lean`. |
| **M4** | $\operatorname{Sym}^2(L_2)$ Lock & $S_{12}$ Provenance | **Split: $\operatorname{Sym}^2(L_2)$ Tier A / $S_{12}$ proxy Tier X** — `sym2_recurrence_int` (over $\mathbb{Z}$) and constant/variable-coefficient $\mathbb{R}$ versions (`DualScale/K3Lock/Basic.lean`) are Tier A. Legacy $S_{12}$ reclassification (`S12_vs_K3.json`, `S12_vs_elliptic.json`, `s12_ledger.csv`) is **quarantined as Tier X**: `s12_recurrence` in `values.json` is Apéry's $\zeta(3)$ sequence (`OEIS A005259`, $u_5 = 819\,005$, residual $765\,005 \neq 0$). |
| **M5** | Hypothesis U $\implies$ Smoothness | **Strictly Conditional Tier C** — `DualScale/NS/HypothesisU.lean` and `DualScale/Physics/MasterDualScale.lean` prove only conditional deductions taking Hypothesis U (Tier C) and Aubin–Lions (Tier L) as explicit hypotheses. The Fluid/Gravity correspondence operates strictly in the slow-derivative hydrodynamic regime (BHMR 2008) which breaks down at diverging gradients/enstrophy, and Tao's (2016) finite-time blowup barrier for averaged 3D Navier–Stokes rules out generic energy/dyadic regularity proofs. |
| **M6** | Campaign v2 & Wave 4 Regeneration | **Completed (Tier A Kernel Verified)** — 839/839 pages, 2,458 DB rows, 54 unique $\eta$-quotients, 338 live zero-custom-axiom Lean 4.33.1 theorems, 14 OCR typo refutations. |
| **M7** | Publication & Release Packages | **Completed (v3.2)** — Bilingual compendia, v3.2 research paper, arXiv source tarball, consolidated release zip with SHA-256 manifest, and 54-sequence OEIS payload. |
| **M8** | Socratic Elenchus Full-Formalization Canon & Roadmap | **Completed & Blind-Audited (`APPROVED`, 0 defects)** — 6,706-chunk ChromaDB KB (44 arXiv papers + Andrews–Berndt Lost Notebook Parts I–IV), 253 new live Lean 4.33.1 theorems incl. 20 negative controls (`RamanujanElenchusCanon.lean`, **591** total live theorems), 10-domain / 12-milestone roadmap (`docs/RAMANUJAN_LEAN4_ELENCHUS_ROADMAP.md`), and Owner's Epistemic Ledger (`dualscale/certificates/ramanujan_elenchus_audit_ledger.json`). |

---

## Since v3.3: releases v3.4 to v4.2

| Release | Date | Content, as titled on GitHub |
|---|---|---|
| v3.4 | 29 Nov 2026 | Lean port to Mathlib 85e3a25, certification loop, first unconditional proofs from Ramanujan's letters to Hardy |
| v3.5 | 29 Nov 2026 | Library R3 cleanup: vacuous theorems removed, `groundStateShift` documented as −E₀ |
| v3.6 | 29 Nov 2026 | Hardy–Ramanujan homage books (FR + EN), physics bridge and black-hole theorems |
| v3.7 | 29 Nov 2026 | The Ramanujan student books (FR + EN): diagrams, Lean 4 primer, human proofs |
| v3.8 | 30 Nov 2026 | Manuscripts re-read, Lean results, reviewed mathematics, book Appendix F |
| v3.9 | 30 Nov 2026 | Student books edition 5: Rogers–Ramanujan in Lean, real-data figures, treasure-hunt interludes |
| v4.0 | 30 Nov 2026 | Jacobi cube and Ramanujan congruences mod 5 and 7 in Lean; autoresearch (55 hypotheses); books with Appendix J |
| v4.1 | 26 Dec 2026 | Ramanujan τ congruences (mod 5, 7, 36, 691) and Niemeier lattice shells in Lean; autoresearch round 4 |
| v4.2 | 27 Dec 2026 | Ramanujan τ congruences (mod 27, 25, 49, 125), zeros of Niemeier lattice sums and five proofs in Lean; autoresearch rounds 5 to 8 |

Where to read:

- **Manuscript loop** (133 pages of the lost notebook and 8 letters, re-read from the images by AI readers; an exact-arithmetic ledger): [docs/elenchus/lost_notebook/README.md](docs/elenchus/lost_notebook/README.md). Agreement of a transcribed formula with a 60-term expansion is evidence, not a proof.
- **Lean results from the lost notebook and the letters:** `dualscale/lean/DualScale/Elenchus/LostNotebook/` (7 files) and `dualscale/lean/DualScale/Elenchus/Autoresearch/` (44 files, and 20 in its folder `Known/`). These files are not imported by `DualScale.lean`: the `DualScale CI` workflow does not compile them. The workflow `lean-autoresearch` builds twenty modules of `Autoresearch/` (table below); the other files are compiled by hand with `lake env lean <file>` (Lean v4.34.0-rc2).
- **Autoresearch loop** (76 hypotheses, H01 to H76, each frozen before its first test, tested in exact arithmetic): [docs/elenchus/autoresearch/REPORT.md](docs/elenchus/autoresearch/REPORT.md), [DISCOVERIES.md](docs/elenchus/autoresearch/DISCOVERIES.md), rules in [program.md](docs/elenchus/autoresearch/program.md).
- **Student books** (French and English): [docs/book/etudiant/](docs/book/etudiant/README.md).

## Second Lean package: `dualscale/lean-niemeier`

[dualscale/lean-niemeier](dualscale/lean-niemeier/README.md) is a separate Lake package (Lean v4.36.0, Mathlib, the Tau Ceti library and a vendored package of the owner). It holds 15 files on the Niemeier lattices, Ramanujan's differential equations for P, Q, R, the τ congruences, and the zeros of lattice sums. Its ledger [AXIOMS.txt](dualscale/lean-niemeier/AXIOMS.txt) lists the axioms of 169 audited theorems: `propext`, `Classical.choice`, `Quot.sound` only. The definitions of the 23 lattices with roots come from Tau Ceti and were read by AI agents, not by a human ([REVIEW_DEFINITIONS.md](dualscale/lean-niemeier/REVIEW_DEFINITIONS.md)).

Continuous integration has three workflows:

| Workflow | What it builds | What it does not cover |
|---|---|---|
| [dualscale_ci.yml](.github/workflows/dualscale_ci.yml) (`DualScale CI`) | the package `dualscale/lean` as imported by `DualScale.lean`, rules R1 to R5, the unit tests | the files of `Elenchus/Autoresearch` and `Elenchus/LostNotebook`; the package `lean-niemeier` |
| [lean_niemeier.yml](.github/workflows/lean_niemeier.yml) (`lean-niemeier`) | `lake build` of `dualscale/lean-niemeier`, then [check_axioms.py](dualscale/lean-niemeier/check_axioms.py): the axioms printed by `Niemeier/Audit.lean` must equal `AXIOMS.txt`, name by name | the package `dualscale/lean` |
| [lean_autoresearch.yml](.github/workflows/lean_autoresearch.yml) (`lean-autoresearch`) | twenty modules of `dualscale/lean` (one `lake build` call each): H61, H65, H76 (round 5); since 27 December 2026, H61Full, H61Coefficients, ThreeTierChecks, ThreeTierChecks2, IntuitionChecks, H88Checks, Principles; and, for the open items of the five principles, SymmetricInvolution, CatalanInvolution, OddDetermination, OddDeterminationChecks, OddDescent, A2Design, GenocchiCoefficient, SphericalDesign, A2SphericalDesign, PrinciplesOpenItems. Then the axioms printed by [Round5Audit.lean](dualscale/lean/DualScale/Elenchus/Autoresearch/Round5Audit.lean) (68 theorems and lemmas) and [Round8Audit.lean](dualscale/lean/DualScale/Elenchus/Autoresearch/Round8Audit.lean) (175) against [ROUND5_AXIOMS.txt](dualscale/lean/DualScale/Elenchus/Autoresearch/ROUND5_AXIOMS.txt) and [ROUND8_AXIOMS.txt](dualscale/lean/DualScale/Elenchus/Autoresearch/ROUND8_AXIOMS.txt), and of OpenItemsAudit.lean (145), JournalV1Audit.lean (54) and SphericalDesignAudit.lean (105) against [OPEN_ITEMS_AXIOMS.txt](dualscale/lean/DualScale/Elenchus/Autoresearch/OPEN_ITEMS_AXIOMS.txt), [JOURNAL_V1_AXIOMS.txt](dualscale/lean/DualScale/Elenchus/Autoresearch/JOURNAL_V1_AXIOMS.txt) and [SPHERICAL_DESIGN_AXIOMS.txt](dualscale/lean/DualScale/Elenchus/Autoresearch/SPHERICAL_DESIGN_AXIOMS.txt), with the same `check_axioms.py`, then a kernel replay of the twenty modules with `leanchecker` | Mathlib is not replayed (no `--fresh`); the other files of `Elenchus/Autoresearch` (`IntuitionOpen.lean` among them) and `Elenchus/LostNotebook` |

The workflow `lean-niemeier` ran for the first time on pull request #13 (run 51957673105, GitHub-hosted runner, 26 December 2026): success in 23 min 35 s. Its log has the lines `Build completed successfully (19590 jobs).`, `PASS: 169 entries, identical to the ledger; 168 with no axiom other than propext, Classical.choice, Quot.sound; 1 with no axiom` and `Audit passed on 15 file(s).` It ran again on commit `9af16db`, with the controls of `check_axioms.py` as its first step (run 51991368280): success in 5 min 34 s, the build restored from the cache of an earlier run, the same three lines in its log, and `controls: 90 cases (9 that must pass, 81 that must be rejected); 61 altered copies of the script`.

The workflow `lean-autoresearch` was added on 26 December 2026, after those runs. It ran for the first time on commit `37d0a7f` (run 52000334424, GitHub-hosted runner, 26 December 2026): the 12 steps succeeded in 4 min 17 s, with `Build completed successfully (3032 jobs).` after each of the three modules, `PASS: 68 entries, identical to the ledger; 68 with no axiom other than propext, Classical.choice, Quot.sound; 0 with no axiom`, and the replay of the three modules. So H61, H65 and H76 are now compiled on a hosted runner as well. Before that, its steps were run on the author's workstation on 26 December 2026 ([lean_autoresearch_local_run.sh](docs/elenchus/autoresearch/verification/round5/producer_checks/lean_autoresearch_local_run.sh), outputs in [raw/lean_autoresearch_local_first_run.txt](docs/elenchus/autoresearch/verification/round5/producer_checks/raw/lean_autoresearch_local_first_run.txt) and [raw/lean_autoresearch_local_run.txt](docs/elenchus/autoresearch/verification/round5/producer_checks/raw/lean_autoresearch_local_run.txt)): Lake built the three modules (160 s, 265 s, 28 s), `PASS: 68 entries, identical to the ledger; 68 with no axiom other than propext, Classical.choice, Quot.sound; 0 with no axiom`, the script refused a ledger with one entry removed and an output with `sorryAx` added, and `leanchecker` ended with exit code 0 on each module.

On 27 December 2026 the workflow was extended to ten modules (H61, H65, H76 and H61Full, H61Coefficients, ThreeTierChecks, ThreeTierChecks2, IntuitionChecks, H88Checks, Principles) and a second ledger, [ROUND8_AXIOMS.txt](dualscale/lean/DualScale/Elenchus/Autoresearch/ROUND8_AXIOMS.txt). It ran on commit `8d79184` (run 52071732847, GitHub-hosted runner, 27 December 2026): the 12 steps succeeded, the job in 7 min 57 s, with 10 lines `Build completed successfully` (one per module), `PASS: 68 entries, identical to the ledger; 68 with no axiom other than propext, Classical.choice, Quot.sound; 0 with no axiom`, `PASS: 175 entries, identical to the ledger; 175 with no axiom other than propext, Classical.choice, Quot.sound; 0 with no axiom`, and the replay of the ten modules. Later that day it was extended to eighteen modules and four ledgers (open items O2, O3, O5, O6, O10 of the five principles); it ran on commit `9d0f9f1` (run 52110608183, GitHub-hosted runner): the job succeeded in 7 min 44 s, with 18 lines `Build completed successfully` and four `PASS` lines (68, 175, 145 and 51 entries, the three standard axioms only). For version 1.1 of the research journal it was extended to twenty modules and five ledgers (open item O6b: SphericalDesign, A2SphericalDesign); it ran on commit `673291a` (run 52133718958, GitHub-hosted runner, manual dispatch): the job succeeded in 9 min 21 s, with 20 lines `Build completed successfully` and five `PASS` lines (68, 175, 145, 54 and 105 entries, the three standard axioms only), and the kernel replay of the twenty modules. It ran again on commit `2c0d8c2` of pull request 20 (run 52137242137): success in 7 min 14 s, the same twenty builds and five `PASS` lines.

## Autoresearch round 5: five statements with proofs

| Id | Statement | What is proved | Files |
|---|---|---|---|
| H62 | For φ = 2P(x²) − P(x): identities between the coefficients of φ⁻ᵏ and of G_k(Q,R)/Rᵏ | Lean, every n and every k | [LevelTwoTrace.lean](dualscale/lean-niemeier/Niemeier/LevelTwoTrace.lean), [deep/H62.md](docs/elenchus/autoresearch/deep/H62.md) |
| H65 | Lost notebook p. 52: α(1−α) = (1/5)((c−1)/(c²+1))⁸ with c³ = 2, and its conjugate with t³ = 10 | Lean, any field of characteristic 0; the reading "cube root of 4" is false | [H65.lean](dualscale/lean/DualScale/Elenchus/Autoresearch/H65.lean), [deep/H65.md](docs/elenchus/autoresearch/deep/H65.md) |
| H71 | A real zero of the continued lattice sum in (9,10) for h = 4, (10,11) for h = 5, (11,12) for h ≥ 6 | Lean, existence only | [RealZeroIntervals.lean](dualscale/lean-niemeier/Niemeier/RealZeroIntervals.lean), [deep/H71.md](docs/elenchus/autoresearch/deep/H71.md) |
| H76 | Sums of squares of Loeschian numbers: three families need at least 8 squares | Lean, this direction only; "8 suffice except for 137" is open | [H76.lean](dualscale/lean/DualScale/Elenchus/Autoresearch/H76.lean), [deep/H76.md](docs/elenchus/autoresearch/deep/H76.md) |
| H61 | Lost notebook p. 57: D(u)·D(−u/D(u)) = 1 for the formal root attached to the zeros of the Rogers–Ramanujan entire function | written proof; Lean for one step (a functional equation on finite windows) | [H61.lean](dualscale/lean/DualScale/Elenchus/Autoresearch/H61.lean), [deep/H61.md](docs/elenchus/autoresearch/deep/H61.md) |

- **Verification record** (who checked what, with the outputs): [docs/elenchus/autoresearch/verification/round5/](docs/elenchus/autoresearch/verification/round5/README.md).
- **Second model family.** A model of another family (Gemini Carbon (High), through the `agy` command line, on the author's workstation) checked commit `3a4377e`: verdict `PASS WITH NOTES`, 8 findings (2 errors in the script `check_axioms.py`, 1 gap in the written proof of H61, 5 remarks on counts and wording), none about a Lean statement or a Lean proof. The producer confirmed each finding with a command and corrected it after that commit. The same verifier then read the corrections (second look, no Lean): verdict `FAIL`, 6 findings (3 errors in the corrected `check_axioms.py`, 1 gap in its controls, 2 remarks); it judges the two changes to the written proof of H61 correct and complete. A third look, at the second version of that script: verdict `FAIL`, 6 findings (4 errors, 1 gap in the controls, 1 remark on the wording). The script was then rewritten as a whitelist that no longer reads build logs. A fourth look, at that third version: verdict `PASS WITH NOTES`, 5 findings (0 errors, 1 gap in the controls, 4 remarks). The script and its controls were tightened after that report; no second family has read these last changes. Reports of the later looks: [second](docs/elenchus/autoresearch/verification/round5/v2_agy_delta/DELTA_REPORT.md), [third](docs/elenchus/autoresearch/verification/round5/v2_agy_delta3/DELTA3_REPORT.md), [fourth](docs/elenchus/autoresearch/verification/round5/v2_agy_delta4/DELTA4_REPORT.md); the whole record: [verification/round5/README.md](docs/elenchus/autoresearch/verification/round5/README.md). The verifier ran on the same workstation as the producer: a request to the other machines of the swarm got no answer, and H61, H65, H76 have been compiled on that one machine only. Report, scripts, mutants and raw outputs: [verification/round5/v2_agy/](docs/elenchus/autoresearch/verification/round5/v2_agy/REPORT.md).
- **Article draft** for Zenodo, built from the repository files: [docs/elenchus/autoresearch/paper_round5/](docs/elenchus/autoresearch/paper_round5/README.md). Not published. A Zenodo draft (deposit 25666459, state `unsubmitted`) holds the PDF built from commit `2e10d37`; a draft is visible to the owner of the account only, and its reserved DOI does not resolve.

## Intuition mode for lattice physics (26 December 2026)

The genetic engine of Project NAMAGIRI (`src/evolution/`) and its physics files (`src/physics/`) were reviewed: [docs/elenchus/intuition/REVIEW_NAGA_ENGINE.md](docs/elenchus/intuition/REVIEW_NAGA_ENGINE.md). At the settings of the old pipeline the genetic search recovered a planted eta quotient in 2 runs out of 20, where the exact inversion already in the repository recovers 5 targets out of 5; the physics labels it attached to a result were strings chosen by keywords.

What was added:

- [src/physics/lattice_theta.py](src/physics/lattice_theta.py): exact counts of lattice points (cubic lattices with or without alternating charges, the triangular lattice with or without three charges), exact rational fits in a dictionary of divisor sums with held-out coefficients, and the reading of the Epstein zeta function as an elementary factor times L-functions.
- [src/evolution/intuition.py](src/evolution/intuition.py): a seeded genetic search with an integer score and an exhaustive control, and the "card", the only form in which the engine states a candidate (status `INTUITION_OPEN`; a test and a control that must fail are mandatory).
- [docs/elenchus/intuition/CANDIDATES.md](docs/elenchus/intuition/CANDIDATES.md): ten candidates I01 to I10 taken from entries of the lost notebook, for the owner's work on frustrated optimisation, universal optimality of the triangular lattice, string theory and the de Sitter window. **They are guesses to be tested later, not results.** The first run of the engine ([ENGINE_RUN.md](docs/elenchus/intuition/ENGINE_RUN.md), generated) checked the coefficient formulas of four of them on 160 coefficients; no statement about zeros, no inequality and no closed form was tested.

```bash
python3 tools/run_physics_intuition.py            # targets and three controls that must fail
python3 -m unittest tests.test_physics_intuition  # 31 tests
```

## Register of the 88 hypotheses, and round 8 (27 December 2026)

Written by an AI agent; no human review; no reading by a second model family; no claim of novelty.

- **Register** (generated from the result files by [make_register.py](docs/elenchus/autoresearch/register/make_register.py)): [docs/elenchus/autoresearch/REGISTER.md](docs/elenchus/autoresearch/REGISTER.md). 88 hypotheses in eight rounds: 22 kept, 42 found in the literature, 18 false, 6 discarded. The kept ones are not of equal standing: 6 have a general statement proved in Lean, 8 are certified computations, 8 are exact finite checks.
- **What replaced each refuted statement:** [docs/elenchus/autoresearch/CORRECTIONS.md](docs/elenchus/autoresearch/CORRECTIONS.md). 19 rows; 8 replaced by a statement with a new identifier, 3 without correction. A replacement is not a proof.
- **Round 8, one hypothesis:** [H88](docs/elenchus/autoresearch/hypotheses/H88.md), kept. The tail of the asymptotic formula for the fifth-order mock theta function ψ₁ has the generating function cosh(3y)/(2cosh(10y) − 1): a certified check at eight points, two of them predicted in writing before the run. After the run the series was recognised as the expansion of a Mordell integral, and the main term of the resulting formula is the classical transformation of the fifth-order functions (Zwegers' thesis, Proposition 4.13). **H87 and H88 are therefore probably not new**; the comparison of the integral with Watson (1937) and Gordon and McIntosh (2003), who could not be read, is owed.
- **Lean:** [H61Coefficients.lean](dualscale/lean/DualScale/Elenchus/Autoresearch/H61Coefficients.lean) (36 theorems: the law D(u)·D(−u/D(u)) = 1 is equivalent to an involution, for formal power series over any commutative ring; the affine solution; the coefficients of degree 2, 4, 6, 8 derived from the law), [H88Checks.lean](dualscale/lean/DualScale/Elenchus/Autoresearch/H88Checks.lean) (7), [ThreeTierChecks2.lean](dualscale/lean/DualScale/Elenchus/Autoresearch/ThreeTierChecks2.lean) (7): built by the workflow `lean-autoresearch` since 27 December 2026, with their axioms in `ROUND8_AXIOMS.txt`. [IntuitionOpen.lean](dualscale/lean/DualScale/Elenchus/Autoresearch/IntuitionOpen.lean) (6: statements that Mathlib cannot prove today, written as `Prop`) is compiled by hand only. Exit code 0 and standard axioms only for each; `audit_lean.py` passes.
- **Rust, a second computation of eight kept statements:** [dualscale/rust/elenchus_checks/](dualscale/rust/elenchus_checks/README.md). One run of 1084 s: 6 checks hold and 12 controls fail as they must. The exact part includes a sieve of the sums of squares of Loeschian numbers for n ≤ 10⁹ (0 disagreements with H76; 0 violations of the seven-squares hypothesis that the Lean reduction needs). The floating-point and multiprecision parts carry no error bound. Same author as the experiments: not an independent review.
- **Programme** (statements proposed for the next rounds, each with its evidence and what is expected to be classical): [docs/elenchus/autoresearch/programme/PROGRAMME.md](docs/elenchus/autoresearch/programme/PROGRAMME.md).
- **The pasted "five principles", made precise:** [docs/elenchus/autoresearch/programme/PRINCIPLES.md](docs/elenchus/autoresearch/programme/PRINCIPLES.md). Each principle, written as precise statements, comes out as a classical fact, an elementary lemma or a reading; the document gives the standing of each statement, what is wrong as written, and what is open. Its Lean index, [Principles.lean](dualscale/lean/DualScale/Elenchus/Autoresearch/Principles.lean), has 30 statements (16 new, among them four mutants proved false); the workflow `lean-autoresearch` builds it. No claim of novelty.
- **Article:** [docs/elenchus/autoresearch/paper_round8/](docs/elenchus/autoresearch/paper_round8/README.md). Version 0.2 published on Zenodo on 2026-12-28: [10.5281/zenodo.25672457](https://doi.org/10.5281/zenodo.25672457) (AI-made, not peer-reviewed, no human review; read by a model of another family before publication).
- **A second pasted specification** was reviewed: [docs/elenchus/intuition/REVIEW_4.md](docs/elenchus/intuition/REVIEW_4.md). It does not compile as given; the instructions it contains for agents (new package, branch, workflow, pull request) were not executed.

---

## Verification Commands (Zero-Token Local Gates)

```bash
# 1. Live Lean 4.33.1 kernel & #print axioms footprint verification (591 theorems)
python3 tools/mathesis-gate/mathesis_gate.py dualscale/lean/DualScale/Discovery --exclude verify_ --exclude NormNumVerified --exclude Notebook

# 2. Static R1-R3 checks on Mathlib-importing modules (offline .lake/ absent)
python3 dualscale/ci/audit_lean.py --root dualscale/lean/DualScale

# 3. Rule R4 citations & bibliography completeness (0 errors, 0 unused entries)
python3 dualscale/ci/audit_citations.py --paper-dir docs/v3_paper --bib dualscale/refs/bib/dualscale.bib

# 4. Rule R5 exact certificates, q-series arithmetic, and unit tests (39/39)
python3 dualscale/ci/validate_refs.py
python3 dualscale/ci/run_certificates.py
python3 dualscale/ci/verify_qseries.py
PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 pytest -v

# 5. Cross-collection ChromaDB RAG query (6,706 chunks)
.venv/bin/python src/literature/chroma_kb.py query "Ramanujan partition congruences mod 5 crank" --n 5 --collection all

# 6. Rebuild v3.2 LaTeX paper, arXiv package, and SHA-256 release bundle
python3 tools/build_publication_packages.py

# 7. Package lean-niemeier (Lean v4.36.0): build, then compare the axioms with the ledger
cd dualscale/lean-niemeier && lake exe cache get && lake build
lake lean Niemeier/Audit.lean > audit.out && python3 check_axioms.py audit.out AXIOMS.txt

# 8. One file of Elenchus/Autoresearch or Elenchus/LostNotebook (Lean v4.34.0-rc2), by hand
cd dualscale/lean && lake env lean DualScale/Elenchus/Autoresearch/H76.lean

# 9. Round-5 article (XeLaTeX): statements, counts and tables are generated from the files
python3 docs/elenchus/autoresearch/paper_round5/build_paper.py

# 10. Register of the hypotheses, round-8 article, Rust checks (build directory outside the repository)
python3 docs/elenchus/autoresearch/register/make_register.py
python3 docs/elenchus/autoresearch/paper_round8/build_paper.py
export CARGO_TARGET_DIR=/path/outside/the/repository
cargo build --release --manifest-path dualscale/rust/elenchus_checks/Cargo.toml
$CARGO_TARGET_DIR/release/elenchus_checks 40000000 100000    # about 3 minutes; 10^9 and 10^6 take about 20
```

---

## Publications, Documentation & Releases

- **Full Lean 4 Formalization Roadmap & Elenchus Blueprint (10 Domains, 12 Milestones):** [docs/RAMANUJAN_LEAN4_ELENCHUS_ROADMAP.md](docs/RAMANUJAN_LEAN4_ELENCHUS_ROADMAP.md).
- **Elenchus Workflow & Owner's Audit Ledger:** [tools/workflows/ramanujan_elenchus_formalization_workflow.py](tools/workflows/ramanujan_elenchus_formalization_workflow.py) and [dualscale/certificates/ramanujan_elenchus_audit_ledger.json](dualscale/certificates/ramanujan_elenchus_audit_ledger.json).
- **Research Paper (v3.2):** [docs/v3_paper/main.tex](docs/v3_paper/main.tex) (compiled PDF synced to `docs/release_consolidated/v3_paper_main.pdf`).
- **Literature Review & Epistemic Map:** [docs/literature/REVUE_LITTERATURE_DETAILLEE.md](docs/literature/REVUE_LITTERATURE_DETAILLEE.md) and [docs/literature/corpus_manifest.json](docs/literature/corpus_manifest.json) (44 arXiv papers).
- **arXiv Submission Package:** [docs/arxiv_submission/metadata.txt](docs/arxiv_submission/metadata.txt) and `docs/arxiv_submission/arxiv_package.zip`.
- **Consolidated Release Manifest (SHA-256):** [docs/release_consolidated/MANIFEST.md](docs/release_consolidated/MANIFEST.md) and `docs/release_consolidated/Final_Release_Package.zip`.
- **OEIS Exact 30-Term Payload (54 Unique Sequences):** [docs/oeis_submission/oeis_batch.txt](docs/oeis_submission/oeis_batch.txt).
- **Student books on Zenodo** (edition 6, same files as GitHub release v4.0; AI-made, not peer-reviewed): French [10.5281/zenodo.24689202](https://doi.org/10.5281/zenodo.24689202), English [10.5281/zenodo.24689203](https://doi.org/10.5281/zenodo.24689203).
- **Round-5 article draft (not published):** [docs/elenchus/autoresearch/paper_round5/main.tex](docs/elenchus/autoresearch/paper_round5/main.tex), metadata in [zenodo.json](docs/elenchus/autoresearch/paper_round5/zenodo.json).
- **Research journal on the five principles, version 1.0 (published, AI-made, not peer-reviewed, no human review):** [10.5281/zenodo.25681688](https://doi.org/10.5281/zenodo.25681688); sources in [docs/elenchus/autoresearch/paper_principles/](docs/elenchus/autoresearch/paper_principles/README.md). Open items O2, O3, O5, O6 and O10 of version 0.1 proved in Lean, O1 narrowed; read by a model of another family (Gemini Carbon, pass with notes, [report](docs/elenchus/autoresearch/verification/journal_v1/REPORT.md)), corrections not read again.
- **Research journal on the five principles, version 1.1 (published, AI-made, not peer-reviewed, no human review; adds open item O6b, a spherical design in Lean):** [10.5281/zenodo.25692334](https://doi.org/10.5281/zenodo.25692334); all versions: [10.5281/zenodo.25681687](https://doi.org/10.5281/zenodo.25681687).
- **Research journal on the five principles, version 1.2 (published 2026-12-28, AI-made, not peer-reviewed, no human review; E₈ a 7-design and not an 8-design, root designs of the 23 rootful Niemeier lattices, H45 for every m, read by a model of another family before publication):** [10.5281/zenodo.25714906](https://doi.org/10.5281/zenodo.25714906).
- **Round-8 article, version 0.2 (published 2026-12-28, AI-made, not peer-reviewed, no human review):** [10.5281/zenodo.25672457](https://doi.org/10.5281/zenodo.25672457); sources in [docs/elenchus/autoresearch/paper_round8/](docs/elenchus/autoresearch/paper_round8/README.md).
- **Livre en français « De τ aux designs », version 1.0 (published 2026-12-28, 42 pages, AI-made, not peer-reviewed, no human review; read by a model of another family before publication):** [10.5281/zenodo.25714927](https://doi.org/10.5281/zenodo.25714927); sources in [docs/book/parcours/](docs/book/parcours/).
