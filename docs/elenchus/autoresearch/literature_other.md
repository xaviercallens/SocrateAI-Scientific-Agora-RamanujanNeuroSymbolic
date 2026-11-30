# Literature review: the other notebook topics (1/E_6, fourth powers and 79, sequences, continued fractions, pi series, editions and errors)

Date of the searches: 2026-11-30. Status: AI-written review; no human has read it.
Nothing here is claimed to be new. A finite agreement is evidence, never a proof. Absence of a hit
in a search is not novelty.

Source tags: **[C]** = confirmed in this session (a page or search result was read in this session);
**[M]** = from memory (not re-checked here); **[R]** = already recorded in the repository documents,
not re-checked here.

## 1. How I searched (so absence can be judged)

- Repository documents read first: `docs/elenchus/lost_notebook/` `README.md`, `GOALS.md`,
  `IDENTIFICATIONS.md` (sections 11, 12, 17 to 20, the table of slips, "Not identified"),
  `MATHEMATICS.md` (3.6, 3.7, the pi-series paragraph, the Lean table), `IMPLICATIONS_MATH.md`,
  `SEQUENCES.md`, `oeis_lookups.json` (structure only). Pages 1 to 133 only; nothing from the
  Narosa volume beyond page 133 was read or transcribed.
- Web: 17 web searches and 14 page fetches (queries on: 1/E_6 and Bialek/Berndt/Yee/Bringmann-Kane;
  g(4) = 19 and 13792; Andrews-Berndt volumes; errors in the lost notebook; Ramanujan-type 1/pi
  series; Rogers-Ramanujan continued fraction; Lean formalizations). Only mathematical terms and
  public titles were sent. Search engine summaries are secondary: where a statement rests only on a
  summary I say so.
- OEIS: four exact-term queries sent (only integers): (a) `504,270648,144912096,77599626552`,
  (b) `1,504,270648,144912096` (same hit), (c) `79,159,239,319,399,479,559`, (d) the first 20
  coefficients of the hexagonal-lattice theta series. Sequence terms were recomputed in this session
  with exact integers (scratch scripts, python `Fraction`/integers, under 1 minute, single process).
- Not done: no paper PDF was read beyond the abstract level except as listed in section 7; Springer
  chapter lists of Parts II to IV were not retrieved (publisher pages refused or redirected); the
  Berndt-Rankin commentary and the Narosa facsimile were not opened.

## 2. Our findings in this area (repository side)

| ID | Finding (where) | Pages | Lean | Status in repo |
|---|---|---|---|---|
| F-E6a | Table p_0..p_12 of 1/E_6 (p_1 = 504, p_2 = 270648, ..., p_12 = 524663917940510191509934144603104) read equal to the exact coefficients (`p104-01`, `p126-01`, check C32) | 104, 126 | `e6InvCoeff_recurrence`, `e6InvCoeff_table`, `e6InvCoeff_twelve` in `dualscale/lean/DualScale/Elenchus/LostNotebook/FourthPowersAndE6.lean` | Layer-0 + Lean (finite) |
| F-E6b | Exponential series (1/2) C p_n = sum c_lambda(n) lambda^-4 e^{2 n pi/lambda}; constant 2/C = 0.94373 (`p097-03`, `p102-03`, `p124-02`) | 97, 102, 124 | none | matched to Hardy-Ramanujan 1918 (R) |
| F-E6c | Slip: third cosine written 2n pi/5, exact needs 4n pi/5 (`p097-03`, check B4); six-term sum for p_12 has two last-digit deviations that cancel (`p104-02`) | 97, 104, 126 | none | Layer-0 |
| F-E6d | Letter claim: with ~ n/((log n)^{3/2} sqrt(prod(1-p^-2))) terms the nearest integer is exact (`p097-05`, `p100-06`, proof `p101`) | 97 to 101 | none | "not identified" |
| F-E6e | 1/E_4 series (`p103`), E_2/E_6, E_2^2/E_6, vanishing for negative n (`p102-09` to `-11`) | 102, 103 | none | matched / attributed |
| F-4a | Sum of x^{m^2+mn+n^2} = 1 + 6(x/(1-x) - x^2/(1-x^2) + x^4/(1-x^4) - ...) (`p093-04`), 60 coefficients | 93 | none | Layer-0 |
| F-4b | mu^4 + nu^4 + (mu+nu)^4 = 2 (mu^2 + mu nu + nu^2)^2 (`p094-02`) | 94 | `fourth_powers_identity` | proved in Lean (any commutative ring) |
| F-4c | Even numbers need at most 18 fourth powers, odd at most 19; 78 = 4*2^4 + 14, 79 = 4*2^4 + 15 (`p095-03`, `-04`). Computed: 79, 159, 239, 319, 399, 479, 559 need exactly 19; none above 559 up to 200000 | 95 | `seventyNine_not_sum_18_fourth_powers`, `seventyEight_not_sum_le_17_fourth_powers` | Layer-0 + Lean (finite) |
| F-4d | "all numbers after a certain point are sums of 16 fourth powers" (`p095-05`); largest n needing more than 16 up to 200000 is 13792 (check F1) | 95 | none | Layer-0 |
| F-4e | Slip: T_12 in the asymptotic expansion, (13/48)^{s/2} and arctan(2/3) as read versus (5/24)^{s/2} and arctan(1/3) computed (`p094-09`) | 94 | none | open reading |
| F-S | 76 sequences from pages 1 to 88 looked up in the OEIS; 281 non-trivial sequences not looked up (`SEQUENCES.md`, `oeis_lookups.json`) | 1 to 88 | none | evidence only |
| F-CF | Rogers-Ramanujan continued fraction, coefficient table u_n, v_n, 5- and 2-dissections, other continued fractions (pages 36 to 56), page 45 three limit points | 36 to 56 | `rr_cf_6_matches_H_over_G_16`, `rr_cf_convergent_diff_vanishes_all_k`, `ono75CF_zero_bounds`, `cubic_cf_matches_eta_quotient_16` | attributed (R) |
| F-PI | Material tied to Ramanujan's 1914 pi paper (page 44 level-5 P, page 47 singular moduli); two rational brackets | 44, 47 | `ramanujan_S0_bracket_7_digits`, `ramanujan_S1_bracket_14_digits` | series itself not proved |
| F-ERR | 26 mismatches judged slips on the page, 9 open readings; list in the table of slips of `IDENTIFICATIONS.md` | various | none | see section 6 |

Recomputed in this session (exact, scratch script): the recurrence p_n = 504 sum_{k=1}^n sigma_5(k) p_{n-k}
reproduces p_0..p_12 above, including p_12; dynamic programming over fourth powers up to 200000 gives
the exact set {79, 159, 239, 319, 399, 479, 559} for "needs 19", maximum 19 overall, maximum 18 over even
numbers, and 13792 as the largest n <= 200000 needing more than 16; the Lambert series of F-4a agrees
with direct counting of (m,n) with m^2+mn+n^2 = k for k < 30 (all exact; finite agreement is evidence only).

## 3. Verdicts per finding

Key: (a) already in the literature, (b) transcription/reading difference, (c) apparently not covered.

| ID | Verdict | Source(s) and how confirmed |
|---|---|---|
| F-E6a | (a) | The values are the coefficients of 1/E_6. OEIS **A000706** "Expansion of modular function 1/E_3 (cf. A013973)", "convolution inverse of A013973" (E_6), reference Ramanujan, Collected Papers pp. 115-7 and Proc. Royal Soc. A 95 (1918) 144-155, the 1918 Hardy-Ramanujan-type paper listed as a link **[C]** (OEIS entry A000706 fetched; our exact terms 504, 270648, 144912096, 77599626552 returned only this entry). The Hardy-Ramanujan table of p_0..p_12 is printed in the 1918 paper **[R]** (IDENTIFICATIONS section 19, read there). Not a discovery. |
| F-E6b | (a) | Exact (not only asymptotic) formulas: Bialek PhD thesis (Illinois, 1995) and Berndt-Bialek-Yee, "Formulas of Ramanujan for the power series coefficients of certain quotients of Eisenstein series", IMRN 2002, no. 21, 1077-1109 **[C]** (search results; MR 1904462 given there); Berndt-Bialek, "On the power series coefficients of certain quotients of Eisenstein series", Trans. AMS 357 (2005), 4379-4412 **[C]** (search result, abstract-level); Bringmann-Kane, "Ramanujan and coefficients of meromorphic modular forms", arXiv:1603.07079 (23 March 2016; authors, title, date and the credit to Berndt-Bialek-Yee **[C]**; reference to pages 102-104 of the Narosa volume **[R]**, read in the arXiv text in an earlier session). A survey statement that "all of Ramanujan's formulas for the coefficients of quotients of Eisenstein series were established" in the two Berndt-Bialek(-Yee) papers is from the Berndt-Yee survey, seen only through a search summary **[C, secondary]**. The constant: OEIS A000706 comment "Ramanujan's asymptotic a(n) ~ c exp(2 pi n), c = 0.94373..., computed by V. Kotesovec (2015)" **[C]**. |
| F-E6c | (b) | The factor 4n pi/5 is the one in the printed 1918 paper **[R]**; the letter's 2n pi/5 is a slip in the letter or a reading difference. No source found noting it (search summaries only). Last-digit deviations in p_12: the printed 1918 paper has the same numbers **[R]**. |
| F-E6d | (c), with a caution | I found no statement of a theorem on the minimal number of terms. Berndt (Bhavanā 4(2), April 2020, "How much of Ramanujan's work has been lost?") quotes a Matlock House letter: "In one of my letters I wrote about the least number of terms which will give the nearest integer to the actual coefficient in the 1/g_3 problem", and says that letter "has not been preserved, or found yet" **[C]**. Our pages 97 to 101 may be that missing material or a draft of it (we date them before 28 June 1918 from `p113-03`). Berndt's statement and our placement may conflict; I could not resolve it without Berndt-Rankin or Andrews-Berndt. This is a point to check in [BerndtRankin1995], not a novelty claim. Whether the result was ever proved or disproved in print: not found (summary-level search only). |
| F-E6e | (a) | 1/E_4 and E_2/E_4 etc.: Bialek thesis; Berndt-Bialek-Yee 2002; Berndt-Bialek 2005; Bringmann-Kane 2016 (formula (1.3), (1.6), (1.7) read earlier **[R]**). The sign/factor discrepancy of E_2/E_6 in the arXiv display is open in the repository, see IDENTIFICATIONS section 19 **[R]**. |
| F-4a | (a) | The theta series of the hexagonal lattice A_2. OEIS **A004016** "Theta series of planar hexagonal lattice A_2" and A180318 "a(-q), a(q) a cubic AGM function" returned for terms 1,6,0,6,6,0,0,12,0,6,0,0,6,12,0,0,6,0,0,12 **[C]**. Borwein-Borwein "A cubic counterpart of Jacobi's identity and the AGM", Trans. AMS 323 (1991) **[R]** title confirmed earlier, not opened now. |
| F-4b | (a) | A polynomial identity (expand both sides); I verified it earlier with sympy **[R]** and it is proved in Lean. It is classical algebra: the identity behind "a^4 + b^4 + (a+b)^4 = 2(a^2+ab+b^2)^2" is elementary; I did not locate a first publication. **[M]** for "classical". |
| F-4c | (a) | OEIS **A046050** "Sum of 19 but no fewer nonzero fourth powers": 79,159,239,319,399,479,559 **[C]**, exactly our recomputed set. g(4) = 19: Balasubramanian, Deshouillers, Dress, announced 1986; full write-up Deshouillers-Dress, "Sums of 19 biquadrates: on the representation of large integers", Ann. Scuola Norm. Sup. Pisa (4) 19 (1992) 113-153 (numdam item ASNSP_1992_4_19_1_113_0) **[C]**; numerical companion Deshouillers-Dress, Math. Comp. 61 (1993), "Numerical results for sums of five and seven biquadrates and consequences for sums of 19 biquadrates" **[C]** (AMS page title seen). The data point "no other integer below 4100 needs 19" is attributed to Dickson, in a 1933 Bulletin AMS survey and a ProofWiki page **[C, secondary]**. So Ramanujan's two claims (18 for even, 19 for odd) are, in modern terms, g(4) = 19 plus the fact that no even number needs 19 (consistent with the seven exceptions being odd). The "no even number needs 19" part for all n rests on the theorem that exceptions are exactly A046050 (OEIS data, comment-level). |
| F-4d | (a) | Davenport (1939) G(4) = 16 (title/statement **[M]**; OEIS A133740 comment attributes G(4) = 16 to Davenport **[C, secondary]**). 13792: search results state it is the largest integer requiring 17 fourth powers and that every integer above 13792 is a sum of at most 16, via Deshouillers-Hennecart-Landreau (numerical, to about 10^245) and Deshouillers-Kawada-Wooley (large integers), "Sums of sixteen biquadrates", Mem. Soc. Math. France 100 (2005) **[C, secondary: summary; the exponent in one summary was garbled, so treat "10^245" as from memory]**. Our computed 13792 up to 200000 agrees. Ramanujan's "it may be likely" is therefore a theorem today. |
| F-4e | (c) as to the T_12 reading; (b) if it is a reading error | Not found. I searched for the letter's content (queries: Hardy letter, 1+2x+2x^16+2x^81, circle method, biquadrates) and got no hit on the letter itself; the commentary is in Berndt-Rankin 1995 (title, authors, publisher AMS/LMS confirmed **[C]**; content not seen). Absence here is a failure of access, not evidence. |
| F-S | (a) for the 76 matched ones; (c) not applicable for the 281 not looked up | See section 4. |
| F-CF | (a) | Berndt-Huang-Sohn-Son, "Some theorems on the Rogers-Ramanujan continued fraction in Ramanujan's lost notebook", Trans. AMS 352 (2000) **[C]** (title in search); Andrews-Berndt Part I, section "Two asymptotic formulas found on page 45 of Ramanujan's lost notebook" **[C]** (section title in the table of contents seen in search); survey Berndt-Rebak, "The Rogers-Ramanujan continued fraction", arXiv:2512.19952 (23 Dec 2025; Communications of KRIMS 1(2) 45-57, 2025) **[C]** (abstract fetched: Ramanujan's letters, notebooks and lost notebook as sources; no open-problem list). Details of p. 49/50 dissections: Andrews 1981 and Hirschhorn via [BaruahSarma2025] **[R]**. |
| F-PI | (a) | Ramanujan 1914, 17 series for 1/pi **[C]** (Zudilin abstract, Baruah-Berndt-Chan summary); first complete proofs by the Borweins 1987 ("not entirely proved until 1987" in the survey summary **[C, secondary]**). Our two Lean "brackets" are numerical statements, not the series. |
| F-ERR | see section 6 | |

## 4. Integer sequences and OEIS

| Item | Result | Source |
|---|---|---|
| 1/E_6 coefficients | A000706 (above). Same entry returned for the 4-term and the 12-term-prefix queries. | [C] |
| Hexagonal theta (our F-4a) | A004016 | [C] |
| Needs 19 fourth powers | A046050 | [C] |
| Fifth-order mock theta coefficients | In `oeis_lookups.json`: e.g. A279135 (Phi(q)), A259920, A259551 matched on 40 terms with signs | [R] (lookups made in an earlier session by `oeis_lookup.py`; not re-run) |
| Remaining 281 sequences | Not looked up (budget). Do not claim novelty. | [R] |
| Strategy risk | Lookups used |a_n| of 16 terms; shifted, bisected or multiple sequences can be missed ([R], `SEQUENCES.md` Limits). | [R] |

Verdict: every sequence in this area that I looked up in this session is in the OEIS. The prior (almost
everything is known) holds. A plausible but unperformed step: look up the 281 remaining ones with the
extended search (differences, bisections, q to -q), then read each OEIS entry's references before using
the word "new".

## 5. The editions of the lost notebook

| Item | Content | Source |
|---|---|---|
| Rediscovery | George Andrews, spring 1976, Wren Library, Trinity College Cambridge, among G. N. Watson's papers; the estate list: "A 139 page manuscript by S. Ramanujan on q-series" | [C] Wikipedia "Ramanujan's lost notebook" (secondary) |
| Facsimile | S. Ramanujan, *The Lost Notebook and Other Unpublished Papers*, Narosa (with Springer), published 22 December 1987 (cited as 1988), reprinted 2008. Wikipedia says the manuscript is "more than one hundred pages written on 138 sides" | [C] (secondary) |
| Andrews-Berndt | Part I 2005, Part II 2009, Part III 2012, Part IV 2013, Part V 2018, all Springer. Part III has ten chapters on ranks, cranks and p(n) (publisher summary). Part V (2018): mock theta functions of the Last Letter, mock theta conjectures, Euler products, the remaining continued fraction entries | [C] (Wikipedia; Illinois and Penn State record pages; Springer search snippets) |
| Eisenstein-series pages 102 to 104 and Hardy-Ramanujan sheets | Treated in the chapter "Formulas for the power series coefficients of certain quotients of Eisenstein series" of Part II (chapter title as recorded in `IDENTIFICATIONS.md`) | [R] title only; I could not confirm which volume's chapter numbering |
| Errors found by readers: pages 335-336 | Two identities on page 336 are incorrect because they rely on divergent series; a corrected version of one is proved; page 335 has two formulas with doubly infinite Bessel series, studied by Berndt-Dixit-Roy-Zaharescu, "New pathways and connections in Number Theory and Analysis motivated by two incorrect claims of Ramanujan", arXiv:1608.03670 (12 Aug 2016), Adv. Math. (to appear at the time of the arXiv listing) | [C] (abstract) |
| Errors: crank page | misprint in the coefficient of q^21 (our `p058-18`), missed n = 214 (our `p061-03`) | [R] Berndt-Chan-Chan-Liaw 2005b and Saikia 2015, as read earlier |
| Complete errata list | Not found. A search for an erratum list of Parts I to V returned none; the authors may hold one in print or on a web page that I did not reach. Absence is not proof that none exists | [C] (negative search) |

Note on scope: the Narosa volume page numbers 332 to 336 of the 2016 paper are not pages of our 133-page
transcription (our numbering is the manuscript page index of the lost notebook plus letters). I do not
know how the numbering maps; **[M]** assumption: those pages are later pages of the same volume. Our
work does not cover them.

## 6. Which of our "slips on the page" are already noted by readers

From the repository table (not re-checked): recorded in the literature in general terms are `p058-18`,
`p061-03` (exactly), `p099-03`/`p100-01` (by Ramanujan himself, `p113-03`), `p097-03` and `p104-02`
(printed 1918 paper agrees with the corrected form or with the page). For the rest of the 26 slips
the repository says "not known to me". This session's searches did not find a catalogue of misprints for
pages 1 to 133; this does not show they are unreported, because the Andrews-Berndt commentary was not
accessible. Class (b) (transcription/reading difference) therefore cannot be separated from class (c)
without opening Parts I to V and Berndt-Rankin. I do not claim any of the slips is new.

## 7. Open problems and recent results (2015 to 2026) our tools could touch

| Topic | Recent result or open point | Source | What our tools could do (plausible, not promised) |
|---|---|---|---|
| Exact formulas for meromorphic modular forms | Bringmann-Kane 2016 (arXiv:1603.07079): general treatment of Ramanujan's pages 102-104 and others | [C] | Exact-rational check of p_n against the series with certified error bounds (mpmath interval arithmetic) for n up to about 100; Lean statement for finite n of "nearest integer after K terms" |
| Minimal number of terms for the nearest integer (F-E6d) | Claim in a lost letter (Berndt 2020, Bhavana); I found no theorem | [C] | Exact computation of the least K(n) for n <= several hundred, compare with the shape n/((log n)^{3/2} ...) of `p097-05`/`p100-06`; the data are a finite test, not a proof. High chance it is known or false as stated: the prior says be sceptical |
| Mock theta coefficients | Andersen-Anderson, "Transcendental formulas for the coefficients of Ramanujan's mock theta functions", arXiv:2509.02777 (2 Sept 2025): exact formulas for all seventeen functions of the Last Letter, building on Andrews' 1964 conjecture for f(q), proved by Bringmann-Ono | [C] | Exact check of the fifth-order functions of pages 19, 23, 79 against partial sums of such formulas |
| Rogers-Ramanujan continued fraction | Berndt-Rebak survey 2025 (arXiv:2512.19952); Baruah-Talukdar, modular identities, arXiv:2410.17110 (Oct 2024) | [C] (search results; abstracts) | Finite-order verification of modular identities (exact series, Lean `norm_num` to order 16 or more) |
| Ramanujan-type 1/pi series | Zudilin survey arXiv:0712.1332 (2007-08), mentions generalisations not yet proven; Baruah-Berndt-Chan, Amer. Math. Monthly 116 (2009) 567-587; Guillera-Zudilin "The art of translation", arXiv:1302.0548; arXiv:1807.07394 "A method for proving Ramanujan series for 1/pi" (title seen); arXiv:2104.12412 "On the elegance of Ramanujan's series for pi" (title seen) | [C] (titles/abstracts, secondary) | Exact rational summation with certified tails to test candidate parameters; a Lean statement of one series needs analytic work beyond `norm_num`. Series discovery is dominated by computer algebra communities (Zudilin, Guillera, Almkvist and others **[M]**) so novelty is unlikely from a small search |
| Waring for fourth powers | g(4) = 19 settled (1986/1992); G(4) = 16, with 13792 the last exception below huge bounds | [C] | Extend the exact DP table beyond 200000 (cheap) and prove in Lean the "needs 19" set below a bound by finite decision; no new theorem expected |
| Lean formalisations nearby | One search (Lean 4, Ramanujan topics) found Ramanujan-Nagell (arXiv:2604.09808) and tau-function projects; none for Rogers-Ramanujan or 1/E_6 | [C] (one search only) | Our Lean files for RR coefficients and 1/E_6 table may be uncommon, but one search cannot establish that |

## 8. Honest summary

- Every integer sequence and every formula in this area that I could check against a source is already in the
  literature (1/E_6: Hardy-Ramanujan 1918, Bialek, Berndt-Bialek-Yee, Bringmann-Kane; theta series: A004016;
  19 fourth powers: A046050 and the Balasubramanian-Deshouillers-Dress theorem).
- Ramanujan's claims on 18/19 and on 16 fourth powers are theorems now; our finite computations agree.
- The only items I could not place are the minimal-term claim (`p097-05`, `p100-06`), the T_12 slip, and the
  unlooked-up sequences. For the first, Berndt (2020) says the letter on it is lost, which may conflict with
  our dating; this needs a reading of Berndt-Rankin.
- Nothing here relates to physics, and nothing is claimed beyond mathematics.
