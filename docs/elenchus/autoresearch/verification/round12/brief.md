# Reading of RAMA v2 and of round 12 (H150 to H152) of the autoresearch loop

You did not write any of this: the producer is Claude (Anthropic). You are a reviewer of another model family. Try to refute it.

OUT = /mnt/data/xdev-cache/agora-wt/agy-round12-out

The worktree you are started in is at commit 433175b (branch rama/v2-round12). Round 12 was frozen, statements AND scripts, in commit 3eb3cbc (hashes in `docs/elenchus/autoresearch/round12_frozen_sha256.tsv`).

## Inputs
- Tool: `scripts/rama_v2.py` (new: compiler, theta-sum stage, dissection stage), `scripts/rama_search.py` (decoys changed), `docs/elenchus/rama/compiled_specs.json` (28 specs), `tests/test_rama_v2.py`, `docs/elenchus/rama/ROUND12.md`.
- Statements: `docs/elenchus/autoresearch/hypotheses/H150.md` .. `H152.md`; experiments `experiments/h150.py` .. `h152.py`, `r12_common.py`, `h150_h152_after_run.py`; outputs in `experiments/outputs_round12/`; results `results/H150.json` .. `H152.json`, `log_round12.tsv`, `REGISTER.md`, `CORRECTIONS.md`.

## Steps (cheap first; save REPORT.md after EVERY step, with a "Not checked" section kept up to date)
1. Freeze: statement file hashes and script hashes against 3eb3cbc; nothing above "## Result" changed.
2. Tool review: read rama_v2.py. Is Ramanujan's f(a,b) right? Is the compiler right (q-Pochhammer with n-dependent start; exponent formula)? Can the theta-sum stage accept something false (it identifies on two thirds and checks on all coefficients: is the check really on all)? Is the self-test (`python3 scripts/rama_v2.py --selftest`, about 1 min) meaningful: decoys, canaries? Was the default behaviour of rama_search.decoys kept (`python3 scripts/rama_search.py --selftest` must print the same summary as docs/elenchus/rama/selftest.json)?
3. Specs: for at least 10 of the 28 specs, compare the spec with the ledger's `latex` field in `docs/elenchus/lost_notebook/sequences.json`; compile them with YOUR OWN code (not rama_v2) and compare with the ledger's 40 coefficients.
4. Recompute independently, with your own code: the products of p031-06 and p031-07 (period 16) to at least x^600; the four m = 3 product components of u and 1/u (H152) to at least 600 coefficients each, and the two that are refused; two of the ten page-50 numerators. Search the literature you know: is sum x^n/(x;x)_(2n) a known product (Slater's list?), and are the 3-dissection components of the Rogers-Ramanujan continued fraction (or of its reciprocal) known as products? Give exact references if you know them, and say when you are not sure.
5. Re-run h150.py, h151.py, h152.py (`cd docs/elenchus/autoresearch/experiments && taskset -c 2,3 nice -n 19 python3 h15N.py`, not with -I) and compare with the outputs. Are the statuses (H150 false, H151 known, H152 false) and the explanations right? Is the claim that p031-06 and p031-07 were already candidates of the first version correct (`docs/elenchus/rama/ledger_candidates.jsonl`)?
6. Read every sentence of the three result files, the Result sections, ROUND12.md, the REGISTER and CORRECTIONS rows for H150 to H152: any claim not supported by an output, any wrong count, any overclaim?

## Rules
- Do not change any tracked file. No commit, no push, no pull request, no comment on GitHub, no message to anyone.
- `taskset -c 2,3 nice -n 19` for scripts; one job at a time; no `lake build`.
- Do not read `lean4/verify_*.lean`, `.lake/`, `inputs/`, `data/`, `*.log`.
- Your scripts and raw outputs go in OUT. Budget: about 40 minutes; write the report early.

## REPORT.md format (in OUT)
1. Verdict on its own line: `ACCEPT`, `ACCEPT WITH NOTES` or `REJECT`.
2. Findings, numbered, each with file and line, the sentence quoted, what is wrong, evidence, severity (error / imprecision / style). 3. What you checked (with your own scripts named). 4. Not checked.
