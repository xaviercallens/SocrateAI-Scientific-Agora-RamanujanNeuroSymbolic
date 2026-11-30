# Literature review: did we discover anything new in the lost notebook?

Date: 2026-11-30. Status: AI-written synthesis of three sub-reviews (`literature_qseries.md`,
`literature_modular.md`, `literature_other.md`). No human has read the manuscript transcriptions or
this review. Nothing here has been checked against MathSciNet, zbMATH or the full text of
Andrews-Berndt, *Ramanujan's Lost Notebook*, Parts I-V.

Source tags are those of the sub-reviews: **CONF/[T]/[A]/[C]** = seen in this session (full text,
abstract, catalogue or data), **REPO/[R]** = recorded in earlier project sessions, not re-opened,
**MEM/[M]** = from memory. Where a claim carries only REPO or MEM, it is not confirmed here.

## 1. Executive verdict

**No established new mathematics.** Every formula, identity and integer sequence that we could
compare with a source is already in the literature or in the OEIS. This was the expected outcome
(prior: almost everything in the lost notebook has been studied by Andrews, Berndt, Garvan,
Hickerson, Mortenson, Bringmann, Ono, Zwegers and others). It is a valid result.

What the project did add, stated at its real weight:

1. **An exact-arithmetic ledger.** Exact integer and `Fraction` series for the transcribed items
   (`tools/lost_notebook/qcheck.py` and companions), with CSV and JSON agreement under rule R5.
   This is engineering and verification, not a theorem.
2. **Lean 4 formalisation of finite or conditional statements.** The mock theta statements are
   `decide`-kernel checks to q^60; the crank, Rogers-Ramanujan (u_n, v_n) and 1/E_6 items are
   finite tables; `ramanujan_mod5_of_euler_jacobi` is conditional on two identities. The Lean
   Rogers-Ramanujan proof is a **re-proof**: AFP (Eberl, Dec 2024) and Lau-Lee-Ono (Lean, 2026)
   precede it (CONF). We did not compare proofs. Do not present ours as first.
3. **A few reading differences**, whose status is as follows.
   - **u_98 = -58 (inked -59), v_94 = -137 (inked -123), u_175 = 23000.** Our integers equal the
     OEIS b-files A007325 and A003823 for n = 0..1199 (CONF). So the *values* are right; the
     differences are in how the page was read or in Ramanujan's slips. Class (b). Not a
     mathematical discovery. Whether Andrews-Berndt note these cells is unknown (not accessible).
   - **Crank page 58, factor a_3 of lambda_21 (Lean `crank_21_inked_false`).** Berndt-Chan-Chan-Liaw
     (J. Combin. Theory A 109, 2005) record "a misprint in the coefficient of q^21" (REPO quote;
     the paper's own text not re-opened). So the existence of a slip at q^21 is known in general
     terms; whether our exact term (a_3 missing from the fifth factor) coincides with theirs is
     **not confirmed**. Class (a) for the fact, undecided for the detail. Do not call it new.
   - **p059-17 (a_0 = 2 versus 1).** A convention difference (BCCL use A_0 = 2, REPO). Class (b).
   - **Page 61, n = 214.** Missed value already reported by BCCL 2010 (CONF citation, REPO quote). Known.
4. **Negative and bounding facts**: the 13792 bound for sums of 16 fourth powers agrees with
   Deshouillers-Hennecart-Landreau (CONF); the "needs 19" set agrees with OEIS A046050 (CONF).

Not claimed: that Ramanujan anticipated physics; that string theory or moonshine statements are
confirmed; that any search failure means novelty. Absence of a hit is not evidence of novelty:
Andrews-Berndt contain many identities no search engine indexes at formula level.

## 2. Project finding versus literature status

Verdict: (a) in the literature, (b) reading or transcription difference, (c) not found by our
searches only (no novelty claim), (d) project artefact with no mathematical claim.

| # | Finding | Verdict | Literature / data | Confirmation |
|---|---|---|---|---|
| 1 | Crank GF coefficients to q^21 (page 58), Lean `crank_1..21` | (a) | Berndt-Chan-Chan-Liaw 2005 | CONF citation; REPO detail |
| 2 | Slip at lambda_21 (a_3) | (a) in general; detail unconfirmed | BCCL 2005 "misprint at q^21" | REPO |
| 3 | Page 59 quotient, bilateral series | (a) | BCCL 2005 Thm 1.3; Saikia arXiv:1406.3299 | CONF/REPO |
| 4 | a_0 = 2 versus 1 | (b) | convention | REPO |
| 5 | Page 61 lists, missing 214 | (a) | BCCL, Ramanujan J. 23 (2010) | CONF/REPO |
| 6 | 5-, 7-, 11-dissections of crank GF | (a) | Garvan 1988; BCCL; Andrews-Berndt III | REPO |
| 7 | Rank GF at 5th roots of unity | (a) | Atkin-Swinnerton-Dyer, Dyson, Andrews-Berndt III | REPO/MEM |
| 8 | Fifth-order mock theta, mock theta conjectures (pp. 19-23, 60) | (a) | Hickerson 1988; Folsom 2008; Andersen 2016; Hickerson-Mortenson 2014 | CONF/REPO |
| 9 | Page 60 line as chi0 relation | (a) relation, (b) reading | as above | REPO; reading is ours |
| 10 | Third order relation (p. 130) | (a) | Watson 1936; Zwegers thesis | CONF |
| 11 | Sixth order (pp. 1-8, 13) | (a) | Andrews-Hickerson 1991; Berndt-Chan 2007 | CONF title |
| 12 | Tenth order (p. 9) | (a); which relation is proved where is not established | Choi; Andrews-Berndt V chapter titles | CONF title only |
| 13 | sigma(q) (p. 14) | (a) | Andrews-Dyson-Hickerson 1988 | CONF |
| 14 | OEIS matches of 29 mock theta/theta series | (a) | OEIS A053250-A053275, A279135, ... | REPO (not re-run) |
| 15 | Composite sequences, 25 re-queried | (c) weakly: 0 true matches; mostly linear combinations of the known ones | OEIS | CONF (negative) |
| 16 | u_n, v_n tables, margin values | (a) | OEIS A007325, A003823 | CONF (exact to n = 1199) |
| 17 | Zero pattern u_n = 0 iff n in {3,8,13,23}; v_n = 0 iff n in {2,4,9} | (a) as statement; proof for all n not in repo | OEIS data to 10000; Baruah-Sarma quoting Hirschhorn | CONF data; attribution REPO |
| 18 | u_98, v_94, u_175 | (b) | OEIS | CONF |
| 19 | 5-dissections of RR continued fraction (p. 50) | (a) | Andrews 1981; Hirschhorn 1998; Baruah-Sarma 2025 | CONF/REPO |
| 20 | RR identities in Lean | (a) theorem; formalised before | Eberl AFP 2024; Lau-Lee-Ono 2026 | CONF |
| 21 | `ramanujan_mod5_of_euler_jacobi` | (a) math; conditional Lean | Bal-Bhatnagar arXiv:2509.00532 | CONF; "no Lean proof" is one query only |
| 22 | Sums of fourth powers (pp. 93-96), 13792 | (a) | DHL 2000; Deshouillers-Kawada-Wooley 2005; BDD 1986-93 | CONF |
| 23 | "Needs 19" set {79,...,559} | (a) | OEIS A046050 | CONF |
| 24 | Identity mu^4+nu^4+(mu+nu)^4 = 2(mu^2+mu nu+nu^2)^2 | (a) elementary | classical | MEM |
| 25 | 1/E_6 table, p_12 (pp. 97-104), Lean recurrence | (a) | Hardy-Ramanujan 1918; OEIS A000706; Bialek; Berndt-Bialek-Yee; Bringmann-Kane | CONF/REPO |
| 26 | Slips on pp. 94 (T_12), 97 (4n pi/5), 115, 125 | (b) probably; T_12 unplaced | Berndt-Rankin not opened | REPO |
| 27 | Letter: p(n) mod 7^3 claim, p(243) = 245 mod 343 | (a) historical correction | Watson 1938 | existence CONF; own exact computation |
| 28 | Last letter: pi^2/(6t) versus pi^2/(5t) | (b) reading | scan not reachable | project data only |
| 29 | Last letter descriptions of mock theta functions | (a) | Zwegers thesis; Folsom-Ono-Rhoades; Griffin-Ono-Rolen; Zudilin | CONF |
| 30 | Coefficient size of f(q) | (a) | Bringmann-Ono 2006; Andersen-Anderson 2025 | CONF |
| 31 | Postcard on number of terms for nearest integer (p. 132, pp. 97-101) | (c) with caveat: not matched in anything seen; Berndt 2020 says a letter on this was lost, which may conflict with our dating | Lehmer 1939; Johansson 2012 (O(sqrt n) terms); Berndt (Bhavana 2020) | CONF as negative; glyphs uncertain |
| 32 | Cardy exponent at c = 1 equals Hardy-Ramanujan exponent | (a) algebra | Cardy 1986; Birmingham-Sen | MEM/CONF listing |
| 33 | Physics statements (DMZ, moonshine, Strominger-Vafa) | no project result | literature only | not recomputed |
| 34 | Page 1-88 integer sequences | (a) for 76 looked up; 281 not looked up | OEIS | REPO |
| 35 | Finite Lean truncations (q^60, n <= 100) | (d) | certify known identities | none |
| 36 | pi-series brackets (pp. 44, 47) | (a) | Ramanujan 1914; Borwein 1987 | CONF |
| 37 | Pages 65-90, 107-112, 123-132 comparisons, sixth/tenth order relations | **no verdict** (not searched) | | |

## 3. What is genuinely open

Open here means "we cannot say", not "open in mathematics".

1. **Detail of the lambda_21 slip** versus BCCL's misprint: needs the BCCL text.
2. **Whether the four cell slips (u_98, v_94, ...) and the 26 slips of IDENTIFICATIONS.md are
   catalogued** in Andrews-Berndt or Berndt-Rankin. We could not open them, so class (b) cannot be
   separated from class (c). No claim either way.
3. **Zero pattern of u_n, v_n for all n.** Verified to 10000 (CONF); no all-n proof in the repo;
   ownership of the theorem (Hirschhorn 1998 as quoted) not established.
4. **The nearest-integer truncation claim for 1/E_6** (`p097-05`, `p100-06`, `p132`): no theorem
   found; reading of the postcard is uncertain; possible conflict with Berndt 2020 about which
   letter holds it. A finite test would be informative but is not a proof, and the claim is
   asymptotic in shape.
5. **Unconditional Lean p(5n+4) = 0 mod 5**: the hypotheses `hEuler`, `hJacobi` are unproved in
   our file. One search found no Lean proof; Mathlib and the Lean community archive were not browsed.
6. **Slip T_12 on page 94** and the E_2/E_6 sign discrepancy: unresolved readings.
7. **p127-06** (6t versus 5t): decided by our numerics and Ramanujan's footnote, not by any text of the letter.
8. **Unsearched areas** (row 37) and the 281 unlooked sequences.
9. **Mock theta conjectures in Lean for all n**: needs Maass-form or Hecke-type machinery; out of budget.
10. The **strong form of Mathieu and umbral moonshine** (a vertex-algebraic construction) is open
    in the literature and not addressable by finite computation.

## 4. Twelve ranked gaps for finite computation plus Lean

Ranking by fit with the tools (exact integers/rationals, Lean finite statements, single-process
CPU) and by how clearly the literature leaves room. "Gap" means a place where an exact finite
result or formalisation might add something; it does not mean the result would be new. Each task
must first check that the statement is not already in the cited paper.

| Rank | Gap | Literature reason it is a gap | Tools | Risk |
|---|---|---|---|---|
| 1 | Unconditional Lean proof of p(5n+4) = 0 mod 5 (prove Euler and Jacobi identities) | No Lean proof found in one search (CONF, weak); elementary route exists: Bal-Bhatnagar arXiv:2509.00532; Lau-Lee-Ono (2026) provide a Lean Jacobi triple product that may be importable | Lean 4 | Mathlib or the archive may already have it; check first |
| 2 | Sign and exact-exceptions tables for the other third-order mock theta functions (phi, chi, psi, omega, nu) | Ghosh Dastidar, arXiv:2606.31606 (2026) proves a sign law for rho(q) by asymptotics plus finite exact computation and only suggests phi and chi (CONF, abstract) | exact integer series to large N; Lean finite sign statements | a follow-up paper may exist; the asymptotic half needs analysis |
| 3 | Exact exceptions lists for sign patterns of R(q)-type products (1/R^5, R^5, R(q^5)/R^5) | Baruah-Sarma arXiv:2503.08517 conjectures; discussion note arXiv:2503.17950 reports failure at n = 0 and period 5555; He-Zhang arXiv:2512.17195 proves one by asymptotics plus finite check (CONF) | big-integer ledger; Lean finite theorems with error bound | active authors; high overlap risk |
| 4 | Proof of the u_n, v_n zero pattern from the 5-dissection product forms | Verified to 10000 (CONF); proof attribution unclear; Chern-Tang show sign periodicity with finite exceptions (CONF) | Lean from Hirschhorn/Andrews formulas | depends on formulas not opened |
| 5 | Least number of terms K(n) for the nearest integer in the 1/E_6 (and Rademacher p(n)) series, n to ~10^5, with interval arithmetic | Ramanujan's claim has no theorem found; Lehmer 1939, Johansson 2012, Banerjee-Paule-Radu-Schneider give O(sqrt n)-type bounds, not the log-denominator form (CONF as listings) | mpmath certified intervals; exact recurrence for p(n) and sigma_5 convolution | finite data cannot decide an asymptotic claim; reading of the postcard first |
| 6 | Finite Lean statements for the two level-2/5 "conjecture-like" and tenth-order-like identities | arXiv:2506.01886, 2409.14834, 2209.13472, Dixit-Kumar 2411.06412 are recent (CONF as hits); attributions unconfirmed | exact verification to q^N, then Lean `decide` | likely already automatic by Hickerson-Mortenson |
| 7 | Mock theta conjectures beyond q^60 in Lean, or the underlying Hecke-type polynomial identities | Only Hickerson, Folsom, Andersen proofs; no formalisation found | Lean `decide +kernel` at larger N; Hecke-type finite-degree identities | large effort for a check, not a theorem |
| 8 | Crank and rank positivity or unimodality tables to n of a few thousand | Chen-Ji-Zang, Stanton arXiv:2209.15114, Chan-Mao ospt problems (CONF as hits); BCCL computed to n = 500 | exact ledger; Lean finite instances | finite checks are evidence only; BCCL covers 500 |
| 9 | Exact check of Andersen-Anderson transcendental formulas for the 17 mock theta functions against our exact coefficient tables | arXiv:2509.02777 (2025), abstract only read (CONF) | mpmath interval arithmetic; certified tails | reproduction, not new; needs the paper's formulas |
| 10 | Kanade-Russell mod 9 and Capparelli-type multi-sum identities: finite search for further families | Many recent papers (Bringmann-Jennings-Shaffer-Mahlburg 2020, Rosengren 2023, Konenkov, Tsuchioka, Xia, arXiv:2609.09653) (CONF as hits; Lean mention unverified) | exact series search; Lean finite statements | competitive; novelty unlikely without experts |
| 11 | Look up the 281 remaining sequences with an extended search (shifts, bisections, q to -q) and check page 65-90 and 107-112 material that was never searched | `SEQUENCES.md` and the 25 re-queries show most composites reduce to known OEIS sequences; the remainder has no verdict | OEIS API with exact terms | most hits will be linear combinations of known sequences |
| 12 | Extend exact tables beyond current ranges (fourth powers beyond 200000; crank n to 500 and beyond; Hurwitz class numbers) | Already settled in the literature (G(4) = 16, 13792; BCCL to 500); verification only | exact integer DP; Lean finite decision of the "needs 19" set | no new theorem expected; value is a reusable audited ledger |

Gaps with the weakest case, listed for honesty: 9, 11 and 12 are reproductions. Gap 1 is the best
fit and the clearest formalisation target, and still depends on a check of Mathlib and the
Lean community archive.

## 5. How this review was made

Synthesis only: no new web search or computation was run for this file. All sourcing is inherited
from the three sub-reviews, whose search methods and limits are in their sections 0 and 6.
Accessed there: arXiv, OEIS (b-files A007325, A003823 to 10001 terms), Wikipedia, Zwegers thesis
text, Numdam and publisher listings. Not accessed: MathSciNet, zbMATH, Google Scholar, the full
text of Andrews-Berndt Parts I-V, Berndt-Rankin, the Narosa facsimile, the scan of the last letter
(HTTP 403). Dates after mid-2026 are as returned by the tools.
