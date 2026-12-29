# A research journal on the five principles: what is proved in Lean 4, what is computed, what is open

Version 1.0 (DOI 10.5281/zenodo.25681688) and version 1.1 (DOI 10.5281/zenodo.25692334) are published on Zenodo;
version 1.1 added open item O6b (a spherical design in Lean, and the roots of A₂ᵏ). The text of this folder is
**version 1.2, published on 28 December 2026 (DOI 10.5281/zenodo.25714906)**: the revised O6b (the roots of E₈ are a 7-design and not an
8-design), the root designs of the 23 rootful Niemeier lattices, H45 for every m, H84 and H85 found in the
literature, and the workflow with eight ledgers. The Lean work of version 1.2 was read by a model of another family
(`../verification/thread_e8_h45/`), and so was the whole text of version 1.2 before publication
(`../verification/journal_v12/`). Written by AI agents (Claude). No human review. No claim of novelty.
`verification_v12.json` records the verdict of that reading, its findings and what was done with each;
`verification_v11.json`, `verification_v10.json` and `verification_v01.json` are the readings of the earlier
versions.

**Version 1.3** (DOI 10.5281/zenodo.25729857, reserved by the new-version draft; printed on the first page) adds
the section on round 10 (`round10.tex`, H110 to H143) and the rank form of H45 found for the dossier
`../hypothesis_h45/DOSSIER.md`. Its new parts were read by the same model family on 2026-12-28 at commit 607f3bc
(`../verification/round10_v13/`): verdict **REJECT**, 16 findings, six of them errors, all confirmed and corrected
afterwards; `verification.json` records them and what was done, and the PDF prints them (the last table). A second
look at the corrections (79f2595, PASS WITH NOTES) and a final look at the next corrections and the Zenodo metadata
(7364a88, FAIL for two metadata errors) followed; the corrections made after the final look have not been read
again.

**Version 1.4** (29 December 2026, no DOI reserved yet; the first page prints the DOI of version 1.3 and says so)
adds the section on rounds 11 to 13 (`round13.tex`, H144 to H161) and Theorem `thm:h161`, the closed forms of the
3-dissections of the Rogers-Ramanujan continued fraction and its reciprocal, with a written proof
(`../hypothesis_h161/PROOF.md`; its checker `check_proof.py` runs in every build). The proof is not in Lean and no
human and no second model family has read it or this section. Building the section found that the runs of H154
(346.6 s) and H160 (438.8 s) went over the budget of 300 s without a recorded deviation; the section says so.

| file | content |
|---|---|
| `round13.tex` | the section on rounds 11 to 13 (H144 to H161) and the written proof of H161. Version 1.4. |
| `round13_facts.py` | the numbers and the table of that section, read from `../results/H144.json` to `H161.json`, and the run of `../hypothesis_h161/check_proof.py`; stops the build when a result file no longer says what the section says in words (status, round, controls, the two runs over budget) or when the checker fails |
| `main.tex` | the text (XeLaTeX). Every theorem, proposition, lemma and corollary has a proof environment. |
| `round9.tex` | the section on round 9 (H89 to H109): calibrations, computed statements, two propositions with written proofs (stackings of triangular layers; the supremum of the real parts of the zeros of the alternating lattice sum of Z^6). Read by `main.tex` through a copy in `generated/`. Read by a second model family with version 1.2. |
| `round9_facts.py` | the numbers and the table of that section, read from `../results/H89.json` to `H109.json`; stops the build when a result file no longer says what the section says in words |
| `round10.tex` | the section on round 10 (H110 to H143), around the frustrated-optimality laboratory: charged sums that are Euler products, exact or interval cross-checks of some of the laboratory's thresholds, stackings of layers (with a written proof, Proposition `prop:stackfree`), depleted lattices, a wrong prediction of the product search. Version 1.3. |
| `round10_facts.py` | the same for round 10, from `../results/H110.json` to `H143.json`; the six controls that did not fail must be exactly those the section names, four of them design errors |
| `build_paper.py` | writes `generated/` from repository files, checks them and the source, compiles. Prints `BUILD OK` or `BUILD FAILED`. |
| `test_build_paper.py` | controls of the checks of the builder that the cross-family reading found too weak: inputs that must be refused (a `≠` in a hypothesis of a "mutant", a ledger line that is not an entry, a theorem inside a comment, a commented-out proof) and the real files, which must pass. Exit code 1 if a control fails. |
| `paper.json` | date and version printed on the first page |
| `record_ci_run.py` | reads one run of the workflow `lean-autoresearch` with `gh` and writes `ci_run.json` |
| `ci_run.json` | that run: id, commit, conclusion, duration, the steps, the `PASS` lines of the eight axiom ledgers |
| `ci_run_v11.json` | the run that version 1.1 printed (five ledgers) |
| `ci_run_v10.json` | the run that version 1.0 printed (eighteen modules, four ledgers, commit 9d0f9f1) |
| `verification.json` | the cross-family reading of the parts new in version 1.3: model, commit, verdict, findings and what was done with each (written by the producer after reading the verifier's report) |
| `verification_v12.json` | the cross-family reading of version 1.2 (commit bbf9885), with its second look |
| `verification_v10.json` | the cross-family reading of version 1.0 (commit 9d0f9f1), and what was done with its 14 findings |
| `verification_v01.json` | the earlier cross-family reading, of version 0.1 (commit f07b163), and what was done with its 13 findings |
| `generated/` | Lean statements copied verbatim, the tables, the facts, the bibliography entries. Written by the builder; not committed. |
| `zenodo.json`, `zenodo_draft.py`, `zenodo_draft.json` | metadata of the deposit; the script that creates or refreshes a Zenodo **draft** with three files, the PDF, `main.tex` and a zip of the LaTeX sources (`main.tex` and `generated/`, which compile without the repository); it holds no call to the publish action; what the draft holds, as read back |

## Build

```bash
python3 docs/elenchus/autoresearch/paper_principles/build_paper.py
```

```bash
python3 docs/elenchus/autoresearch/paper_principles/test_build_paper.py
```

The builder reads the Lean files of `dualscale/lean/DualScale/Elenchus/Autoresearch/` (the index
`Principles.lean` above all) and of `dualscale/lean-niemeier/Niemeier/`, the eight axiom ledgers of the workflow
`lean-autoresearch`, the two ledgers of `lean-niemeier`, the workflow file, the result files and logs of the loop
(through `../register/make_register.py`), the outputs of `../programme/` and of `dualscale/rust/elenchus_checks`,
`ci_run.json`, `verification.json` and the bibliography `dualscale/refs/bib/dualscale.bib`. It stops when:

- the workflow builds other modules than the eight audit files list, or an audit file, its ledger and the Lean source
  of a module disagree on the theorems and lemmas of that module;
- a ledger has a line that is neither an entry, nor a comment, nor a known status line (the grammar of
  `dualscale/lean-niemeier/check_axioms.py`), or holds an axiom other than `propext`, `Classical.choice`,
  `Quot.sound`;
- a Lean file of either package, comments and strings removed, contains `sorry`, `admit` or `native_decide`, or
  declares an `axiom` (rule E1 of the text);
- an output of a program says that a check is false or that a control did not fail, or the coefficients of the
  Catalan involution differ from an independent computation;
- a kept statement of the table of certified statements has a run that is not `ok`, a control that did not fail, or a status other than `keep`;
- `ci_run.json` is not a successful run, its `PASS` lines do not match the ledgers, or one of the files it checked
  (the twenty-four modules, the ledgers, the audit files, the workflow) differs from that run's commit;
- a name that `main.tex` sets in code font is not declared in the Lean sources (comments removed), or a theorem the
  text calls a mutant or a control does not conclude with a negation;
- a result file of round 9 has another status than the one `round9.tex` gives it, a control that did not fail, a
  violation, a zero count other than one, or an enclosure that no longer gives the inequality printed;
- a result file of round 10 has another status than the one `round10.tex` gives it, a control that did not fail
  other than the six the section names, or a certified inequality or count that the section prints
  no longer holds;
- a statement environment is not followed by its own proof before the next statement (LaTeX comments removed), or
  XeLaTeX reports a missing glyph, an undefined reference or an overfull line wider than 15 pt.

The first page says what the PDF was built from: a commit, or a working tree with paths that are not committed.

## Before a deposit

1. Commit and push this folder.
2. Run `build_paper.py` again: the first page then names the commit.
3. `python3 zenodo_draft.py --deposition ID` to refresh the draft. The script refuses a tree that is not clean or
   not pushed, except with `--working-tree`, which writes in the notes of the deposit, in capitals, that the draft is
   not for publication in that state.
4. Publishing is a separate act, done by the owner on Zenodo or on the owner's word. A published version is permanent.

<!-- draft-state:begin -->
## State of the draft

**Published on 2026-12-28 as version 1.3** (record https://zenodo.org/records/25729857, DOI 10.5281/zenodo.25729857; all versions: 10.5281/zenodo.25681687), with the files below, after the final look recorded in `verification.json`. The paragraph that follows is the state of the deposit read back just before publication.

Deposit 25729857 on Zenodo, state `unsubmitted` (a draft: visible to the owner of the account only; the reserved DOI 10.5281/zenodo.25729857 does not resolve until publication). Written on 2026-12-28 21:29 UTC: the PDF it holds (299715 bytes, MD5 `4d449eb0fcd17bbb9f23c7aaa72a25ea`) was built from the files of commit `d2e83bf`, which is pushed, and says so on its first page. The version printed is "1.3". With it: `five_principles_research_journal_v1.3.tex` (66833 bytes), `five_principles_research_journal_latex_sources.zip` (64252 bytes) (the LaTeX source, and the zip with which it compiles). This paragraph is written by `zenodo_draft.py` from `zenodo_draft.json`.
<!-- draft-state:end -->
