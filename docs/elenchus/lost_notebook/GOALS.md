# Manuscript loop: goals

Purpose: go back to the manuscript images (Ramanujan's letters to Hardy and the "lost notebook",
Narosa 1988 facsimile) and turn what is written there into checked statements, then say what
they mean for mathematics and physics. The earlier automatic extraction kept about a quarter of
the statements on a page and marked legible items as illegible; this loop re-reads the images.

Each round of the loop runs a workflow, then the gates, then updates the table below.

## Goals and how each is measured

| Goal | Done when | Measured by |
|---|---|---|
| G1 Letters re-read | all 8 letter pages compared with the image; each `[?]` either resolved with a Layer-0 check or kept with a stated reason | `docs/elenchus/transcriptions/ramanujan-ono-*.md`, section "Image re-read" |
| G2 Lost notebook transcribed | 133 of 133 pages have `pages/pNNN.md` and `ledger/pNNN.json` | `python3 tools/lost_notebook/validate_ledger.py` (pages count, 0 errors) |
| G3 Exact triage | every q-series identity on a page is VERIFIED_TO_N, MISMATCH or NOT_CHECKED with a reason; every MISMATCH was re-read by a second reader | same validator; `second_reader` field |
| G4 Lean | page 75 items (2), (3), (4), (6) have candidate statements; proofs where tractable; 0 `sorry`, 0 axioms | Lean build, `preflight_audit.py --summary` |
| G5 Sequences | integer sequences from verified series compared with the classical catalog and the OEIS | `docs/elenchus/lost_notebook/SEQUENCES.md` |
| G6 Implications | one document on consequences in mathematics and in physics (black holes, string theory), each claim tagged Lean / Layer-0 / literature / conjecture, every literature claim resolving in `dualscale/refs/bib/dualscale.bib` | `docs/elenchus/lost_notebook/IMPLICATIONS.md`, `validate_refs.py` |

## Rules

- A finite agreement of power series is evidence that a reading is right. It is not a proof.
- A MISMATCH is a result: either the reading is wrong or the page is. Say which, if known.
- Nothing here changes the status of the repository: it stays OPEN and not certified.
- Page numbering: manuscript page NNN is image `lost_nb_p-(NNN+36).jpg` (page 13 is `p-049`).

## Progress

| Round | Letters pages | Lost-notebook pages | Entries (verified / mismatch / not checked) | Notes |
|---|---|---|---|---|
| 1 | 8 of 8 | 24 (1 to 24) | 222 / 6 / 36 | 222 counts ledger rows (extra parameter values and labelled variants included). Letters: 4 items legible and numerically false as written. Lean: 4 candidates, 10 proved lemmas and special cases on page 75. |
| 2 | — | 32 (25 to 56) | 363 / 16 / 89 | Pages 41 to 56 hold many statements that are not power-series identities (tables, integrals, modular equations): hence the larger not-checked count. Several mismatches are slips on the page itself (a wrong table cell, f(-x^7) for f(-x)), each kept as written with the corrected variant recorded separately. |
| 3 | — | 32 (57 to 88) | 178 / 13 / 271 | From page 57 on, the notebook is mostly working tables (crank coefficients and their factors, dissections, lists of residues) rather than finished identities; these are transcribed and, where a rule could be computed, checked as exact list or polynomial comparisons. Several tables are still unidentified. |
| 4 | — | 45 (89 to 133) | 49 / 0 / 271 | Pages 89 to 133 are letters and working sheets (sums of fourth powers, coefficients of 1/E_6 and similar functions, tables of p(n) residues): asymptotic and numerical statements, checked numerically in the notes where possible, not as power series. All 133 pages are now transcribed and second-read. |
| 5 (synthesis) | — | — | 812 / 35 / 667 in total | IDENTIFICATIONS.md (27 families tied to sources, 133 pages), SEQUENCES.md (pages 1 to 88), IMPLICATIONS_MATH.md and IMPLICATIONS_PHYSICS.md, each revised after an adversarial review (22 and 23 findings applied). |

## State of the goals after round 5

| Goal | State |
|---|---|
| G1 Letters re-read | Done: 8 of 8 pages. One `[?]` remains (a pencil note on page 76). Four items are legible and numerically false as written. |
| G2 Lost notebook transcribed | Done: 133 of 133 pages; the validator reports 0 errors. |
| G3 Exact triage | Done: every entry has a status and a `second_reader` field. 35 mismatches remain, 26 judged slips on the page and 9 open readings. |
| G4 Lean | Partly done: finite statements and special cases are proved (crank page 58 for n <= 21, Rogers–Ramanujan coefficients to n = 100, 1/E_6 table, fifth-order mock theta relations to 60 coefficients, page 75 item (2) for x = 1..6, refutation of page 73 item (8) as written). No lost-notebook identity is proved in full. p(5n+4) = 0 mod 5 for all n is not done. |
| G5 Sequences | Partly done: pages 1 to 88; 76 of 285 non-parametric sequences were looked up in the OEIS. |
| G6 Implications | Done as drafts by AI agents, reviewed by AI agents. Not read by a human. |

## Next rounds

1. Lean: the tractable targets listed in IMPLICATIONS_MATH.md section 5 (polynomial identities and finite-order statements first), and candidates for the letter items listed at the end of T2_QUEUE.md.
2. Sequences: extend to pages 89 to 133 and look up the remaining sequences.
3. A human reading of the 9 open mismatches and of the entries whose glyphs were settled by the computation rather than by the ink (each note says so).
4. A comparison with the Andrews–Berndt volumes, which the agents could not open, to see which slips are already recorded.

| 6 (Lean and book) | — | — | — | Lean files under `Elenchus/LostNotebook/`; student book Appendix F (FR and EN); MATHEMATICS.md reviewed (40 coherence tests, 40 pass). |
