# Reading of round 11 (H144 to H149) of the autoresearch loop, and of six proposals for RAMA

You did not write any of this: the producer is Claude (Anthropic). You are a reviewer of another model family. Try to refute it.

OUT = /mnt/data/xdev-cache/agora-wt/agy-round11-out

The worktree you are started in is at commit cba9bd2 (branch elenchus/round11-rama). Round 11 took its statements from the near misses of RAMA (`scripts/rama_search.py`, `docs/elenchus/rama/`).

## Inputs
- Frozen statements: `docs/elenchus/autoresearch/hypotheses/H144.md` .. `H149.md` (text above "## Result"), hashes in `docs/elenchus/autoresearch/round11_frozen_sha256.tsv`; the freeze commit is f868afb (`git show f868afb`).
- Experiments: `docs/elenchus/autoresearch/experiments/h144.py` .. `h149.py`, `round11_lib.py`, `r11_page50.py`, `h146_after_run.py`; raw outputs in `experiments/outputs_round11/`.
- Results: `docs/elenchus/autoresearch/results/H144.json` .. `H149.json`, `log_round11.tsv`, the regenerated `REGISTER.md` and `CORRECTIONS.md`.
- Proposals: `docs/elenchus/rama/ROUND11_PROPOSALS.md`.

## Steps (cheap first; save REPORT.md after EVERY step, with a "Not checked" section kept up to date)
1. Freeze: check that the text above "## Result" of each H file has the sha256 recorded (sha256 of that text, rstripped, plus one newline) and is unchanged since f868afb.
2. Independent recomputation with YOUR OWN code (do not import round11_lib or r11_page50): the four page-54 identities and the period 20 (to x^300 at least); the four page-22 identities; u = (q,q^4;q^5)/(q^2,q^3;q^5) and the ten 5-dissection formulas (to m = 100 at least); the signs and zeros of H149 (to m = 400 at least). Compare with the ledger `docs/elenchus/lost_notebook/sequences.json` (entries p054-20..23, p022-02, -03, -05, -06, p050-05..14). Check that Ramanujan's f(a,b) is implemented correctly.
3. Re-run the six scripts (`cd docs/elenchus/autoresearch/experiments && taskset -c 2,3 nice -n 19 python3 h14N.py`; not with -I) and compare with the outputs. Are the controls real controls (does each perturbed statement test something)? Is the verdict false for H146 and H148 right, and are the explanations in their result files right (H146: series in q^2 of period 10; class-D decoys; H148: Rogers-Slater sums are theta series over f(-x))?
4. Read every sentence of the six result files (status_note, novelty_search, what_is_and_is_not_shown), the Result sections, REGISTER.md rows for H144..H149, CORRECTIONS.md rows for H146, H148, and ROUND11_PROPOSALS.md: any claim not supported by an output, any wrong count, any overclaim (novelty, proof), any wrong citation? The literature was searched by snippets only: say if you know where these identities are proved (Andrews-Berndt volumes, Slater's numbers, Hirschhorn 1998) and whether the statuses known/false are right.
5. Are the six proposals sound and testable as written? Which would you do first?

## Rules
- Do not change any tracked file. No commit, no push, no pull request, no comment on GitHub, no Zenodo call, no message to anyone.
- `taskset -c 2,3 nice -n 19` for scripts; one job at a time; no `lake build`. Another reviewer may run at the same time: be patient with CPU.
- Do not read `lean4/verify_*.lean`, `.lake/`, `inputs/`, `data/`, `*.log`.
- Your scripts and raw outputs go in OUT. Budget: about 40 minutes; write the report early.

## REPORT.md format (in OUT)
1. Verdict on its own line: `ACCEPT`, `ACCEPT WITH NOTES` or `REJECT`.
2. Findings, numbered, each with file and line, the sentence quoted, what is wrong, evidence, severity (error / imprecision / style). 3. What you checked (with your own scripts named). 4. Not checked.
