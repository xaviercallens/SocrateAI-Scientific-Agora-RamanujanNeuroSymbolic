ACCEPT WITH NOTES

## Findings

1. **`docs/elenchus/rama/ROUND12.md` (line 34), `docs/elenchus/autoresearch/CORRECTIONS.md` (line 34), and `docs/elenchus/autoresearch/register/make_register.py` (line 170) — Five of H150's 13 predicted entries were already RAMA v1 candidates on 40 coefficients, not near misses.**
   - **Quoted sentences:**
     - `docs/elenchus/rama/ROUND12.md:34`: `"| H150 | false | the 13 predicted near misses are found at the predicted periods with 400 compiled coefficients; but p031-06 and p031-07 are products too (period 16), which the statement listed as refused: they were already candidates of the first version (a design error: the candidate ledger was not read) |"`
     - `docs/elenchus/autoresearch/CORRECTIONS.md:34` and `register/make_register.py:170`: `"With 400 compiled coefficients the product search finds the 13 predicted near misses at the predicted periods, but also p031-06 and p031-07 (period 16), which the statement had wrongly listed as refused: they were already candidates of the first version on 40 coefficients."`
   - **What is wrong:** Only **8** of the 13 predicted entries of `H150(a)` (`p054-20, -21, -22, -23`, `p022-03, -06`, `p014-06b`, `p033-04`) were near misses in `docs/elenchus/rama/ledger_near_misses.jsonl`. The remaining **5** (`p006-03v`, `p006-05`, `p034-04`, `p034-05`, `p034-07`) were **already accepted candidates of the first version of RAMA on 40 coefficients** (`docs/elenchus/rama/ledger_candidates.jsonl`, lines 28, 32, 33, 50, 62)—with the exact same v1 candidate status as `p031-06` and `p031-07`. (`H150.md:47` and `results/H150.json:6` accurately wrote *"the 13 predicted entries"*, which `ROUND12.md`, `CORRECTIONS.md`, and `make_register.py` turned into *"the 13 predicted near misses"*, conflating the 13 entries of `PRED` with the 13 near misses present across all 28 compiled specs—5 of which are the page-50 non-products `p050-07, -08, -09, -12, -14`.)
   - **Evidence:** `step5_compare_reruns.py` (`step5_out.txt`, Section 2), cross-referencing `docs/elenchus/rama/compiled_specs.json` against `docs/elenchus/rama/ledger_candidates.jsonl` (`7` entries: `p006-03v, p006-05, p031-06, p031-07, p034-04, p034-05, p034-07`) and `docs/elenchus/rama/ledger_near_misses.jsonl` (`13` entries: `8` in `PRED` + `5` on page 50).
   - **Severity:** error

2. **`scripts/rama_v2.py` (lines 136–137, `_poch_into`) — Compiler bug when `e == 0` and `sigma != 1` (e.g. `(-1; q)_n`).**
   - **Quoted lines:**
     - Docstring (`rama_v2.py:124–125`): `"Returns None if the symbol has a factor (1 - x^0), i.e. is zero or undefined."`
     - Code (`rama_v2.py:136–137`): `if e == 0: return None`
   - **What is wrong:** At `e == 0`, the factor `(1 - sigma * x^0)` equals `1 - sigma`, which vanishes **only** when `sigma == 1`. When `sigma == -1` (the standard Ramanujan q-Pochhammer symbol `(-1; q)_L`, whose `j = 0` factor is `1 - (-1) q^0 = 2`), `_poch_into` erroneously returns `None`. In `compile_spec` (`rama_v2.py:165–176`), this silently drops every `k >= 1` summand when `(-1; q)_k` appears in `num` (or raises `"division by a symbol with a zero factor"` when in `den`).
   - **Evidence:** `step2_tool_audit.py` (`step2_audit_out.txt`, item 5): compiling `sum_{n >= 0} q^n (-1; q)_n` (`fac = [-1, 0, 0, 1, 1, 0]`) via `rama_v2.compile_spec` returns `[1, 0, 0, 0, 0, 0, ...]` instead of `[1, 2, 2, 4, 4, 8, ...]`. None of the 28 specs in `docs/elenchus/rama/compiled_specs.json` reaches `e == 0`, so Round 12's compiled series are unaffected.
   - **Severity:** error

3. **`docs/elenchus/autoresearch/hypotheses/H150.md` (line 49) and `docs/elenchus/autoresearch/results/H150.json` (line 24) — Unqualified scope of `"every near miss"` in `what_is_and_is_not_shown`.**
   - **Quoted sentence:** `"Shown: with 400 compiled coefficients the product search reaches every near miss whose written right side is a product or a quotient of single theta functions, at the periods read from the page with the triple product."`
   - **What is wrong:** `docs/elenchus/rama/ledger_near_misses.jsonl` contains **25** near misses, of which only **13** were compiled in `compiled_specs.json` and tested in `H150` (`8` products + `5` page-50 two-theta quotients). Among the **12** uncompiled near misses, `p013-09` and `p013-10` (in the ledger variable `x = q^(1/3)`, period `18` in `x`) and `p009-05` .. `p009-08` (in `x = q^(1/3)`, period `lcm(6, 15) = 30 > 24` in `x`, which `max_period = 24` would not reach even on 400 coefficients) also have written right-hand sides that are products/quotients of single theta functions and q-Pochhammer products. The sentence holds only **within the 13 near misses included in `compiled_specs.json`**.
   - **Evidence:** `step6_prose_and_nearmiss_audit.py` (`step6_audit_out.txt`, Section 1), inspecting all 25 rows of `docs/elenchus/rama/ledger_near_misses.jsonl` against `sequences.json["latex"]`.
   - **Severity:** imprecision

4. **`docs/elenchus/autoresearch/hypotheses/H151.md` (line 47) and `docs/elenchus/autoresearch/results/H151.json` (line 6, `status_note`) — Identification window reported as `266 of 400` instead of `267 of 400` (for `shift = 0`) and `265–266` of `397–399` (for `shift > 0`).**
   - **Quoted sentence:** `"True on the range: with one named denominator, the theta-sum stage identifies on the first 266 of 400 coefficients, and checks on all 400, exactly the written numerators..."`
   - **What is wrong:** `rama_v2.theta_stage` (`scripts/rama_v2.py:358`) computes `window = n - max(rs.MIN_HELD_OUT, n // 3)` on `body` of length `n = 400 - shift`:
     - For the **18** entries with `shift = 0` (`n = 400`), `window = 400 - 400 // 3 = 400 - 133 = 267` (`identified_below = 267`, i.e. the first **267** coefficients `0 .. 266`, holding out `133`).
     - Only **3** entries have `identified_below = 266`: `p014-06b` and `p050-12` (`shift = 1`, `checked_below = 399`) and `p050-14` (`shift = 2`, `checked_below = 398`).
     - **`p050-08`** (`shift = 3`, `checked_below = 397`) has `identified_below = 397 - 132 = 265`.
   - **Evidence:** `step6_prose_and_nearmiss_audit.py` (`step6_audit_out.txt`, Section 3).
   - **Severity:** imprecision

5. **`scripts/rama_v2.py` (lines 276–297 and 354–373, `_one_theta` and `theta_stage`) — `theta_stage` checks all `n` coefficients, but lacks an upper bound on `(e, a, b)` / minimum-term overdetermination requirement and accepts sparse non-theta polynomial numerators.**
   - **Quoted docstring (`rama_v2.py:355–356`):** `"Accept if, for one denominator D of the list, D * series has a numerator of at most two theta terms that is identified on the first two thirds of the coefficients and agrees with every coefficient after them."`
   - **What is wrong:** `full == _sparse(num, n)` genuinely checks all `n` coefficients `0 .. n-1` (and because all 5 denominators in `denominators(n)` satisfy `d[0] = 1`, equality of `num` mod `x^n` is equivalent to equality of `N / D` with `series` on all `n` coefficients). However, unlike `rama_search.smallest_period` (which bounds `period <= max_period` and requires `>= 2` full periods in the fitted window), `_one_theta` and `identify` place no upper bound on `(e, a, b)` and do not require any `|k| >= 2` theta term (or any non-zero held-out term) to fall below `n`. Consequently, `theta_stage` falsely accepts non-theta sparse polynomial perturbations whose 4th theta exponent `e + 3a + b` (or 3rd exponent `e + 4a` when `a = b`) is `>= n`.
   - **Evidence:** `step2_tool_audit.py` (`step2_audit_out.txt`, item 4): at `n = 400` (`window = 267`), `theta_stage` accepts the 3-monomial quotient `(1 + x^90 + x^140) / f(-x)` as `[f(x^90, x^140)] / f(-x)` (next theta term at `x^410 >= x^400`) and accepts the perturbed Rogers–Ramanujan series `G(x) + (x^200 + 2 x^250) / f(-x)` as `[f(-x^2, -x^3) + x^200 f(x^50, x^50)] / f(-x)` (next theta term at `x^400`). None of the 22 series in `H151` or 10 components in `H152` lies in this under-constrained regime.
   - **Severity:** imprecision

6. **`scripts/rama_v2.py` (lines 449–461, `selftest`) and `docs/elenchus/rama/ROUND12.md` (line 25) — `rama_v2.selftest` checks acceptance (`r is not None`), not whether the identified numerator is right.**
   - **Quoted sentences:**
     - `docs/elenchus/rama/ROUND12.md:25`: `"50 of 50 random two-theta quotients found with the right numerator;"`
     - `scripts/rama_v2.py:449`: `"# random true two-theta quotients must be accepted with the right numerator; changed ones and three-theta"`
   - **What is wrong:** `rama_v2.selftest` (`rama_v2.py:460–461`) only executes `r = theta_stage(s); acc_true += r is not None` (reported under `"theta_true_two_term_accepted": "50/50"`). It never compares `r["denominator"]` or `r["numerator"]` against the generated `dname` and `[t1, t2]`.
   - **Evidence:** `step2_tool_audit.py` (`step2_audit_out.txt`, item 3): when we independently inspect the 50 runs at `seed = 1729`, 47/50 match `(dname, {t1, t2})` as normalized tuples and the remaining 3/50 (`idx = 26, 27, 36`, where a generated term was `f(x^a, -x^a)` with `a in {23, 1, 10}`) return the same denominator and the algebraically identical canonical form `f(-x^(4a), -x^(4a))`, so all 50 numerator series do match, even though `selftest` does not test this.
   - **Severity:** imprecision

7. **`scripts/rama_v2.py` (lines 388–396, `classify`), and `docs/elenchus/rama/ROUND12.md` (line 35) / `H151.md` (line 50) / `results/H151.json` (line 24) — Minor checkpoint ordering in `classify` and `"22 written numerators"` phrasing.**
   - **Quoted sentences:**
     - `scripts/rama_v2.py:389–395`: `'"""The product search, then the theta-sum stage, on one series (after its leading zeros and sign are taken out)."""'` / `norm = _normalise(series); if norm is None: return {"stage": None, "why": "no leading coefficient +-1"}`
     - `ROUND12.md:35` / `H151.md:50` / `results/H151.json:24`: `"the theta-sum stage reads 22 written numerators with their signs"`
   - **What is wrong:**
     1. `classify` gates `rama_search.search(series, max_period)` behind `_normalise(series)` (`leading coefficient +-1`), even though `rama_search.search` natively handles arbitrary rational `scale`. In `H152`, 3 of the 14 `m = 7` components (`u` at `r = 3` with first non-zero coefficient `2`; `1/u` at `r = 2, 4` with first non-zero coefficients `3, 2`) exit at `"no leading coefficient +-1"` before `rama_search.search` runs (`step4_independent_recompute.py` confirms none of those 3 has a periodic product up to period 80 after dividing out its leading coefficient, so `H152` is unaffected).
     2. Of the 22 numerators in `H151`, 18 are written as theta numerators on Ramanujan's page (`p050`: 10, `p031`: 2, single-theta quotients: 6), whereas on page 54 (`p054-20..23`) Ramanujan wrote infinite products and the 4 positive-argument quintuple-product numerators were written in the Round 11 review / `H151` statement (as `H151.md:15,47` notes).
   - **Severity:** style

---

## What was checked

All verification scripts and raw outputs are saved in `/mnt/data/xdev-cache/agora-wt/agy-round12-out`:

1. **Step 1 — Freeze verification (`step1_check_freeze.py`, `step1_freeze_out.txt`):**
   - Verified worktree `HEAD` = `433175b4bb57b4c6fb528a1abcbc28facd65415b` against freeze commit `3eb3cbcee2ac64a79d7069695c3f559c1622dbf4`.
   - Verified `docs/elenchus/autoresearch/round12_frozen_sha256.tsv` is unchanged since `3eb3cbc`.
   - Verified `sha256_file_at_freeze`, `sha256_statement_text` (stripped `## Statement` section), and inline freeze hashes in `## Result` for `H150.md`, `H151.md`, and `H152.md`, confirming each file at `433175b` starts byte-for-byte with its `3eb3cbc` contents followed only by `\n## Result\n...`.
   - Verified `sha256_script` for `experiments/h150.py`, `experiments/h151.py`, `experiments/h152.py`, `experiments/r12_common.py`, `scripts/rama_v2.py`, `scripts/rama_search.py`, and `docs/elenchus/rama/compiled_specs.json` (all byte-identical between `3eb3cbc` and `433175b`).

2. **Step 2 — Tool review (`step2_tool_audit.py`, `step2_rama_v2_selftest.json`, `step2_audit_out.txt`):**
   - Read `scripts/rama_v2.py`, `scripts/rama_search.py`, and `tests/test_rama_v2.py` line by line.
   - Checked Ramanujan's `f(a, b)` (`theta` and `_theta_sparse`) by brute-force summation over `m in [-25, 25]` across 100 `(a, b, sa, sb)` tuples, and verified all 5 `denominators(n)` (`f(-x)`, `f(-x^2)`, `phi(-x)`, `phi(-x^2)`, `psi(-x) = f(-x, -x^3)`) against independent definitions.
   - Audited `compile_spec` / `_poch_into` / `_exponent` (confirming exact handling of `n`-dependent starts and quadratic exponents on all 28 specs, and catching Finding 2 at `e == 0, sigma == -1`) and `theta_stage` (confirming `full == _sparse(num, n)` checks all `n` coefficients, and constructing the sparse-polynomial false-positive examples in Finding 5).
   - Ran `python3 scripts/rama_v2.py --selftest` (`ok: true`, 46 s), `python3 scripts/rama_search.py --selftest` (both printed `summary` and full `selftest(500, 1729)` JSON dict strictly equal to `docs/elenchus/rama/selftest.json`), and all 5 test assertions of `tests/test_rama_v2.py`.

3. **Step 3 — Specs audit (`step3_independent_specs.py`, `step3_specs_out.txt`):**
   - Compared all **28 of 28** specs in `docs/elenchus/rama/compiled_specs.json` against the `latex` transcriptions in `docs/elenchus/lost_notebook/sequences.json` (including `p014-06b`, transparently disclosed as a 12-variant fit to the 40 ledger coefficients because only two left-hand terms appear on page 14, and `p033-04` with its `[?]` factor `(1 - x^3)`).
   - Wrote a standalone q-series compiler from scratch (`step3_independent_specs.py`, zero imports from `rama_v2` or `rama_search` for compilation, using Euler's logarithmic-derivative recurrence for periodic products and independent polynomial multiplication/division for q-Pochhammer sums): **28/28** independently compiled series match all 40 ledger coefficients in `sequences.json`, and **28/28** match `rama_v2.compile_spec` to 400 coefficients.

4. **Step 4 — Independent recomputations and literature check (`step4_independent_recompute.py`, `step4_recompute_out.txt`):**
   - **`p031-06` and `p031-07` to `x^1200` (1201 coefficients):** Recomputed `sum_{n >= 0} x^n / (x; x)_(2n)` and `sum_{n >= 0} x^n / (x; x)_(2n+1)` independently and verified exact equality up to `x^1200` with: (i) the period-16 products in `x = q`, (ii) the period-8 products in `x = -q`, (iii) Ramanujan's page-31 two-theta quotients `[f(x^11, x^13) - x f(x^5, x^19)] / phi(-x)` and `[f(x^7, x^17) - x^2 f(x, x^23)] / phi(-x)`, and (iv) the single-theta quotients `f(x^3, x^5) / f(-x)` and `f(x, x^7) / f(-x)`.
   - **`m = 3` dissection of `u` and `1/u` to 1001 coefficients per component (`q^3002`):** Independently recomputed `u(q) = (q, q^4; q^5)_inf / (q^2, q^3; q^5)_inf` and `v(q) = 1/u(q)` and confirmed all four period-15 product components (`u_(3k+1)`, `u_(3k+2)`, `v_(3k)`, `v_(3k+2)`) to 1001 coefficients each, while confirming that the two refused components (`u_(3k)` and `v_(3k+1)`) have no periodic Euler-product expansion up to period 80 (nor do the three `m = 7` components with leading coefficients `2, 3, 2`).
   - **Page-50 numerators to 600 coefficients each (`q^3004`):** Independently recomputed all **10 of 10** page-50 two-theta formulas (`u_(5k+r)` and `v_(5k+r)`, `r = 0..4`) to 600 coefficients per component; all 10 match identically.
   - **Literature audit:**
     - *Is `sum_{n >= 0} x^n / (x; x)_(2n)` (and `sum_{n >= 0} x^n / (x; x)_(2n+1)`) a known product?* **Yes.** Using `phi(-x)/f(-x) = (x; x^2)_inf` and the quintuple product identity (e.g. B. C. Berndt, *Ramanujan's Notebooks, Part III*, Springer, 1991, Ch. 16, Entry 28(iv), p. 80) specialized to `(Q, z) = (x^8, x)` and `(Q, z) = (x^8, x^3)`, Ramanujan's written page-31 numerators satisfy for all `n`:
       `f(x^11, x^13) - x f(x^5, x^19) = (x, x^7, x^8; x^8)_inf (x^6, x^10; x^16)_inf = (x; x^2)_inf f(x^3, x^5)` and
       `f(x^7, x^17) - x^2 f(x, x^23) = (x^3, x^5, x^8; x^8)_inf (x^2, x^14; x^16)_inf = (x; x^2)_inf f(x, x^7)`.
       Dividing by `phi(-x)` yields `f(x^3, x^5) / f(-x) = (-x^3, -x^5, x^8; x^8)_inf / (x; x)_inf` and `f(x, x^7) / f(-x) = (-x, -x^7, x^8; x^8)_inf / (x; x)_inf` (period 8 in `-q`, period 16 in `q`). These sum-product identities are classical: L. J. Rogers, *Proc. London Math. Soc.* (2) 16 (1917), 315–336; L. J. Slater, *"Further identities of the Rogers-Ramanujan type"*, *Proc. London Math. Soc.* (2) 54 (1952), 147–167 (equations (38)–(39); cf. A. V. Sills, *Electron. J. Combin.* 10 (2003), #R13, `arXiv:math/0304026`, §3.38–3.39, and J. McLaughlin, A. V. Sills, P. Zimmer, *Electron. J. Combin.* DS15 (2008); I am not certain of the exact ordering/sign-convention pairing between Slater's `(38)` and `(39)` without opening the print PDF); and G. E. Andrews & B. C. Berndt, *Ramanujan's Lost Notebook, Part II*, Springer, 2009 (page 31). (Note: calling `rama_v2.theta_stage` on `p031-06` and `p031-07` with its default denominator list—where `f(-x)` precedes `phi(-x)`—also directly finds `[f(x^3, x^5)] / f(-x)` and `[f(x, x^7)] / f(-x)`.)
     - *Are the 3-dissection components of the Rogers–Ramanujan continued fraction (or of its reciprocal) known as products?* The 2-dissection (`m = 2`, four period-10 products; `u_(2k)` is already entry `p050-15` on page 50 of `sequences.json` and `ledger_candidates.jsonl`; G. E. Andrews, *Adv. Math.* 41 (1981), 186–208) and the 5-dissection (`m = 5`, Lost Notebook p. 50; M. D. Hirschhorn, *Ramanujan J.* 2 (1998), 521–527; Andrews & Berndt, *Part I*, 2005) are classical. For `m = 3`, algebraically `u(q) = f(-q, -q^4) / f(-q^2, -q^3) = (A_0(q^3) - q A_1(q^3)) / (B_0(q^3) - q^2 B_2(q^3))` (each theta series has only two non-zero residue classes mod 3), and rationalizing by `B_0^3 - q^6 B_2^3` yields cubic combinations of period-15 theta functions; modular/dissection identities for `R(q)` and `1/R(q)` appear in M. D. Hirschhorn, *The Power of q*, Springer, 2017, N. D. Baruah & P. Talukdar, *"Identities for the Rogers-Ramanujan Continued Fraction"*, `arXiv:2410.17110`, *J. Korean Math. Soc.* 62(1) (2025), 97–126, and N. D. Baruah & A. Sarma, `arXiv:2503.08517` (*Ramanujan J.*, 2025), **but without reading those full texts I am not sure whether the explicit period-15 infinite-product forms of `u_(3k+1), u_(3k+2), v_(3k), v_(3k+2)` are stated verbatim there**. Round 12 rightly makes no novelty claim (`H152` is `false` and flags the `m = 3` products as `OPEN` leads requiring a literature check).

5. **Step 5 — Live experiment re-runs and candidate verification (`step5_h150_rerun.json`, `step5_h151_rerun.json`, `step5_h152_rerun.json`, `step5_after_run_rerun.json`, `step5_compare_reruns.py`, `step5_out.txt`):**
   - Re-ran `h150.py` (`EXIT=2`), `h151.py` (`EXIT=0`), `h152.py` (`EXIT=2`), and `h150_h152_after_run.py` (`EXIT=0`) sequentially, one job at a time, under `taskset -c 2,3 nice -n 19 python3` (without `-I`).
   - Verified type-strict equality (`type(a) is type(b)` recursively, ignoring only `"seconds"`) of every output against `docs/elenchus/autoresearch/experiments/outputs_round12/` and `docs/elenchus/autoresearch/results/H150..H152.json`, with empty `stderr`.
   - Confirmed all three statuses (`H150 = false`, `H151 = known`, `H152 = false`), all `9/9` negative controls (`3/3` per hypothesis), and confirmed that `p031-06` and `p031-07` were indeed already `OPEN` candidates in `docs/elenchus/rama/ledger_candidates.jsonl` (lines 69–70, `period` of length 8 with `twist: true`, `x = -q`).

6. **Step 6 — Line-by-line prose and register audit (`step6_prose_and_nearmiss_audit.py`, `step6_audit_out.txt`):**
   - Read every sentence of `results/H150.json` .. `H152.json`, `H150.md` .. `H152.md`, `docs/elenchus/rama/ROUND12.md`, `docs/elenchus/rama/README.md`, `docs/elenchus/autoresearch/log_round12.tsv`, `REGISTER.md`, `CORRECTIONS.md`, and `register/make_register.py`.
   - Verified all aggregate counts in `REGISTER.md` (`152` hypotheses = `42 keep + 70 known + 26 false + 14 discard`; theme totals `13 + 21 + 21 + 20 + 56 + 21 = 152`; kept level totals `7 + 14 + 21 = 42`) and `CORRECTIONS.md` (`27` rows = `26 false + H86`, `8` replaced by a new id, `3` without correction).
   - Verified `git status --short` in the repository worktree is completely clean.

---

## Not checked

- **Lean 4 compilation (`lake build`):** Not run, per explicit review rule (`no lake build`); Round 12 added or modified no Lean files.
- **Original manuscript page scans of Ramanujan's Lost Notebook:** Specs in `compiled_specs.json` were checked against the `latex` transcriptions and 40 stored coefficients in `docs/elenchus/lost_notebook/sequences.json` (per repository token/PDF exclusion rules, `docs/**/*.pdf` and `inputs/` were not opened).
- **Full-text PDF verification of print/external articles:** Exact equation-number pairing between `(38)` and `(39)` in Slater (1952) and whether the four period-15 `m = 3` products of `u` and `1/u` appear explicitly in Baruah–Talukdar (`arXiv:2410.17110` / *J. Korean Math. Soc.* 62 (2025)) or Hirschhorn (*The Power of q*, 2017) were not verified from full-text PDFs.
- **Uniqueness of two-theta numerators beyond `rama_v2.identify`'s search order:** `H151` explicitly notes that uniqueness of a two-theta representation is not shown (`theta_stage` returns the first solution in a fixed order that agrees on all `n` coefficients).
- **Hypotheses `H01`–`H149` from Rounds 1–11:** Checked only for aggregate register/corrections count consistency and cross-references from Round 12.
