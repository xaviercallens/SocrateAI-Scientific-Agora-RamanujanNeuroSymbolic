# Reading of RAMA v3 and of round 13 (H153 to H161) of the autoresearch loop

You did not write any of this: the producer is Claude (Anthropic). You are a reviewer of another model family. Try to refute it.

OUT = /mnt/data/xdev-cache/agora-wt/agy-round13-out

The worktree you are started in is at commit 34e2c27 (branch rama/v3-round13). H153 to H160 were frozen, statements AND scripts, in commit 0e2f2b2; H161 was frozen after their run and before its own, in 19541bc (hashes in `docs/elenchus/autoresearch/round13_frozen_sha256.tsv`).

## Central claim to attack (H161, `docs/elenchus/rama/ROUND13.md`, section "The conjectured 3-dissection")
With x = q^3 and [r] = (x^r; x^15)_inf, u = (q,q^4;q^5)_inf/(q^2,q^3;q^5)_inf = A0 + q A1 + q^2 A2 and 1/u = B0 + q B1 + q^2 B2, the seven closed forms listed there (A0..B2 and D = A1 B0 - x A2 B2 = -(x^3;x^3)(x^15;x^15)/(x^5;x^5)^2) hold to 3000 coefficients each.

## Inputs
- Tool: `scripts/rama_v3.py` (two-product stage, Cramer stage, families), `scripts/prior_art.py`, `tests/test_rama_v3.py`, `docs/elenchus/rama/ROUND13.md`, `docs/elenchus/rama/prior_art/README.md`.
- Statements: `docs/elenchus/autoresearch/hypotheses/H153.md` .. `H161.md`; experiments `experiments/h153.py` .. `h161.py`, `r13_common.py`, `r13_count.py`; outputs `experiments/outputs_round13/`; results `results/H153.json` .. `H161.json`, `log_round13.tsv`, `REGISTER.md`, `CORRECTIONS.md`.

## Steps (cheap first; save REPORT.md after EVERY step, with a "Not checked" section kept up to date)
1. Freeze: file and statement hashes against 0e2f2b2 and 19541bc; nothing above "## Result" changed; H161's script committed before its output.
2. Recompute the central claim with YOUR OWN code (not rama_v3, r13_common, rama_v2 or rama_search; e.g. sympy, PARI/gp if present, or plain Python integers): all seven series to at least 1500 coefficients each. Check also the two Cramer identities B0 A0 + x A2 B1 = 1 - x A1 B2 and B2 A0 + A1 B1 = -A2 B0 (as series in x). Then try to explain or refute: is D an eta quotient for a structural reason? Is A0's factor ([7][8] - x[2][13]) a known theta-function expression (e.g. via the quintuple product or a Weierstrass three-term relation)? A derivation, even a sketch, is worth more than more coefficients.
3. Literature: do you know a published 3-dissection of the Rogers-Ramanujan continued fraction R(q) or of 1/R(q) (Andrews-Berndt, Lost Notebook I/II; Hirschhorn, The Power of q; Gugg; Baruah; Chern-Tang; McLaughlin; Xia-Yao)? Give exact references when you know them, and say plainly when you are not sure. Do not invent references.
4. Tool review: read `rama_v3.py`. Can the two-product stage accept a false decomposition (where is it checked on the held-out part)? Is the integer Euler filter (`_euler_int`) exact? Is the self-test meaningful (`taskset -c 2,3 nice -n 19 python3 scripts/rama_v3.py --selftest`, about 1 min)?
5. Re-run at least h155.py and h161.py (`cd docs/elenchus/autoresearch/experiments && taskset -c 2,3 nice -n 19 python3 h1NN.py`, not with -I) and compare with the outputs. Are the statuses right: H154 and H155 inconclusive (control K3 true, called a design error), H156 to H158 false, H153, H159, H160 known, H161 keep? Is the explanation of K3 right (50 coefficients per component enough for period 15)?
6. Read every sentence of the nine result files, the Result sections, ROUND13.md, prior_art/README.md and the REGISTER/CORRECTIONS rows for H153 to H161: any claim not supported by an output, any wrong count, any overclaim (especially about novelty)?

## Rules
- Do not change any tracked file. No commit, no push, no pull request, no comment on GitHub, no message to anyone.
- `taskset -c 2,3 nice -n 19` for scripts; one job at a time; no `lake build`.
- Do not read `lean4/verify_*.lean`, `.lake/`, `inputs/`, `data/`, `*.log`.
- Your scripts and raw outputs go in OUT. Budget: about 40 minutes; write the report early.

## REPORT.md format (in OUT)
1. Verdict on its own line: `ACCEPT`, `ACCEPT WITH NOTES` or `REJECT`.
2. Findings, numbered, each with file and line, the sentence quoted, what is wrong, evidence, severity (error / imprecision / style). 3. What you checked (with your own scripts named). 4. Not checked.
