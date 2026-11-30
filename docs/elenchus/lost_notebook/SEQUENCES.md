# Lost notebook: integer sequences from the verified checks (goal G5)

Scope: manuscript pages 1 to 88 (the pages finished when this was run). Readings of the
facsimile are by AI agents. Nothing here is a proof, and nothing here is claimed to be new.

## Method

**What is computed.** `tools/lost_notebook/extract_sequences.py` (Layer 0: no network, no model)
loads every `checks/pNNN.py` as `validate_ledger.py` does, evaluates each check whose ledger
status is VERIFIED_TO_N (exact rational arithmetic, truncation at q^59), and, when the first 40
coefficients of the **left side** are integers, records them in `sequences.json` under the entry id.

- Rows evaluated and kept: **546**. Skipped: 136 parameter-value duplicates (entries saying
  "same identity as ... at a = ..."), 81 left sides with a non-integer coefficient.
- Identical 40-term sequences are merged (`ids` lists the entries sharing one): **451 distinct**.
- **357** of them are "non-trivial" (at least 8 non-zero terms and some |coefficient| > 2); the
  other 94 are theta-type patterns or very sparse (`trivial: true`).
- 72 of the 357 carry a free parameter (`param: true`, a heuristic on the entry text): the check
  evaluates the identity at an arbitrary rational value (a = 2, -3, ...), so the recorded integers
  are not a canonical sequence. They were not looked up.
- Some rows of pages 57 to 88 are tables or residues packed as a series (`kind: numeric`, and the
  "mod 7", "mod 11" checks of pages 70 and 71): they are recorded but they are artifacts of the
  check, not sequences attached to a function.

Run: `python3 tools/lost_notebook/extract_sequences.py --max-page 88` (about 4 to 5 minutes on
8 cores the first time, 15 CPU-minutes; results are cached per page under
`tools/lost_notebook/__pycache__/seqcache/`, keyed by the hashes of the check file, the ledger,
`qcheck.py` and the script, so a second run takes seconds). Without `--max-page` it takes every
ledger present, including pages still being written.

**Catalog.** `src/math_engine/exact_qseries.match_classical_catalog` (33 classical series). It
compares the first 30 terms, as an exact prefix, up to an overall sign. It does not try shifts or
q -> -q, so q f_1(q), phi_0(-q) and the like are not found by it.

**OEIS.** `tools/lost_notebook/oeis_lookup.py` (network; not Layer 0) sent, for 76 chosen
sequences, one search each on the absolute values of the first 16 terms from the first non-zero
one (a second one on the decimated series when every other term is zero): **85 requests** in all,
b-file fetches included, one at a time. Only integers and A-numbers were sent. The comparison is
then exact and local, on every term we have: same signs, overall sign changed, or signs (-1)^n
(q -> -q); when the OEIS data line was shorter than our terms the b-file was fetched. The raw
outcome is in `oeis_lookups.json` and is copied into `sequences.json` by the Layer-0 script.
Chosen: every non-parametric non-trivial sequence of kind `mock_theta` or `partial_theta` (59),
9 from the crank pages 57 to 88, and 8 others from pages 1 to 56.

**What a match means.** "A-number, N of 40" means: the N computed coefficients (40 minus our
leading zeros) are equal to N consecutive terms of that OEIS entry. It says that the series
*as transcribed and checked* starts like the OEIS sequence; it does not prove that the two are
equal, and it says nothing about what is written in the literature: OEIS names are quoted as
the OEIS gives them. A match on fewer terms than we have is listed as a non-match (see
`near` in `oeis_lookups.json`).

**Counts.** Sequences extracted 546; distinct 451; catalog matches 10 (6 non-trivial);
OEIS: 76 looked up, **29 matches** (all on every available term), **47 with no match found**;
375 distinct sequences not looked up (281 of them non-trivial).

One disagreement between the catalog and the OEIS showed up: the catalog labels its psi_0
series A053259, while the OEIS entry whose terms and name match is A053260 ("psi_0(q)"). The
names returned by the OEIS for A053257 (f_1), A053258 (phi_0), A053262 (chi_0), A053264 (F_0)
also differ from the catalog labels attached to those numbers (phi_0, F_0, f_1, -). The catalog
was not edited.

## Table: sequences with a catalog or an OEIS match

| Entry ids | Page | Generating function (left side as transcribed) | First 12 terms | Catalog | OEIS | Terms compared |
|---|---|---|---|---|---|---|
| p002-02 | 2 | `(1-q)(1-q^2)... { 1 - q(1-q)/((1+q)(1+q^2)) + q^4(1-q)(1-q^3)/((1+q)...(1+q^4)) - ... }` | 1, -2, 2, -2, 0, -2, 4, 0, 2, -2, 2, -4 | - | A264136: Expansion of f(-q) * phi(q) in powers of q where f() is a Ramanujan theta function and phi() is a 6th-order mock theta function. | 40 of 40 (same signs) |
| p003-02 | 3 | `1/(1-q) + q(1+q)/((1-q)(1-q^3)) + q^3(1+q)(1+q^2)/((1-q)(1-q^3)(1-q^5)) + ...` | 1, 2, 3, 4, 6, 8, 11, 14, 18, 24, 30, 38 | mock6_rho (A053270), 30 terms | A053270: Coefficients of the '6th-order' mock theta function rho(q). | 40 of 40 (same signs) |
| p003-03, p041-10 | 3 | `1 - q(1-q)/(1-q^2)^2 + q^4(1-q)(1-q^3)/((1-q^2)^2(1-q^4)^2) - ...` | 1, -1, 1, -2, 3, -4, 5, -7, 10, -13, 16, -21 | - | A106507: G.f.: Product_{k>0} (1-x^(2k-1))/(1-x^(2k)). | 40 of 40 (same signs) |
| p004-01 | 4 | `(1+2q+2q^4+...) (1 + 4q^2/(1+q^2) + 4q^6/(1+q^4) + 4q^{12}/(1+q^6) + ...) - 8(1+q^2+q^6+.. ...` | 1, -6, 12, -8, 6, -24, 24, 0, 12, -30, 24, -24 | - | A213384: Expansion of phi(-q)^3 in powers of q where phi() is a Ramanujan theta function. | 40 of 40 (same signs) |
| p004-05 | 4 | `(1+q+q^2+q^5+...) { 1 - q(1-q)/((1+q)(1+q^2)) + q^4(1-q)(1-q^3)/((1+q)...(1+q^4)) - ... }` | 1, 0, 2, 0, 2, -2, 0, 0, 2, 0, 2, 0 | - | A260149: Expansion of f(q) * phi(q) in powers of q where f() is a Ramanujan theta function and phi() is a 6th-order mock theta function. | 40 of 40 (same signs) |
| p006-01, p016-06 | 6 | `1 - q(1-q)/((1+q)(1+q^2)) + q^4(1-q)(1-q^3)/((1+q)(1+q^2)(1+q^3)(1+q^4)) - ... + 2 { q (1+ ...` | 1, 1, 8, 9, 17, 25, 47, 63, 106, 144, 216, 296 | - | A261454: Expansion of a(x^2) / f(-x) in powers of x where a() is a cubic AGM theta function and f() is a Ramanujan theta function. | 40 of 40 (same signs) |
| p006-03e, p035-07, p081-09, p081-13 | 6 | `[not on the page: the product missing from the 'e.g.'] 1+q+q^3+q^6+...` | 1, 1, 0, 1, 0, 0, 1, 0, 0, 0, 1, 0 | ramanujan_psi (A010054), 30 terms | not looked up (catalog only) | - |
| p010-09 | 10 | `1 + q/(1-q)^2 + q^2/((1-q)^2 (1-q^2)^2) + ...` | 1, 1, 3, 6, 12, 21, 38, 63, 106, 170, 272, 422 | - | A006330: Number of corners, or planar partitions of n with only one row and one column. | 40 of 40 (same signs) |
| p013-10 | 13 | `[psi(w q^{1/3}) - psi(w^2 q^{1/3})]/((w - w^2) q^{1/3})` | 0, 1, 1, 0, -2, -3, 0, 2, 4, 0, -5, -5 | - | A267852: Expansion of psi(x) * psi(x^9) * f(-x^3) / psi(x^3)^2 in powers of x where psi(), and f() are Ramanujan theta functions. | 39 of 40 (same signs; the other 1 are our leading zeros) |
| p017-01 | 17 | `\sum_{n\ge0} \frac{q^{n^2}}{\prod_{k=1}^n(1+q^k+q^{2k})}` | 1, 1, -1, 0, 2, -2, -1, 3, -2, 0, 3, -4 | - | A053274: Coefficients of the '6th-order' mock theta function gamma(q). | 40 of 40 (same signs) |
| p017-02, p069-01 | 17 | `\sum_{n\ge0} \frac{q^{n^2}}{\prod_{k=1}^n(1-q^k+q^{2k})}` | 1, 1, 1, 0, 0, 0, 1, 1, 0, 0, -1, 0 | mock3_chi (A053252), 30 terms | not looked up (catalog only) | - |
| p018-04b, p020-04b, p023-03, p080-07 | 18 | `[q^{1/5}]\ F(q^{1/5}):\quad \sum_m a_{5m+1}q^m` | 1, 0, 1, 0, 1, 0, 1, 0, 2, 0, 1, 0 | - | A259357: Expansion of f(-x^5)^2 / f(-x, -x^4) in powers of x where f(,) is the Ramanujan general theta function. | 20: the check packs this series as U(q^2), so 40 coefficients hold 20 terms |
| p018-04c, p020-04c, p023-04 | 18 | `[q^{2/5}]\ F(q^{1/5}):\quad \sum_m a_{5m+2}q^m` | 0, 1, 0, 0, 0, 1, 0, 1, 0, 1, 0, 0 | - | A259358: Expansion of f(-x^5)^2 / f(-x^2, -x^3) in powers of x where f(,) is the Ramanujan general theta function. | 20: same packing as p018-04b |
| p019-01 | 19 | `\sum_{n\ge0}(-1)^nq^{n^2}(q;q^2)_n` | 1, -1, 1, 0, 1, -1, 0, -1, 1, -1, 1, 0 | - | A053258: Coefficients of the '5th-order' mock theta function phi_0(q). | 40 of 40 (q -> -q) |
| p019-03 | 19 | `\sum_{n\ge0}q^{(n+1)(n+2)/2}(-q;q)_n` | 0, 1, 0, 1, 1, 0, 1, 1, 1, 1, 1, 1 | mock5_psi0 (A053259), 30 terms | A053260: Coefficients of the '5th-order' mock theta function psi_0(q). | 39 of 40 (same signs; the other 1 are our leading zeros) |
| p019-04 | 19 | `\sum_{n\ge0}q^{n(n+1)/2}(-q;q)_n` | 0, 1, 1, 1, 1, 1, 1, 2, 1, 1, 2, 2 | - | A053261: Coefficients of the '5th-order' mock theta function psi_1(q). | 39 of 40 (same signs; the other 1 are our leading zeros) |
| p019-05 | 19 | `\sum_{n\ge0}\frac{q^{n^2}}{(-q;q)_n}` | 1, 1, -1, 1, 0, 0, -1, 1, 0, 1, -2, 1 | mock5_f0 (A053256), 30 terms | A053256: Coefficients of the '5th-order' mock theta function f_0(q). | 40 of 40 (same signs) |
| p019-06 | 19 | `\sum_{n\ge0}\frac{q^{n(n+1)}}{(-q;q)_n}` | 0, 1, 0, 1, -1, 1, -1, 2, -2, 1, -1, 2 | - | A053257: Coefficients of the '5th-order' mock theta function f_1(q). | 39 of 40 (same signs; the other 1 are our leading zeros) |
| p020-11, p025-02 | 20 | `\sum_{n\ge1}\frac{q^{2n-1}}{(q^n;q)_n}` | 0, 1, 1, 2, 1, 3, 2, 3, 3, 5, 3, 6 | - | A053262: Coefficients of the 5th-order mock theta function chi_0(q). | 39 of 40 (same signs; the other 1 are our leading zeros) |
| p020-12 | 20 | `\sum_{n\ge1}\frac{q^{n}}{(q^n;q)_n}` | 0, 1, 2, 2, 3, 3, 4, 4, 6, 5, 7, 8 | - | A053263: Coefficients of the '5th-order' mock theta function chi_1(q). | 39 of 40 (same signs; the other 1 are our leading zeros) |
| p020-13 | 20 | `\sum_{n\ge1}\frac{q^{2n^2}}{(q;q^2)_n}` | 0, 0, 1, 1, 1, 1, 1, 1, 2, 2, 2, 3 | - | A053264: Coefficients of the '5th-order' mock theta function F_0(q). | 38 of 40 (same signs; the other 2 are our leading zeros) |
| p020-14 | 20 | `\sum_{n\ge1}\frac{q^{2n^2-2n+1}}{(q;q^2)_n}` | 0, 1, 1, 1, 1, 2, 2, 2, 3, 3, 3, 4 | - | A053265: Coefficients of the '5th-order' mock theta function F_1(q). | 39 of 40 (same signs; the other 1 are our leading zeros) |
| p023-08 | 23 | `\sum_{m\ge0}\frac{q^{5m^2}}{(q;q^5)_{m+1}(q^4;q^5)_m}` | 1, 1, 1, 1, 1, 2, 2, 2, 2, 3, 3, 4 | - | A279135: Coefficients of the '5th-order' mock theta function Phi(q) with a(0)=1. | 40 of 40 (same signs) |
| p026-06 | 26 | `v = x/(1+ x^4[?]/(1+ x^8[?]/(1+ ...))) x 1/(1+ x/(1+ x^2/(1+ ...))), then (1-v)/(1+v) = ph ...` | 1, -2, 4, -8, 14, -22, 36, -56, 84, -126, 184, -264 | - | A261968: Expansion of phi(q^5) / phi(q) in powers of q where phi() is a Ramanujan theta function. | 40 of 40 (same signs) |
| p031-02 | 31 | `1 - q/(1+q^2) + q^4/((1+q^2)(1+q^4)) - q^9/((1+q^2)(1+q^4)(1+q^6)) + ...` | 1, -1, 0, 1, 1, -1, -1, 1, 0, -2, 0, 2 | - | A053250: Coefficients of the '3rd-order' mock theta function phi(q). | 40 of 40 (q -> -q) |
| p031-03 | 31 | `{1 - q/(1+q^2) + q^4/((1+q^2)(1+q^4)) - ...} - 2{q/(1+q) - q^4/((1+q)(1+q^3)) + q^9[?]/((1 ...` | 1, -3, 2, -1, 5, -5, 3, -5, 6, -10, 10, -8 | - | A132970: Expansion of phi(-x) * chi(-x) in powers of x where phi(), chi() are Ramanujan theta functions. | 40 of 40 (same signs) |
| p041-11 | 41 | `\text{False * } \frac{1+x-x^5-x^8+\cdots}{1+x+x^3+x^6+\cdots}` | 1, 0, 0, -1, 1, -2, 2, -3, 4, -5, 6, -8 | - | A143065: Expansion of quotient of a Ramanujan false theta series by the theta series of triangular numbers in powers of x. | 40 of 40 (same signs) |
| p041-12 | 41 | `* \ (1 - x + x^2 - x^5 + \cdots)(1+x)(1+x^3)(1+x^5)\cdots` | 1, 0, 0, 2, 0, 0, 0, 2, 2, 0, 2, 2 | - | A143063: Expansion of the product of a false theta function and a Ramanujan theta function in powers of x. | 40 of 40 (same signs) |
| p050-22 | 50 | `1 + 240(1^3 x/(1-x) + 2^3 x^2/(1-x^2) + ...)` | 1, 240, 2160, 6720, 17520, 30240, 60480, 82560, 140400, 181680, 272160, 319680 | eisenstein_E4 (A004009), 30 terms | not looked up (catalog only) | - |
| p051-11 | 51 | `1 - 504(1^5 x/(1-x) + ...)` | 1, -504, -16632, -122976, -532728, -1575504, -4058208, -8471232, -17047800, -29883672, -51991632, -81170208 | eisenstein_E6 (A013973), 30 terms | not looked up (catalog only) | - |
| p054-13 | 54 | `3 :— [x = ab] { f^9(-x)/f^3(-x^3) + 27 x f^9(-x^3)/f^3(-x) }^(1/3) = psi^3(x)/psi(x^3) + 3 ...` | 1, 6, 0, 6, 6, 0, 0, 12, 0, 6, 0, 0 | cubic_agm_a (A004016), 30 terms | not looked up (catalog only) | - |
| p061-11, p061-14 | 61 | `1 - q - q^2 + q^5 + q^7 - q^12 - q^15 + q^22 + q^26 - q^35` | 1, -1, -1, 0, 0, 1, 0, 1, 0, 0, 0, 0 | euler_eta (A010815), 30 terms | not looked up (catalog only) | - |
| p061-15-id | 61 | `Identification (not written as an equation on the page): (q^{1/3};q^{1/3})_inf^2` | 1, -2, -1, 2, 1, 2, -2, 0, -2, -2, 1, 0 | - | A002107: Expansion of Product_{k>=1} (1 - x^k)^2. | 40 of 40 (same signs) |
| p076-09 | 76 | `(1 + 2q^2 + 2q^8 ...) + 2 q^{1/2} (1 + q^4 + q^12 + ...) [Reading: phi(q^{1/2})` | 1, 2, 0, 0, 2, 0, 0, 0, 0, 2, 0, 0 | theta_3 (A000122), 30 terms | not looked up (catalog only) | - |
| p079-05b | 79 | `Closed form, not on the page: f_0(q) + 2 phi(q^2)` | 1, 1, 1, 1, 2, 0, 1, 1, 2, 1, 2, 1 | - | A259920: Expansion of phi(-x^5) * f(-x^5) / f(-x, -x^4) in powers of x where phi() and f() are Ramanujan theta functions. | 40 of 40 (same signs) |
| p079-07b | 79 | `Closed form, not on the page: phi_0(-q) + phi(q)` | 1, 0, 2, 1, 2, 1, 2, 1, 3, 2, 4, 4 | - | A259551: Expansion of f(x^2, x^3) * f(-x^4, -x^6) / f(-x^2) in powers of x where f(,) is the Ramanujan general theta function. | 40 of 40 (same signs) |

## No match found

"No match found" means: **no match found in the lookups made** (one search on 16 terms per
sequence, two when a decimated variant exists; 76 sequences, 85 requests). It does **not** mean
that the sequence is absent from the OEIS, and it is no evidence of novelty: most of these left
sides are sums, differences or products of classical functions (a sum of two mock theta
functions, a mock theta function times a theta series, a dissection component), which the OEIS
may hold under another normalisation (shifted, divided by a constant, with q replaced by -q or
q^2) or not at all. The generating function and the entry id are given so that a human can check.

| Entry ids | Page | Generating function (left side as transcribed) | First 14 terms | Queries | Remark |
|---|---|---|---|---|---|
| p004-06v | 4 | `[variant of entry 06 with the third exponent of the prefactor read as 9] (1+q^3+q^9+...) { 1 - q(1-q)/((1+q)(1+q^2)) + q^4(1-q)(1-q^3)/((1+q)...(1+q^4 ...` | 1, -1, 2, 0, 0, -1, 2, -2, 1, 0, 2, 0, 0, -2 | 1 |  |
| p004-07 | 4 | `(1+q+q^2+...) { q/(1+q) - q^4(1-q)/((1+q)(1+q^2)(1+q^3)) + ... }` | 0, 1, 0, 1, -2, 2, 0, 2, -2, 0, 0, 1, -2, 2 | 1 |  |
| p006-06, p012-02 | 6 | `[marginal mark] (1 - q + q^2 - q^5 - q^7 ...)/(1 - 2q + 2q^4 - ...)` | 1, 1, 3, 6, 10, 17, 28, 43, 66, 100, 146, 212, 305, 430 | 1 |  |
| p007-01, p013-06 | 7 | `q/(1[-]q)^2 + q^3(1+q)(1+q^2)/((1[-]q)^2(1[-]q^3)^2) + q^5(1+q)...(1+q^4)/((1[-]q)^2(1[-]q^3)^2(1[-]q^5)^2) + ...` | 0, 1, 2, 4, 7, 12, 21, 34, 54, 85, 130, 195, 290, 424 | 1 |  |
| p009-05 | 9 | `(1) q^{2/3} phi(q^3) - [psi(w q^{1/3}) - psi(w^2 q^{1/3})]/(w - w^2)` | 0, -1, 2, 0, -2, 2, 0, -4, 4, 0, -7, 10, 0, -11 | 1 |  |
| p009-06 | 9 | `(2) q^{-2/3} psi(q^3) + [w phi(w q^{1/3}) - w^2 phi(w^2 q^{1/3})]/(w - w^2)` | 0, 0, 1, -2, 0, 3, -4, 0, 6, -6, 0, 10, -12, 0 | 1 |  |
| p009-07 | 9 | `(3) X(q^3) - [w chi(w q^{1/3}) - w^2 chi(w^2 q^{1/3})]/(w - w^2)` | 1, 1, 0, -1, -2, 0, 1, 2, 0, -4, -3, 0, 4, 4 | 1 |  |
| p009-08 | 9 | `(4) chi(q^3) + q^{2/3} [X(w q^{1/3}) - X(w^2 q^{1/3})]/(w - w^2)` | 0, 0, 0, -1, -1, 0, 1, 2, 0, 0, -1, 0, 3, 1 | 1 |  |
| p009-09 | 9 | `(5) phi(q^{1/2}) - q^{-1/2} psi(-q^2) + q^{-1} chi(q^4)` | 0, 0, 1, 2, 2, 4, 4, 4, 7, 6, 8, 10, 12, 16 | 1 |  |
| p009-10 | 9 | `(6) psi(q^{1/2}) + q^{1/2} phi(-q^2) + X(q^4)` | 1, 2, 1, 2, 2, 0, 4, 4, 3, 8, 7, 8, 10, 8 | 1 |  |
| p010-02, p010-03 | 10 | `(1) 1 - q/(1-q^4) * 1/(1+q) + q^4/((1-q^4)(1-q^8)) * 1/((1+q)(1+q^3)) - ...` | 1, -1, 1, -1, 2, -3, 3, -4, 5, -7, 8, -9, 12, -15 | 1 |  |
| p013-09 | 13 | `phi(q^3) - psi(q^{1/3}) - q^{-1} psi(q^3)` | 0, 0, 0, 1, -1, 1, -1, 2, -3, 1, -2, 4, -6, 5 | 1 |  |
| p013-11, p013-14 | 13 | `q^{-1} psi(q^2) + 1/(1-q) + q(1+q)/((1-q)(1-q^3)) + q^3 (1+q)(1+q^2)/((1-q)(1-q^3)(1-q^5)) + ...` | 0, 1, 3, 3, 3, 6, 9, 11, 12, 18, 27, 30, 36, 47 | 1 |  |
| p017-03 | 17 | `\sum_{n\ge0} \frac{q^{n^2}}{\prod_{k\le 3n+1,\,3\nmid k}(1+q^{k/3})}` | 1, -1, 1, 0, 0, -1, 1, -1, 1, -1, 1, 0, 1, -2 | 1 |  |
| p017-07 | 17 | `\frac{1+\sqrt3}{2} f_1(-q) + \frac{3+\sqrt3}{6} f_2(-q)` | 1, -1, 0, 0, 1, 1, 0, -2, -1, 0, 1, 2, 0, -3 | 1 |  |
| p017-09 | 17 | `\frac12(1+e^{i\pi/4}) f(iq) + \frac12(1+e^{-i\pi/4}) f(-iq)` | 1, 0, 0, 0, 1, 0, 1, 0, 0, 0, 0, 0, 1, 0 | 2 | 0/1 pattern on the first terms; OEIS results agree on at most 20 terms and then differ |
| p018-04, p020-04, p023-02 | 18 | `[q^{0/5}]\ F(q^{1/5}):\quad \sum_m a_{5m}q^m` | 1, 0, 0, 1, 0, 1, -1, 1, 0, 1, -1, 2, 0, 2 | 1 |  |
| p018-04d, p020-04d, p023-05 | 18 | `[q^{3/5}]\ F(q^{1/5}):\quad \sum_m a_{5m+3}q^m` | 0, -1, -1, -1, 0, -2, -1, -2, -1, -2, -1, -3, -1, -3 | 1 |  |
| p021-05 | 21 | `\frac{\sum_{n\ge0}q^{n(n+1)/2}(-q;q)_n}{\sum_{n\ge0}q^{n(n+1)/2}}` | 1, 0, 1, -1, 2, -2, 4, -5, 7, -8, 12, -15, 20, -24 | 1 |  |
| p021-06 | 21 | `\frac{1+\sum_{n\ge0}q^{(n+1)(n+2)/2}(-q;q)_n}{\sum_{n\ge0}q^{n(n+1)/2}}` | 1, 0, 0, 0, 1, -1, 1, -1, 3, -3, 3, -4, 7, -7 | 1 |  |
| p021-07 | 21 | `\frac{\sum_{n\ge0}q^{(n+1)(n+2)/2}(-q;q)_n}{\sum_{n\ge0}q^{n(n+1)/2}}` | 0, 1, -1, 2, -2, 3, -4, 6, -7, 10, -13, 17, -21, 28 | 1 |  |
| p022-01, p022-01b | 22 | `\sum q^{n(n+1)/2}(-q;q)_n + \sum(-1)^nq^{2(n+1)^2-1}(q^2;q^4)_n` | 1, 2, 1, 1, 1, 1, 2, 0, 1, 3, 2, 2, 2, 2 | 1 |  |
| p022-02 | 22 | `\sum\frac{q^{n(n+1)}}{(-q;q)_n} - 2\sum(-1)^nq^{2(n+1)^2-1}(q^2;q^4)_n` | 1, -2, 1, -1, 1, -1, 2, 0, 1, -3, 2, -2, 2, -2 | 1 |  |
| p022-03 | 22 | `\sum q^{n(n+1)/2}(-q;q)_n - \sum\frac{q^{(2n+1)^2}}{(q^2;q^4)_{n+1}}` | 1, 0, 1, 0, 1, 0, 2, 0, 1, 0, 2, 0, 2, 0 | 2 | series in q^2; neither it nor its decimation matched |
| p022-04, p022-04b | 22 | `\sum q^{(n+1)(n+2)/2}(-q;q)_n + \sum(-1)^nq^{2n^2}(q^2;q^4)_n` | 1, 1, -1, 1, 2, 0, 1, 1, 2, 1, 0, 1, 1, 2 | 1 |  |
| p022-05 | 22 | `\sum\frac{q^{n^2}}{(-q;q)_n} - 2\sum(-1)^nq^{2n^2}(q^2;q^4)_n` | -1, 1, 1, 1, -2, 0, -1, 1, -2, 1, 0, 1, -1, 2 | 1 |  |
| p022-06 | 22 | `\sum q^{(n+1)(n+2)/2}(-q;q)_n - \sum\frac{q^{4(n+1)^2}}{(q^2;q^4)_{n+1}}` | 0, 1, 0, 1, 0, 0, 0, 1, 0, 1, 0, 1, 0, 2 | 2 |  |
| p023-07 | 23 | `2 + \sum_{n\ge1}\frac{q^n}{(q^{n+1};q)_n} + A(q)` | 3, 3, 3, 3, 3, 6, 6, 6, 6, 9, 9, 12, 12, 15 | 1 | equals 3 x p023-08 (A279135) on the 40 terms (local comparison) |
| p023-09 | 23 | `\sum_{n\ge0}\frac{q^{n^2}}{(-q;q)_n} + 2\sum_{m\ge0}\frac{q^{10m^2}}{(q^2;q^{10})_{m+1}(q^8;q^{10})_m}` | 3, 1, 1, 1, 2, 0, 1, 1, 2, 1, 2, 1, 3, 2 | 1 | equals p079-05b (A259920) + 2 on the 40 terms (local comparison) |
| p023-10 | 23 | `\sum_{n\ge0}(-1)^nq^{n^2}(q;q^2)_n + \sum_{m\ge0}\frac{q^{5m^2}}{(q;q^5)_{m+1}(q^4;q^5)_m}` | 2, 0, 2, 1, 2, 1, 2, 1, 3, 2, 4, 4, 5, 4 | 1 | equals p079-07b (A259551) + 1 on the 40 terms (local comparison) |
| p024-01 | 24 | `\sum_{n\ge0}\frac{(-1)^nq^{3n^2}}{(-q;q^2)_n(q^4;q^4)_n}` | 1, 0, 0, -1, 1, -1, 1, -2, 2, -2, 2, -3, 4, -4 | 1 |  |
| p024-06 | 24 | `(-q;q^2)_\infty(q^2;q^2)_\infty\sum_{n\ge0}\frac{q^{n(n+1)/2}}{(q^2;q^2)_n}` | 1, 2, 0, 1, 2, -1, 2, 1, 0, 1, 1, 3, -1, 1 | 1 |  |
| p024-07 | 24 | `(q^4;q^4)_\infty\sum_{n\ge0}\frac{q^{n(n+1)/2}}{(q^2;q^2)_n}` | 1, 1, 0, 2, -1, 1, 1, 1, 0, 0, 2, -1, 3, -1 | 1 |  |
| p025-05 | 25 | `1 + q/((1-q)(1-q)) + q^2/((1-q)(1-q^2)(1-q)(1-q^3)) + ...` | 1, 1, 3, 6, 11, 19, 32, 51, 81, 125, 189, 282, 415, 601 | 1 |  |
| p039-01 | 39 | `1 + x^3[?]/(1+x^3)^2 + x^12[?]/((1+x^3)^2(1+x^6)^2) + ...` | 1, 0, 0, 1, 0, 0, -2, 0, 0, 3, 0, 0, -3, 0 | 1 |  |
| p058-18-corr, p059-09 | 58 | `Corrected form (a_3 restored; not what the ink shows): + q^21 a_1 a_2 (a_3 + 1)(a_2 - a_1 + 1)(a_5 + a_4 + a_3 + a_2 + a_1 + 1) x (a_8 - a_6 + a_4 + a ...` | 1, 0, 1, 1, 2, 2, 4, 4, 7, 8, 12, 13, 20, 21 | 1 | coefficients of a polynomial of degree 42 (crank polynomial identity), not an infinite sequence |
| p060-03-id | 60 | `Identification (not written as an equation on the page): the expression p060-03 equals 1 + 3 ( q/(1-q) + q^5/((1-q)(1-q^4)(1-q^6)) + q^20/((1-q)(1-q^4 ...` | 1, 3, 3, 3, 3, 6, 6, 6, 6, 9, 9, 12, 12, 15 | 1 | equals 3 x p023-08 (A279135) - 2 on the 40 terms (local comparison) |
| p060-05 | 60 | `1 + 2q + 2q^2 + q^3 + 2q^4 + 3q^5 + 4q^6 + 3q^7 + 3q^8 + 4q^9 + 6q^10 + 6q^11 [a second '3q^9' is written below the line, not deleted]` | 1, 2, 2, 1, 2, 3, 4, 3, 3, 4, 6, 6, 0, 0 | 1 | row of a table: the page stops at q^11, not an infinite sequence |
| p060-08 | 60 | `q/(1-q) + q^5/((1-q)(1-q^4)(1-q^6)) ; q/(1-q) ( 1 + q^4/((1-q^4)(1-q^6)) ; 1/(1-q^4)` | 0, 1, 1, 1, 1, 2, 2, 2, 2, 3, 3, 4, 4, 5 | 1 | a rational function (two terms of a series): matches several OEIS entries on 16 to 19 terms and then differs |
| p060-09 | 60 | `q + q^2 + 2q^3 + q^4 + 3q^5 + 2q^6 + 3q^7 + 3q^8 + 5q^9 + 3q^10 + 6q^11` | 0, 1, 1, 2, 1, 3, 2, 3, 3, 5, 3, 6, 0, 0 | 1 | row of a table: the page stops at q^11, not an infinite sequence |
| p060-13 | 60 | `1 + 2q^2 + q^3 + 2q^4 + 2q^6 + q^7 [below the line: + q^5 + 3q^8] [Reading: sum_{n>=0} q^{5n^2}/((q;q^5)_{n+1}(q^4;q^5)_n) + sum_{n>=1} (-1)^n q^{n^2} ...` | 1, 0, 2, 1, 2, 1, 2, 1, 3, 0, 0, 0, 0, 0 | 1 | row of a table: the page stops at q^8, not an infinite sequence |
| p071-18d | 71 | `[integer beside entry 0] 1 [with the supplied numerator (3,4)(7)]` | 1, 1, 2, 1, 1, 1, 2, 2, 3, 2, 3, 2, 3, 3 | 1 | residues mod 7 of p(7n) (both sides reduced mod 7): an artifact of the check, not a canonical sequence |
| p071-19b | 71 | `[integer beside entry 1] 1` | 1, 1, 1, 1, 1, 1, 2, 1, 2, 2, 2, 2, 3, 3 | 1 | residues mod 7 of p(7n+1): same remark |
| p071-20b | 71 | `[integer beside entry 2] 2` | 2, 2, 0, 2, 4, 0, 2, 4, 2, 2, 4, 4, 6, 4 | 1 | residues mod 7 of p(7n+2): same remark |
| p078-01 | 78 | `1 + q(1-q)/(1+q)^2 + q^2 ...` | 1, 1, -2, 3, -7, 11, -13, 15, -18, 26, -34, 36, -39, 49 | 1 |  |
| p079-01b | 79 | `Closed form, not on the page: psi_0(q) - phi(q^2)` | 0, 1, -1, 1, 0, 0, 0, 1, 0, 1, -1, 1, -1, 2 | 1 |  |
| p082-06b | 82 | `[Not on the page: p082-04b at a` | 0, -2, -2, -2, -2, -2, -4, -4, -4, -4, -6, -8, -10, -10 | 1 | common factor -2 removed before the lookup |

### Not looked up

The lookup budget (about 80 requests) did not cover everything. These non-trivial sequences were **not** sent to the OEIS; nothing is known here about whether they are in it. Their terms are in `sequences.json` (`oeis_lookup: "not_looked_up"`).

- continued_fraction (10): p027-03, p044-05, p044-07, p044-08, p044-09, p044-12, p044-13, p044-15, p045-01, p049-04
- integral (2): p051-02, p053-14
- modular_equation (14): p053-10, p053-11, p053-12, p055-02, p055-03, p055-04, p055-05, p055-06, p055-14, p055-15, p055-16, p055-18, p055-20, p055-21
- numeric (20): p061-01, p061-02, p061-03-corr, p061-04, p061-05b, p061-06, p061-07, p061-08b, p083-06b, p083-08b, p086-03, p087-03, p087-04, p087-05, p087-06, p087-07, p087-08, p088-03, p088-04, p088-05
- other (1): p054-25
- q_series (159): p006-03v, p006-04, p006-05, p006-07, p008-01, p008-02, p010-04, p010-06, p010-10, p010-11, p014-02, p014-06b, p014-07, p015-01, p020-03, p020-03b, p020-03c, p020-03d, p022-07, p024-02, p024-03, p024-04, p024-05, p025-01, p025-03, p025-04, p025-06, p025-07, p025-08, p026-04, p029-05, p029-06, p029-08, p029-09, p031-06, p031-07, p031-10, p033-03, p033-04, p033-07, p034-04, p034-05, p034-06, p034-07, p034-08, p035-01, p035-04, p035-08, p035-09, p035-10, p038-10, p041-08, p041-09, p041-13, p041-14, p043-01, p044-01, p044-02, p046-07, p046-08, p046-09, p046-10, p047-01, p047-05, p047-06, p048-10, p048-11, p048-12, p048-13, p048-14, p048-16, p048-17, p048-19, p048-20, p050-05, p050-06, p050-07, p050-08, p050-09, p050-10, p050-11, p050-12, p050-13, p050-14, p050-15, p050-19, p050-20, p050-21, p050-23, p051-10, p051-12, p051-14, p053-15, p053-16, p053-17, p054-03, p054-04, p054-09, p054-10, p054-14, p054-15, p054-16, p054-20, p054-21, p054-22, p054-23, p055-12, p056-01, p056-02, p056-03, p056-06, p058-06, p058-07, p058-08, p058-09, p058-10, p058-11, p058-12, p058-13, p058-14, p058-15, p058-16, p058-17, p059-10, p059-11, p059-12, p059-13, p059-14, p060-06-id, p063-02, p064-07, p070-02a, p070-03a, p070-03b, p070-04a, p070-04b, p070-05a, p070-05b, p070-06a, p070-06b, p070-07a, p070-07b, p070-08a, p070-08b, p070-09a, p070-09b, p070-10a, p070-10b, p070-11a, p070-11b, p071-18c, p071-19a, p071-20a, p071-21a, p071-21b, p071-22a, p071-22b, p071-23c, p071-23d
- with a parameter at an arbitrary value (72): p001-03, p003-06, p003-07, p005-01, p005-02, p005-03, p005-04, p010-01, p010-08, p011-01, p011-02, p011-03, p011-04, p012-01, p012-07, p012-08, p015-02, p016-01, p016-02, p016-03, p026-10, p026-11, p026-12, p027-02, p027-06, p027-08, p028-02, p028-03, p028-04, p028-05, p028-08, p028-09, p028-10, p028-11, p028-12, p030-03, p030-04, p031-01, p032-02, p032-04, p032-05, p033-06, p036-05, p036-13, p037-01, p038-08, p038-09, p041-01, p041-04, p041-06, p041-07, p041-15, p042-02, p042-06, p042-07, p042-09, p042-12, p042-13, p043-03, p043-04, p048-04, p048-05, p054-11, p054-12, p054-17, p057-03, p057-11, p057-13, p057-14, p057-16, p057-19, p057-20

## Limits

- The transcriptions are AI readings of the facsimile; a sequence is the sequence of the
  *reading that passed the check*, which may differ from what Ramanujan wrote.
- Only the left side of each check is recorded, as the check wrote it (some checks move terms
  across the equality or multiply both sides by a power of q; fractional powers of q are replaced
  by integer ones). The "generating function" column is the ledger text truncated to one line;
  the exact expression is the code of `checks/pNNN.py`.
- 40 coefficients. Agreement with an OEIS entry on 38 to 40 terms (20 for two packed series) is
  strong evidence of identity, not a proof.
- The OEIS search was made on absolute values of 16 terms; a sequence that is in the OEIS only
  as a multiple, a difference, a bisection or with another offset pattern of zeros is missed.
  Common integer factors were removed only for the three lookups made after the first pass.
- 281 non-trivial distinct sequences were not looked up at all (budget). 72 of them depend on an
  arbitrary parameter value and are not worth looking up as they stand.
- The flags `param` and `trivial` are heuristics on the entry text and on the size of the terms;
  the duplicate filter is a text pattern. A parametric entry whose text does not show the
  parameter next to q or x is not flagged.
- OEIS names were not checked against the literature. The catalog match uses 30 terms.
- Pages 89 to 133 are not included.
