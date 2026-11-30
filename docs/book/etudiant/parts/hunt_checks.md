# Fact sources for the Interlude "Treasure Hunt of the Lost Notebook" (hunt_en.md / hunt_fr.md)

Paths relative to the repository root. NB = `docs/elenchus/lost_notebook`. LEAN = `dualscale/lean/DualScale`.
Web: confirmed in this session by web search (public titles only). Readings of the manuscripts are by AI agents; no human has read them.

## Web-confirmed (external)
| Statement | Source |
|---|---|
| Andrews found the manuscript in spring 1976 in the Wren Library, Trinity College, Cambridge, in Watson's papers; a Springer description speaks of 138 pages; papers came via Rankin; accounts of the route vary | web search: Wikipedia "Ramanujan's lost notebook"; Springer description of Andrews-Berndt "Ramanujan's Lost Notebook" (search result summary, pages not read in full) |
| Narosa 1988 facsimile "The Lost Notebook and Other Unpublished Papers"; Andrews-Berndt multi-volume commentary (Springer) | same search |
| Andrews and Garvan, "Dyson's crank of a partition", Bull. AMS 18 (1988) 167-171 | web search (AMS record) |
| Garvan, "The crank of partitions mod 8, 9 and 10", Trans. AMS 322 (1990) | web search (AMS record) |
| Hickerson, Inventiones Math. 94 (1988) 639-660, proof of the (fifth order) mock theta conjectures | web search (Numdam/mathdoc record; later papers) |
| Zwegers, thesis "Mock theta functions", Utrecht, defended 30 Oct 2002, supervisor Zagier; arXiv 0807.4834 | web search |
| Folsom 2008 gave another proof (Maass forms) | web search (Folsom PAMS paper listed); in NB/IMPLICATIONS_MATH.md section 3 |
| Eguchi, Ooguri, Tachikawa 2010 (arXiv 1004.0956; Experimental Math. 20 (2011)): K3 elliptic genus and M24 dimensions | web search |
| Gannon, "Much ado about Mathieu", arXiv 1211.5531 (Nov 2012); other sources credit Gannon with the M24-module result. The repository bib dates it 2016 (journal); I wrote "preprint 2012" | web search; NB/IMPLICATIONS_PHYSICS.md section 2 ([Gannon2016]) |
| Dabholkar, Murthy, Zagier, "Quantum black holes, wall crossing and mock modular forms", arXiv 1208.4074: single-centred degeneracies = coefficients of mock Jacobi forms; framework includes Ramanujan's mock theta functions, Hurwitz-Kronecker class numbers, Mathieu/umbral moonshine | web search |
| Dyson 1944 crank idea (Eureka) | NB/IDENTIFICATIONS.md method paragraph ([Dyson1944] confirmed by web search there); not re-confirmed here |
| "written in the last year of his life after return to India" | quoted from memory (standard account); flagged in the text |
| Zagier 2009 "harmonic Maass form"; Bringmann-Ono 2006 (Inventiones) exact formula for f(q); Hardy-Ramanujan 1918 (Proc. LMS); Berndt-Bialek-Yee 2002; Baxter 1980; Bringmann-Ono statements | NB/IMPLICATIONS_MATH.md section 3, IMPLICATIONS_PHYSICS.md; bib keys in `dualscale/refs/bib/dualscale.bib`; the texts were not opened (quoted from the repository files, not re-confirmed on the web) |
| Hard hexagon critical activity (11+5 sqrt5)/2 | NB/IMPLICATIONS_PHYSICS.md section 7 table ([Baxter1980]); not re-confirmed on the web |
| 79 = 4*2^4 + 15*1^4 is a sum of 19 fourth powers | arithmetic: 64+15 = 79 |

## Ledger counts
| Statement | Source |
|---|---|
| 133 pages; 812 verified / 35 mismatch / 667 not checked = 1514 rows | NB/LEDGER_SUMMARY.md line 8; NB/LEDGER_SUMMARY.json `rows` |
| second reader: agree 1413, corrected 68, added 23, disputed 10 | NB/LEDGER_SUMMARY.json `second_reader` |
| q_series: 497 / 20 / 102 | NB/LEDGER_SUMMARY.json `by_kind` |
| 26 of 35 mismatches judged slips, 9 open | NB/MATHEMATICS.md section 7 item 3; book Appendix F.1 |
| pages 91, 92, 133 printed, not manuscript | NB/MATHEMATICS.md section 7 item 4 |
| 40 coherence tests, 40 PASS, 4 negative controls rejected; independent support of u98, v94, a3 of p58, denominators of p53 | NB/MATHEMATICS.md section 4 and section 7 item 3 |
| 29 OEIS matches among 76 lookups | NB/SEQUENCES.md; NB/IMPLICATIONS_PHYSICS.md section 7 |
| 8 letter pages; no human has read the readings | NB/README.md "Limits"; NB/IMPLICATIONS_PHYSICS.md header |
| "complete" means every family placed; four engines (Jacobi triple product, quintuple product, Heine/Bailey, modular transformation and what fails) | NB/MATHEMATICS.md intro and sections 2.1-2.4 |
| unplaced tables: pages 65-68, 72, 73, 83, 84, 86; seventh order not shown | NB/MATHEMATICS.md section 7 items 4 and 6 |
| matched / attributed / from memory vocabulary | NB/IDENTIFICATIONS.md "Status of a family" |

## Chests
| Chest | Statement | Source |
|---|---|---|
| 1 | page 58 expands the crank product to q^21, a_k = x^k + x^-k, a_i a_j = a_{i+j} + a_{|i-j|} | NB/IDENTIFICATIONS.md section 1; book Appendix F.3 |
| 1 | `crank_1`..`crank_21`, `crank_21_inked_false`, `crank_at_one`, `crank_logDeriv` | LEAN/Elenchus/LostNotebook/CrankCoefficients.lean |
| 1 | fifth factor inked (a5+a4+a2+a1+1), a3 missing; constant terms 44 and 48 | NB/LEDGER_SUMMARY.md `p058-18`; book Appendix F.3 |
| 2 | nine lists, counts 47/27/27/22/23/17+2/26/26/2; 214 missing; struck 115,123,139,155 and 17,23 are correct; computed to n=320; published study to n=500 | NB/IDENTIFICATIONS.md section 1 table; LEDGER_SUMMARY.md `p061-03`, `-05`, `-08` |
| 3 | u98 inked -59 vs -58; v94 inked -123 vs -137; only differing cells; `rrU_table`, `rrV_table`, `rrU_inked_iff`, `rrV_inked_iff` | LEDGER_SUMMARY.md `p049-05`, `p049-06`; LEAN/Elenchus/LostNotebook/RRFractionCoefficients.lean |
| 4 | `rogers_ramanujan_one/two`, `qb_thm`, `L0_eq_Fa`, `L1_eq_Fa`, `jtp_fin`, `card_mod5_eq_sum_card_le`, `coeff_RR1prod`; about 1700 lines; not imported by DualScale.lean; not proved: differences >= 2, analytic form | LEAN/Elenchus/LostNotebook/RogersRamanujan.lean; book Appendix F.2, G.4 |
| 4 | B, C of page 20 equal f(-q^5)G, f(-q^5)H | NB/MATHEMATICS.md section 1.1 |
| 5 | p019-05 statement and Phi; equation (0.1) of Hickerson-Mortenson 2014; 60 terms | NB/IDENTIFICATIONS.md section 4; NB/IMPLICATIONS_PHYSICS.md section 2 |
| 5 | `p019_03/04/05/06_mod_q60`, `p060_03_id_mod_q60` | LEAN/Elenchus/LostNotebook/MockThetaOrder5.lean |
| 5 | mock theta conjectures equivalent (Andrews-Garvan 1989), proved Hickerson, Folsom | NB/IMPLICATIONS_MATH.md section 3 |
| 5 | phi names different functions (p013, p009, p018, p020) | NB/MATHEMATICS.md section 1.2 |
| 6 | f(q) of p129-02, relations p130-08/09, growth law p130-02, -18520 vs -18532.89 (n=100), -2660008 vs -2660175.04 (n=200) | NB/IMPLICATIONS_PHYSICS.md section 2 |
| 6 | `mock3_f_plus_4psi_neg_eq_eta_16`, `mock3_2phi_neg_minus_f_eq_eta_16`, `mock5_chi0_eq_2F0_sub_phi0_neg_16`, `mock6_phi_psi_rho_sigma_exact_16`, `mock7_F0_F1_F2_exact_16` | LEAN/Discovery/RamanujanElenchusCanon.lean, RamanujanHorizon2Core.lean; NB/MATHEMATICS.md section 6 |
| 6 | Alexis box (new kind of functions, no proof of what they were) | general statement; Zwegers 2002 above |
| 7 | p104-01 values p0=1, p1=504, p2=270648 (arithmetic: 504*504+504*33), p12 = 524663917940510191509934144603104; two faint digit groups; six-term addition | NB/IMPLICATIONS_MATH.md "Letters and loose sheets"; MATHEMATICS.md section 6 |
| 7 | `e6InvCoeff_recurrence`, `_table`, `_twelve` | LEAN/Elenchus/LostNotebook/FourthPowersAndE6.lean |
| 8 | pages 93-96, identity p094-02, T12 mismatch ((13/48)^{s/2} vs (5/24)^{s/2}) | NB/IMPLICATIONS_MATH.md "Letter on sums of fourth powers" |
| 8 | `fourth_powers_identity`, `seventyNine_not_sum_18_fourth_powers`, `seventyEight_not_sum_le_17_fourth_powers` | LEAN/Elenchus/LostNotebook/FourthPowersAndE6.lean; MATHEMATICS.md section 6 |
| 9 | 506 legible cells; 27 legible of 250 on p89; p88 column transcribed with table in view | NB/IMPLICATIONS_MATH.md "Residue tables"; book Appendix F.2, F.4 |
| 9 | `page87_cells`, `page88_cells`, `page89_cells`, `lostNotebook_partition_residues_card`, `ramanujan_mod{5,7,11}_upto250`, `ramanujan_mod5_of_euler_jacobi` | LEAN/Elenchus/LostNotebook/PartitionResidues.lean, PartitionMod5.lean |
| 10 | letters re-read; p75 item (4) leading coeff 2; item (2) bounds, x=1..1000; four false items (p73 (7), (8), p70/71 III(3), p75 (7)) | book Appendix F.1 |
| 10 | `ono75_item2_case_one..six`, `ono75_item7_nearest_integer_literal_false`, `ramanujan73_item8_literal_false` | LEAN/Elenchus/Candidates/RamanujanOno75.lean, RamanujanOno73.lean |

## Section 4 (implications)
| Statement | Source |
|---|---|
| Cardy c=1 exponent = Hardy-Ramanujan exponent; `cardy_c1_eq_hardy_ramanujan` | LEAN/Physics/RamanujanBridge.lean; NB/IMPLICATIONS_PHYSICS.md section 7 |
| Quarter-BPS degeneracies; mock Jacobi forms; not Ramanujan's series; Q30, Q42 "essentially equal" to order 5 and 7 functions, match with ledger not computed | NB/IMPLICATIONS_PHYSICS.md section 2 ([DMZ2012]); web check of the DMZ abstract |
| Moonshine; umbral proposals H^(3)_{2B,1} = -2 q^{-1/12} f(q^2) etc. are conjectural | NB/IMPLICATIONS_PHYSICS.md section 3 ("Moonshine") |
| Hard hexagons | NB/IMPLICATIONS_PHYSICS.md section 4 and 7 |
| Not claimed: Ramanujan anticipating physics; astrophysical black hole counting; string theory unconfirmed | NB/IMPLICATIONS_PHYSICS.md "What is not claimed" and header |
