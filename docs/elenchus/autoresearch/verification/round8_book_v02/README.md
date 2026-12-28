# Reading before publication: round-8 article v0.2, the French book, deep/H45.md, the Rust README (28 December 2026)

Reader: Gemini Carbon (High), through `agy`, in an isolated worktree made by the AgoraSwarmHermes worktree manager,
at commit `bbf9885` of `main`. Producer: Claude. The brief is `brief.md`; the report, unchanged, is `REPORT.md`; the
reader's scripts are in `scripts/` and some of its outputs in `raw/` (outputs ending in `.out` were renamed
`_output.txt`, because the repository ignores `*.out`). No path in these files needed the home directory replaced.
Verdict: **ACCEPT WITH NOTES**, 17 findings. Each was checked by the producer with a command or a source before
it was acted on.

| # | Finding (short) | What was done |
|---|---|---|
| 1 | Sharma's initial is S., not N. | Confirmed (MaRDI portal: Shruti Sharma). Corrected in `parcours.bib` and `hypothesis_h45/README.md`. |
| 2 | The book always said it was built from uncommitted files (its own `generated/` folder); "à partir de le commit" | Confirmed. `generated/` is now ignored and not counted; the sentence reads "à partir du commit". |
| 3 | The printed rebuild command fails | Corrected: `python3 -I docs/book/parcours/build_book.py --root .`, from the root of the repository. |
| 4 | Round-8 article: "No continuous-integration workflow compiles these files" is false today | Confirmed in `lean_autoresearch.yml`. Rewritten: true for version 0.1; today the workflow builds all files but `IntuitionOpen.lean`, checks `ROUND8_AXIOMS.txt`, replays them; a few controls are proved false inside the files. |
| 5 | Round-8 article: integrality of the tower, the Genocchi coefficient, the comparison of the Mordell integral are given as open | Confirmed (`OddDeterminationChecks.O2`, `GenocchiCoefficient.genocchi_coeff`, `programme/o1_mordell/`). Completed in place, marked "Version 0.2", with what is still not done. The register note of H61 now mentions O2. |
| 6 | `paper_round8/zenodo.json` still at version 0.1 | Updated (version, statuses, Rust sentence, reading by a second family). |
| 7 | "pour chaque référence" is false (six references have no note); Deligne's entry broken (`IH\\'ES`, lower-cased title) | Sentence corrected (a reference without a note was not opened here). `dualscale.bib`: `IH{\'E}S`, title braced. |
| 8 | Placeholder title for arXiv:2611.06278; the strict form of H85 does not follow from the abstract | Title set. H85 now worded as weak form from universal optimality, strict form resting on an unread statement of the preprint, in every document. |
| 9 | "une seconde construction complète … 0 modules recompilés" overstates | Reworded: all tasks reused earlier compilations, modules recompiled: 0. |
| 10 | PRINCIPLES.md: 88 hypotheses, 19 rows; Genocchi listed as open | Same as findings 7 and 8 of `../journal_v12/`; corrected. |
| 11 | deep/H45.md: `a2_sub_a1` is stated for m ≥ 1 only | Corrected. |
| 12 | deep/H45.md: five claims fail and one holds, not six fail | Confirmed in `experiments/h45_deep.py`; a dated correction added (the old text kept). |
| 13 | H14 range is 0 < D < 99996, not D < 100000 | Corrected in the register note and in the book. |
| 14 | Corrections table: `H21.lean` covers primes 11 to 31, Python 11 to 61 | Corrected in the register. |
| 15 | Book: the eight vectors are not shown to be simple roots; the Gram matrix is 4 times Cartan in doubled coordinates | Reworded in chapter 8. |
| 16 | Rust README: 480 MiB truncated, 481 rounded | Both memory figures now rounded. |
| 17 | French: English notes and BibTeX keys in the bibliography, spaces before colons in references, "fausses fonctions thêta" | Terminology changed to "fonctions mock thêta" and "formes modulaires mock"; one arXiv id set in code font. The English notes, the keys inside notes and the spacing of `plainnat` in French were **not** changed. |

## Second look (same reader, commit 9ff8633)

The same model read these corrections and those of the journal (`../second_look_v12/REPORT.md`): **PASS WITH
NOTES**; of the 17 findings above, 16 fixed and 1 partly fixed (17: the English notes and the spacing of the
bibliography, left as said). Among its 5 new errors, two concern this folder: the book still said that the journal
was not read by another family (chapter 11, corrected), and row 8 above said "in every document" while one sentence
of the journal had been missed (corrected). The corrections made after the second look have not been read again.

Not covered by these readings: anything changed after commit `9ff8633`.
