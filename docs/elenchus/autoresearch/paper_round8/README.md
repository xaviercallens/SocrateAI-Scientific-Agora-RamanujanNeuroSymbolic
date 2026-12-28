# Article of round 8: the register, the involution law of H61 in Lean, the tail of H88

Written by an AI agent. No human review. Version 0.2 was read by a model of another family before publication (status box of the PDF); the two sentences added in version 0.3 were read in the readings of `../verification/round10_v13/`. Version 0.3 is published on Zenodo (2026-12-28, DOI 10.5281/zenodo.25729866); version 0.2 is 10.5281/zenodo.25672457. Nothing here is a novelty claim.

| file | content |
|---|---|
| `main.tex` | the text (XeLaTeX). Every theorem, proposition and lemma has a proof environment. |
| `build_paper.py` | writes `generated/` from repository files, checks the source, compiles. Prints `BUILD OK` or `BUILD FAILED`. |
| `paper.json` | date and version printed on the first page |
| `generated/` | Lean statements copied verbatim, the tables, the facts, the bibliography entries. Written by the builder; do not edit. |
| `zenodo.json` | metadata of the deposit |
| `zenodo_draft.py` | creates or refreshes a Zenodo **draft**. It holds no call to the publish action. |
| `zenodo_draft.json` | what the draft holds, as read back from Zenodo (written by the script) |

## Build

```bash
python3 docs/elenchus/autoresearch/paper_round8/build_paper.py
```

The builder reads: the result files of the loop (through `../register/make_register.py`), `../results/H88.json`,
the Lean files of `dualscale/lean/DualScale/Elenchus/Autoresearch/`, the outputs of the Rust programs
(`dualscale/rust/elenchus_checks/OUTPUT.jsonl`, `PROBE_OUTPUT.jsonl`, `OUTPUT.meta.json`), the outputs of
`../programme/involution_tower.py` and `../programme/explore_mordell5.py`, and the bibliography
`dualscale/refs/bib/dualscale.bib`. It stops if a sentence of `main.tex` that states a number in words no longer
matches the data, if the list of g_k or of c_k in `H88Checks.lean` differs from the recurrence, or if a check of
an output file is false.

The first page says what the PDF was built from: a commit, or a working tree with paths that are not committed.

## Before a deposit

1. Commit and push the files the article quotes.
2. Run `build_paper.py` again: the first page then names the commit.
3. `python3 zenodo_draft.py --deposition ID` to refresh the draft. The script refuses a tree that is not clean or
   not pushed.
4. Publishing is a separate act, done by the owner on Zenodo. A published version is permanent.

`--working-tree` exists for a first draft made before the commit. The script then requires that the PDF itself
says it was built from a working tree, and writes in the notes of the deposit, in capitals, that the draft is not
for publication in that state.

## State of the deposit

Version 0.2 was published on Zenodo on 2026-12-28 (record 25672457, DOI 10.5281/zenodo.25672457), after a
reading by a model of another family and a second look (`../verification/round8_book_v02/`). The record was read
back: version 0.2, one file `register_involution_mordell_round8_v0.2.pdf` (142636 bytes, MD5
`112429427b50f8da58ef063c96473831`), built from the files of commit `89d9f18`; the PDF of version 0.1 that the draft held
was removed before publication. Version 0.2 restricts the register to H01-H88, gives the statuses of the review of
28 December 2026 (H68, H84 and H85 known; H45 proved in Lean for every m) and completes in place, marked
"Version 0.2", the sentences of version 0.1 that are no longer true. `zenodo_draft.json` holds the state of the draft
just before publication.
