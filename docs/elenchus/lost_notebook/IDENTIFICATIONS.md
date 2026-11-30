# Lost notebook, pages 1 to 133: identifications in the published literature

Scope: manuscript pages 001 to 133, all the pages that the loop transcribed. Sections 1 to 15
(pages 1 to 88) were written first; sections 16 to 27 (pages 89 to 133), the new rows of the table
of slips and the new items of the list "Not identified" were added on 2026-11-30 and are marked
as such. Citations in square brackets resolve in `dualscale/refs/bib/dualscale.bib`.

## Method and what the words mean

Starting points were the remarks "identification from memory" left by the readers in
`ledger/pNNN.json`. For each family the sources were looked up online. Bibliographic data
(authors, title, journal, volume, pages, year) were confirmed with the Crossref record of each
item, except [Dyson1944] and [Zagier2009] (confirmed by a web search: Eureka table of contents,
Numdam) and [Berndt1998Remaining], [Saikia2015] (read directly). The chapter titles of
Andrews and Berndt's five volumes come from the Crossref chapter records; the section titles
quoted for Parts I and III come from the publisher's reading samples (front matter, table of
contents, first pages of the first chapters).

Texts actually opened and read (formulas visible): [BCCL2005b] (complete), the first eleven pages
of [BCCL2005], [Saikia2015], [HickersonMortenson2014] (arXiv version), [Berndt1998Remaining],
the reading samples of [AndrewsBerndtI] and [AndrewsBerndtIII], the introduction of
[BaruahSarma2025] (arXiv version). Nothing else was opened: for every other source only the
title, the abstract when Crossref has one, or a chapter or section title was seen.

Status of a family:

- **matched**: a formula was read in a source and compared with the transcribed entry, by
  algebra or by an exact computation with `tools/lost_notebook/qcheck.py` (60 coefficients;
  scripts `src_checks.py`, `s12.py` in the scratch directory of this run, not kept in the
  repository). A match says that the page and the source state the same thing. It is not a proof,
  and the proofs are in the sources, not here.
- **attributed**: a source on exactly this topic was found and confirmed, its formula was not
  compared (text not accessible).
- **from memory only**: no source was opened; the name is the reader's or mine.

Page numbers of the lost notebook given by a source ("p. 48", "pp. 18, 20") are quoted only
where I read them in the source. Novelty is never claimed: where it is said below that a slip
"is not known to me to have been noted", this is a statement about what I could read, nothing
more. Most of the Andrews and Berndt commentary was not accessible.

### Method for pages 89 to 133 (added 2026-11-30)

The starting points were again the remarks "identification from memory" in `ledger/p089.json`
to `ledger/p133.json`; every entry discussed below was read in its `pages/pNNN.md` and in the
ledger, and the formulas are quoted from there. Bibliographic data of every key added for these
pages were confirmed with the Crossref record of the item ([Bialek1995]: the record of the
university repository). Crossref dates the issue of [Hurwitz1899] June 1898; the volume is cited
with the year 1899.

Texts actually opened and read (formulas visible): [HardyRamanujan1918Modular], complete, in an
online transcription of Ramanujan's Collected Papers (paper 37), not in the journal;
[BringmannKane2017], introduction, section 2 and the list of references, in the HTML rendering
of the arXiv version 1603.07079 (the journal version was not read); the abstracts of [Bialek1995]
and [BerndtYee2002Survey]. Not opened: [BBY2002], [BerndtBialek2005], [BerndtRankin1995], the
two chapters of [AndrewsBerndtII] on quotients of Eisenstein series (their titles come from the
Crossref chapter records), and every other key first cited in sections 16 to 27. For these only
the title or a quotation in a text that I read was seen, and the sections say so.

The words matched, attributed and from memory only keep the meaning given above. Computations
made for sections 16 to 27 are in `tools/lost_notebook/identifications_p089_133.py` (17 checks,
labels A1 to F2), which is kept in the repository; the others are ledger entries. In the table
of slips, "the page as read" means: as read by two AI readers from the facsimile; no human has
confirmed the readings, and a discrepancy can be a misreading.

## 1. Crank generating function: coefficients, factors, classification tables

Pages and entries: 58 (`p058-01` to `-18`), 59 (`p059-01` to `-21`), 61 (`p061-01` to `-09`);
related scratch on 83 to 85 (`p083-06b`, `p085-03b`).

What the entries say: page 58 is the expansion of
prod (1-q^k)/((1-xq^k)(1-q^k/x)) = sum lambda_n q^n up to q^21 with a_k = x^k + x^{-k};
page 59 lists small factors of lambda_13 .. lambda_26 and holds two unsigned expressions;
page 61 has nine lists of integers n.

Sources: [BCCL2005b] (sections "Entries on pages 58 and 59" and "Congruences for the
coefficients lambda_n on pages 179 and 180"), [BCCL2005], [BCCL2010], [Saikia2015] (survey of
the former), [AndrewsBerndtIII] chapter 4 "Ranks and Cranks, Part III" (sections 4.2 "Key
formulas on page 59", 4.4 "Further entries on pages 58 and 59", 4.5 "Congruences for the
coefficients lambda_n on pages 179 and 180"; titles only). The crank itself:
[AndrewsGarvan1988], [Garvan1988], [Dyson1944].

Status: **matched**, in the following precise sense.

- Page 58. [BCCL2005b] states that Ramanujan "has written out the first 21 coefficients in the
  power series representation of the crank" with a_n = a^n + a^{-n}: this is the identification
  made by computation in `p058-01`.
- Page 59, quotient. [BCCL2005] Theorem 1.3 ("On p. 59 ... a quotient of two power series,
  with the highest power of the numerator being q^21 and the highest power of the denominator
  being q^22. Underneath he records another power series with the highest power being q^5.
  Although not claimed by Ramanujan, the two expressions are equal"): with A_n = a^n + a^{-n},
  (q;q)_inf/((aq;q)_inf (q/a;q)_inf) = {1 - sum_{m>=1,n>=0} (-1)^m q^{m(m+1)/2+mn} (A_{n+1} - A_n)}/(q;q)_inf.
  This is `p059-18` followed by `p059-19`. Recomputed here from the source's formula at
  a = 2 and a = -3/2: 60 coefficients agree. Note A_0 = 2, which is the "2 written over a 1"
  that the readers saw in `p059-18`.
- Page 59, bilateral series. [Saikia2015] (2.19), (2.20) and Theorem 2.12 (attributed there to
  Berndt, Chan, Chan and Liaw) give S_1 = 1/(1+a) + sum_{n>=1} (-1)^n q^{n(n+1)/2} {1/(1+aq^n) + 1/(a+q^n)}
  and S_2 = 1 + sum_{m>=1,n>=0} (-1)^{m+n} q^{m(m+1)/2+nm} (a_{n+1} + a_n), with
  (1+a) S_1 = S_2 = F_{-a}(q). These are `p059-16` and `p059-17`. See section "slips" for a_0.
- Page 59, margin (`p059-15`). [BCCL2005b]: "To the left of each n, 15 <= n <= 26, are the
  unexplained numbers 16 x 16, undecipherable, 27 x 27, -25, 49, -7.19, 9, -7, -9, -11.15, -11,
  and -4". Our reading: 16 [struck: x 11], -23, 27 [struck: x 1?], -25, 49, -7.19, 9, -7, -9,
  -11.15, -11, -4. Nine of the twelve agree outright; the first three differ (struck multipliers,
  and -23 where the source has "undecipherable"). The source also calls them unexplained.
- Page 61. [BCCL2005b]: "On page 61 ... he offers rougher drafts of nine of the ten tables;
  Table 6 is missing". The nine lists of `p061-01` to `-09` correspond to Tables 1, 2, 3, 4, 5,
  8, 9, 7, 10 in that order, and the congruence attached to each list by our computation is the
  one in the source (lambda_n = 0, 1, -1, a-1+1/a, -(a-1+1/a) modulo a_2; 0, 1, -1 modulo
  a_1 - 1; 0 modulo a_1 + 1). The numbers of the tables are not legible in my copy of the source,
  so the comparison is on the counts and on the values the text names:

  | Source table | Count in the source | Ledger entry | Count on page 61 |
  |---|---|---|---|
  | 1: 0 mod a_2 | 47 | `p061-01` | 47 |
  | 2: 1 mod a_2 | 27 | `p061-02` | 27 |
  | 3: -1 mod a_2 | 27 ("not 26": "Ramanujan missed one value, namely, n = 214") | `p061-03` | 26, and 214 is the missing one |
  | 4: a-1+1/a mod a_2 | 22 | `p061-04` | 22 |
  | 5: -(a-1+1/a) mod a_2 | 23 | `p061-05` | 19 left standing + 4 struck (115, 123, 139, 155) = 23 |
  | 7: 0 mod a-1+1/a | 19 | `p061-08` | 17 left standing + 2 struck (17, 23) = 19 |
  | 8: 1 mod a-1+1/a | 26 | `p061-06` | 26 |
  | 9: -1 mod a-1+1/a | 26 | `p061-07` | 26 |
  | 10: 0 mod a+1+1/a | 2: "14, 17" | `p061-09` | 14, 17 |

  The source computed lambda_n up to n = 500 and states that none of the completeness claims is
  proved; the ledger computed to n = 320.

Open questions: the source's description of pages 179 to 181 (the final tables, and the
factorisations by rho-factors on page 181) will have to be compared when those pages are
transcribed. Whether [AndrewsBerndtIII] comments on the numbers struck out on page 61 is not
known to me.

## 2. Dissections of the crank generating function (5, 7, 11) and pages 63, 64

Pages and entries: 18 and 20 (`p018-04`, `p020-03`), 70 (`p070-02a` to `-11a`), 71
(`p071-18c` to `-23d`), 63 (`p063-02`), 64 (`p064-07`).

What the entries say: F(q^{1/5}) = A - 4 q^{1/5} cos^2(2n pi/5) B + 2 q^{2/5} cos(4n pi/5) C - 2 q^{3/5} cos(2n pi/5) D;
on page 71 six quotients such as (7)/(1,6), on page 70 ten quotients to the modulus 11, each
with an integer beside it.

Sources: [AndrewsBerndtIII] Entry 2.1.1 "(pp. 18, 20)", read in the sample; [Garvan1988]
(first proofs of the 5-, 7- and 11-dissections, according to [BCCL2005]); [BCCL2005],
[BCCL2005b] Theorems 3.1, 4.1, 4.2; [AndrewsBerndtIII] chapter 3 "Ranks and Cranks, Part II"
and section 4.7 "Series on pages 63 and 64 related to cranks" (titles only).

Status:

- 5-dissection, pages 18 and 20: **matched** by algebra with [AndrewsBerndtIII] (2.1.6) to
  (2.1.12): F_5(q) = A(q^5) - (z+1/z)^2 q B(q^5) + (z^2+1/z^2) q^2 C(q^5) - (z+1/z) q^3 D(q^5),
  A = (q^5;q^5) G^2/H, B = (q^5;q^5) G, C = (q^5;q^5) H, D = (q^5;q^5) H^2/G; with
  z = exp(2 pi i n/5) the multipliers are those of `p020-03`.
- 7-dissection, page 71: **matched** by algebra with [BCCL2005b] Theorem 4.1, which states
  F_a(q) = (1/f(-q^7)) { f^2(-q^21,-q^28) + (A_1 - 1) q f(-q^14,-q^35) f(-q^21,-q^28)
  + A_2 q^2 f^2(-q^14,-q^35) + (A_3 + 1) q^3 f(-q^7,-q^42) f(-q^21,-q^28)
  - A_1 q^4 f(-q^7,-q^42) f(-q^14,-q^35) - (A_2 + 1) q^6 f^2(-q^7,-q^42) } modulo S_3.
  In the notation of the page ((7) = (q^7;q^7)_inf, (a,7-a) = (q^a;q^7)_inf (q^{7-a};q^7)_inf)
  the six quotients are (3,4)(7)/((1,6)(2,5)), (7)/(1,6), (2,5)(7)/((1,6)(3,4)), (7)/(2,5),
  (7)/(3,4), (1,6)(7)/((2,5)(3,4)), and the six multipliers agree with those found by
  computation in `p071-18c` to `-23c` (at a seventh root of unity -(A_2+1) = A_1 + A_3). The
  source says the six quotients "are found on the bottom of page 71 (written upside down)".
- 11-dissection, page 70: **attributed** ([Garvan1988] Theorem 6.7 and [BCCL2005b] Theorem 4.2,
  which says the quotients appear "on page 70"). The formula of Theorem 4.2 is garbled in my
  copy and was not compared.
- Pages 63 and 64: **attributed** on the strength of the section title of [AndrewsBerndtIII]
  4.7 only.

Open questions: the integers written beside each quotient (1, 1, 2, 3, 5, 4 on page 71; p(r)
modulo 7 and modulo 11 according to the checks `p071-18d` etc.) are not mentioned in what I
read of the sources.

## 3. Rank generating function at fifth roots of unity, and the functions phi, psi

Pages and entries: 18 (`p018-04`), 20 (`p020-04` and following), 23, 74 to 77, 80
(`p080-05` to `-10`), 85 (`p085-01b`).

What the entries say: with f(q) = sum q^{n^2}/((zq;q)_n (q/z;q)_n), z a fifth root of unity,
the part of f in exponents 0 mod 5 is A(q) - 4 sin^2(n pi/5) phi(q),
phi(q) = -1 + sum q^{5n^2}/((q;q^5)_{n+1} (q^4;q^5)_n); on pages 74 to 80 the same series with
z + 1/z = -(sqrt5+1)/2 is written sum a_n q^n and its components a_{5m+j} are sought.

Sources: [AndrewsBerndtIII] Entry 2.1.2 "(p. 20)" and Entry 2.1.3 "(p. 184)", read in the
sample; proofs and history in [AndrewsBerndtIII] chapter 2, [AtkinSwinnertonDyer1954],
[Dyson1944], [Garvan1988].

Status: **matched**.

- `p020-04` is the q^0 component of [AndrewsBerndtIII] (2.1.17),
  f_5(q) = A(q^5) + (z + 1/z - 2) phi(q^5) + q B(q^5) + (z + 1/z) q^2 C(q^5) - (z + 1/z) q^3 D(q^5) - (z^2 + 1/z^2 - 2) psi(q^5)/q^5,
  since z + 1/z - 2 = -4 sin^2(n pi/5); phi and psi are defined there exactly as in the ledger
  (with the -1).
- `p080-07`, `p080-08` and the vanishing of a_{5m+4} are [AndrewsBerndtIII] (2.1.21) to
  (2.1.23): lambda_{5n+1} -> (q^5;q^5) G, lambda_{5n+2} -> -((sqrt5+1)/2) (q^5;q^5) H,
  lambda_{5n-1} = 0. Recomputed from the source's definition (2.1.20): 31 coefficients of each.
  The source locates this on page 184, so pages 74 to 80 appear to be the working behind an
  entry that is stated later in the manuscript; the sample does not mention pages 74 to 80.

Open questions: the component a_{5m+3}, left blank on page 80 and worked out on pages 74 and 75
(`p074-12b`, `p075-14`), follows from (2.1.17) but I did not find it stated as an entry.

## 4. Fifth order mock theta functions and the mock theta conjectures

Pages and entries: 19 (`p019-01` to `-06`), 21 to 23 (`p023-09`), 60 (`p060-03-id`,
`p060-11`), 62 (`p062-01`), 74 (`p074-06`), 77 (`p077-08`), 79 (`p079-01b`, `-05b`, `-07b`).

What the entries say: for instance
sum q^{n^2}/(-q;q)_n = sum_m (-1)^m q^{5m^2}/((q;q^5)_inf (q^4;q^5)_inf) - 2 phi(q^2) (`p019-05`).

Sources: [AndrewsGarvan1989] (statement and equivalence of the ten conjectures), [Hickerson1988]
(proof), [Folsom2008] (another proof), [AndrewsBerndtV] chapters 3, 5, 6 ("Fifth order mock
theta functions: elementary identities", "The mock theta conjectures: equivalence", "Fifth
order mock theta functions: proof of the mock theta conjectures"; titles only),
[HickersonMortenson2014] (statements read), [Andrews1986Fifth], [GordonMcIntosh2012].

Status: **matched** for the seven statements below; the rest of the pages **attributed**.

Comparison with [HickersonMortenson2014], equations (0.1), (4.11) to (4.18), (4.21), (4.22),
where Phi(q) = -1 + sum q^{5n^2}/((q;q^5)_{n+1}(q^4;q^5)_n) = q g(q,q^5) and
Psi(q) = -1 + sum q^{5n^2}/((q^2;q^5)_{n+1}(q^3;q^5)_n) = q^2 g(q^2,q^5) are the phi, psi of
the page. Each line was checked by rewriting the J-products of the source as the theta series
and products of the ledger:

| Ledger | Function (source name) | Source equation |
|---|---|---|
| `p019-01` | phi_0(-q) | (4.12) with q -> -q |
| `p019-02` | -phi_1(-q) | (4.17) with q -> -q |
| `p019-03` | psi_0(q) | (4.13) |
| `p019-04` | psi_1(q) | (4.18) |
| `p019-05`, `p023-09`, `p079-05b` | f_0(q) | (0.1) = (4.11); also recomputed from (0.1), 60 coefficients |
| `p019-06` | f_1(q) | (4.16) |
| `p060-03-id` | chi_0(q) = 2 + 3 Phi(q) - (q^5;q^5)^2 j(q^2;q^5)/j(q;q^5)^2 | (4.15) with (4.21) |

Two remarks. The ledger notes of `p019-01` and `p019-02` call the left sides "tenth-order type
series"; by the definitions in the source they are the fifth order functions phi_0 and phi_1 at
-q. And the working sheet of page 60, line 3, is the mock theta conjecture for chi_0, as the
second reader suspected. (Added 2026-11-30: the two notes in `ledger/p019.json` were corrected
after a check against these definitions: the left sides equal phi_0(-q) and -phi_1(-q) to 60
coefficients and agree with none of the four tenth order functions beyond 5 coefficients;
checks A1 to A3 of `tools/lost_notebook/identifications_p089_133.py`.)

Open questions: `p060-01` (the first two lines of page 60) is a MISMATCH that no source I read
explains; pages 21, 22 (relations in q and q^2, quotients by 1 + q + q^3 + ...) were not
compared with [AndrewsBerndtV] chapter 3.

## 5. Sixth order mock theta functions

Pages and entries: 1 to 8 (`p001-06`, `p002-02`, `p003-02`, `p004-05`, `p004-07`, `p006-01`,
`p008-05`), 13 (`p013-07` to `-14`), 17 (`p017-01`).

What the entries say: phi(q) = sum (-1)^n q^{n^2} (q;q^2)_n/(-q;q)_{2n},
psi(q) = sum (-1)^n q^{(n+1)^2} (q;q^2)_n/(-q;q)_{2n+1}, and relations such as
q^{-1} psi(q^2) + rho(q) = (-q;q^2)_inf^2 (1 + q + q^5 + ...) (`p013-11`).

Sources: [AndrewsHickerson1991], [BerndtChan2007], [AndrewsBerndtV] chapter 7 "Sixth order mock
theta functions" (title only), [HickersonMortenson2014] (definitions read).

Status: definitions **matched**: phi, psi, rho, sigma of `p013-07`, `-08`, `-11`, `-12` are
(4.23) to (4.26) of [HickersonMortenson2014], term for term. The relations between them and
the two-variable generalisations of pages 1 to 8: **attributed**
([AndrewsHickerson1991], not opened). The names lambda(-q), mu(-q) for `p013-13`, `-14`:
**from memory only** as to which entry is which (the source defines lambda and mu in (4.27),
(4.28); I did not compare).

Open questions: `p006-03` (a factor psi(q) too many on the page) is a slip on the page according
to the readers; not known to me whether it has been noted.

## 6. Tenth order mock theta functions

Pages and entries: 9 (`p009-01` to `-12`).

What the entries say: four functions phi, psi, X, chi and eight numbered relations: (1) to (4)
with cube roots of unity and q^{1/3}, (5) and (6) with q^{1/2}, (7) and (8) with a Mordell
integral.

Sources: [Choi1999], [Choi2000], [Choi2002], [Choi2007]; [AndrewsBerndtV] chapters 8 to 13
("Tenth order mock theta functions: Part I, the first four identities", "Part II, identities
for phi_10, psi_10", "Part III, identities for chi_10, X_10", "Part IV", "Transformation
formulas: 10th order mock theta functions", "Two identities involving a Mordell integral and
Appell-Lerch sums"; titles only); [Zwegers2010]; [Andrews1981Mordell] for the Mordell
integrals in the lost notebook.

Status: definitions **matched** with [HickersonMortenson2014] (4.43) to (4.46):
phi = sum q^{n(n+1)/2}/(q;q^2)_{n+1}, psi = sum q^{(n+1)(n+2)/2}/(q;q^2)_{n+1},
X = sum (-1)^n q^{n^2}/(-q;q)_{2n}, chi = sum (-1)^n q^{(n+1)^2}/(-q;q)_{2n+1}, as in
`p009-01` to `-04`. The eight relations: **attributed** (which of Choi's four papers proves
which relation is not established here; the chapter titles of [AndrewsBerndtV] suggest
that the eight relations of this page are the subject of chapters 8 to 11 and 13).

## 7. Third order mock theta functions

Pages and entries: 2 (`p002-03`, `-04`), 15 (`p015-06`), 17 (`p017-01`, `-02`), 29 (`p029-08`),
31 (`p031-02`, `-03`), 38 (`p038-06`), 39 (`p039-01`, `-05`), 69 (`p069-01`), 72 (`p072-04`),
78 (`p078-04`).

What the entries say: e.g. f(x^3) in terms of two-denominator series and phi(-x)^2/(x^3;x^3)
(`p039-01`); the coefficients of chi(q) = sum q^{n^2}/prod (1 - q^k + q^{2k}) to q^63
(`p069-01`).

Sources: [Watson1936], [Watson1937] (the classical account); [AndrewsBerndtV] chapters 2 and 4
("Third order mock theta functions: elementary identities", "... partial fraction expansions";
titles only); for the modern theory [Zwegers2002], [BringmannOno2006], [Zagier2009].

Status: **attributed**. Only the definition f(q) = sum q^{n^2}/(-q;q)_n^2 was compared with a
source ([HickersonMortenson2014] (4.4)). That `p031-02` is "the classical relation
2 phi(-q) - f(q) = theta quotient" is **from memory only**.

## 8. The series sigma(q) of page 14

Pages and entries: 14 (`p014-02`, `-03`).

What the entries say: 1 + q/(1+q) + q^3/((1+q)(1+q^2)) + ... = 1 + q{1 - q(1-q) + q^2(1-q)(1-q^2) - ...}.

Sources: [Andrews1986LN5], [ADH1988].

Status: **attributed** (titles and bibliographic data confirmed; neither paper opened, so that
these two identities are the ones treated there is from memory).

## 9. Partial and false theta functions

Pages and entries: 4, 5, 7, 12, 13 (`p013-01` to `-05`), 16, 25 to 29, 31 (`p031-04`), 34, 36
(`p036-03`, `-04`), 37, 38, 40, 66 (`p066-06`), 80 (`p080-02`), 82 (`p082-04b`).

What the entries say: e.g. sum x^n (x;x^2)_n = 1 + x - x^5 - x^8 + ... (page 29); products
phi(a,x) phi(b,1/x) of partial theta series (page 28); the partial theta series as an entire
function of a (`p026-09`).

Sources: [Andrews1981LN1]; [Andrews2005LN9] (for `p026-09`); [AndrewsBerndtI] chapter 9 "The
Rogers-Fine identity" (sections on the series sum (-1)^n q^{n(n+1)/2},
sum q^{n(3n+1)/2}(1 - q^{2n+1}), sum q^{3n^2+2n}(1 - q^{2n+1})) and section 11.5 "False theta
functions"; [AndrewsBerndtII] chapter "Partial theta functions" (title only).

Status: **attributed** (no formula compared). The remark in `p066-06`, `p082-04b` that the
two-term expansion is "a partial fraction identity of the lost notebook" probably points to
[AndrewsBerndtI] chapter 12 "Partial fractions", whose introduction says these expansions "have
intimate associations with mock theta functions": **from memory only** as to the entry.

## 10. Identities of Rogers-Ramanujan type

Pages and entries: 6 (`p006-03v`, `-04`, `-05`), 10 (`p010-02`, `-03`), 24 (`p024-01` to
`-05`), 31 (`p031-08`), 33, 38 (`p038-09`), 41 (`p041-04`, `-06`), 54 (`p054-20`), 57
(`p057-01` to `-06`).

What the entries say: e.g.
sum q^{2n^2}/((-q;q^2)_n (q^4;q^4)_n) = sum_m (-1)^m q^{m(7m+1)/2}/(q^2;q^2)_inf (`p024-04`);
on page 57 a product over the zeros of sum a^k x^{k^2}/(x;x)_k.

Sources: [Slater1952]; [AndrewsBerndtI] chapter 11 "Rogers-Ramanujan-Slater-type identities"
(sections for the moduli 5; 3, 6 and 12; 7); chapter 10 "An empirical study of the
Rogers-Ramanujan identities"; chapter 13 "Hadamard products for two q-series" and
[Andrews2005LN8] for `p057-05`, `-06`.

Status: **attributed** for page 57 (the introduction of [AndrewsBerndtI] describes chapter 13
as two product expansions, "one for a function prominent in the theory of the Rogers-Ramanujan
identities", "the other for a quasi-theta function"; formulas not compared). **From memory
only** for the labels "Rogers-Selberg (modulus 7)", "Slater's list, modulus 20", "Rogers,
modulus 20": the individual identities were not located in [Slater1952].

Open questions: the slips of `p033-08`, `p033-09` ((1+x^3)(1+x^6) written for (1+x^3)(1+x^9))
and of `p057-15` (argument ax carried down): not known to me whether they have been noted.

## 11. The Rogers-Ramanujan continued fraction

Pages and entries: 36 (`p036-01`, `-02`), 44 (`p044-07`), 46, 47, 48 (`p048-01` to `-19`),
49, 50, 53 (`p053-01`, `-02`, `-05`), 56 (`p056-01` to `-16`), 26 (`p026-06`).

Sources: [AndrewsBerndtI] chapters 1 to 5; [Andrews1981LN3]; [BHSS2000] (abstract: proofs of
lost notebook claims "involving, among other things, modular equations, transformations, zeros,
and class invariants"); [Kang1999]; [BCHKSS1999]; [Hirschhorn1998]; [Berndt1998Remaining];
[BaruahSarma2025].

Status by group:

- `p048-10`, `p048-11`: **matched** with [AndrewsBerndtI] Entry 1.3.1 "(p. 48)":
  sum (-1)^n (10n+3) q^{(5n+3)n/2} = (3/R^2 + R^3) q^{2/5} f^3(-q^5) and
  sum (-1)^n (10n+1) q^{(5n+1)n/2} = (1/R^3 - 3R^2) q^{3/5} f^3(-q^5). Recomputed from the
  source: 60 coefficients each.
- `p046-04`: **matched** with [Berndt1998Remaining] (17), "found on page 46 of the lost
  notebook": with alpha = (1+sqrt(1+4k))/2, beta = (-1+sqrt(1+4k))/2,
  1/(1 + (k+q)/(1 + (k+q^2)/(1 + ...))) = 1/(alpha + q/(alpha + beta q + q^2/(alpha + beta q^2 + ...))).
- Pages 49 and 50, the coefficients u_n, v_n and their 5-dissections (`p049-03` to `-08`,
  `p050-05` and following): **attributed**. [BaruahSarma2025] writes that "Ramanujan, in his lost
  notebook [p. 50] recorded formulas for sum c(5n+j) q^n and sum d(5n+j) q^n, 0 <= j <= 4, which
  were proved by Andrews" ([Andrews1981LN3]; see also [AndrewsBerndtI] chapter 4, section 4.3
  "Further identities involving the power series coefficients of C(q) and 1/C(q)") and that
  [Hirschhorn1998] gave product forms. One consistency check with that source: it lists the only
  vanishing coefficients as c(2) = c(4) = c(9) = 0 and d(3) = d(8) = d(13) = d(23) = 0; the
  table of page 49 as read has v_2 = v_4 = v_9 = 0 and u_3 = u_8 = u_13 = u_23 = 0 and no other
  zero cell. The 2-dissection of page 50 and the table itself (to n = 100, and the seven
  13-digit values at n = 1000 to 1004) are not mentioned in what I read.
- Page 48, zero x(a) of 1 - ax/(1 - ax^2/(1 - ...)) (`p048-01` to `-07`): **attributed**
  ([BHSS2000] abstract mentions zeros; [AndrewsBerndtI] section 6.6 "Zeros"; formulas not
  compared).
- Page 46, integral representations (`p046-01`, `-02`): **attributed** ([AndrewsBerndtI]
  section 14.4 "Integral representations of the Rogers-Ramanujan continued fraction").
- Pages 53 and 56, the parameter k = R(q) R^2(q^2) (`p053-02`, `p056-05`, `-06`):
  **attributed** ([AndrewsBerndtI] section 1.8 "Identities involving the parameter
  k = R(q)R^2(q^2)"; [Berndt1998Remaining] says that on page 56 Ramanujan "factored" a theta
  identity of degree 5 into two identities with (1 -+ sqrt5)/2, which fits `p056-12`, `-13`; the
  formulas are garbled in my copy).
- Pages 36, 47, 48 (Lambert series for f^2(-x^5) times u, v, u^3/v^2, ...): **from memory
  only**, presumably [AndrewsBerndtI] chapter 4, section 4.4 "Generalized Lambert series".

Open questions: the wrong cells u_98 = -59 (for -58) and v_94 = -123 (for -137) of page 49, the
sign and subscript slips of `p050-16`, `-17`, `-18`, the interchanged arguments of `p056-04`
and the missing factor of `p056-16`: not known to me whether they have been noted.

## 12. Other continued fractions and their asymptotics

Pages and entries: 27 (`p027-03`), 42 (`p042-04`), 43, 44 (`p044-05`, `-08`, `-12`, `-14`),
45 (`p045-01` to `-09`).

What the entries say: page 45: the continued fraction 1/(1 - 1/(1+x - 1/(1+x^2 - ...))) has
three limit points governed by a cube root of unity; (3x)^{1/3} times the same with e^{nx} is
Gamma(1/3)/Gamma(2/3) e^{G(x)}.

Sources: [AndrewsBerndtI] chapter 6 "Other q-continued fractions", chapter 7 "Asymptotic
formulas for continued fractions" (section 7.3: "Two asymptotic formulas found on page 45 of
Ramanujan's lost notebook"), chapter 8 "Ramanujan's continued fraction for
(q^2;q^3)_inf/(q;q^3)_inf"; [BerndtSohn2002]; [ABSYZ2003]; [ABSYZ2005].

Status: **attributed** (page 45 confirmed by the section title; no formula compared). The
names "cubic continued fraction", "Ramanujan-Goellnitz-Gordon continued fraction" and the
entry numbers of the second notebook quoted in the ledger: **from memory only**.

Open questions: `p044-14` (a continued fraction that reproduces four written terms and then
leaves the triangular-number series) is not explained.

## 13. Incomplete elliptic integrals

Pages and entries: 51 (`p051-01` to `-06`), 52 (`p052-01` to `-09`), 53 (`p053-03`, `-04`,
`-14`).

What the entries say: e.g. int_0^x f(-t) f(-t^3) f(-t^5) f(-t^15) dt as an incomplete elliptic
integral of modulus 3/5 with limits in v = x f^3(-x) f^3(-x^15)/(f^3(-x^3) f^3(-x^5)).

Sources: [BCH2000]; [AndrewsBerndtI] chapter 15 "Incomplete elliptic integrals", with sections
"Elliptic integrals of order 5 (I), (II), (III)", "of order 15", "of order 14", "An elliptic
integral of order 35".

Status: **attributed**. The orders 5, 15, 14 and 35 in the section titles are exactly the
levels found on pages 51 to 53; no formula compared. A reference by Raghavan and Rangachari
quoted from memory in the ledger was **not confirmed** online and is not in the bib.

## 14. Eisenstein series at levels 5 and 7, modular relations, the forty identities

Pages and entries: 44 (`p044-01`), 50 (`p050-19`, `-20`), 51 (`p051-07` to `-11`), 53
(`p053-06` to `-09`), 55 (`p055-01` to `-12`), 54 (cubes of theta functions).

What the entries say: Q, R at levels 5 and 7 as polynomials in f(-x), f(-x^5) or f(-x^7);
relations "n = 2, 3, 4, 5, 7" between eta quotients; H G^11 - x^2 G H^11 = 1 + 11 x (GH)^6
(`p055-12`).

Sources: [BCSS2000]; [AndrewsBerndtII] chapters "Eisenstein series and modular equations",
"Miscellaneous results on Eisenstein series" (titles only); [AndrewsBerndtI] chapter 17
"Modular equations in Ramanujan's lost notebook" (section "Eta-function identities");
[BerndtEtAl2007Forty] and [AndrewsBerndtIII] chapter 8 "Ramanujan's forty identities for the
Rogers-Ramanujan functions"; [Son1998] for cubic theta identities.

Status: **attributed** for the Eisenstein series and the eta-quotient relations (titles match
the topic; no formula compared); **from memory only** for the statement that `p055-12` is one
of the forty identities and for page 54.

Open questions: the slip f(-x^7) for f(-x), repeated in `p053-06`, `-07`, `-08`, the exponents
of `p055-09`, and the missing divisor x in `p051-09`: not known to me whether they have been
noted.

## 15. Scratch pages 58 to 89 in general

[AndrewsBerndtIII], introduction (read): "the approximately twenty pages of scratch work in the
lost notebook apparently pertain more to cranks than to any other topic ... In particular,
pages 58-89 in the lost notebook likely include some pages that Ramanujan intended to keep in
his principal stack, but most of this work probably would have been relegated to a secondary
pile". [Saikia2015], reporting [BCCL2010]: "pages 65 (same as page 73), 66, 72, 77, 80-81, and
83-85 are almost surely related to the crank, while they were unable to determine conclusively
if the remaining pages pertain to cranks".

Status: **attributed** as a general description. Two things the ledger adds and that I did not
see in these sources: pages 74 to 76 and 80 work on the rank series at a fifth root of unity
(section 3), and pages 60, 62, 79 on the mock theta conjectures (section 4). The remark
"page 65 (same as page 73)" should be compared with our transcriptions of those two pages.

## Pages 89 to 133 (sections 16 to 27, added 2026-11-30)

What these pages are. Page 89 ends the table of pages 87 and 88; page 90 is one more sheet;
pages 91 and 92 are a printed part-title, "Letters from Srinivasa Ramanujan to G.H. Hardy and
some sheets from the Lost Notebook" (`p091-01`), and its blank verso. From page 93 on, the
facsimile therefore reproduces letters and loose sheets, not the 1920 manuscript itself; page 133
is the printed title of the next part of the volume.

Tags used in sections 16 to 27. Every statement carries one tag. **[Layer-0]**: an exact or
numerical computation made in this repository, named by a ledger entry or by a check of
`tools/lost_notebook/identifications_p089_133.py` (labels A1 to F2; run it to reproduce).
**[Literature]**: a published statement, with a key of the bib; the words "read" and "from
memory" say whether I saw it in the source. **[Interpretation]**: a reading of the page or a link
between a page and a source that is not a theorem. **[Conjecture]**: an open statement. No
statement in these sections is kernel-checked in Lean, so the tag [Lean ✓] does not occur.
An agreement of 60 coefficients, or of some digits, is evidence for a reading; it proves nothing.

## 16. Table of p(n) modulo 2, 3, 5, 7, 11 (pages 87 to 89)

Pages and entries: 87 (`p087-01` to `-09`), 88 (`p088-01` to `-07`), 89 (`p089-01` to `-03`).

What the entries say: a table with one row for each $n$ and the columns $p(n) \bmod 2, 3, 5, 7,
11$, where $p(n)$ is the number of partitions of $n$; page 89 as read has the rows 151 to 200,
for instance "158 | 0 1 2 1 5" and "160 | 0 0 1 1 0" (`p089-01`); page 87 also has $p(n)$ modulo
13, 17, 19, 23 for $n = 5..17$ and tallies of how often each residue occurs.

- [Layer-0] The 27 cells of rows 151 to 160 that two readers could read equal
  $p(n) \bmod (2,3,5,7,11)$ (`p089-01`); rows 161 to 200 are not readable (`p089-02`). On pages
  87 and 88 every legible cell that was compared agrees (`p087-01` to `-08`, `p088-01` to `-05`).
- [Interpretation] So the table ran from $n = 1$ to $n = 200$. Why Ramanujan tallied the residues
  is not stated on the pages.
- [Literature] Ramanujan's congruences $p(5n+4) \equiv 0 \pmod 5$, $p(7n+5) \equiv 0 \pmod 7$,
  $p(11n+6) \equiv 0 \pmod{11}$ and his manuscript on $p(n)$ and $\tau(n)$ are, from memory, the subject of
  [BerndtOno2001] and of the chapter "Ramanujan's Unpublished Manuscript on the Partition and
  Tau Functions" of [AndrewsBerndtIII] (titles confirmed with Crossref; not opened).

Sources: [AndrewsBerndtIII] introduction (the general remark on pages 58 to 89 quoted in
section 15), [BerndtOno2001].

Status: **from memory only** for any link between this table and the manuscript on $p(n)$ and
$\tau(n)$. No published description of the table itself was found.

## 17. Letter to Hardy on sums of fourth powers (pages 93 to 96)

Pages and entries: 93 (`p093-01` to `-09`), 94 (`p094-01` to `-11`), 95 (`p095-01` to `-05`),
96 (`p096-01` to `-04`). The facsimile prints the six sheets sideways, two to a page, in the order
93 right, 94 left, 94 right, 93 left, 95, 96; the heading is "Fitzroy House" (`p093-01`).

What the entries say. The letter starts from Hardy's result that every number is a sum of 33
fourth powers and proposes to replace $1 + 2x + 2x^{16} + 2x^{81} + \dots$ by another series.
With $\chi(n) = 1, -1, 0$ for $n \equiv 1, 2, 0 \pmod 3$ and $\phi(x) = x + x^4 + x^9 + \dots$:

$$\sum_{\mu,\nu=-\infty}^{\infty} x^{\mu^2+\mu\nu+\nu^2} = 1 + 6\left(\frac{x}{1-x} - \frac{x^2}{1-x^2} + \frac{x^4}{1-x^4} - \frac{x^5}{1-x^5} + \dots\right) \quad (\texttt{p093-04}),$$

$$\sum_{\mu,\nu} x^{(\mu^2+\mu\nu+\nu^2)^2} = 1 + 6\{\phi(x) - \phi(x^4) + \phi(x^{16}) - \phi(x^{25}) + \phi(x^{49}) - \phi(x^{64}) + \dots\} \quad (\texttt{p093-06}),$$

$$\mu^4 + \nu^4 + (\mu+\nu)^4 = 2(\mu^2+\mu\nu+\nu^2)^2 \quad (\texttt{p094-02}).$$

If the coefficients of the $s$-th power of the second series are positive from some point on,
every large even number is a sum of $3s$ fourth powers and every large odd number a sum of
$3s+1$ (`p094-03`). The letter then gives the terms $T_1, T_2, T_3, T_4, T_6, T_{12}$ of the
asymptotic formula $C^s n^{s/2-1}\{T_1 + T_2 + \dots\}/\Gamma(s/2)$ for those coefficients, with
$C = 3\sqrt\pi(1 - \tfrac12 + \tfrac14 - \tfrac15 + \dots) = \pi\sqrt{\pi/3}$ (`p094-04` to
`-10`), and ends with three remarks: "all even numbers without exception can be expressed as the
sum of 18 fourth powers while the odd numbers without exception can be expressed as the sum of 19
fourth powers", with $78 = 4\cdot2^4 + 14\cdot1^4$ and $79 = 4\cdot2^4 + 15\cdot1^4$
(`p095-03`, `-04`); "it may be likely that all numbers after a certain point can be expressed as
the sum of 16 fourth powers" (`p095-05`); the number of representations of $N$ by 3 fourth powers
exceeds $2^{(1/2-\epsilon)\log N/\log\log N}$ for infinitely many $N$ (`p096-02`).

- [Layer-0] `p093-04` and `p093-06` agree to 60 coefficients as read (the second has only five
  nonzero coefficients below $x^{60}$). The quartic identity `p094-02` is an identity of
  polynomials (check F2, and by expansion in the ledger).
- [Layer-0] $T_2$, $T_3$, $T_4$, $T_6$ and the constant $C$ agree with a numerical evaluation
  (`p094-05` to `-08`, `-10`). $T_{12}$ as read does not: see the table of slips (`p094-09`).
- [Layer-0] Up to 200000 no number needs more than 19 fourth powers; exactly 79, 159, 239, 319,
  399, 479, 559 need 19; no even number needs more than 18; the largest number that needs more
  than 16 is 13792 (check F1; the ledger entry `p095-03` covered $n < 100$ only).
- [Literature] `p093-04` is the Lambert series of the theta function of the form
  $\mu^2+\mu\nu+\nu^2$, the function $a(q)$ of [BorweinBorwein1991] (from memory; title
  confirmed, not opened).
- [Literature] Every sufficiently large integer is a sum of 16 fourth powers, and 16 cannot be
  lowered: [Davenport1939] (from memory as to the statement; title and data confirmed). This is
  the statement `p095-05` calls likely.
- [Literature] Every positive integer is a sum of 19 fourth powers: the theorem is due to
  Balasubramanian, Deshouillers and Dress (1986; reference not confirmed online, hence no key);
  [DeshouillersDress1993] and [DHL2000] are later numerical papers on 19 and 16 biquadrates
  (titles confirmed, not opened). From memory.
- [Interpretation] The letter proves none of its closing remarks. By the two items above the
  remarks of `p095-03` and `p095-05` are theorems today, as far as I know (from memory).
- [Conjecture] The lower bound `p096-02` is called "quite easy to prove" in the letter, which
  gives no proof; I did not find it in a source.
- [Literature] The "partition method" of the letter is the circle method of Hardy and Ramanujan;
  the singular series for fourth powers is studied in [HardyLittlewood1922PN4] (title confirmed,
  not opened). The asymptotic `p096-03` for the number of integers up to $n$ that are sums of two
  squares, $C n/\sqrt{\log n}$, is Landau's theorem, discussed in [Hardy1940] (from memory); the
  constant is computed in [Shanks1964] (title confirmed, not opened).

Sources: [BerndtRankin1995] is, by its description, the edition of the letters with commentary;
it was not opened, so I do not know its page for this letter.

Status: **from memory only** for the mathematical identifications; **attributed** to
[BerndtRankin1995] as the place where the letter is edited (title and a search summary only).

Open questions: whether [BerndtRankin1995] records the discrepancy in $T_{12}$; the date of the
letter.

## 18. Letter from Matlock on the number of terms that give the nearest integer (pages 97 to 101)

Pages and entries: 97 (`p097-01` to `-06`), 98 (`p098-01` to `-07`), 99 (`p099-01` to `-04`),
100 (`p100-01` to `-06`), 101 (`p101-01` to `-05`); the correction on page 113 (`p113-03`).

What the entries say. With $\sum \alpha_n x^n = 1/(1 - 504(1^5x/(1-x) + 2^5x^2/(1-x^2) + \dots))$
(`p097-02`; in modern notation $1/E_6$),

$$\alpha_n = C\Big\{e^{2n\pi} + \frac{(-1)^n e^{n\pi}}{2^4} + 2\cos\Big(\frac{2[?]n\pi}{5} + 8\tan^{-1}2\Big)\frac{e^{2n\pi/5}}{5^4} + \dots\Big\}, \qquad C = \frac{32}{9}\cdot\frac{\{\Gamma(3/4)\}^{16}}{\pi^4} = .94373\dots$$

(`p097-03`, `-04`). The letter then claims: with only
$\big[\tfrac34 n(1-\epsilon)/((\log n)^{3/2}\sqrt{(1-5^{-2})(1-13^{-2})(1-17^{-2})\cdots})\big]$
terms the nearest integer is not $\alpha_n$ for infinitely many $n$ (`p097-05`), and with
$\big[n(1+\epsilon)/((\log n)^{3/2}\sqrt{\cdots})\big]$ terms it is $\alpha_n$ for all large $n$
(`p100-06`, proof on page 101). The count uses the number $p(\lambda)$ of integers up to
$\lambda$ that are sums of two coprime squares,
$p(\lambda) \sim \dfrac{3\lambda}{2\pi\sqrt{\log\lambda}}\cdot\dfrac{1}{\sqrt{(1-5^{-2})(1-13^{-2})(1-17^{-2})\cdots}}$ (`p098-05`).

- [Literature, read] The series is formula (7.1) of [HardyRamanujan1918Modular]:
  $\tfrac12 C p_n = \sum_{(\lambda)} c_\lambda(n)\lambda^{-4}e^{2n\pi/\lambda}$, $\lambda$ a sum of
  two coprime squares, with $C = 1 + 480\sum k^7/(e^{2k\pi}-1) = 9\pi^4/(16\{\Gamma(3/4)\}^{16})$,
  $c_1(n) = 1$, $c_2(n) = (-1)^n$, $c_5(n) = 2\cos(\tfrac45 n\pi + 8\arctan 2)$, and the remark
  "$2/C = 0.94373$". The constant of the letter is $2/C$ of the paper: the same number.
- [Layer-0] $2/C = 0.94373205$ (check B3, `p097-04`). The third term fits the exact $\alpha_n$
  with $4n\pi/5$ and not with $2n\pi/5$ (check B4, `p097-03`): see the table of slips.
- [Layer-0] The two lists of `p097-06` were checked by enumeration and the sieve relation of
  `p098-01` by an exact count up to 200000 (ledger);
  $(1+\tfrac17)(1+\tfrac1{11})(1+\tfrac1{19}) = \sqrt{2(1-3^{-2})(1-7^{-2})(1-11^{-2})(1-19^{-2})}$
  is an exact equality of rationals, both squares being $3686400/2140369$ (`p098-03`).
- [Literature] The asymptotic `p098-02` for sums of two squares, with the constant
  $1/\sqrt{2\prod_{p \equiv 3 (4)}(1-p^{-2})}$, is Landau's theorem; see [Hardy1940] and
  [Shanks1964] (from memory; the name on the page before "has proved that" is not legible).
- [Interpretation] On page 113 Ramanujan writes that he "made a slight mistake in the proof of the
  least no. of terms": the cosines should be $2\cos(2kn\pi/p + 8\tan^{-1}\theta)$ with an
  integer $k$ that he had omitted (`p113-03`). This refers to the cosines of pages 99 and 100
  (`p099-03`, `p100-01`), so the letter of pages 97 to 101 is earlier than 28 June 1918.
- [Conjecture] The two statements on the number of terms (`p097-05`, `p100-06`) are argued in the
  letter; I found no source that states them as proved theorems, and the ledger did not test them.

Sources: [HardyRamanujan1918Modular] (read in full, in an online transcription of the Collected
Papers); [BerndtRankin1995] (not opened; a search summary attributes to a survey by Berndt and
Yee, presumably [BerndtYee2002Survey], the statement that the letters of pages 97 to 126 are
printed with commentary on pages 175 to 191 of that book: I did not see the sentence myself).

Status: **matched** for formula (1) of the letter and its constant; **from memory only** for the
counting of sums of two squares; the theorem on the number of terms is **not identified**.

## 19. A three-page manuscript on 1/E_6, E_2/E_6, E_2^2/E_6, 1/E_4, E_2/E_4 (pages 102 to 104)

Pages and entries: 102 (`p102-01` to `-13`), 103 (`p103-01` to `-08`), 104 (`p104-01`, `-02`).

What the entries say. With $C = 1 + 480\sum k^7/(e^{2k\pi}-1)$ and $p_n$, $u_n$, $v_n$ the
coefficients of $1/E_6$, $(\pi/3)E_2/E_6$, $(\pi/3)^2E_2^2/E_6$ (`p102-01`, `-07`, `-08`):

$$\tfrac12 C p_n = \frac{c_1(n)}{1^4}e^{2n\pi} + \frac{c_2(n)}{2^4}e^{n\pi} + \frac{c_5(n)}{5^4}e^{2n\pi/5} + \dots$$

and the same with $u_n$, $v_n$ and the exponents 3 and 2 in place of 4 (`p102-03` to `-05`),
$c_5(n) = 2\cos(4n\pi/5 + 8\tan^{-1}2)$ (`p102-06`); on page 103 the analogue for $1/E_4$:

$$\tfrac13 C p_n = (-1)^n\Big\{\frac{c_1(n)}{1^3}e^{n\pi\sqrt3} + \frac{c_3(n)}{3^3}e^{n\pi/\sqrt3} + \frac{c_7(n)}{7^3}e^{n\pi\sqrt3/7} + \dots\Big\}, \quad c_1(n) = 1,\ c_3(n) = -1$$

with $C = 1 + 504(1^5/(e^{\pi\sqrt3}+1) - 2^5/(e^{2\pi\sqrt3}-1) + \dots)$ (`p103-02`, `-03`, `-05`);
all series are said to vanish for negative integers $n$; page 104 is the table $p_0, \dots,
p_{12}$ and the sum of six terms for $p_{12}$.

- [Literature, read] [BringmannKane2017] (arXiv version, introduction): "Ramanujan (see pages
  102-104 of [the Narosa volume]) then stated further formulas for other meromorphic functions
  but ... did not provide a proof. His claims concerning meromorphic modular forms with simple
  poles were then subsequently proven by Bialek in his Ph.D. thesis". The abstract of
  [Bialek1995] (read) says the formulas for "$1/E_4$, $E_4/E_6$ and other functions involving the
  Eisenstein series $E_4$, $E_6$ and $E_2^*$ ... are stated, without proof, in a three-page
  manuscript published with his 'lost notebook'".
- [Literature, read] Formula (1.3) of [BringmannKane2017] for $1/E_4 = \sum\beta_nq^n$ is
  $\beta_n = (-1)^n\dfrac{3}{E_6(\rho)}\sum_{(\lambda)}\sum_{(c,d)}\dfrac{h_{(c,d)}(n)}{\lambda^3}e^{\pi n\sqrt3/\lambda}$,
  $\rho = e^{\pi i/3}$: the series (i) of page 103, with $C = E_6(\rho)$.
- [Layer-0] The constant of `p103-02` equals $E_6(\rho) = 24\sqrt3\,\Omega^6$,
  $\Omega = (6\pi)^{-1/2}(\Gamma(1/3)/\Gamma(2/3))^{3/2}$, the value given in the same source
  (check C1). Summed over $\lambda < 400$, the series (1.3) reproduces the exact coefficient
  $\beta_{10}$ within $4\cdot10^{-8}$ when the term of modulus 3 is $-1$, as on the page
  ($c_3 = -1$), and misses it by $6\cdot10^{6}$ when that term is $(-1)^n$, which is how
  $h_{(2,1)}(n)$ is displayed in the arXiv version (check C4). I did not read the journal version.
- [Literature, read] Formulas (1.6), (1.7) of [BringmannKane2017], attributed there to Theorem
  2.12 of [Bialek1995], give $E_2/E_6$ and $E_2^2/E_6$ as the same sum with $N^3$ and $N^2$ in
  place of $N^4$: the shape of (ii), (iii) of page 102. As displayed in the arXiv version they
  carry no factor $3/\pi$, $(3/\pi)^2$; the page has these factors (in the definitions of $u_n$,
  $v_n$), the numerical checks `p102-04`, `p102-05` need them [Layer-0], and equation (4.4) of
  the same source has $(3/\pi)^\ell$. Not resolved here. The same source mentions "a formula for
  $E_2/E_4$ obtained by Bialek", which is the topic of (ii) of page 103.
- [Literature, read] The table of `p104-01` and the column of `p104-02` are printed in sections
  6 and 7 of [HardyRamanujan1918Modular], digit for digit [Layer-0: check B1; the six decimals
  compared by eye and in check B5]. See the table of slips for the last digits.
- [Literature] Formulas (I), (II) of `p102-12`, `p103-08` (the value of
  $1 - 24\sum kq^{2k}/(1-q^{2k})$ at the images of $i$ and of $\omega$) follow from the
  transformation law of $E_2$ (from memory); [Layer-0] numerical agreement in the ledger.

Sources: [HardyRamanujan1918Modular], [Bialek1995], [BringmannKane2017], [BBY2002],
[BerndtBialek2005], and the chapter "Formulas for the Power Series Coefficients of Certain
Quotients of Eisenstein Series" of [AndrewsBerndtII] (the last three: titles only).

Status: **matched** for $1/E_6$ (i), the table and the column of page 104, and for $1/E_4$
(page 103 (i)); **attributed** for $E_2/E_6$, $E_2^2/E_6$, $E_2/E_4$ and for the vanishing at
negative $n$.

## 20. Sheets used for the paper of 1918 (pages 123 to 126)

Pages and entries: 123 (`p123-01` to `-11`), 124 (`p124-01` to `-23`), 125 (`p125-01` to
`-08`), 126 (`p126-01` to `-07`).

What the entries say: the list of the sums of two coprime squares up to 200 (`p123-02`); the
partial fractions of $\theta/(1 - 504\sum k^5x^k/(1-x^k))$ over the poles (`p123-04`, `p125-06`);
series (1) for $p_n$ with $\lambda = 2^{a_2}5^{a_5}13^{a_{13}}\cdots$ (`p124-02`, `-03`); four
closed forms of $C$ (`p124-06` to `-09`); the cosines $c_\lambda$ up to $\lambda = 50$
(`p124-11` to `-22`), for instance $c_{10} = 2\cos(3n\pi/5 - 8\tan^{-1}2)$,
$c_{13} = 2\cos(10n\pi/13 + 8\tan^{-1}5)$; products of cosines for $\lambda = 65, 85, 1105$
(`p125-02` to `-04`); the table and the decimal columns for $n = 0, 1, 2, 3, 6, 12$ (page 126).

Comparison with [HardyRamanujan1918Modular] (read):

| Page (ledger) | In the paper |
|---|---|
| `p125-06`, `p123-04` | Theorem 3, (6.5): $\tfrac12Cf(q) = \dfrac{1}{1-q^2e^{2\pi}} + \dfrac{1}{2^4(1+q^2e^{\pi})} + \sum\{\dots\}$ |
| `p124-02`, `-03`, `p123-01`, `-07` | (7.1) and the line $\lambda = 2^{a_2}5^{a_5}13^{a_{13}}17^{a_{17}}\cdots$ |
| `p124-05`, `-09` | $C = 1 + 480(\dots) = 9\pi^4/(16\{\Gamma(3/4)\}^{16})$; the page writes $(3/4)^2\pi^4/\{\Gamma(3/4)\}^{16}$ |
| `p124-08` | "An alternative expression for $C$ is $C = 96^2e^{-8\pi/3}\{(1-e^{-4\pi})(1-e^{-8\pi})\cdots\}^{16}$" |
| `p124-10` | footnote 18: "Gauss, Werke, Vol. III, pp. 418-419, gives the values of various powers of $e^{-\pi}$" |
| `p124-11` to `-14` | $c_1, c_2, c_5, c_{10}, c_{13}$, the same five formulas |
| `p126-01`, `p104-01` | the 13 values $p_0, \dots, p_{12}$ |
| `p126-02` to `-07`, `p104-02` | the six columns for $n = 0, 1, 2, 3, 6, 12$ |
| `p123-11` | $\dfrac{535^{n+1}-(-31)^{n+1}}{566} \le p_n \le \dfrac{352(535.5)^n + 21(-24)^n}{373}$ |
| `p125-05`, `p102-09` | the function $\Omega(x)$ is "equal to $p_n$ ... when $x = n$ ... and to zero when $x = -n$. But we must reserve the discussion of these peculiarities for some other occasion" |

- [Layer-0] Checks B1, B2, B3, B5 compare the printed numbers with exact computation.
- [Interpretation] Three readings of the ledger can be settled by the printed text. In
  `p123-11` the right member is read "[55?]2 ... / [5?]73" and the middle "phi(n)"; the paper has
  352, 373 and $p_n$, and remarks that $2/C$ "is very nearly equal to $352/373 = 0.94370$". Both
  readings satisfy the inequality for $n < 60$ [Layer-0, check B2], so the computation could not
  decide; the paper does. In `p124-13` the numerator "3n pi" (against "2n pi") is the printed
  one. In `p113-01` the reference "1.16[?]" fits formula (1.6) of the paper, of which the
  introduction says that its sum "is equal to $r_s(n)$ if $s$ is 4, 6, or 8, but not in any other
  case": this is the sentence Ramanujan questions.
- [Interpretation] Not in the paper as I read it: the closed forms `p124-06`, `p124-07`; the
  cosines $c_{17}$ to $c_{50}$ (`p124-15` to `-22`); the rule for the number of cosines
  (`p124-23`); the products for $\lambda = 65, 85, 1105$ (`p125-02` to `-04`). All except
  `p124-21`, `p124-23` and `p125-04` agree numerically with the pole expansion [Layer-0, ledger].

Sources: [HardyRamanujan1918Modular]; later proofs and generalisations: [BBY2002],
[BerndtBialek2005], [BringmannKane2017] (which rewrites the formula as a sum over primitive
ideals of $\mathbb{Z}[i]$).

Status: **matched**, in the sense of the table above.

## 21. Letter of 28 June 1918 and its enclosure on 1/E_4 (pages 113 to 115)

Pages and entries: 113 (`p113-01` to `-04`), 114 (`p114-01` to `-13`), 115 (`p115-01` to `-07`).

What the entries say. The letter asks Hardy to "mention these in the paper without proof. After
all we have got only two neat examples to offer, viz g_2 and g_3" (`p113-02`). The enclosure
gives, for $1/E_4$,

$$\tfrac13 C p_n = (-1)^n\sum_\lambda\frac{c_\lambda}{\lambda^3}e^{n\pi\sqrt3/\lambda} \quad (\texttt{p114-12}),$$

$\lambda = 3^{a_3}7^{a_7}13^{a_{13}}19^{a_{19}}\cdots$ with $a_3 = 0$ or 1 and primes $6k+1$
(`p115-01`), the first 20 values of $\lambda$ (`p115-02`), four closed forms of $C$ (`p114-07`
to `-10`), and $c_1 = 1$, $c_3 = -1$, $c_7 = 2\cos(2n\pi/7 + 6\tan^{-1}3\sqrt3)$,
$c_{13} = 2\cos(6n\pi/13 + 6\tan^{-1}2\sqrt3)$, $c_{19} = 2\cos(4n\pi/19 - 6\tan^{-1}5\sqrt3)$,
$c_{21} = -2\cos(4n\pi/7 + 6\tan^{-1}3\sqrt3)$ (`p115-03` to `-06`).

- [Literature, read] This is formula (1.3) of [BringmannKane2017], with the same description of
  $\lambda$ ("$\lambda = 3^a\prod p_j^{a_j}$ where $a = 0$ or 1, $p_j$ is a prime of the form
  $6m+1$") and
  $h_{(c,d)}(n) = 2\cos\big((ad+bc-2ac-2bd+\lambda)\tfrac{\pi n}{\lambda} - 6\arctan\tfrac{c\sqrt3}{2d-c}\big)$
  for $\lambda = c^2-cd+d^2 \ge 7$, $ad - bc = 1$.
- [Layer-0] Evaluated at every representation of $\lambda = 7, 13, 19$, the function $h$ of the
  source equals $c_7$, $c_{13}$, $c_{19}$ of the page for $n = 1..7$ (check C2). For
  $\lambda = 21$ it equals $-2\cos(4n\pi/7 - 6\tan^{-1}3\sqrt3)$ and not the formula of the page
  (check C3; the ledger found the same from the exact coefficients, `p115-06`).
- [Layer-0] $C = (\pi/3)^6\cdot2^9/\{\Gamma(2/3)\}^{18}$ (`p114-10`) is the value
  $24\sqrt3\,\Omega^6$ of the source (check C1). The 20 values of `p115-02` are the 20 smallest
  $a^2+ab+b^2$ with $a, b$ coprime (ledger).
- [Literature, read] The paper as printed does not contain the $g_2$ result: its only example is
  $1/g_3$ ([HardyRamanujan1918Modular], section 6: "As an example, we select the function ...").
  So the request of `p113-02` was not carried out in the printed paper.
- [Literature] The formula for $1/E_4$ was proved in [Bialek1995] and [BerndtBialek2005] treats
  the same coefficients (abstract of the thesis read; the paper's title only). The partial
  fractions `p114-03`, `p114-06` are Theorem 2 of [HardyRamanujan1918Modular] applied at
  $\alpha = i$ and $\alpha = \omega$ (read for $\alpha = i$, Theorem 3).

Sources: [BringmannKane2017], [Bialek1995], [BerndtBialek2005], [BBY2002],
[HardyRamanujan1918Modular], [BerndtRankin1995] (not opened).

Status: **matched** (series, description of $\lambda$, constant, $c_7$, $c_{13}$, $c_{19}$);
$c_{21}$ differs from the source in one sign.

## 22. Letters from Matlock House on odd and even suffixes (pages 105, 106, 116 to 120)

Pages and entries: 105 (`p105-01` to `-03`), 106 (`p106-01` to `-03`), 116 (`p116-01` to
`-07`), 117 (`p117-01` to `-08`), 118 (`p118-01` to `-08`), 119 (`p119-01` to `-13`), 120
(`p120-01` to `-04`).

What the entries say. Write $T_\mu(n)$ for the term of suffix $\mu$ in the series for the
coefficients of $1/E_6$ (page 105) or of $Q/R = E_4/E_6$ (page 117). With
$\phi(x) = 1 + 24\big(\frac{x}{1-x} + \frac{3x^3}{1-x^3} + \frac{5x^5}{1-x^5} + \dots\big)$
(`p116-01`), page 116 has six identities, for instance

$$\phi(\sqrt x)\,\phi(-\sqrt x)\,\phi(x) = 1 - 504\Big(\frac{1^5x}{1-x} + \frac{2^5x^2}{1-x^2} + \dots\Big) \quad (\texttt{p116-03}),$$

and pages 106, 117, 118 state how the coefficients of $1/\phi$, $1/\phi^2$, $Q(x^2)/R(x)$ and of
the eighth powers of theta functions over $R$ split into odd and even suffixes, for instance
$b_n = -3(T_2 + T_{10} + T_{26} + \dots)$ for $\sum b_nx^n = 1/\phi(x)$ (`p117-08`),
$g_n = \tfrac{11}{16}(T_1 + T_5 + T_{13} + \dots) - \tfrac14(T_2 + T_{10} + T_{26} + \dots)$
(`p118-01`), and $b_n = 18\{(n + \tfrac3\pi)T_2(n) + (n + \tfrac{15}\pi)T_{10}(n) + (n + \tfrac{39}\pi)T_{26}(n) + \dots\}$
for $\sum b_nx^n = 1/\phi(x)^2$ (`p106-02`).

- [Layer-0] The identities (1) to (8) of pages 116 and 117 and their restatements on page 119
  agree to 60 coefficients (`p116-02` to `-07`, `p117-01`, `-02`, `p119-07` to `-11`). The
  statements about the $T$'s are supported numerically with a few terms (`p117-04`, `-08`,
  `p106-02`, `p119-13`); the relations between generating functions that they imply agree to 60
  coefficients (`p118-06` to `-08`, which are derived entries, not written on the page).
- [Literature] [BringmannKane2017] (read): "Berndt, Bialek, and Yee [BBY2002] were then first to
  explicitly compute the Fourier coefficients of meromorphic modular forms with second-order
  poles, resolving the last of Ramanujan's claims about their coefficients", with the example
  (1.4) for $E_4^2/E_6^2$, whose general term has the factor $(n + \tfrac{3N}{2\pi})$.
- [Interpretation] The factor $(n + 3\mu/(2\pi))$ of `p106-02`, `p106-03` has the same form as
  that factor in (1.4), and $1/\phi^2$ has double poles; I did not see the formula for
  $1/\phi^2$ itself in a source.
- [Literature] (7) and (8) of page 117 express the eighth powers of
  $1 - 2x + 2x^4 - \dots$ and of $1 + x + x^3 + \dots$ by $Q(x)$ and $Q(x^2)$; these are
  classical formulas for sums of eight squares and eight triangular numbers (from memory, no
  source confirmed).

Sources: the chapter "Two Letters on Eisenstein Series Written from Matlock House" of
[AndrewsBerndtII] (title from the Crossref chapter record; not opened), [BBY2002] (not opened),
[BerndtYee2002Survey] (abstract read: it surveys "formulas for the power series coefficients of
certain quotients of Eisenstein series").

Status: **attributed**. That the two letters of the chapter title are those of pages 105 to 106
and 116 to 118 is **from memory only**.

Open questions: page 120 (`p120-04`) is rough arithmetic whose object was not identified.

## 23. Products for powers of Gamma(1/4) and sums over Gaussian integers (pages 107 to 111)

Pages and entries: 107 (`p107-01` to `-08`), 108 (`p108-01` to `-05`), 109 (`p109-01` to
`-03`), 110 (`p110-01` to `-17`), 111 (`p111-01` to `-14b`).

What the entries say. A letter (its first sheets are not among these pages) gives, after
$\pi^2\prod_p(1 - p^{-2}) = 6$, ..., $\pi^{10}\prod_p(1-p^{-10}) = 93555$ (`p107-02` to `-06`),

$$\Big\{\frac{\Gamma(1/4)}{2\pi^{1/4}}\Big\}^4\Big(1 - \frac1{3^2}\Big)\Big\{\Big(1 - \frac1{(1+2i)^2}\Big)\Big(1 - \frac1{(1-2i)^2}\Big)\Big\}\Big(1 - \frac1{7^2}\Big)\cdots = 4 \quad (\texttt{p107-07}),$$

and the values 12, 40, 140, 480, 1650 for the exponents 8, 12, 16, 20, 24 (`p108-02` to
`p109-01`), the complex primes being taken with odd real part. The loose sheets 110 and 111
define $Z(s) = \prod(1-w^{-s})^{-1}$ over the Gaussian primes $w$, write
$Z(s) = \lambda_s\{\Gamma(1/4)\}^{2s}/(5^{s/4}(8\pi)^{s/2})$ with $\lambda_4 = 1/12$,
$\lambda_8 = 1/84$, ..., up to $\lambda_{60}$ (`p110-02` to `-14`), and give the recurrence

$$12\{3x^4Z(4) + 7x^8Z(8) + 11x^{12}Z(12) + \dots\}^2 = 1\cdot7\cdot9\,x^8Z(8) + 3\cdot11\cdot13\,x^{12}Z(12) + \dots \quad (\texttt{p110-07}).$$

- [Layer-0] The tables $\lambda_4, \dots, \lambda_{60}$ and $a_2, \dots, a_{30}$ satisfy the two
  recurrences exactly as read (`p110-03` to `-17`, `p111-10` to `-14`); the constants 12, 40,
  140, 480, 1650 are $1/a_4, \dots, 1/a_{12}$ and agree numerically (`p108-02` to `p109-01`).
- [Literature] For $s = 4k$ the sum $\sum w^{-4k}$ over the nonzero Gaussian integers is a
  rational multiple of $\varpi^{4k}$, $\varpi = \Gamma(1/4)^2/(2\sqrt{2\pi})$, the rational
  numbers being the Hurwitz numbers $E_k$: [Hurwitz1899] (from memory; title and data confirmed,
  not opened). [Layer-0] With $E_1, E_2, E_3 = 1/10, 3/10, 567/130$ (from memory) one gets
  $\lambda_{4k} = 80^kE_k/(4\,(4k)!)$ $= 1/12, 1/84, 1/(6\cdot11\cdot13)$, the first three
  entries of the table (check D1).
- [Interpretation] So the table of page 110 is, up to the factor $80^k/(4(4k)!)$, a table of
  Hurwitz numbers to $k = 15$, and the recurrence `p110-07` is the recurrence for the Laurent
  coefficients of the Weierstrass function of the square lattice (the ledger's remark; from
  memory). For $s \equiv 2 \pmod 4$ the page restricts to $w$ with odd real part.
- [Layer-0] `p111-05` and `p111-07` hold numerically only with the factor of $w = 1$, which is not
  written: see the table of slips.

Sources: [Hurwitz1899]. No commentary on these pages was found; [BerndtRankin1995] was not opened.

Status: **from memory only**.

## 24. A sum over n of 1/((x+ni)^r (x-ni)^s) (page 112)

Pages and entries: 112 (`p112-01` to `-06`).

What the entries say: with $\alpha = 2\pi x$, the sum
$\dfrac1{x^{r+s}} + \dfrac1{(x+i)^r(x-i)^s} + \dfrac1{(x-i)^r(x+i)^s} + \dots$ is expanded in
exponentials $e^{-2\pi kx}$ (`p112-04`), and the same sum multiplied by $\zeta(r+s)$ is written
with $\zeta(r+s-1)$ and the functions $\phi_{-r,s-1}(e^{-2\pi x})$ (`p112-06`).

- [Layer-0] `p112-04` holds numerically to 25 digits for three pairs $(r,s)$ once the general
  term is supplied (ledger); the page writes only its first terms.
- [Literature, read] The notation is that of [Ramanujan1916]: a footnote of
  [HardyRamanujan1918Modular] cites that paper for "the function called by Ramanujan
  $\Phi_{1,6}$".

Status: notation **attributed**; the formula itself is **not identified**.

## 25. Letter on the congruences of p(n) (pages 121, 122) and the printed title of page 133

Pages and entries: 121 (`p121-01`, `-02`), 122 (`p122-01` to `-03`), 133 (`p133-01`, `-02`).

What the entries say. A letter from Fitzroy House describes four methods. The first "gives only
$p(5n+4) \equiv 0 \bmod 5$, $p(7n+5) \equiv 0 \bmod 7$" (`p121-02`); by the second "the
divisibility by 5, 5^2, 5^3 and 7, 7^2, 7^3 is established quite easily"; the third rests on the
Euler products for $\{(1-x)(1-x^2)\cdots\}^n$, $n = 2, 4, 6, 8, 12, 24$, "proved by Mr Mordell"
(`p122-01`); the fourth gives $11^2$; "Thus the divisibility by $5^a7^b11^c$ when
$a = 0,1,2,3$; $b = 0,1,2,3$; $c = 0,1,2$ amounting to $4\times4\times3 - 1$ or 47 cases of the
conjectured theorem are proved" (`p122-03`). Page 133 is a printed title: "Properties of p(n)
and tau(n) defined by the equations" with the two generating functions.

- [Interpretation] The "conjectured theorem" is taken to be Ramanujan's published conjecture: if
  $24n \equiv 1 \pmod{5^a7^b11^c}$ then $p(n) \equiv 0 \pmod{5^a7^b11^c}$. The letter does not
  state it.
- [Layer-0] For $n \le 3000$ that statement holds for the moduli 5, 25, 125, 7, 49, 11, 121 and
  fails for $7^3$: $24\cdot243 \equiv 1 \pmod{343}$ and $p(243) = 133978259344888 \equiv 245
  \pmod{343}$ (check E1). So the cases with $b = 3$, as read and as interpreted, cannot have been
  proved.
- [Literature] The failure for $7^3$ and the corrected exponent of 7 are classical: the modified
  conjecture was proved for powers of 5 and 7 in [Watson1938] and for powers of 11 in
  [Atkin1967] (from memory; titles and data confirmed, not opened). The counterexample
  $p(243)$ is attributed from memory to Chowla (1934; reference not confirmed online).
- [Literature] Page 133 is the title of the manuscript edited in [BerndtOno2001] and in the
  chapter "Ramanujan's Unpublished Manuscript on the Partition and Tau Functions" of
  [AndrewsBerndtIII] (titles confirmed; that the printed title belongs to that manuscript is
  from memory).

Status: **from memory only**; the page-133 link is **attributed** by title.

## 26. The last letter to Hardy: mock theta functions (pages 127 to 131)

Pages and entries: 127 (`p127-01` to `-06`), 128 (`p128-01`, `-02`), 129 (`p129-01` to `-05`),
130 (`p130-01` to `-15`), 131 (`p131-01` to `-14`).

What the entries say: the Eulerian series (A), (B), (C) and their behaviour as
$q = e^{-t}$, $t \to 0$; the description of a "mock theta-function" (`p128-02`); for
$f(q) = 1 + \dfrac{q}{(1+q)^2} + \dfrac{q^4}{(1+q)^2(1+q^2)^2} + \dots$ (`p129-02`) the
statements on its values near roots of unity, the limit
$f(q) + \sqrt{\pi/t}\,e^{\pi^2/(24t) - t/24} \to 4$ for $q = -e^{-t}$ (`p130-01`), and the size of
its coefficients (`p130-02`); four third order, ten fifth order and three seventh order
functions, with relations such as

$$2\phi(-q) - f(q) = f(q) + 4\psi(-q) = \frac{1 - 2q + 2q^4 - 2q^9 + \dots}{(1+q)(1+q^2)(1+q^3)\cdots} \quad (\texttt{p130-08, -09}).$$

- [Layer-0] The relations `p130-08`, `-09`, `-10`, `-15` and `p131-02` to `-06` agree to 60
  coefficients as read; in `p130-10` the numerical factor 3 is not legible and was supplied by
  the computation, and in `p131-03` two overwritten signs were decided by it. The asymptotic
  statements were tested numerically only (`p127-03`, `-04`, `-06`, `p130-01`, `-02`).
- [Layer-0] The fifth order functions defined on pages 130 and 131 are the series of section 4:
  $f(q) = \sum q^{n^2}/(-q;q)_n$ (`p130-11`) is the left side of `p019-05`, and the left sides of
  `p019-01`, `p019-02` are $\phi(-q)$ of `p130-12` and $-\phi(-q)$ of `p131-08` (checks A1, A2).
- [Literature] Third order relations: [Watson1936]; fifth order relations: [Watson1937];
  seventh order functions: [Hickerson1988b]; the size of the coefficients of $f(q)$
  (`p130-02`): [Dragonette1952], [Andrews1966], and the exact formula of [BringmannOno2006];
  the behaviour near roots of unity (`p129-03`, `-04`): [FOR2013]; the claim of `p130-03` that no
  single theta function removes the singularities of $f(q)$: [GriffinOnoRolen2013]; the modern
  framework: [Zwegers2002], [Zagier2009]. All from memory as to which statement is proved where;
  the data of [Dragonette1952], [Andrews1966] were confirmed for this file, the other keys were
  already in the bib.

Status: **attributed**; the definitions of the fifth order functions are **matched** through
section 4 ([HickersonMortenson2014], read there).

Open questions: in `p127-06` the ink has "$\pi^2/(6t)$" in the exponent of (C) while the footnote
of page 128 and the numbers require $\pi^2/(5t)$ (ledger); not known to me whether an edition
notes it.

## 27. Postcard on the number of terms of the series for p(n) (page 132)

Pages and entries: 132 (`p132-01` to `-04`).

What the entries say: taking about $\beta\sqrt n/\log n$ terms, $\beta = 4\pi\sqrt{2/3}[?]$, the
error is $O((\log n)^{-3/2})[?]$; with $\alpha\sqrt n/\log n$ terms,
$\alpha = \tfrac{4\pi}5\sqrt{2/3}$, a single term is $\Omega(\sqrt{\log n})$; so "in order that
$p(n)$ may be the nearest integer to the approximate sum, $s$ need not be taken beyond
$\beta\sqrt n/\log n$ and cannot be taken below $\alpha\sqrt n/\log n$" (`p132-04`).

- [Layer-0] Only the arithmetic of the exponents was checked, by hand in the ledger
  (`p132-02`, `-03`); several glyphs are uncertain.
- [Literature] The series is that of [HardyRamanujan1918]; a convergent form is
  [Rademacher1937] (from memory).
- [Conjecture] The statement on the number of terms is the postcard's; I found no source for it.

Status: **from memory only**; the claim itself is **not identified**.

## Physics-facing references (for later writers)

All bibliographic data below were confirmed online; none of these papers was opened for this
file, so what each is said to contain is the standard description, **from memory**.

| Topic | Keys |
|---|---|
| Mock modular forms and black hole microstate counting | [DMZ2012], [DVV1997], [StromingerVafa1996], [Sen2008] |
| Mock modular forms: definitions and theory | [Zwegers2002], [Zagier2009], [BringmannOno2006], [BringmannOno2010], [FOR2013], [GriffinOnoRolen2013] |
| Rogers-Ramanujan identities, hard hexagon model, Virasoro minimal model characters | [Baxter1980], [ABF1984], [RochaCaridi1985], [KKMM1993], [LepowskyWilson1984] |
| Moonshine and mock modular forms | [EOT2011], [CDH2014], [Gannon2016] |
| Rank, crank and partition congruences | [Dyson1944], [AtkinSwinnertonDyer1954], [AndrewsGarvan1988], [Garvan1988], [Mahlburg2005] |
| Mock theta conjectures | [AndrewsGarvan1989], [Hickerson1988], [Folsom2008] |
| Partition asymptotics | [HardyRamanujan1918], [Rademacher1937] |
| Ramanujan's question theta = 1/3 + 4/(135(n+k)) (letters, not the lost notebook) | [FGKP1995] |

## Entries judged slips on the page

"Recorded" means that I read the remark in the source named. "Not known to me" means only
that; the Andrews and Berndt commentary on these pages was not accessible.

| Entry | Page as written | What holds (ledger) | In the literature |
|---|---|---|---|
| `p058-18` | fifth factor of lambda_21 written a_5 + a_4 + a_2 + a_1 + 1 | with a_3 restored | Recorded in general terms: [BCCL2005b] "We have corrected a misprint in the coefficient of q^21"; [Saikia2015] "he had incorrectly written the coefficient of q^21". Neither says which term, so the agreement is on the line, not on the detail. |
| `p061-03` | list of n with lambda_n = -1 mod a_2 lacks 214 | 214 belongs to the list | Recorded exactly: [BCCL2005b] "Ramanujan missed one value, namely, n = 214". |
| `p061-05` | 115, 123, 139, 155 struck out | they belong to the list | The source's count for this table (23) equals the page's list with the four numbers restored; no remark on the deletion seen. |
| `p061-08` | 17, 23 struck out | they belong to the list | Same: the source's count (19) includes them; no remark seen. |
| `p059-17` | brackets (a_1 + 1) | (a_1 + 2), i.e. a_0 = 2 | [Saikia2015] (2.20) prints the series with "a_0 := 1", as on the page. By computation (scratch script, a = 2 and a = -1/3) S_2 equals (1+a) S_1 and the crank product to 60 terms with a_0 = 2 and only to 1 term with a_0 = 1, and the proof given in that survey substitutes a value equal to 2 at n = 0. The companion formula is stated in [BCCL2005] Theorem 1.3 with A_0 = 2. The original statement of Theorem 2.12 in [BCCL2005] is beyond the pages I could read, so whether the convention is discussed there is not known to me. |
| `p071-23a`, `-23b` | quotient 6 written (1,6)/((3,4)(2,5)), no factor (7) | with (7) | [BCCL2005b] Theorem 4.1 has the factor (f^2(-q^7,-q^42)/f(-q^7)); no remark on page 71 lacking it seen. |
| `p061-16` | q^20 | q^23 | Not known to me. |
| `p004-06` | prefactor 1 + q^3 + q^7 | 1 + q^3 + q^9 | Not known to me. |
| `p006-03` | extra factor psi(q) | without it | Not known to me. |
| `p014-06` | no factor q on the right | with q | Not known to me. |
| `p033-08`, `p033-09` | (1 +- x^3)(1 +- x^6) | (1 +- x^3)(1 +- x^9) | Not known to me. |
| `p049-05` | u_98 = -59 | -58 | Not known to me (the reading itself is disputed between the two readers). |
| `p049-06` | v_94 = -123 | -137 | Not known to me. |
| `p050-16`, `p050-18` | minus sign on the wrong line | exchanged | Not known to me. |
| `p050-17` | subscripts 0, 1, 2 | 0, 2, 4 | Not known to me. |
| `p051-09` | integrand sqrt(Q) dx | sqrt(Q) dx/x | Not known to me. |
| `p053-06`, `-07`, `-08` | denominator f(-x^7) | f(-x) | Not known to me. |
| `p055-09` | exponents 2, 2 | relation with fourth powers | Not known to me. |
| `p056-04` | 5 phi^2(-x) - phi^2(-x^5) | 5 phi^2(-x^5) - phi^2(-x) | Not known to me. |
| `p057-15` | P_{n-2}(ax) | P_{n-2}(a) | Not known to me. |
| `p062-03` | -5q^3, with 1 written under the 5 | +q^3 (Ramanujan's own correction) | Not a slip left standing; not looked for. |
| `p094-09` (added 2026-11-30, as are the rows below) | $T_{12}$ with $\tan^{-1}(2/3)$ and the factor $(13/48)^{s/2}$, i.e. the number $3+2i$ | numerically the term belongs to $3+i$: modulus$^2$ $5/24 = 10/48$, angle $\tan^{-1}(1/3)$ [Layer-0, `p094-09`, two readers; one glyph of the first cosine is uncertain] | Not known to me; [BerndtRankin1995] was not opened. |
| `p097-03` | third term of $\alpha_n$: $2\cos(2n\pi/5 + 8\tan^{-1}2)$ | $2\cos(4n\pi/5 + 8\tan^{-1}2)$ [Layer-0, check B4] | The printed paper has $\tfrac45 n\pi$ ([HardyRamanujan1918Modular], read), as do pages 102, 123, 124. No remark on the letter was seen. |
| `p104-02`, `p126-07` | terms of $p_{12}$: $\dots395.329$ and $-.003$ | computed $\dots395.328051$ and $-.001902$; the two deviations cancel in the sum [Layer-0, check B5] | The printed paper has the same six numbers, .329 and $-0.003$ included ([HardyRamanujan1918Modular], read); it makes no remark, and I saw none elsewhere. Not a disagreement between page and print. |
| `p115-06` | $c_{21} = -2\cos(4n\pi/7 + 6\tan^{-1}3\sqrt3)$ | inner sign minus [Layer-0, `p115-06` and check C3] | The general formula of [BringmannKane2017] (read) gives the minus sign. Whether [Bialek1995], [BerndtBialek2005] or [BerndtRankin1995] remark on the sign in the letter is not known to me. |
| `p125-04` | $C_{1105}$: first factor $2\cos(2[?]n\pi/5 - 8\tan^{-1}2)$ | $2\cos(n\pi/5 - 8\tan^{-1}2)$ [Layer-0, check B6] | Not known to me; the products of page 125 are not in the printed paper as I read it. |
| `p106-03` | $T_{26}$ with $(n + 39/(2\pi))$ | $T_{13}$ [Layer-0, numerical, `p106-03`] | Not known to me. |
| `p111-05`, `p111-07` | products beginning with the factor of $w = 3$ | the factor of $w = 1$ is needed [Layer-0, numerical] | Not known to me. |
| `p122-03` | divisibility by $7^3$ counted among the 47 proved cases | false for $7^3$ under the usual reading of the conjecture: $p(243) \equiv 245 \pmod{343}$ [Layer-0, check E1; Interpretation as to which statement is meant] | Recorded in general terms: the corrected conjecture is the subject of [Watson1938] (title; from memory as to contents). Whether an edition of this letter comments on the 47 cases is not known to me. |
| `p127-06` | exponent $\pi^2/(6t)$ in the asymptotic form of (C) | $\pi^2/(5t)$, as Ramanujan's own footnote on page 128 says [Layer-0, numerical] | Not known to me. |
| `p099-03`, `p100-01` | cosines $2\cos(2n\pi/p + 8\tan^{-1}\theta)$ | $2\cos(2kn\pi/p + 8\tan^{-1}\theta)$ | Recorded by Ramanujan himself in the letter of 28 June 1918 (`p113-03`): "I omitted k in my letter". |

Mismatches that the readers did not attribute to the page (`p017-04`, `p018-05`, `p018-06`,
`p044-14`, `p048-06`, `p056-16`, `p060-01`, `p075-12`, `p080-02`) are readings or abbreviated
statements still open; nothing in the sources read bears on them.

## Not identified

No source was found, or looked for with success, for the following.

- `p087-01` to `p088-07`: the table of p(n) modulo 2, 3, 5, 7, 11 (and 13, 17, 19, 23) for
  n up to 150 with tallies of residues. The general description of section 15 applies; a
  published discussion of this table was not found.
- `p086-01` to `-09`: three rows of coefficients of slowly growing series and 0/1 rows.
- `p064` to `p068`, `p072`, `p073`, `p083`, `p084`: scratch arithmetic (rows of integers with
  multiplicities, signed sums), beyond the general remark quoted in section 15.
- `p059-15`: the marginal numbers of page 59; the source also calls them unexplained.
- `p049-07` (u_175 = 2?000) and the purpose of the values at n = 1000 to 1004.
- `p048-06` and `p048-07`: the second, nested approximation to the zero x(a) and its value
  1/(5((7/9)sqrt3 - 1)) at a = 1.
- `p052-03`: the small table of moduli of degrees 1, 3, 9; `p052-07` to `-09`: the formula for
  1/t^5 + t^5 with the constant C.
- `p056-14`: the heavily corrected formula with Q and F.
- `p021` (asymptotics as q -> 1 of three q-series), `p026` (asymptotic expansion): no source
  looked up.
- `p017-04`, `p018-05`, `p018-06`, `p060-01`, `p080-01`, `p080-09` (expansion under the blank
  right side): unresolved readings.
- Pages 1, 5, 10 to 12, 15, 16, 30, 32, 40 to 42: the two- and three-parameter transformations
  (a, b, c). They are presumably treated in [AndrewsBerndtII] (chapters "The Heine
  transformation", "The Sears-Thomae transformation", "Bilateral series", "Well-poised series",
  "Bailey's lemma and theta expansions": titles confirmed, contents not seen) and in
  [Andrews1981LN2]; no entry was matched, so these stay **from memory only**.

Pages 89 to 133 (added 2026-11-30). With these items the list covers all 133 pages.

- `p089-02`, `p089-03`: rows 161 to 200 of the table of $p(n)$ modulo 2, 3, 5, 7, 11 (not
  readable) and the numerals beside them; as for pages 87 and 88, no published discussion of the
  table was found (section 16).
- `p090-01` to `-09`: the sheet solving $e^x = 10^6x^{10^6}$ by successive approximation,
  $x = 10^6(16.45 + \eta'')$, and the isolated number 357.37 at its head. No source was looked
  up with success; the purpose of the computation is not stated on the page.
- `p091-01`, `p092-01`, `p133-01`, `-02`: printed pages of the facsimile volume, not manuscript.
- `p094-09`: the term $T_{12}$ (see the table of slips); `p096-02`: the lower bound for the
  number of representations by three fourth powers.
- `p097-05`, `p100-06`, `p101-01` to `-05`: the two statements on the number of terms that give
  the nearest integer for the coefficients of $1/E_6$, and their proof. The place where the
  letter is edited is known ([BerndtRankin1995], not opened); whether the statements have been
  proved in print is not known to me.
- `p098-03`: the exact equality
  $(1+\tfrac17)(1+\tfrac1{11})(1+\tfrac1{19}) = \sqrt{2(1-3^{-2})(1-7^{-2})(1-11^{-2})(1-19^{-2})}$.
- `p102-09` to `-11`, `p103-06`, `-07`, `p118-04`: the vanishing of the series at negative
  integers $n$. For $1/E_6$ the printed paper states it without proof (section 20); for the
  other functions no source was read.
- `p106-02`, `-03`, `p119-13`, `p120-02`: the coefficients of $1/\phi(x)^2$ with the factors
  $(n + 3\mu/(2\pi))$; presumably in [BBY2002], not opened.
- `p107-01` to `p111-14`: the products for powers of $\Gamma(1/4)$ and the tables $\lambda_s$,
  $a_s$; identified with Hurwitz numbers from memory and by three values only (section 23); no
  commentary found. `p109-02`, `-03`: the announced analogues for $\Gamma(1/6)$, $\Gamma(1/3)$.
- `p112-01` to `-06`: the expansion of $\sum_n (x+ni)^{-r}(x-ni)^{-s}$.
- `p120-01`, `-03`, `-04`: fragments and rough arithmetic on the back of the sheet of page 119.
- `p124-01` (the value $e^{.0579\dots}$ of $\tfrac12C$, last digits uncertain), `p124-21` (the
  argument of $\tan^{-1}$ in $c_{41}$, under a blot), `p124-23` (struck lines on the number of
  cosines), `p125-07`, `p125-08` (scratch work).
- `p132-01` to `-04`: the postcard on the number of terms of the series for $p(n)$.
