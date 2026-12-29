# Prior art for the 3-dissection of the Rogers-Ramanujan continued fraction (round 13)

Searched on 2026-12-29, before the statements of round 13 were fixed. A search that finds nothing is not a proof
of novelty: MathSciNet was not searched, and the books of Andrews-Berndt (Lost Notebook I) and Hirschhorn (The
Power of q) were not opened.

## Databases queried by `scripts/prior_art.py` (raw hits in this folder)

| file | database | query | hits |
|---|---|---|---|
| `oeis_u_m3_r0.json` ... `oeis_inv_u_m3_r2.json` | OEIS | first 15 non-zero-led terms of each of the six components of the 3-dissections of u and 1/u | 0 for each |
| `zb_dissection_rr_cf.json` | zbMATH Open | dissection Ramanujan continued fraction | 17 |
| `zb_3dissection_rr.json` | zbMATH Open | 3-dissection Rogers-Ramanujan | 1 (Cao 2010, Somos' dissection identities: about (q;q), (q;q)^3, (q;q)(q^2;q^2)) |
| `zb_trisection_rr.json` | zbMATH Open | trisection Rogers-Ramanujan | 1 (Chu and Wang 2008, multisection of triple products) |
| `zb_multisection_rr_cf.json` | zbMATH Open | multisection continued fraction Rogers-Ramanujan | 1 |

The OEIS does have u itself (A007325) and its comments give a level-3 modular equation (Somos), not the
3-dissection.

## Papers read (alphaXiv full text or the authors' pdf)

| paper | what it has | 3-dissection of R(q)? |
|---|---|---|
| Berndt and Rebak, The Rogers-Ramanujan continued fraction (survey, arXiv:2512.19952) | values, modular equations, R(q) and R(q^3) | no |
| Chern and Tang, The Rogers-Ramanujan continued fraction and related eta-quotient representations (Bull. Aust. Math. Soc. 2021) | Q(alpha, beta) in K0(15), from R(q) and R(q^3); 5-dissections | no (but the level-15 tools) |
| McLaughlin, m-dissections of some infinite products (Ramanujan J. 2021) | m-dissections of R_(m,t) for m prime to 6; Hirschhorn's 5-dissections of R(q) | no: m = 3 is outside the theorem |
| Hirschhorn and Roselin, 2-, 3-, 4-, 6-dissections of the cubic continued fraction (2010) | the cubic case; quotes Ramanujan's 2-dissections of R(q); cites Hirschhorn 1998 (5-dissection) and Lewis-Liu 2000 (4-dissection) | no |
| Somos, A multisection of q-series (essay, csuohio.edu) | 5-section of (q;q) and R(q^5); trisection of (q;q) | no |
| Chaudhary, Chaudhary and Choi (Appl. Math. Sci. 2016) | 3-dissection of 1/((q;q)(q^2;q^2)) with R(q^12) | no |

## Conclusion of the search

The 2-, 4- and 5-dissections of R(q) and its reciprocal are known (Ramanujan, Andrews 1981, Hirschhorn 1998 and
2011, Lewis and Liu 2000). No 3-dissection of R(q) was located. The components that round 12 found as products of
period 15 stay OPEN, with this search recorded.
