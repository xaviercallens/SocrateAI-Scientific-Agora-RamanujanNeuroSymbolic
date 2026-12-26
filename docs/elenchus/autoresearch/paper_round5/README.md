# Article on five statements of autoresearch round 5 (draft for Zenodo)

Written 2026-12-26 by an AI agent. No human review. **Not published**: nothing has been sent to Zenodo, and a
Zenodo version cannot be withdrawn once it is published, so that step waits for the owner.

## What is here

| File | Content |
|---|---|
| `main.tex` | the article (English, XeLaTeX): statements, written proofs, the Lean statements, the verification record, what is not proved |
| `build_paper.py` | writes everything under `generated/` from the repository files, checks the source, compiles |
| `lean_statements.py` | copies the Lean statements out of the five `.lean` files, verbatim |
| `zenodo.json` | the deposit metadata (title, description, creators, licence CC BY-SA 4.0, keywords, related identifiers) |

`generated/` and the PDF are not committed; `python3 build_paper.py` rebuilds them.

## What is generated and what is typed

Generated from files, never typed in `main.tex`:

- every Lean statement shown in a ruled box (`generated/*.lean`, from the five source files);
- the table of files: counts of `theorem` and `lemma` declarations and the SHA-256 of each file;
- the two toolchain versions (from the `lean-toolchain` files);
- the verification table and the reviewed commit (from `../verification/round5/verification.json`);
- the bibliography entries (copied by key from `dualscale/refs/bib/dualscale.bib`, rule R4).

Typed: the mathematics of the written proofs. It follows `../deep/H61.md`, `H62.md`, `H65.md`, `H71.md`, `H76.md`;
if one of those files changes, the corresponding section of `main.tex` must be changed by hand.

## Build

```bash
python3 docs/elenchus/autoresearch/paper_round5/build_paper.py
```

Needs `xelatex`, `bibtex`, and the fonts DejaVu Serif, DejaVu Sans Mono and TeX Gyre DejaVu Math. The script ends
with `BUILD OK` only if: every theorem, proposition and lemma has a proof environment; no character is missing
from the fonts; no reference or citation is undefined; no line overflows by more than 15 pt.

## Before a deposit

1. The verification table must not hold a line "pending" that matters to the reader: rebuild after
   `verification.json` is final. (On 26 December 2026 no line is pending; one line says that no other machine
   of the swarm answered, and one that no human reviewed.)
2. Commit and push the repository first, then rebuild: the PDF must be the one built from the pushed files, and
   the deposit must name that commit next to the reviewed one.
3. Set `paper_version` in `verification.json` and `version` in `zenodo.json` to the same value.
4. Create a draft deposit, upload `main.pdf`, set the metadata from `zenodo.json`, read the draft page, and publish
   only when the owner says so.
