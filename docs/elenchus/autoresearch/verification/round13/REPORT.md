ACCEPT WITH NOTES

## Findings

1. **`scripts/rama_v3.py` (lines 128–132, 207–209, and 259–266, `pool_members`, `two_product_stage`, and `dissection_v3`) — `dissection_v3` crashes with `IndexError` and silently corrupts the trailing coefficient of `B * t_a / t_b` whenever `len(series)` is not divisible by `m`.**
   - **Quoted lines:**
     - `scripts/rama_v3.py:128–132`: `items = [(name, ser[:n])]` / `items.append((f"{name} * {ka} / {kb}", kmul(kmul(ser, sa, n), ib, n)))`
     - `scripts/rama_v3.py:207–209`: `for i in range(n - shift):` / `if x[i]:` / `rem[i + shift] -= coef * x[i]`
     - `scripts/rama_v3.py:259–266`: `bases = [(f"{row['of']} r={row['r']}", comp, len(row["exponents"])) for row, comp in block if row["stage"] == "product"]` / `pool_n = max(len(c) for _, c in block)` / `pool = pool_members(bases, pool_n)` / `hit = two_product_stage(comp, [(k, s[:len(comp)]) for k, s in pool], max_period)`
   - **What is wrong:** When `len(series) % m != 0` (e.g. `len(u) = 151` or `301` at `m = 3`), components with `r < len(series) % m` have length `pool_n = len(series) // m + 1`, whereas sibling product bases `B` at `r >= len(series) % m` (such as `s r=1`, `s r=2`, `1/s r=2`) have length `pool_n - 1`. Because `dissection_v3` passes raw slices `comp` instead of rebuilding `B` to `pool_n` from `row["exponents"]`:
     1. Bare pool items `(name, ser[:pool_n])` keep length `pool_n - 1`, so `two_product_stage` (`rama_v3.py:208`) raises `IndexError: list index out of range` at `i = pool_n - 1` when `shift = 0` on a component of length `pool_n`.
     2. Atom-ratio items `kmul(kmul(ser, sa, pool_n), ib, pool_n)` treat the missing `(pool_n - 1)`-th coefficient of `ser` as `0`, silently corrupting index `pool_n - 1` of every `B * t_a / t_b` derived from that base (for `u[:301]` on `'s r=1 * t3[15] / t2[15]'`, index `100` evaluates to `353417` instead of `-1292287`).
     Neither `rama_v3.selftest()` nor `tests/test_rama_v3.py` calls `dissection_v3`. Round 13's outputs are unaffected because all nine experiment scripts use series lengths divisible by `m` (`60, 90, 150, 180, 3000, 6000, 9000`).
   - **Evidence:** `step4_tool_audit.py` (`step4_tool_audit_out.txt`, items `[2a]` and `[2b]`).
   - **Severity:** error

2. **`docs/elenchus/autoresearch/REGISTER.md` (line 91) and `docs/elenchus/autoresearch/register/make_register.py` (line 262) — Per-theme status breakdown omits `inconclusive`, making Theme B's counts sum to `24` instead of `26`.**
   - **Quoted lines:**
     - `docs/elenchus/autoresearch/REGISTER.md:91`: `"### B. Rogers-Ramanujan functions and Schur's polynomials (26: 4 keep, 14 known, 5 false, 1 discard)"`
     - `docs/elenchus/autoresearch/register/make_register.py:262`: `out.append(f"### {theme}. {name} ({len(sel)}: " + ", ".join(f"{c[s]} {s}" for s in ("keep", "known", "false", "discard") if c[s]) + ")")`
   - **What is wrong:** `4 + 14 + 5 + 1 = 24 != 26`. Commit `34e2c27` added `"inconclusive"` to the top-level summary loop (`make_register.py:239`, producing `161 hypotheses: 43 keep, 73 known, 29 false, 14 discard, 2 inconclusive` on `REGISTER.md:5`), but omitted `"inconclusive"` from the per-theme breakdown loop on `make_register.py:262`, dropping `H154` and `H155` (`2 inconclusive`) from Theme B's header sum.
   - **Evidence:** `step6_prose_audit.py` (`step6_audit_out.txt`, Section 5).
   - **Severity:** error

3. **`docs/elenchus/autoresearch/hypotheses/H160.md` (line 23) — Periods of `f(x^3, x^5) / f(-x)` in `x` and `-x` are swapped.**
   - **Quoted sentence:** `"Jacobi's triple product makes f(x^3,x^5)/f(-x) a product of period 16 in -x and 8 in x; the reader gave the references."`
   - **What is wrong:** By Jacobi's triple product, `f(x^3, x^5) / f(-x) = (-x^3, -x^5, x^8; x^8)_inf / (x; x)_inf = (x^6, x^8, x^10; x^16)_inf (x^16; x^16)_inf / ((x; x)_inf (x^3, x^5; x^8)_inf)` has Euler-product period **16 in `x`** and period **8 in `-x`** (`y = -x` gives `(y^3, y^5, y^8; y^8)_inf / (-y; -y)_inf`, period `8`; cf. `docs/elenchus/rama/ledger_candidates.jsonl` lines 69–70, `twist: true`, `len(period) = 8`), the reverse of what `H160.md:23` states. (This is in the frozen `## Why plausible` section; `H160`'s `## Statement` and `experiments/h160.py` test the theta quotient directly and are unaffected.)
   - **Evidence:** `step6_prose_audit.py` (`step6_audit_out.txt`, item `[1]`: smallest Euler period is `16` in `+x` and `8` in `-x`).
   - **Severity:** error

4. **`scripts/rama_v3.py` (lines 163–186, `_passes_filter` and `two_product_stage`) and `docs/elenchus/rama/ROUND13.md` (lines 9–10) — `_passes_filter` rejects valid `rama_search.search` product remainders (`dilation > 1`, `|scale| > 8`, or exponents in `13..48`).**
   - **Quoted sentences:**
     - `docs/elenchus/rama/ROUND13.md:9–10`: `"A component refused by the product and theta stages is tested for C = c x^s X + Y, with X in a pool and Y any product accepted by the product search (held-out third included)."`
     - `scripts/rama_v3.py:184–185`: `"Accept C = c x^s X + Y with X in the pool and Y = (product accepted by rama_search.search on the whole remainder, held-out third included)."`
   - **What is wrong:** Before calling `rs.search(rem, max_period)`, `two_product_stage` filters `rem` through `_passes_filter(rem, max_period)`. Beyond the narrower bounds documented in `_passes_filter` (`|c0| <= 8` vs arbitrary rational `scale` in `rs.search`; `EXPONENT_BOUND = 12` vs `rs.MAX_EXPONENT = 48`), `_passes_filter` omits `rs.search`'s `dilation` reduction (`step = gcd(...)`, `rama_search.py:243–247`). As a result, any dilated product remainder `x^s Y(x^d)` (`d >= 2`) whose period in `x^d` is `P <= max_period` with `d * P > max_period` (e.g. `d = 2, P = 16 <= 30`) is accepted by `rs.search(rem, 30)` yet rejected by `_passes_filter(rem, 30)`. (Also, when `X` and `Y` share the same leading power `e = 0`, e.g. `C = X + Y = 2 + ...`, `not late` tests only `coef = 2` leaving `Y - X`, while `late` tests only `shift in 1..12` with `coef in {+1, -1}`.)
   - **Evidence:** `step4_tool_audit.py` (`step4_tool_audit_out.txt`, items `[3]`, `[4]`, `[5]`).
   - **Severity:** imprecision

5. **`docs/elenchus/autoresearch/hypotheses/H154.md` (line 42) and `docs/elenchus/autoresearch/results/H154.json` (line 6) — Inaccurate claim that `H154`'s statement wrote `'below'`.**
   - **Quoted sentence:** `"50 coefficients per component are enough for a period of 15 (the search needs 3P + 4 = 49); the statement wrote 'below' wrongly."`
   - **What is wrong:** Neither `H154`'s `## Statement` nor anything above `## Result` in `H154.md` contains the word `'below'` (`H154.md:27` simply wrote `"(K3) both are accepted from 150 coefficients of u (50 per component)"`; it was `H153.md:27` that wrote `"below 3P + 4 for P = 18"`).
   - **Evidence:** `step6_prose_audit.py` (`step6_audit_out.txt`, item `[2]`).
   - **Severity:** imprecision

6. **`docs/elenchus/autoresearch/results/H153.json` (line 476), `H156.json` (line 169), `H157.json` (line 496), `H158.json` (line 240), `H159.json` (line 51), and `H160.json` (line 58) — Boilerplate `"lean_plan"` attributes every hypothesis in Round 13 to `"identities ... between modular functions of level 15"`.**
   - **Quoted sentence:** `"lean_plan": "none this round: the identities are between modular functions of level 15; a Lean proof needs theta-function machinery absent from Mathlib."`
   - **What is wrong:** None of `H153`, `H156`, `H157`, `H158`, `H159`, or `H160` concerns identities of level 15: `H153` tests Ramanujan's cubic continued fraction `RC(q)` (periods 6, 18, 24 in `x`); `H156`, `H157`, and `H158` are refuted finite-search count hypotheses on `GG(q)` (period 24), `R_(7,t)(q)` (period 21), and the 6-dissection of `u(q)` (period 30); `H159` tests the 2-dissection of `u(q)` (period 10 in `x = q^2`); and `H160` tests `p031-06` and `p031-07` (period 16 in `x`). (Similarly, `"score_reasons"["F"]` on line 18 of `H153, H158, H159, H160` copies `"modular functions of level 15 or 21 or 24: machinery absent from Mathlib"`.)
   - **Evidence:** `step6_prose_audit.py` (`step6_audit_out.txt`, Section 4).
   - **Severity:** imprecision

7. **`docs/elenchus/rama/ROUND13.md` (lines 12–13) vs `scripts/rama_v3.py` (lines 325 and 377), and `scripts/rama_v3.py` (lines 271–272) — Minor `selftest` and `why` diagnostic wording mismatches.**
   - **Quoted lines:**
     - `docs/elenchus/rama/ROUND13.md:12–13`: `"A sum of two products whose terms are both outside the pool is not seen (the self-test checks that such sums are refused, not mis-identified)."` vs `scripts/rama_v3.py:377`: `and all(o["accepted"] is False or o["rebuilt_equal"] for o in rep["outside_pool"])`
     - `scripts/rama_v3.py:271–272`: `else: row["pool_size"] = len(pool)` (leaving `row["why"]` unchanged from `rama_v2.classify`)
   - **What is wrong:**
     1. At `seed = 4181`, all `6/6` `outside_pool` sums are refused (`ROUND13.md:20`), but `selftest()`'s pass condition `rep["ok"]` allows `o["accepted"] == True` whenever `rebuilt_equal` is `True` (matching `rama_v3.py:325`'s docstring rather than `ROUND13.md:12–13`).
     2. When `two_product_stage` (the third stage in `dissection_v3`) runs on a component and refuses it, `dissection_v3` leaves `rama_v2.classify`'s two-stage diagnostic `"why": "refused by both stages"` (or `"no product; no leading coefficient +-1 for the theta-sum stage"` on `1/s r=2, 4` in `results/H158.json`, even though `two_product_stage` also tested those components against the 482-member pool).
   - **Evidence:** `step4_rama_v3_selftest.json`, `scripts/rama_v3.py:265–272, 376–379`, and `step6_prose_audit.py` (`step6_audit_out.txt`, item `[3.H158]`).
   - **Severity:** style

---

## What was checked

All verification scripts and raw outputs are saved in `/mnt/data/xdev-cache/agora-wt/agy-round13-out`:

1. **Step 1 — Freeze verification (`step1_check_freeze.py`, `step1_freeze_out.txt`):**
   - Verified worktree `HEAD` = `34e2c2709dc7dd4aba83df2358468b91f336d953` (`rama/v3-round13`) and linear commit ancestry `0e2f2b28f12c3622e2c2c4b5948c36f269ac0b17` (`H153..H160` frozen) -> `19541bc8e0a1b972e5c0f7cb6649cc49a094c2b5` (`H161` frozen) -> `34e2c27` (results).
   - Verified zero output/result files (`outputs_round13/*`, `results/H153..H161.json`) existed at `0e2f2b2` or `19541bc`, and verified `19541bc` added only `hypotheses/H161.md`, `experiments/h161.py`, and the single `H161` row in `round13_frozen_sha256.tsv` (unchanged between `19541bc` and `34e2c27`).
   - Verified `sha256_file_at_freeze`, `sha256_statement_text`, `sha256_script`, inline `## Result` SHA-256 hashes, and `results/H153..H161.json` `frozen_*_sha256` fields across all 9 hypotheses and all 6 shared files, confirming nothing above `\n## Result\n` and no script/tool changed after freeze.

2. **Step 2 — Standalone recomputation and complete elementary proof of H161 (`step2_independent_recompute.py`, `step2_recompute_out.txt`):**
   - **Standalone recomputation (zero imports from `rama_v3`, `rama_v2`, `rama_search`, or `r13_common`):** Implemented standalone big-int Kronecker multiplication (cross-checked against schoolbook convolution), Newton series inversion, Jacobi triple products, logarithmic-derivative periodic products, and Rogers–Ramanujan `G(q), H(q)` sums.
   - Verified `u(q)` and `1/u(q)` agree across all three definitions (`f(-q,-q^4)/f(-q^2,-q^3)`, periodic product, and `H(q)/G(q)`) to `q^8999`, verified all **7 of 7** closed forms (`A0, A1, A2, B0, B1, B2` and `D = A1 B0 - x A2 B2`) agree across all **3,000** coefficients (`x^0 .. x^2999`), and verified both Cramer linear identities (`B0 A0 + x A2 B1 = 1 - x A1 B2` and `B2 A0 + A1 B1 = -A2 B0`, plus `A1 B0 + A0 B1 + x A2 B2 = 0` and Cramer's rule `D * A0`, `D * B1`) to `x^2999`.
   - **Complete elementary algebraic proof of all seven closed forms (for all `|q| < 1`):**
     Let `x = q^3`, `[r] = (x^r; x^15)_inf` (`1 <= r <= 14`), `[15] = (x^15; x^15)_inf`, and `j_r = j(x^r; x^15) = [r][15-r][15]`.
     1. *3-dissection of numerator and denominator theta series:* Splitting Jacobi's triple product modulo 3 gives `N(q) = f(-q, -q^4) = N0(x) + q N1(x)` (**zero `q^2` term**) with `N0 = j_6`, `N1 = -(j_4 + x j_1)`, and `D_RR(q) = f(-q^2, -q^3) = D0(x) + q^2 D2(x)` (**zero `q^1` term**) with `D0 = j_7 - x j_2`, `D2 = -j_3`. Thus **`A0`'s factor `([7][8] - x[2][13])` is `D0(x) / [15]`** (`[f(-x^7, -x^8) - x f(-x^2, -x^13)] / (x^15; x^15)_inf`). It is not a single product (verified up to period 60 in `step6_prose_audit.py`) because Watson's quintuple product identity at `(Q, z) = (x^5, -x^-1)` factors the *opposite-sign* partner `([7][8] + x[2][13])[15] = j_7 + x j_2` (and at `(Q, z) = (x^5, -x^2)` factors `j_4 - x j_1`, opposite in sign to `-N1 = j_4 + x j_1`).
     2. *Index-5 sublattice identity:* Applying the index-5 lattice substitution `(u, v) = (2m + n, m - 2n)` (`v = 3u mod 5`, `u^2 + v^2 = 5(m^2 + n^2)`, `3u - v = 5(m + n)`) to Euler's pentagonal double sum `(x; x)_inf^2 = sum_{m,n in Z} (-1)^(m+n) x^((3m^2 - m + 3n^2 - n)/2)` splits `(x; x)_inf^2` into 5 decoupled cosets (with `u = -2 mod 5` vanishing via `j(1; x^15) = 0`), proving `N0(x) D0(x) - x N1(x) D2(x) = j_6(j_7 - x j_2) - x(j_4 + x j_1) j_3 = (x; x)_inf^2`.
     3. *Cubic norms (`A0, A2, B0`, and symmetric `B1`):* With `omega = e^(2 pi i / 3)`, rationalizing `u = (N0 + q N1)/(D0 + q^2 D2)` by `D0^3 + x^2 D2^3 = prod_{k=0}^2 D_RR(omega^k q) = (x; x)_inf^2 Da [15] / ([2][3]^2[7][8][12]^2[13])` (and `1/u` by `N0^3 + x N1^3 = prod_{k=0}^2 N(omega^k q) = (x; x)_inf^2 Db [15] / ([1][4][6]^2[9]^2[11][14])`) cancels `(x; x)_inf^2 [15]` and directly proves the exact closed forms of `A2`, `A0 = (-D0/D2) A2`, `B0`, and the symmetric formula `B1 = (-N1/N0) B0 = B0 ([4][11] + x[1][14]) / ([6][9])`.
     4. *Weierstrass three-term specializations (`B1` two-product form, `A1`, `B2`, and `D`):* With modulus `Q = x^15`, Weierstrass's three-term relation `j(ac)j(a/c)j(bd)j(b/d) - j(ad)j(a/d)j(bc)j(b/c) = (b/c) j(ab)j(a/b)j(cd)j(c/d)`:
        - at `(x^8, x^3, x^2, x)` gives `(W1) j_2 j_4 j_6 - j_1 j_6 j_7 = x j_1 j_3 j_4`, and together with `(x^7, x^5, x^4, x)` (`j_3 j_4^2 j_6 - j_1 j_6^2 j_7 = x j_2 j_3^2 j_5`) proves `j_4 j_6 (j_3(j_4 + x j_1) - j_2 j_6) = x j_2 j_3^2 j_5`, converting `B0 ([4][11] + x[1][14]) / ([6][9])` into H161's two-product `B1`;
        - `(W1)` together with `(x^6, x^4, x^3, x)` (`(W2) j_3^2 j_6 - j_1 j_7^2 = x j_2^2 j_4`) and `(x^6, x^4, x, x^2)` (`(W3) j_2 j_6 j_7 - j_3 j_4 j_7 = -x^2 j_1 j_2 j_3`) proves that the claimed single-product forms of `(A1, B2)` satisfy the `q^1` and `q^2` convolution equations `B0 A1 + x A2 B2 = -A0 B1` and `B1 A1 + A0 B2 = -A2 B0`, whose determinant `A0 B0 - x A2 B1 = 1 + O(x)` is a unit in `Q[[x]]`, uniquely determining `A1` and `B2`;
        - at `(x^7, x^4, x, x^2)` directly proves `j_2 j_7 j_6^2 + x^2 j_1 j_4 j_3^2 = j_3 j_6 j_5^2`; dividing by `-[5]^4 [10]^4 [15]^4` yields `D = A1 B0 - x A2 B2 = -(x^3; x^3)_inf (x^15; x^15)_inf / (x^5; x^5)_inf^2`, explaining structurally why `D` collapses to an eta quotient.

3. **Step 3 — Literature audit and `prior_art/` verification:**
   - Audited all 10 cached JSON files in `docs/elenchus/rama/prior_art/`: the 6 OEIS queries (`oeis_u_m3_r0.json`..`oeis_inv_u_m3_r2.json`) match the exact first 15 non-zero-led coefficients of `A0..B2` (`0` hits each), and the 4 zbMATH Open JSON files match the exact counts (`17, 1, 1, 1`) in `prior_art/README.md` (including Paudel–Sellers–Wang, `arXiv:2609.13131`, 2026, which treats 5-dissections of overpartitions).
   - Surveyed published dissections of `R(q)` and `1/R(q)`: **2-dissection** (Ramanujan, *Lost Notebook*, p. 50; G. E. Andrews, *Adv. Math.* **41** (1981), 186–208; G. E. Andrews & B. C. Berndt, *Ramanujan's Lost Notebook, Part I*, Springer, 2005, Entries 4.3.1–4.3.2; M. D. Hirschhorn, *Ramanujan J.* **24** (2011), 85–92, and **40** (2016), 227–235); **4-dissection** (R. Lewis & Z.-G. Liu, *Ramanujan J.* **4** (2000), 347–352; Hirschhorn, *Ramanujan J.* **24** (2011), 85–92; related `2^k`-dissection methods by E. X. W. Xia & X. M. Yao, *Int. J. Number Theory* **7** (2011), 1589–1593, and *Rocky Mountain J. Math.* **43** (2013)); **5-dissection** (Ramanujan, *Lost Notebook*, p. 50; M. D. Hirschhorn, *Ramanujan J.* **2** (1998), 521–527, and *The Power of q*, Springer, 2017; Andrews & Berndt, *Part I*, 2005; S. Chern & D. Tang, *Bull. Aust. Math. Soc.* **103** (2021), 248–259); **`m`-dissections for `gcd(m, 6) = 1`** (J. McLaughlin, *Ramanujan J.* **57** (2021), 403–426, `m = 3` excluded); and **level-3 modular equations / cubes relating `R(q)` and `R(q^3)`** (B. C. Berndt, *Ramanujan's Notebooks, Part III*, Springer, 1991, Ch. 16; C. Gugg, *J. Number Theory* **132** (2012), 1519–1553; N. D. Baruah & P. Talukdar, *J. Korean Math. Soc.* **62**(1) (2025), 97–126, `arXiv:2410.17110`).
   - I do not know a published source stating the explicit 3-dissection `A0..B2` and `D` of `R(q)` and `1/R(q)`, though without opening the full print texts of Andrews–Berndt (*Lost Notebook I–II*), Hirschhorn (*The Power of q*), Gugg (2012), or Baruah–Talukdar (2025) I cannot rule out its presence there. Round 13 makes no novelty claim, discloses the unopened books and MathSciNet, and keeps `H161` as `OPEN`.

4. **Step 4 — Tool review (`step4_tool_audit.py`, `step4_tool_audit_out.txt`, `step4_rama_v3_selftest.json`):**
   - Read `scripts/rama_v3.py`, `scripts/prior_art.py`, `tests/test_rama_v3.py`, `scripts/rama_v2.py`, and `scripts/rama_search.py` line by line.
   - Confirmed `two_product_stage` checks the held-out third of the remainder `rem = comp - coef * x^shift * X` via Stage 3 of `rs.proofread` inside `rs.search(rem, max_period)` (plus `rebuild_two == comp` over the entire component length in `dissection_v3`), confirmed `_euler_int` is exact whenever `c[0] == 1` and `c` is integer, ran all 6 unit tests in `tests/test_rama_v3.py` (`6/6 PASS`), and ran `taskset -c 2,3 nice -n 19 python3 scripts/rama_v3.py --selftest` (`ok: True`, `12/12` calibrations, `6/6` late placements, `0/12` decoys, `0/12` canaries, `0/6` outside-pool sums, `kmul == schoolbook`). Caught Findings 1, 4, and 7.

5. **Step 5 — Experiment re-runs and status / `K3` verification (`step5_h155_rerun.json`, `step5_h156_rerun.json`, `step5_h159_rerun.json`, `step5_h161_rerun.json`, `step5_exit_codes.tsv`, `step5_compare_reruns.py`, `step5_out.txt`):**
   - Re-ran `h155.py` (`exit 1`), `h161.py` (`exit 0`), `h159.py` (`exit 0`), and `h156.py` (`exit 2`) sequentially under `taskset -c 2,3 nice -n 19 python3` (without `-I`), verifying `0` type-strict JSON diffs (ignoring `"seconds"`), identical exit codes, and empty `stderr` against `experiments/outputs_round13/`, and verified all 9 stored `outputs_round13/H153..H161.json` against `results/H153..H161.json`, `exit_codes.tsv`, and `log_round13.tsv`.
   - Confirmed all 9 status assignments (`H153, H159, H160 = known`; `H154, H155 = inconclusive`; `H156, H157, H158 = false`; `H161 = keep`) and experimentally confirmed the `3P + 4 = 49` threshold for `P = 15`: at `L = 48` coefficients per component (`144` of `u`) both `H154` and `H155` return `False`, whereas at `L = 49` (`147` of `u`) and `L = 50` (`150` of `u`, `K3`) both return `True` (at `L = 49`, `H154` succeeds via `late = True`, discovering the symmetric decomposition `B1 = B0([4][11] + x[1][14])/([6][9])`; at `L >= 50`, `not late` succeeds directly).

6. **Step 6 — Line-by-line prose and register audit (`step6_prose_audit.py`, `step6_audit_out.txt`):**
   - Read every sentence of `results/H153.json`..`H161.json`, `hypotheses/H153.md`..`H161.md`, `docs/elenchus/rama/ROUND13.md`, `docs/elenchus/rama/prior_art/README.md`, `docs/elenchus/rama/README.md`, `log_round13.tsv`, `REGISTER.md`, `CORRECTIONS.md`, and `register/make_register.py`.
   - Verified all component counts, periods, pool sizes (`209, 228, 314, 333, 482`), and global register/corrections counts (`161 = 43 keep + 73 known + 29 false + 14 discard + 2 inconclusive`; kept levels `7 + 14 + 22 = 43`; `CORRECTIONS.md` `30` rows = `29 false + H86`), catching Findings 2, 3, 5, 6, and 7.
   - Verified `git status --short` in the repository worktree is completely clean.

---

## Not checked

- **Live re-execution of `h153.py`, `h154.py`, `h157.py`, `h158.py`, and `h160.py`:** Their frozen scripts were read line by line and their stored outputs (`experiments/outputs_round13/`) were cross-checked type-strictly against `results/H153..H160.json`, `exit_codes.tsv`, and `log_round13.tsv` (while `H154`'s claims are superseded and independently verified to `3,000` coefficients in Step 2 and via `h161.py` in Step 5, and `H160`'s `p031-06`/`p031-07` identity was already verified independently to `1,201` coefficients in Round 12's review), but those five scripts were not re-executed live in this 40-minute budget.
- **Full-text inspection of unopened print/external references:** Andrews & Berndt (*Ramanujan's Lost Notebook, Parts I–II*, 2005/2009), Hirschhorn (*The Power of q*, 2017), Gugg (*J. Number Theory* 132 (2012)), Baruah & Talukdar (*J. Korean Math. Soc.* 62 (2025)), Slater (*Proc. London Math. Soc.* (2) 54 (1952), exact equation-number pairing of `(38)` and `(39)`), and MathSciNet were not opened.
- **Live network re-queries of `scripts/prior_art.py`:** Cached JSON responses in `docs/elenchus/rama/prior_art/` were audited against the computed series prefixes and `prior_art/README.md`, without re-querying the live OEIS or zbMATH APIs.
- **Lean 4 compilation (`lake build`):** Not run, per explicit review rule (`no lake build`); Round 13 adds or modifies no Lean files.
- **Hypotheses `H01`–`H152` from Rounds 1–12:** Checked only for aggregate count consistency in `REGISTER.md` and `CORRECTIONS.md` and for `H159`/`H160`'s cross-references to Round 12.
