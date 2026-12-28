# Review before publication: research journal "five principles" version 1.2 draft, and the texts it rests on

The owner wants to publish these texts on Zenodo after an independent review by another model family. The producer is Claude (Anthropic). You are the reviewer.

OUT = /mnt/data/xdev-cache/agora-wt/agy-review-journal-v12-out

## Texts to review
1. `docs/elenchus/autoresearch/paper_principles/main.tex` (the journal, English, about 29 pages) with `paper.json`, `ci_run.json`, `README.md`. Build it: `python3 docs/elenchus/autoresearch/paper_principles/build_paper.py` (prints BUILD OK; output under `generated/`, ignored by git). Read the PDF text (`pdftotext`).
2. `docs/elenchus/autoresearch/programme/PRINCIPLES.md` (the five principles, revised 2026-12-28).
3. `docs/elenchus/autoresearch/REGISTER.md` section 4 and `docs/elenchus/autoresearch/open_hypotheses_review/README.md` (the statuses changed on 28 December: H68, H84, H85 known; H45 level L; notes on H12, H14, H42).
4. New entries of `dualscale/refs/bib/dualscale.bib`: Chan2005Cranks, FaulhuberShafkulovskaZlotnikov2023, FaulhuberPetersen2026, Waldherr2010, BaruahBegum2019, ChenJiZang2017, Nossek2013.

## Steps
1. Every number stated in words or digits in texts 1 and 2 against its source file (ledger files `*_AXIOMS.txt`, `ci_run.json`, `REGISTER.md`, result JSON files under `docs/elenchus/autoresearch/results/`).
2. Every Lean name cited (in `\lean{}`, code spans, tables) exists in `dualscale/lean` or `dualscale/lean-niemeier` sources, and the sentence describing it matches the statement (hypotheses included). Pay attention to E8 (`E8SphericalDesign.lean`, `SphericalDesignSeven.lean`), Niemeier root designs (`dualscale/lean-niemeier/Niemeier/RootDesign*.lean`), H45 (`H45Complete.lean`), `PrinciplesOpenItems.lean`.
3. Citations: does each cited work say what the text attributes to it? Use the web if you can (arXiv abstracts and PDFs). Mark titles you could not check.
4. Consistency between the journal, PRINCIPLES.md and the register (statuses, levels, what is open).
5. Overclaims: novelty, "proved" where only computed, tiers.
6. Language and clarity problems that would embarrass a publication (short list).
## Rules
- You did not write this. Try to refute it: look for false sentences, overclaims, wrong numbers, wrong citations, statements whose Lean name does not exist or does not say what the text says, and contradictions between documents.
- Work at commit bbf9885 (branch main of xaviercallens/SocrateAI-Scientific-Agora-RamanujanNeuroSymbolic), in the worktree you are started in. Do not change any tracked file there.
- No commit, no push, no pull request, no comment on GitHub, no Zenodo call, no message to anyone.
- Resource rules: `taskset -c 2,3 nice -n 19` for any build; one job at a time; any Lean command must run under `flock /mnt/data/xdev-cache/tmp/lean.lock`. Do not run `lake build` (the hosted runs already did); reading Lean sources and `grep` are enough.
- Do not read `lean4/verify_*.lean`, `.lake/`, `inputs/`, `data/`, `*.log`.
- Order: cheap steps first. Save REPORT.md after EVERY step, with a section "Not checked" kept up to date, so that a timeout still leaves a useful report.
- Your scripts and raw outputs go in OUT (below), not in the worktree.

## REPORT.md format
1. Verdict on its own line: `ACCEPT`, `ACCEPT WITH NOTES` or `REJECT`.
2. Findings, numbered, each with: file and line, the sentence quoted, what is wrong, the evidence (a command and its output, or a source), severity (error / imprecision / style).
3. What you checked and how. 4. Not checked.
