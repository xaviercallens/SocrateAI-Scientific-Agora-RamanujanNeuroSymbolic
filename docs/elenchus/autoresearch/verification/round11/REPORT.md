ACCEPT WITH NOTES

## Findings

1. **`docs/elenchus/autoresearch/hypotheses/H148.md` (lines 21, 43) and `docs/elenchus/autoresearch/results/H148.json` (lines 5, 19) — Frozen sub-statement `(c)` diverges from `experiments/h148.py` (lines 69–80), and post-run prose misstates what `224` counts.**
   - **Quoted sentences**:
     - `H148.md:21` / `H148.json:19`: `"(c) applied to the 40 coefficients of every ledger sequence that has first coefficient 1 and is not skipped by RAMA, the stage \"f(-x) times the sequence is ternary on its 40 coefficients\" accepts the five page-50 near misses and at most 40 sequences in all."`
     - `H148.md:43` / `H148.json:5`: `"Parts (a) and (c) hold: ... on the ledger (224 sequences with first coefficient +-1, 40 coefficients) the stage accepts 27, among them the five page-50 near misses..."`
   - **What is wrong**:
     1. Taken literally (`c[0] == 1`), only **171** non-`param`, non-`trivial` ledger sequences qualify, **17** are accepted, and **4 of the 5** page-50 near misses are excluded (`p050-09` has `c[0] = -1`; `p050-08`, `p050-12`, and `p050-14` have `c[0] = 0` and first nonzero coefficient `-1`). Thus `(c)` as literally frozen is **false** (the overall hypothesis verdict `H148 = false` is unaffected because `(b)` is already false).
     2. Even the post-run prose `"224 sequences with first coefficient +-1, 40 coefficients"` is inaccurate: `c[0] in {1, -1}` selects **179** sequences (20 accepted, only 2 of the 5 page-50 near misses: `p050-07`, `p050-09`). In `h148.py:72-80`, the script strips leading zeros (`body = c[nz[0]:]`), filters by `abs(body[0]) == 1` (first *nonzero* coefficient `+-1`), and multiplies on `len(body) = 40 - nz[0]` coefficients (`45` of the `224` sequences have `c[0] = 0` and `< 40` coefficients after shifting).
   - **Evidence**: `step4_5_audit_verification.py` (`step4_5_audit_verification.json`, key `h148_variants`) and `docs/elenchus/autoresearch/experiments/h148.py:69-80`.
   - **Severity**: **error**

2. **`docs/elenchus/autoresearch/hypotheses/H148.md` (line 48) and `docs/elenchus/autoresearch/results/H148.json` (line 23) — Wrong count (`18` instead of `13`) of accepted sequences not checked beyond 40 coefficients.**
   - **Quoted sentence**: `"Not shown: that the 27 accepted sequences are theta series over f(-x) beyond 40 coefficients (18 of them are not checked further)."`
   - **What is wrong**: Among the 27 accepted ledger sequences (`H148.json:54-82`), **all 10** page-50 entries (`p050-05` .. `p050-14`, checked to `m = 400` in `H147` and `H148(a)`) and **all 4** page-54 entries (`p054-20` .. `p054-23`, checked to `x^200` in `H148(b)` and `x^1000` in `H144`) are included—**14** sequences checked further, leaving **`27 - 14 = 13`** unchecked (`p006-03v`, `p006-05`, `p008-02`, `p014-06b`, `p020-13`, `p023-08`, `p031-06`, `p031-07`, `p033-04`, `p034-04`, `p034-05`, `p034-07`, `p060-08`), not `18`. The subtraction `27 - (5 + 4) = 18` forgot the five non-near-miss page-50 dissection entries (`p050-05, -06, -10, -11, -13`).
   - **Evidence**: `step4_5_audit_verification.py` (`step4_5_audit_verification.json`, key `h148_variants.checked_further_audit`).
   - **Severity**: **error**

3. **`docs/elenchus/autoresearch/hypotheses/H149.md` (lines 43, 47) and `docs/elenchus/autoresearch/results/H144.json` (line 63), `H145.json` (line 53), `H146.json` (line 89), `H147.json` (line 90), `H148.json` (line 107), `H149.json` (lines 5, 84) — Two wrong bibliographic citations (`Andrews 1978` for `Andrews 1981`; `arXiv:math/0607202` misidentified as an annotated version of Slater's list).**
   - **Quoted sentences**:
     - `H149.md:43,47` & `H144..H149.json`: `"Andrews 1978 proved Szekeres' observation"` / `"- Prior work: Andrews 1978; Richmond-Szekeres 1978; Chern-Tang arXiv:2003.12706 (snippets only)."`
     - `H144..H149.json` (`novelty_search`): `"Slater (1952) list of 130 identities and its annotated version (Sills et al., arXiv:math/0607202), not opened"`
   - **What is wrong**:
     1. Richmond & Szekeres appeared in **1978** (*Acta Sci. Math. (Szeged)* 40 (1978), 347–369), whereas Andrews's proof of Szekeres's sign observation appeared in **1981** (G. E. Andrews, *"Ramanujan's 'lost' notebook. III. The Rogers-Ramanujan continued fraction"*, *Adv. Math.* 41 (1981), 186–208—the year `1981` even appears in the producer's own search query on the same line).
     2. `arXiv:math/0607202` is D. Bowman, J. McLaughlin, and A. V. Sills, *"Some more identities of the Rogers-Ramanujan type"* (*Ramanujan J.* 18 (2009), 307–325), which proves new computer-found identities—not an annotated version of Slater's 1952 list (that compendium is J. McLaughlin, A. V. Sills, and P. Zimmer, *"Rogers-Ramanujan-Slater Type Identities"*, *Electron. J. Combin.* DS15 (2008), 1–59).
   - **Evidence**: Bibliographic verification of *Adv. Math.* 41 (1981) 186–208, `arXiv:math/0607202`, and *Electron. J. Combin.* DS15 (2008).
   - **Severity**: **error**

4. **`docs/elenchus/rama/ROUND11_PROPOSALS.md` (line 38) — Wrong minimum-coefficient formula `2P + 6` for `rama_search.py` (actual threshold is `3P + 4`, or `~3 d P_reduced + 4` under dilation `d`), and decoy class D caveat in P1.**
   - **Quoted sentences**:
     - `ROUND11_PROPOSALS.md:38`: `"The ledger stores 40 coefficients per sequence; a product of period P needs about 2P + 6 of them before RAMA can see it."`
     - `ROUND11_PROPOSALS.md:43-44`: `"Refuted if new candidates disagree with the compiled sides, or if decoys of period > 24 are accepted."`
   - **What is wrong**:
     1. In `scripts/rama_search.py:265`, Stage 3 holds out `max(6, L // 3)` coefficients (not a fixed `6`), leaving `fit = L - max(6, L // 3)`, `len(a) = fit - 1`, and `smallest_period` (`rama_search.py:138`) requires `len(a) >= 2P + 2`, i.e. `ceil(2L / 3) >= 2P + 3`, which gives **`L >= 3P + 4`** (for `P >= 6`). At `P = 20` (`p054-20`), `2P + 6 = 46` coefficients returns **`None`** (`fit = 31`, `len(a) = 30 < 42`); the exact minimum where `rama_search.search(..., max_period=20)` succeeds is **`64 = 3*20 + 4`** (and **`67`** coefficients in `q` for `p022-03`, where `dilation = 2` and `P = 10`).
     2. In `rama_search.py:394`, `decoys()` hardcodes class D to periods `13..18`; testing `max_period = 24` requires parameterizing class D to periods `> 24` first (as H146 itself showed).
   - **Evidence**: `scripts/rama_search.py:138,265,394` and `step4_5_audit_verification.py` (`step4_5_audit_verification.json`, key `p1_and_p2_thresholds`).
   - **Severity**: **error**

5. **`docs/elenchus/rama/ROUND11_PROPOSALS.md` (lines 46–52) — Proposal P2's template `f(-x^a, -x^b)` misses all four page-54 Rogers–Slater sums, cannot recognize page-50 exponents on 40 ledger terms, and uses a non-quantitative refutation rule.**
   - **Quoted sentences**: `"The next step is to identify the support: a sum of theta functions f(-x^a, -x^b) has its support on quadratic progressions, which can be recognised exactly from the first nonzero terms and then checked on all the others. Refuted if the stage accepts many sequences whose numerators are not theta functions (H148 (c) counts this on the ledger)."`
   - **What is wrong**:
     1. **Wrong sign template for Rogers–Slater / quintuple-product numerators**: Multiplying the four page-54 sums by `f(-x) = (x;x)_inf` gives quintuple products of the form `f(+x^a1, +x^b1) - x^e f(+x^a2, +x^b2)` with **positive** arguments `+x^a, +x^b` (`p054-20`: `f(x^16,x^14) - x^2 f(x^26,x^4)`; `p054-21`: `f(x^19,x^11) - x^3 f(x^29,x)`; `p054-22`: `f(x^17,x^13) - x f(x^23,x^7)`; `p054-23`: `f(x^22,x^8) - x^2 f(x^28,x^2)`, verified to `x^400`). An exhaustive search proves `p054-20` has **no** representation as `s1 x^e1 f(-x^a1,-x^b1) + s2 x^e2 f(-x^a2,-x^b2)` with negative arguments `-x^a, -x^b`. P2 must allow general signs `f(s_a x^a, s_b x^b)` (`s_a, s_b in {+1, -1}`).
     2. **Unidentifiable on 40 ledger coefficients**: In **10 of 10** page-50 formulas (`H147`), `e2 + b2 >= 54 > 40 - xp`, and in **9 of 10** formulas `b1 >= 41 > 40 - xp`; neither `b1` nor `b2` even appears in the 40 ledger terms, so P2 cannot identify or hold-out-test two-theta supports without P1 (`>= 400` terms).
     3. **Vague refutation threshold**: `"accepts many sequences"` is not an executable falsification threshold (unlike `0` false accepts on seeded decoys).
   - **Evidence**: `step4_5_audit_verification.py` (`step4_5_audit_verification.json`, keys `page54_quintuple_and_p2` and `p1_and_p2_thresholds.page50_40term_visibility`).
   - **Severity**: **error**

6. **`docs/elenchus/rama/ROUND11_PROPOSALS.md` (lines 53–57) — Proposal P3's `*Test:*` demands ten formulas from dissecting `u` alone (which only has five 5-dissection components), and dissecting 40-term ledger sequences fails RAMA's minimum-length gate.**
   - **Quoted sentences**: `"A stage that splits a series into its residue classes modulo m = 2, 3, 5, 7 and runs the product and theta-sum stages on each component would have found page 50 from u alone. Test: the stage, given only u = (q,q^4;q^5)/(q^2,q^3;q^5), must return the ten formulas of H147; given decoys, nothing."`
   - **What is wrong**:
     1. Splitting `u` modulo `m = 5` produces **five** components (`u_(5m)` .. `u_(5m+4)`), not the **ten** formulas of `H147`. Returning the other five (`v_(5m)` .. `v_(5m+4)`) requires also inverting the input (`v = 1/u`) and dissecting `1/u`, which P3's stage specification omits.
     2. On 40-term ledger sequences, `m = 5` leaves `8` terms per component and `m = 7` leaves `5–6` terms—both below `2 * MIN_HELD_OUT = 12` (`rama_search.py:262`), so every component is immediately killed at the length checkpoint unless P1 compiles `>= 1500–2000` terms first.
   - **Evidence**: `docs/elenchus/rama/ROUND11_PROPOSALS.md:53-57`, `docs/elenchus/autoresearch/hypotheses/H147.md:17-25`, `scripts/rama_search.py:48,262`.
   - **Severity**: **error**

7. **`docs/elenchus/rama/ROUND11_PROPOSALS.md` (lines 58–61) — Proposal P4 mischaracterizes page 22 and omits the `q -> +-q^2` dilations/twists and mock-theta orders actually needed.**
   - **Quoted sentences**: `"For a sequence that is a mock theta function plus a product (page 22), subtract each fifth- and seventh-order mock theta function of a fixed list, with small shifts and integer multipliers, and run the product stage on the residual."`
   - **What is wrong**:
     1. In `sequences.json`, the page-22 entries `p022-02, -03, -05, -06` already store the *entire* LHS difference of two fifth-order mock theta functions, which is already a pure infinite product (found directly by RAMA at 40 terms for `p022-02, -05` and at `>= 67` terms with `max_period = 12` for `p022-03, -06`).
     2. Even when isolating a single fifth-order mock theta function from `H145(a)-(d)`, every one of the four identities pairs a function in `q` (`f_1(q), f_0(q), psi_1(q), psi_0(q)`) with a second fifth-order mock theta function evaluated at **`-q^2` or `+q^2`** (`+2 q^-1 phi_1(-q^2)`, `-2 phi_0(-q^2)`, `-q F_1(q^2)`, `-F_0(q^2) + 1`). Subtracting undilated `c * q^s M(q)` (`s >= 0`) fails on all four page-22 identities. Moreover, the remaining `mock_theta` near misses in `ledger_near_misses.jsonl` are on page 9 (`p009-05..08`, **tenth-order**) and page 13 (`p013-09..10`, **third/sixth-order**), outside a 5th/7th-order list.
   - **Evidence**: `docs/elenchus/lost_notebook/sequences.json` (`p022-02, -03, -05, -06`), `docs/elenchus/rama/ledger_near_misses.jsonl:1-6`, and Watson (1937).
   - **Severity**: **error**

8. **`docs/elenchus/autoresearch/CORRECTIONS.md` (line 33), `docs/elenchus/autoresearch/register/make_register.py` (line 180), `docs/elenchus/autoresearch/hypotheses/H148.md` (line 19), and `docs/elenchus/autoresearch/results/H148.json` (line 19) — Conflation of page-50 *components* with page-50 *numerators*.**
   - **Quoted sentences**:
     - `CORRECTIONS.md:33` / `make_register.py:180`: `"f(-x) times a series is ternary for the numerators of page 50 and also for the Rogers-Slater sums of page 54 (theta series over f(-x));"`
     - `H148.md:19` / `H148.json:19`: `"(a) For each of the ten components of H147 (with their signs and powers of x removed, i.e. the numerators {f(..) +- x^e f(..)}), f(-x) times the component has all coefficients in {-1, 0, 1} for m <= 400;"`
   - **What is wrong**: A component of `H147` with its outer sign and power of `x` removed is `{f(..) +- x^e f(..)} / f(-x)`, *not* the numerator `{f(..) +- x^e f(..)}`. Multiplying the **component** by `f(-x)` yields the ternary numerator, whereas multiplying the **numerator** by `f(-x)` fails to be ternary for **all 10 of 10** page-50 formulas (producing coefficients `+-2` as early as `x^1` for `u_(5m+3)` and `x^2` for `v_(5m+3)`). (`h148.py:34-37` multiplies the component correctly.)
   - **Evidence**: `step4_5_audit_verification.py` (`step4_5_audit_verification.json`, key `corrections_numerators_vs_components`).
   - **Severity**: **imprecision**

9. **`docs/elenchus/autoresearch/hypotheses/H149.md` (lines 43, 48), `docs/elenchus/autoresearch/results/H149.json` (lines 5, 16, 23), and `docs/elenchus/rama/ROUND11_PROPOSALS.md` (lines 62–68) — Unacknowledged duplication of Round 1 `H03`, contradiction with `results/H03.json` on the literature proof of the zeros, and overlooked Jacobi-product cancellation in Proposal P5.**
   - **Quoted sentences**:
     - `H149.md:43` / `H149.json:5`: `"the exact list of zeros was not seen in a source."` (`H149.json:16`: `"zero list not located"`)
     - `ROUND11_PROPOSALS.md:66-68`: `"For H149, the route would be the theta-sum form of H147: each component is a sum of two theta series over f(-x), and its sign needs a positivity argument on the quotient, not available in Mathlib today."`
   - **What is wrong**:
     1. Round 1 `H03` (`hypotheses/H03.md`, `results/H03.json`, `REGISTER.md:89`) already tested the exact same zero sets (`u`: `{3, 8, 13, 23}`, `v`: `{2, 4, 9}`) and mod-5 sign patterns to `n < 14000` (`m < 2800` > `2000`), and `results/H03.json:11` already noted that Andrews (1981) proved `v_2 = v_4 = v_9 = 0, u_3 = u_8 = 0` and Hirschhorn (1998) proved the full sign pattern and remaining exceptions `u_13 = u_23 = 0` for all `m`.
     2. In Proposal P5, the two-theta series numerator itself has mixed signs, so positivity is not proved directly on `"a sum of two theta series over f(-x)"`; rather, by Jacobi's triple product `f(-x^a, -x^b) = (x^a, x^b, x^75; x^75)_inf`, dividing a single `f(-x^a, -x^b)` by `f(-x) = (x;x)_inf` cancels every numerator factor against distinct denominator factors, leaving `prod_{m notin {0,a,b} mod 75} (1 - x^m)^(-1)` with manifestly positive coefficients. This immediately settles **7 of the 10** residue classes (those with `+` inside the braces), leaving only the **3** difference classes (`u_(5m+3), v_(5m+2), v_(5m+4)`) for Hirschhorn's product-difference rearrangement. Also, P5 (and P6) omit an explicit `*Refuted if*` criterion.
   - **Evidence**: `docs/elenchus/autoresearch/results/H03.json:9-11` and `docs/elenchus/rama/ROUND11_PROPOSALS.md:62-71`.
   - **Severity**: **imprecision**

10. **`docs/elenchus/autoresearch/hypotheses/H147.md` (line 43) and `docs/elenchus/autoresearch/results/H147.json` (line 5) — Ledger-interleaving claim in `status_note` is not verified by `experiments/h147.py`.**
    - **Quoted sentence**: `"True on the range: u_n, the coefficients of the ledger's p050 entries interleaved, are those of (q,q^4;q^5)/(q^2,q^3;q^5), and the ten 5-dissection formulas of page 50 hold for m <= 400."`
    - **What is wrong**: `experiments/h147.py` (and `r11_page50.py`) never loads `sequences.json`; it checks the ten 5-dissections starting from `uv(5 * M)` directly. The ledger comparison was done only in an unkept pre-freeze exploration script (`H147.md:11`), though our independent `step2_independent_recompute.py` confirmed agreement on all 40 coefficients of `p050-05..14`.
    - **Evidence**: `docs/elenchus/autoresearch/experiments/h147.py:1-40` and `outputs_round11/H147.json`.
    - **Severity**: **imprecision**

11. **`docs/elenchus/autoresearch/hypotheses/H148.md` (line 29) — Prose control `K3` is logically self-contradictory as phrased.**
    - **Quoted sentence**: `"Controls that must FAIL: ... (K3) (c) accepts at most 4 sequences."`
    - **What is wrong**: Substituting `4` for `40` in `(c)` yields `"accepts the five page-50 near misses and at most 4 sequences in all"`, which is impossible (`5 <= 4`). `experiments/h148.py:87` avoided vacuity by testing `k3 = len(accepted) <= 4` alone.
    - **Evidence**: `H148.md:21,29` vs `h148.py:87`.
    - **Severity**: **style**

12. **`docs/elenchus/autoresearch/hypotheses/H146.md` (line 48) and `docs/elenchus/autoresearch/results/H146.json` (line 26) — Experiment scripts `h144.py` .. `h149.py` were not included in freeze commit `f868afb`.**
    - **Quoted sentence**: `"Before the run, h146.py was changed to compute the sixth series to 200 coefficients as stated (the first draft gave 199)."`
    - **What is wrong**: Because `f868afb` froze the markdown hypotheses and `round11_lib.py` without `h144.py..h149.py`, git history cannot independently attest that the `199 -> 200` fix in `h146.py` occurred strictly before the first run (though `200` faithfully implements the frozen statement).
    - **Evidence**: `git show --stat f868afb` vs `git show --stat cba9bd2`.
    - **Severity**: **style**

---

## What was checked

1. **Step 1 — Freeze verification (`step1_freeze_check.py`, `step1_freeze_check.json`)**:
   - Checked commit `cba9bd2` against freeze commit `f868afb`. Confirmed `docs/elenchus/autoresearch/round11_frozen_sha256.tsv` is unchanged since `f868afb`, and for all six files `H144.md` .. `H149.md` verified that `sha256((text_above_Result.rstrip() + "\n").encode("utf-8"))` matches `sha256_file_at_freeze`, matches `git show f868afb:...`, and matches the hash quoted inline in `## Result` (and `sha256_statement_text` matches `## Statement` stripped).

2. **Step 2 — Independent recomputation and ledger check (`step2_independent_recompute.py`, `step2_independent_recompute.json`)**:
   - Wrote standalone pure-Python power-series code from scratch (no imports from `round11_lib` or `r11_page50`):
     - **Page 54 (H144)**: Verified `(a)–(d)` to `x^500`, exact inverse Euler transform smallest period `20` matching `S20..S23`, and exact match with all 40 ledger coefficients of `p054-20..23` in `docs/elenchus/lost_notebook/sequences.json`.
     - **Page 22 (H145)**: Verified `(a)–(d)` to `q^400`, exact match with all 40 ledger coefficients of `p022-02, -03, -05, -06`, and smallest Euler period `20` in `q` (`10` in `q^2`, all odd powers zero) for `(c)` and `(d)/q`.
     - **Ramanujan's `f(a,b)` and Page 50 (H147)**: Cross-checked `f(a,b)` against Jacobi's triple product `(-a; ab)_inf (-b; ab)_inf (ab; ab)_inf` for equal- and mixed-sign inputs, verified `f(-x) = f(-x,-x^2) = (x;x)_inf`, and inspected `round11_lib.theta_f` (confirming exact enumeration of `Z` via `(k, -k-1)` and exact integer powers `sa**p * sb**q`). Recomputed `u = (q,q^4;q^5)/(q^2,q^3;q^5)`, `v = 1/u`, and all ten 5-dissections for `0 <= m <= 400` (`q^2004`), matching all 40 ledger coefficients of `p050-05..14`.
     - **Signs and zeros (H149)**: Verified for `0 <= m <= 1000` (`q^5004`) that `u_n = 0` iff `n in {3, 8, 13, 23}` and `v_n = 0` iff `n in {2, 4, 9}`, with strict mod-5 signs everywhere else.

3. **Step 3 — Re-running scripts, auditing controls, and auditing `false` verdicts (`step3_rerun_all.sh`, `step3_compare_outputs.py`, `step3_compare_outputs.json`, `rerun_outputs/*`)**:
   - Re-ran `h144.py` .. `h149.py` and `h146_after_run.py` sequentially (one job at a time) under `taskset -c 2,3 nice -n 19 python3` (without `-I`). Every exit code (`0` for `h144, h145, h147, h149, h146_after_run`; `2` for `h146, h148`), empty `stderr`, and JSON payload (modulo `seconds`) reproduced `experiments/outputs_round11/` and `results/H144..H149.json` identically.
   - Confirmed all `18/18` coded controls (`K1..K3` in `h144.py..h149.py`) test real perturbations and evaluate to `False`.
   - Confirmed both `false` verdicts (`H146`, `H148`) and their explanations are **right**:
     - **H146**: `p022-03` and `p022-06/q` are power series in `x = q^2` of period `10 <= 12`, so `rama_search.search(..., max_period=12)` finds them once given `>= 67` terms in `q` (40 ledger terms = 20 terms in `x`, giving 13 fitted exponents `< 2*10 + 2 = 22`); and `decoys()` class D builds true products of period `13..18`, which `max_period = 20` must accept (`50/50`).
     - **H148**: Multiplying each of the four page-54 products by `f(-x) = (x;x)_inf` produces a quintuple product with `Q = x^10`, expanding into two disjoint quadratic progressions with coefficients in `{-1, +1}` (hence ternary for all `n`).

4. **Step 4 — Literature provenance, status verification, and register/claims audit (`step4_5_audit_verification.py`, `step4_5_audit_verification.json`)**:
   - Read every sentence of `results/H144..H149.json`, `H144..H149.md`, `log_round11.tsv`, `REGISTER.md`, `CORRECTIONS.md`, `make_register.py`, and `ROUND11_PROPOSALS.md`. Verified all aggregate counts in `REGISTER.md` (`149 = 42 keep + 69 known + 24 false + 14 discard`) and `CORRECTIONS.md` (`25` rows = `24 false + H86`). Zero novelty or proof overclaims are made (`0` hypotheses marked `keep`).
   - Confirmed all six statuses (`known` for `H144, H145, H147, H149`; `false` for `H146, H148`) are **right**, with exact classical locations:
     - **H144 (`known`)**: L. J. Rogers (1894, 1917); L. J. Slater (*Proc. London Math. Soc.* (2) 54 (1952), 147–167) identities **#98 (= #79)** for `(a)`, **#94** for `(b)`, **#99** for `(c)`, and **#96** for `(d)`; Andrews & Berndt, *Ramanujan's Lost Notebook, Part II* (Springer, 2009).
     - **H145 (`known`)**: Ramanujan's fifth-order mock theta relations `f_1(q) + 2 q^-1 phi_1(-q^2)`, `f_0(q) - 2 phi_0(-q^2)`, `psi_1(q) - q F_1(q^2)`, and `psi_0(q) - F_0(q^2) + 1`, proved in **G. N. Watson (1937)**, *"The mock theta functions (2)"*, *Proc. London Math. Soc.* (2) 42, 274–304, and expounded in **Andrews & Berndt, *Ramanujan's Lost Notebook, Part V* (Springer, 2018), Ch. 4**.
     - **H147 (`known`)**: Lost Notebook p. 50; **M. D. Hirschhorn (1998)**, *"On the expansion of Ramanujan's continued fraction"*, *Ramanujan J.* 2, 521–527; **Andrews & Berndt, *Ramanujan's Lost Notebook, Part I* (Springer, 2005), Ch. 1**.
     - **H149 (`known`)**: Asymptotic mod-5 sign pattern in **Richmond & Szekeres (1978)** (*Acta Sci. Math. (Szeged)* 40, 347–369); exact signs/zeros `v_2, v_4, v_9, u_3, u_8` in **G. E. Andrews (1981)** (*Adv. Math.* 41, 186–208); complete all-`m` proof including `u_13 = u_23 = 0` in **Hirschhorn (1998)** (and revisited in Chern & Tang, `arXiv:2003.12706` / *Czechoslovak Math. J.* 71 (2021)).

5. **Step 5 — Assessment and prioritization of the six RAMA proposals (`ROUND11_PROPOSALS.md`)**:
   - **Soundness and testability as written**:
     - **P1 (Series compiler)**: Architecturally sound and highest impact, once the term-count formula is corrected from `2P + 6` to `3P + 4` (Finding 4), `decoys()` class D is parameterized to `> max_period`, and each compiled LHS is gated against the existing 40 ledger coefficients (preventing an LLM compiler from reading an `= RHS` product in `latex`).
     - **P2 (Theta-sum stage)**: Sound core idea, **not sound as written** until generalized from `f(-x^a, -x^b)` to `f(s_a x^a, s_b x^b)` (`s_a, s_b in {+1, -1}`), run on P1-compiled series (`>= 400` terms rather than 40), and given an exact decoy false-acceptance gate (Finding 5).
     - **P3 (Dissection stage)**: Sound concept, **test broken as written** (`u` alone gives 5 components, not 10; requires either testing `{u, 1/u}` or adding reciprocal dissection, plus P1 series of `>= 1500` terms; Finding 6).
     - **P4 (Mock theta residual stage)**: **Unsound as written** for both page 22 and the remaining `mock_theta` near misses unless dilations/twists `q -> +-q^k` (and `q^-1` shifts) plus 3rd/6th/10th-order mock theta functions are included (Finding 7).
     - **P5 (Sign-and-zero miner -> Lean)**: Plausible workflow plan, lacks a `*Refuted if*` criterion, must deduplicate against existing register entries (`H03`), and should use Jacobi triple-product factor cancellation in `(x;x)_inf` for the 7 additive components of `H149` (Finding 9).
     - **P6 (Second-family check)**: Sound governance step; needs an explicit canary test (seeded transcription error from the page) to make it falsifiable.
   - **Which to do first**: **P1 first** (paired with **P6**'s 40-term/independent page check on compiled LHS definitions), followed by **P2 -> P3 -> P4 -> P5**. Round 11 proved the 40-coefficient ceiling is the primary bottleneck blocking RAMA itself (`p022-03, -06` already pass at `max_period = 12` once `>= 67` terms are available) *and* P2, P3, and P5 all require `>= 400–1600` coefficients to operate non-vacuously.

---

## Not checked

- **Lean 4 compilation (`lake build`)**: Not run, per explicit review rule (`no lake build`); Round 11 added no Lean files.
- **Full-text PDF verification of print-only monographs**: Classical proofs and equation numbers (Slater 1952 `#94, #96, #98/#79, #99`; Watson 1937; Andrews 1981; Hirschhorn 1998; Andrews–Berndt *Parts I, II, V*) were verified via mathematical structure and bibliographic indexing rather than opening local PDFs (excluded by repository rules).
- **The 13 unchecked accepted ledger sequences of `H148(c)` beyond 40 coefficients**: `p006-03v`, `p006-05`, `p008-02`, `p014-06b`, `p020-13`, `p023-08`, `p031-06`, `p031-07`, `p033-04`, `p034-04`, `p034-05`, `p034-07`, and `p060-08` were not compiled from manuscript scans beyond their 40 ledger terms.
- **Rounds 1–10 hypotheses outside `H03`**: Only `H03` was inspected in detail (for deduplication against `H149`); other prior rounds in `REGISTER.md` / `CORRECTIONS.md` were checked only for aggregate count consistency.
