# Article on five statements of autoresearch round 5 (draft for Zenodo)

Written 2026-12-26 by an AI agent. No human review. **Not published.** A Zenodo draft exists (deposit
25666459, state `unsubmitted`, written 2026-12-26 19:32 UTC; values in `zenodo_draft.json`). Only the owner of the
Zenodo account can open a draft, and its reserved DOI does not resolve. A Zenodo version cannot be withdrawn once
it is published, so that step waits for the owner.

## What is here

| File | Content |
|---|---|
| `main.tex` | the article (English, XeLaTeX): statements, written proofs, the Lean statements, the verification record, what is not proved |
| `build_paper.py` | writes everything under `generated/` from the repository files, checks the source, compiles |
| `lean_statements.py` | copies the Lean statements out of the five `.lean` files, verbatim |
| `zenodo.json` | the deposit metadata (title, description, creators, licence CC BY-SA 4.0, keywords, related identifiers) |
| `zenodo_draft.py` | creates the draft or refreshes it: uploads `main.pdf`, sets the metadata, reads the draft back and compares. It holds no call to the publish action |
| `zenodo_draft.json` | what the last run of that script read back: deposit number, state, file name, size, MD5 and SHA-256 of the PDF, the commit it was built from |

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
3. `version` in `zenodo.json` must be the start of `paper_version` in `verification.json` (the script refuses
   otherwise). For a publication both hold the final version, with no "draft" in it.
4. `python3 zenodo_draft.py` creates a draft deposit, uploads `main.pdf`, sets the metadata from `zenodo.json`
   (it adds the commit the PDF was built from to the notes) and reads the draft back. It refuses to run if tracked
   files are modified, if the branch is not at its upstream commit, or if the PDF is older than its sources.
   Publish only when the owner says so.

## The draft of 26 December 2026

The draft holds one file, the PDF built from commit `2e10d37` (143222 bytes, 16 pages). Its first
page says "version 0.1, draft, not published". Before a publication:

1. set the final version in `verification.json` and `zenodo.json`, commit, push, rebuild;
2. `python3 zenodo_draft.py --deposition 25666459` sends the new PDF and the metadata to the same draft
   (a file with another name must be removed from the draft by hand);
3. read the draft page; the owner publishes.

The first upload was answered by an HTTP 504 of the server although the file had been stored: the script now looks
at what the draft holds before it sends a file, and after an error.
