# Article of round 8: the register, the involution law of H61 in Lean, the tail of H88

Written by an AI agent. No human review; no reading by a second model family. Nothing here is a novelty claim.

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

## State of the draft

Deposit 25672457 on Zenodo, state `unsubmitted` (a draft: visible to the owner of the account only; the
reserved DOI 10.5281/zenodo.25672457 does not resolve). Refreshed on 2026-12-27 06:00 UTC: the PDF it holds
(136668 bytes, MD5 `38af4eecb46a74fe6800224ba0202f6e`) was built from the files of commit
`c7bc10f`, which is pushed, and says so on its first page. It replaced a first upload made earlier
the same day with `--working-tree`, from files that were not committed. The version printed is still
"0.1, draft, not published": the final version has to be set, and the steps above run again, before
any publication. The numbers of this paragraph are read from `zenodo_draft.json`.

Version 0.2 (28 December 2026), in the repository only: the builder now restricts the register to H01-H88 (the
register has grown with later rounds, which had broken the build), and the statuses are those of the review of
28 December 2026 (H68, H84 and H85 known; H45 proved in Lean for every m). The Zenodo draft above still holds
version 0.1; refreshing it, and any publication, is for the owner to decide.
