# Literature review: q-series, partition congruences, crank/rank, Rogers-Ramanujan type, and the fractions u_n, v_n

Date: 2026-11-30. Scope: our findings in `docs/elenchus/lost_notebook/` (IDENTIFICATIONS.md families 1 to 11,
sections 16 to 19, MATHEMATICS.md section 6, Lean files under `dualscale/lean/DualScale/Elenchus/LostNotebook/`).

Prior: almost everything is known. A finite agreement is evidence, not proof. Nothing below is claimed new.
A negative ("already known") result is the expected and useful outcome. String theory is unconfirmed and not
used here. Readings of the manuscript are by AI agents, no human has read them.

## 0. Source tags and how we searched

| Tag | Meaning |
|---|---|
| **CONF** | confirmed in this session (2026-11-30): a search result, abstract, catalogue page or b-file was seen and the cited fact read there |
| **REPO** | stated in `IDENTIFICATIONS.md` as read from the source in an earlier session; NOT re-opened now |
| **MEM** | from memory only; not confirmed in this session |

Searches made in this session (web search, standard mode, plus fetches). Only mathematics, titles and integers were
sent; no repository or personal details.

1. OEIS full-text/sequence search (`oeis.org/search?q=...`): the first 18 to 20 terms of u_n (page 49 column u) and of v_n;
   a 3-term query on the 13-digit margin values u_1000..u_1002.
2. OEIS b-files A007325 and A003823 (10001 terms each) downloaded and compared exactly with our own integer computation.
3. Queries: Hirschhorn 1998 expansion of Ramanujan's continued fraction; Baruah-Sarma 2025 sign patterns; Berndt-Chan-Chan-Liaw
   cranks and dissections / "Cranks, really the final problem"; Hickerson-Mortenson 2014; Rogers-Ramanujan formalization
   (Lean, Isabelle); formalization of p(5n+4) mod 5; Balasubramanian-Deshouillers-Dress g(4)=19; Davenport/Deshouillers-
   Hennecart-Landreau/Deshouillers-Kawada-Wooley sixteen biquadrates; Bialek / Bringmann-Kane 1/E_6; Kanade-Russell mod 9;
   rank-crank recent results; recent lost-notebook arXiv papers.
4. Databases reached through the search engine: arXiv, numdam, AFP, OEIS, Springer/Illinois records. Not searched: MathSciNet,
   zbMATH (no access), Google Scholar, any full text of Andrews-Berndt Parts I-V (paywalled; not opened).
5. Not searched at all in this session: the p(n) mod 2,3,5,7,11 table (pages 87-89), page 90, the Gamma(1/4) tables (pages
   107-111), pages 65-86 scratch. Hence no verdict for them (see section 5).

Absence of a hit in these searches is NOT evidence of novelty: the Andrews-Berndt volumes contain many identities that
no search engine indexes at formula level.

## 1. Verdicts per project finding

Verdict key: (a) already in the literature, (b) transcription or reading difference, (c) apparently not covered
(by the searches of section 0 only).

| # | Project finding (pages, Lean) | Verdict | Sources | Tags |
|---|---|---|---|---|
| 1 | Page 58: first 21 crank coefficients lambda_n in the basis a_k = x^k + x^-k (`p058-01..18`; Lean `crank_1..crank_21`) | (a) | Berndt, Chan, Chan, Liaw, "Cranks and dissections in Ramanujan's lost notebook", J. Combin. Theory Ser. A 109 (2005) 91-120 (title, venue, pages, abstract: results "appear in abbreviated form in the lost notebook"). Theorem and equation numbers not read here | CONF for citation; REPO for the "first 21 coefficients" statement |
| 2 | Slip on page 58: fifth factor of lambda_21 (a_3 missing); Lean `crank_21_inked_false` | (a) in general terms; the exact term is not confirmed as recorded | Same paper: "corrected a misprint in the coefficient of q^21" (REPO quote; says no term) | REPO |
| 3 | Page 59 quotient and its equality to the series with A_n = a^n + a^-n; page 59 bilateral series | (a) | BCCL 2005 (Thm 1.3, REPO), Saikia, "A study of the crank function in Ramanujan's Lost Notebook", arXiv:1406.3299 (CONF exists; (2.19), (2.20), Thm 2.12 REPO) | CONF/REPO |
| 4 | `p059-17` brackets (a_1 + 1) vs (a_1 + 2), i.e. a_0 = 2 vs 1 | (b): a convention (a_0 = 1 versus 2) in the source's statement, not a new fact | IDENTIFICATIONS.md section "slips"; Theorem 1.3 of BCCL uses A_0 = 2 (REPO) | REPO |
| 5 | Page 61: nine lists of n with lambda_n = 0, 1, -1, ... modulo a_2 etc.; missing 214 in the "-1 mod a_2" list; Ramanujan's struck numbers | (a) | BCCL, "Cranks - really, the final problem", Ramanujan J. 23 (2010) 3-15 (CONF: citation); "Ramanujan missed one value, namely n = 214" and counts 47, 27, 26/27, 22, 23, 19, 26, 26, 2 (REPO, from BCCL 2005b) | CONF/REPO |
| 6 | Pages 18, 20, 70, 71: 5-, 7-, 11-dissection of the crank generating function | (a) | Garvan 1988 (first proofs, per BCCL, REPO); BCCL 2005 Thms 3.1, 4.1, 4.2; Andrews-Berndt, Lost Notebook Part III, Entry 2.1.1 (p. 18, 20) (REPO, from a reading sample) | REPO |
| 7 | Rank GF at fifth roots of unity; phi, psi, (2.1.17), (2.1.21)-(2.1.23) | (a) | Andrews-Berndt III ch. 2 (REPO sample); Atkin-Swinnerton-Dyer 1954, Dyson 1944 (MEM) | REPO/MEM |
| 8 | Fifth order mock theta: pages 19-23, 60 vs the ten mock theta conjectures; our 60-coefficient Lean theorems `p019_0x_mod_q60` | (a) | Hickerson-Mortenson, "Hecke-type double sums, Appell-Lerch sums, and mock theta functions (I)", Proc. LMS 2014, arXiv:1208.1421 (CONF: new proof of the mock theta conjectures, DOI 10.1112/plms/pdu007; equation numbers REPO); Andersen, arXiv:1604.05294 (CONF: unified proof as equality of vector-valued nonholomorphic modular forms); Hickerson 1988 (Invent. Math., first proof), Andrews-Garvan 1989, Folsom 2008 (MEM/REPO) | CONF/REPO/MEM |
| 9 | OEIS identification of 29 mock theta and theta-type series (A053256..A053265, A053270, A053274, A264136, A260149, ...) | (a) | `oeis_lookups.json` (prior session): all 29 matches on every compared term; OEIS names quote Ramanujan's functions. Not re-run here | REPO |
| 10 | Page 49: u_n, v_n tables, n <= 100, and the 13-digit margin values | (a) for the sequences; (b) for four cells (slips) | See section 2 | CONF |
| 11 | Page 49 zero pattern: u_n = 0 only for n = 3, 8, 13, 23; v_n = 0 only for n = 2, 4, 9 | (a) as a known statement (Baruah-Sarma quoting Hirschhorn-type result, REPO); checked here to n < 10000 | See section 2 | CONF (computation) / REPO (attribution) |
| 12 | Page 50: 5-dissections of the coefficients (`p050-05`...) | (a) | Andrews, "Ramanujan's 'lost' notebook, III. The Rogers-Ramanujan continued fraction", Adv. Math. 41 (1981) 186-208 (CONF: DOI and pages from the OEIS A003823 link list); Hirschhorn 1998 product forms: the 1998 dissections of R(q) and 1/R(q) are confirmed by the abstract of Chern-Tang (CONF); original paper not opened. Baruah-Sarma, arXiv:2503.08517, Ramanujan J. (to appear) (CONF) | CONF |
| 13 | Rogers-Ramanujan identities, finite Schur/Andrews route in Lean `rogers_ramanujan_one/two` | (a): the theorem is classical; and formalized elsewhere before us | Eberl, "The Rogers-Ramanujan Identities", Archive of Formal Proofs, 2 Dec 2024 (CONF; follows Andrews-Eriksson via Jacobi triple product). Lau, Lee, Ono, "Formalized q-series: The Rogers-Ramanujan Identities and Beyond", arXiv:2607.01544, v1 1 Jul 2026, v3 14 Aug 2026 (CONF; Lean; produced with AxiomProver; JTP and RR, Bailey lemma). We did not compare proofs. Our route (Schur 1917 / Andrews 1970 polynomial identity, own `q`-binomial development in ZZ[[X]]) is a re-proof, not a first | CONF |
| 14 | Lean: `ramanujan_mod5_of_euler_jacobi` (p(5n+4) = 0 mod 5 conditional on Euler's and Jacobi's identities) | (a): the congruence is Ramanujan's; no unconditional formalization found by one search | Bal and Bhatnagar, arXiv:2509.00532 (30 Aug 2025; CONF): 4-page proof needing only a limiting case of Jacobi's triple product, also tau(5m+5) = 0 mod 5. Bringmann-Craig-Ono route via no cusp forms in small weight (CONF as a search hit, PMC12586220). No Lean/Isabelle/Coq hit in one query: absence only | CONF |
| 15 | Fourth powers, pages 93-96: all large n sum of 16, all n sum of 19; our exact count: largest n needing more than 16 is 13792 (check F1, to 200000) | (a) | g(4) = 19: Balasubramanian-Deshouillers-Dress, C. R. Acad. Sci. Paris 303 (1986) 85-88 and 161-163, completed by Math. Comp. 61 (1993) 195-207 (CONF). 16: Davenport, Ann. Math. 40 (1939) 731-747 (CONF); Deshouillers-Hennecart-Landreau, J. Theor. Nombres Bordeaux 12 (2000) 411-422: numbers <= ~10^4 not sums of 16 biquadrates, largest 13792, and the largest not a sum of 17 is 1248 (CONF); Deshouillers-Kawada-Wooley, Memoires SMF 100 (2005): every integer above 10216 not divisible by 16 is a sum of 16 (CONF). So our 13792 AGREES with the literature | CONF |
| 16 | Lean `seventyNine_not_sum_18_fourth_powers`, `fourth_powers_identity` | (a) trivial/classical | 79 needs 19 is the classical lower bound for g(4) (MEM); the identity mu^4+nu^4+(mu+nu)^4 = 2(mu^2+mu nu+nu^2)^2 is elementary (MEM) | MEM |
| 17 | Pages 97-104: 1/E_6 series, 1/E_4, E_2/E_6 etc.; Lean `e6InvCoeff_recurrence`, p_12 = 524663917940510191509934144603104 | (a) | Hardy-Ramanujan 1918 (7.1) (REPO read); Bialek PhD thesis 1995 and Bringmann-Kane, "Ramanujan and coefficients of meromorphic modular forms", arXiv:1603.07079 (CONF as hit; formulas REPO); Bringmann-Kane, "Ramanujan-like formulas for Fourier coefficients of all meromorphic cusp forms", arXiv:1603.09250, Adv. Math. 2020, DOI 10.1016/j.aim.2020.107308 (CONF); Berndt-Bialek-Yee for second-order poles (CONF as the search summary says "first to compute explicitly", the 2002 date MEM) | CONF/REPO |
| 18 | Slips of pages 94 (T_12), 97 (4n pi/5 vs 2n pi/5), 115, 125 | (b) probably transcription or Ramanujan's own slips | Not found in any source reached; BerndtRankin 1995 not opened. Page 113 acknowledges the k omission (REPO) | REPO |
| 19 | Slips u_98 = -58 (inked -59), v_94 = -137 (inked -123), u_175 = 23000 | (b) readings; values are exact | OEIS b-files A007325, A003823 agree with our integers (section 2) | CONF |

## 2. The fractions u_n, v_n of page 49: exact comparison with the OEIS

Definitions (page 49): sum u_n x^n = 1/(1 + x/(1 + x^2/(1 + ...))), sum v_n x^n = 1 + x/(1 + x^2/(1 + ...)). With the
Rogers-Ramanujan product of Lean `RRFractionCoefficients.lean`, U = prod (1-x^(5k-1))(1-x^(5k-4))/((1-x^(5k-2))(1-x^(5k-3))), V = 1/U.

Our exact integer computation (python integers, power-series multiplication/division by (1 - x^k), n < 1200; script kept in the session scratchpad,
not in the repository):

| Check | Result |
|---|---|
| u_98, v_94, u_175 | -58, -137, 23000 |
| u_1000..u_1004 | 5993121914765, -6350438492321, 4250929592570, -425926536804, -3696977344774 |
| v_1000, v_1001, v_1002 | 5610128323077, 4746999287152, -2820232875415 (v_1002 is blank on page 49) |
| zeros n >= 1 below 1200 | u: 3, 8, 13, 23. v: 2, 4, 9 |
| OEIS A007325 (10001-term b-file) vs our u_n | identical for n = 0..1199 [CONF] |
| OEIS A003823 (10001-term b-file) vs our v_n | identical for n = 0..1199 [CONF] |
| zeros in the b-files, n <= 10000 | u: exactly 3, 8, 13, 23; v: exactly 2, 4, 9 [CONF, OEIS data] |

OEIS names (CONF): A007325 "G.f.: Product_{k>0} (1-x^(5k-1))*(1-x^(5k-4))/((1-x^(5k-2))*(1-x^(5k-3)))", also "G.f.: 1/(1 + x/(1 + x^2/(1 + ...)))", references
Andrews-Berndt Lost Notebook Part I p. 57, Andrews, Amer. Math. Monthly 104 (1997) 918-925, Duke, Bull. AMS 42 (2005) 137-162 eq. (6.4). A003823 "Power series expansion of the
Rogers-Ramanujan continued fraction 1+x/(1+x^2/(1+...))", links Andrews Adv. Math. 41 (1981) and Chen-Huang, Int. J. Number Theory 1 (2005) 53-63.
A search with 18-term prefixes found A007325, A226556 (u) and A003823, A128664 (v). The 13-digit margin values are not found as a 3-term query (no results), which only means the OEIS data
lines do not contain n = 1000+ terms; they are covered by the b-files above instead.

Verdict: the page-49 table (n <= 100, margin values at 1000-1004, v_1000, v_1001) is a table of known sequences; the OEIS lists the same terms and the four slips found by us are
misreadings or Ramanujan's slips (b). The finite vanishing statement "u_n = 0 iff n in {3, 8, 13, 23}, v_n = 0 iff n in {2, 4, 9}" is consistent with the attribution in Baruah-Sarma (REPO quote) and with the OEIS data to 10000; no proof for all n is in our repository.
Ownership of the zero-pattern theorem is not established here (Hirschhorn 1998 as quoted by Baruah-Sarma; not opened).

## 3. Open problems and results 2015-2026 that an exact ledger, Lean 4 and finite search could address

Each item is a lead, not a claim of feasibility. Tags as in section 0.

| # | Topic | What is known (source) | Tool that could help | Risk |
|---|---|---|---|---|
| 1 | Sign patterns of coefficients of R(q)-type products | Chern-Tang, "5-Dissections and sign patterns of Ramanujan's parameter and its companion", arXiv:2003.12706, to appear Czechoslovak Math. J. (CONF): periodic sign patterns with finitely many exceptions. Baruah-Sarma, arXiv:2503.08517 (CONF): sign patterns/congruences for 1/R^5, R^5, R(q^5)/R^5, e.g. A(9n+4) = 0 mod 3. A discussion paper arXiv:2503.17950 (CONF as hit) says the conjectures fail at n = 0 and reports period 5555. He-Zhang, arXiv:2512.17195 (CONF) prove a Baruah-Sarma conjecture by asymptotics plus finite verification | exact ledger: extend the exceptions lists to large N with big integers; Lean: finite-range sign theorems with a verified error bound | known authors are active; high chance of overlap |
| 2 | Lean formalization of p(5n+4) = 0 mod 5 unconditionally | We have the deduction conditional on two identities (REPO). Elementary route: Bal-Bhatnagar arXiv:2509.00532 (CONF). Lau-Lee-Ono 2026 (CONF) give a Lean JTP: the missing hypothesis `hJacobi`-type identities may be importable | Lean 4 | a standalone development; check Mathlib status first |
| 3 | Bailey-pair and Hecke-type machinery for mock theta | Lau-Lee-Ono state this as groundwork for mock theta and modular forms (CONF); Hickerson-Mortenson (CONF) | Lean: first fifth-order identities beyond 60 coefficients | large |
| 4 | New "conjecture-like" and tenth-order-like identities | Two 2/5-level mock theta conjecture-like identities, arXiv:2506.01886 (CONF as hit); Dixit-Kumar, "The Rogers-Ramanujan dissection of a theta function", arXiv:2411.06412 (CONF as hit: generalizes page 27 of the lost notebook); arXiv:2209.13472, new tenth-order like identities for second, sixth, eighth order (CONF as hit) | exact search for further parameter families, then reduction to known identities | authors may already cover |
| 5 | Rogers-Ramanujan type identities (Kanade-Russell mod 9, Capparelli) | Bringmann-Jennings-Shaffer-Mahlburg, J. reine angew. Math. 766 (2020) (CONF); Rosengren, Ramanujan J. 2023 (CONF); Konenkov JCTA 2024, Tsuchioka Ramanujan J. 2024, Xia 2026 (CONF as hit, details not read); arXiv:2609.09653 "The three Kanade-Russell identities modulo nine" (hit; its Lean mention was not verified) | finite search with exact series: new Nahm-sum / multi-sum identities, then Lean finite statements | competitive and well-covered |
| 6 | Rank and crank positivity and equidistribution | Chen-Ji-Zang: Andrews-Dyson-Rhoades unimodality of spt-crank (CONF as hit), near equidistribution (arXiv:1704.00882, CONF as hit); Stanton positivity for rank/crank polynomials and cyclotomic divisibility, arXiv:2209.15114 (CONF as hit); Chan-Mao ospt problems (arXiv:1811.07321 CONF as hit; final status not verified) | exact ledger: crank polynomials for n up to few thousand with exact integers, positivity checks; Lean: finite instances | finite checks are evidence only |
| 7 | Crank tables of page 61 beyond n = 500 | BCCL computed to n = 500 and say no completeness claim is proved (REPO). Ledger: n <= 320 | exact ledger to 500+ with integer arithmetic; classify lambda_n mod a_2 etc. | BCCL already covers 500 |
| 8 | Exact formulas for 1/E_k coefficients and nearest-integer truncation (pages 97-101, 132) | Bialek, Berndt-Bialek-Yee, Bringmann-Kane (CONF as hits); the statements on the minimal number of terms are not identified as proved (REPO) | exact rational/interval arithmetic to test the claim for n up to a bound | statement is asymptotic; finite tests cannot decide |
| 9 | Zero-pattern of u_n, v_n for all n | Zeros confirmed to 10000 (CONF, OEIS); proof status for all n not established here | Lean: from the 5-dissection formulas (Hirschhorn/Andrews), a product-form argument | depends on formulas not opened |

## 4. Honest summary of what the project has and has not added

- Everything in sections 1 to 2 with a source is already in the literature or in the OEIS. The two sets of numbers we can *now* tie directly to external data (not just to
  a paper's statement) are: the u_n, v_n tables (A007325, A003823 to n = 1199 exactly) and the 13792 bound for 16 biquadrates (DHL 2000).
- Our contributions are (b)-type: corrected readings of the manuscript (u_98, v_94, u_175, a_3 on page 58, others) and formalization in Lean of finite or conditional statements.
- Lean: the Rogers-Ramanujan proof has two earlier formalizations (Eberl, AFP 2024; Lau-Lee-Ono, Lean 2026). We did not compare. Do not present ours as first.
- No item reaches (c) in a way that supports a novelty claim.

## 5. Not covered (no verdict)

Pages 65 to 89 scratch (partly crank by BCCL 2010 per REPO: pages 65, 66, 72, 77, 80-81, 83-85), the p(n) residue table (pages 87-89), page 90 (e^x = 10^6 x^(10^6)),
pages 107-111 (Gamma(1/4) products), page 112, pages 123-132 comparisons beyond the 1918 paper, the sixth and tenth order relations of pages 1 to 13. For these the earlier
IDENTIFICATIONS.md status ("attributed", "from memory", "not identified") stands and nothing in this review changes it.
