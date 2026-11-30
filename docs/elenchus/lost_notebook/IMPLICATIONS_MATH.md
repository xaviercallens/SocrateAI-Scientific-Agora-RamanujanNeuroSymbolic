# The re-read lost notebook and letters: what they contribute to mathematics

Scope. This document covers the mathematics only. Physics is treated in a companion document;
the one physical remark made here is in section 3. Sources inside the repository:
`LEDGER_SUMMARY.md`, `IDENTIFICATIONS.md`, `SEQUENCES.md`, `pages/pNNN.md`, `ledger/pNNN.json`
(this directory), and the section "Image re-read of the letters, 2026-11-29" of
`docs/elenchus/T2_QUEUE.md`.

Two page numberings occur and must not be confused. "Manuscript page NNN" (entry ids `pNNN-xx`)
is a page of the Narosa facsimile [Narosa1988]. "Letter image 67 to 76" is one of the eight
photographed letter pages handled in `T2_QUEUE.md` and in the Lean files `RamanujanOno67.lean`
to `RamanujanOno76.lean`. Manuscript page 75 and letter image 75 are different sheets.

## Tags

| Tag | Meaning |
|---|---|
| **[Lean ✓]** | Proved in Lean 4 with Mathlib in this repository; the theorem and file are named. The names were checked with `grep`; the build was not re-run for this document. |
| **[Layer-0]** | Exact or numerical computation done in this repository; the entry id or script is given. |
| **[Literature]** | Published theorem; the key resolves in `dualscale/refs/bib/dualscale.bib`. |
| **[Interpretation]** | A reading of the ink, or a judgement about it. Not a theorem. |
| **[Conjecture]** | A mathematical statement that is not proved. |

One sentence, one tag. When an entry was compared with a formula in a published source, two
things are kept apart: the comparison is work done in this repository (**[Layer-0]**, recorded in
`IDENTIFICATIONS.md`; the scripts of that comparison were not kept), and the theorem is the
source's (**[Literature]**).

A *q-series* is a power series in a variable $q$ (Ramanujan often writes $x$). The notation
$(a;q)_n = (1-a)(1-aq)\cdots(1-aq^{n-1})$, with $(a;q)_\infty$ for the infinite product, is used
throughout, and $(a,b;q)_\infty$ means $(a;q)_\infty(b;q)_\infty$. Ramanujan's $f(-x)$ is
$(x;x)_\infty$. Because the pages use the letters $\phi$, $\psi$, $f$ for several different
functions, this document adds a subscript for the order (for instance $\phi_3$, $\psi_6$,
$\phi_{10}$) and writes $\Phi$, $\Psi$ for the two series of page 20, as
[HickersonMortenson2014] does; the subscripts and capitals are not on the pages.

## 1. What the re-reading established

AI agents read all 133 manuscript pages from the facsimile images, and the 8 letter images. Each
page was read by one AI reader and then re-read against the image by a second AI reader who had
the first transcription; the two readings are therefore not independent. In some cells the
computed values were already known to the reader, and the ledger notes say where (for instance
`p088-01`, `p104-01`). The field `second_reader` of the 1514 rows reads "agree" 1413 times,
"corrected" 68 times, "added" 23 times and "disputed" 10 times. **[Layer-0]** (count over
`ledger/pNNN.json`) No human has confirmed any reading.

The result is a ledger of 1514 rows: 812 "verified to $N$", 35 mismatches, 667 not checked
(`LEDGER_SUMMARY.md`). **[Layer-0]** A row is one statement at one parameter value, or a labelled
variant that is not on the page; a single line of the manuscript can give several rows.

- **Verified to $N$** means: the two sides, as read, were expanded by exact rational arithmetic
  and their first 60 coefficients agree (fewer where the note says so, for instance 13 values for
  the table `p104-01`). This is evidence that the reading is right. It is not a proof of the
  identity: two different power series can share 60 coefficients.
- **Mismatch** means the two sides, as read, differ at some coefficient. Either the reading is
  wrong or the page is. The second reader re-read every mismatch.
- **Not checked** means the statement is not a power-series identity (prose, a definition, an
  integral, an asymptotic formula, a scratch table) or could not be read well enough to test.
  Several of these rows carry a numerical test instead, which the notes record.

What is not established: that any reading equals what Ramanujan wrote; that any identity is true
beyond the coefficients computed; and anything new. The 667 unchecked rows are almost half the
ledger, and from manuscript page 57 on they are the majority. **[Layer-0]** (`LEDGER_SUMMARY.md`)

## 2. The mathematics on the pages, by family

### Mock theta functions

A *mock theta function*, in Ramanujan's last letter (manuscript pages 127 to 131), is a
$q$-series that behaves near every root of unity like a modular form, without being one.
**[Interpretation]** (a paraphrase of the prose of those pages as read, not a definition in the
modern sense) In the last letter he grouped his examples by "order" 3, 5 and 7; the order is a
label, not a defined quantity. Functions found in the lost notebook were later called sixth order
[AndrewsHickerson1991] and tenth order [Choi1999]; these names are not on the pages.
**[Literature]**

- Order 3, last letter, manuscript page 130, `p130-08` and `p130-09`:
  $$2\phi_3(-q) - f_3(q) = f_3(q) + 4\psi_3(-q) = \frac{1 - 2q + 2q^4 - 2q^9 + \cdots}{(1+q)(1+q^2)(1+q^3)\cdots},$$
  with the three third order functions as defined on pages 129 and 130 (`p129-02`, `p130-04`,
  `p130-05`; the page writes $f$, $\phi$, $\psi$):
  $f_3(q)=\sum_{n\ge0} q^{n^2}/(-q;q)_n^2$, $\phi_3(q)=\sum_{n\ge0} q^{n^2}/(-q^2;q^2)_n$,
  $\psi_3(q)=\sum_{n\ge1} q^{n^2}/(q;q^2)_n$. Both equalities agree to 60 terms. **[Layer-0]**
  In `p130-09` the first factor of the denominator is blotted and $(1+q)$ was supplied from the
  general term; for that factor the agreement supports a reconstruction, not a reading.
  **[Interpretation]**
- Order 5, page 19, `p019-05`:
  $$\sum_{n\ge0}\frac{q^{n^2}}{(-q;q)_n} = \frac{\sum_{m\in\mathbb Z}(-1)^m q^{5m^2}}{(q,q^4;q^5)_\infty} - 2\Phi(q^2),\qquad \Phi(q) = -1+\sum_{m\ge0}\frac{q^{5m^2}}{(q;q^5)_{m+1}(q^4;q^5)_m}.$$
  On the page $\Phi$ is written $\phi$ and is defined on page 20 (`p020-09`). The two sides agree
  to 60 terms. **[Layer-0]** The left side is the fifth order function called $f_0(q)$ in the
  literature, and the line as transcribed is the same formula as equation (0.1) of
  [HickersonMortenson2014]. **[Layer-0]** (comparison recorded in `IDENTIFICATIONS.md`, section 4;
  scripts not kept) The identity is one of the mock theta conjectures, proved in [Hickerson1988].
  **[Literature]**
- Page 60, `p060-03`: an expression with no equality sign,
  $\dfrac{1-q^2-q^3+\cdots}{(1-q)^2(1-q^4)^2\cdots} + \dfrac{q}{1-q} + \dfrac{q^3}{(1-q^2)(1-q^3)} + \cdots$.
  The ledger row `p060-03-id` (an identification, not a line of the page) finds that it agrees to
  60 terms with $1 + 3\,\Phi(q)$, $\Phi$ as above. **[Layer-0]** The second series,
  $q/(1-q)+q^3/((1-q^2)(1-q^3))+\cdots$, agrees to 60 terms with $\chi_0(q)-1$, where
  $\chi_0(q)=\sum_{n\ge0}q^n/(q^{n+1};q)_n$ is a fifth order function. **[Layer-0]**
  (`p060-03-id`; a 60-term agreement, no source was read for this second form of $\chi_0$) If
  both agreements are equalities, the line has the shape
  $\chi_0(q) = 2 + 3\Phi(q) - (\text{theta quotient})$. **[Interpretation]** A statement of
  that shape for $\chi_0$ is in [HickersonMortenson2014], (4.15) with (4.21), and belongs to the
  mock theta conjectures proved in [Hickerson1988]. **[Literature]** That page 60 is a working
  sheet for this relation is a reading. **[Interpretation]**
- Functions later called sixth order, page 13, `p013-11`:
  $$q^{-1}\psi_6(q^2) + \frac{1}{1-q} + \frac{q(1+q)}{(1-q)(1-q^3)} + \cdots = (1+q)^2(1+q^3)^2(1+q^5)^2\cdots(1+q+q^5+\cdots),$$
  where, from `p013-08` (the page writes $\psi$),
  $\psi_6(q) = \frac{q}{1+q} - \frac{q^4(1-q)}{(1+q)(1+q^2)(1+q^3)} + \cdots = \sum_{n\ge0}(-1)^n q^{(n+1)^2}(q;q^2)_n/(-q;q)_{2n+1}$.
  The two sides agree to 60 terms. **[Layer-0]**
- Functions later called tenth order, page 9: four definitions, e.g. `p009-01` (the page writes
  $\phi$),
  $\phi_{10}(q) = \frac{1}{1-q} + \frac{q}{(1-q)(1-q^3)} + \frac{q^3}{(1-q)(1-q^3)(1-q^5)} + \cdots$,
  and eight numbered relations. Relation (1), `p009-05`, agrees to 60 terms, but part of its right
  side is hidden by ink and was fixed by the computation, so the agreement supports a
  reconstruction, not a reading. **[Layer-0]** Relations (7) and (8) contain an integral and were
  only tested numerically (difference below $10^{-30}$ at $n=1$, $2$ and $1/2$, `p009-11`,
  `p009-12`). **[Layer-0]** In `p009-11` the sign of one exponent is not legible and was fixed by
  that numerical test, so there too the agreement supports a reconstruction, not a reading.
  **[Interpretation]**

### Partial and false theta functions

A *partial theta series* is a theta series summed over $n\ge0$ instead of all integers; a *false
theta series* has the exponents of a theta series and the wrong signs. Page 29, `p029-01`
(checked at $a=2$):
$$1 - \frac{ax(1+ax)}{1+ax^2} + \frac{a^2x^2(1+ax)(1+ax^3)}{(1+ax^2)(1+ax^4)} - \cdots = 1 - ax + a^2x^3 - a^3x^6 + \cdots .$$
Page 13, `p013-01`: $\frac{1}{1+q} - \frac{q^2(1-q)}{(1+q)(1+q^2)(1+q^3)} + \cdots = 1 - q + q^3 - q^6 + \cdots$.
Both agree to 60 terms. **[Layer-0]**

### Rogers-Ramanujan identities and the continued fraction

An identity "of Rogers-Ramanujan type" equates a sum over $n$ with a theta series divided by an
infinite product. Page 24, `p024-04`:
$$\sum_{n\ge0}\frac{q^{2n^2}}{(-q;q^2)_n(q^4;q^4)_n} = \frac{\sum_{m\in\mathbb Z}(-1)^m q^{m(7m+1)/2}}{(q^2;q^2)_\infty}$$
(agrees to 60 terms). **[Layer-0]** The Rogers-Ramanujan continued fraction is
$R(x) = x^{1/5}/(1 + x/(1 + x^2/(1 + \cdots)))$. Page 48, `p048-10`, with $\rho$ Ramanujan's
letter for it:
$$3 + 7x - 13x^4 - 17x^7 + \cdots = \Big(\frac{3}{\rho^2} + \rho^3\Big)\{(1-x^5)(1-x^{10})\cdots\}^3\,x^{2/5}$$
(agrees to 60 terms). **[Layer-0]** The line as transcribed is the same formula as Entry 1.3.1 of
[AndrewsBerndtI], recomputed from the source to 60 coefficients. **[Layer-0]** (comparison
recorded in `IDENTIFICATIONS.md`, section 11; scripts not kept) The proof is in that book.
**[Literature]** Page 49 tabulates, for $n\le100$, the power-series coefficients $u_n$ of
$1/(1+x/(1+x^2/(1+\cdots)))$ and $v_n$ of its reciprocal; the cells as read equal the exact
coefficients except the two discussed in section 4, and three cells of `p049-03` were overwritten
on the page and read with the computed value in hand. **[Layer-0]** (`p049-03` to `p049-06`)

### Crank tables and rank/crank dissections

The *rank* of a partition is its largest part minus its number of parts [Dyson1944].
**[Literature]** The *crank* is a second statistic, defined in [AndrewsGarvan1988]; for $n>1$ the
coefficient of $x^mq^n$ in $\prod_{k\ge1}(1-q^k)/((1-xq^k)(1-q^k/x))$ is the number of
partitions of $n$ with crank $m$ [AndrewsGarvan1988]. **[Literature]** Write
$\sum_{n\ge0}\lambda_n q^n$ for this product; the exception at $n=1$ is visible in
$\lambda_1 = x + x^{-1} - 1$, which is not a count. Page 58 begins, with no heading (`p058-01`),
$$1 + q(a_1-1) + q^2a_2 + q^3(a_3+1) + q^4(a_4+a_2+1) + \cdots,\qquad a_k = x^k + x^{-k},$$
and continues to $q^{21}$. These five coefficients equal $\lambda_0,\dots,\lambda_4$; the check
is an exact comparison of Laurent polynomials in $x$. **[Layer-0]** [BCCL2005b] states the same
identification of pages 58 and 59. **[Literature]**

Page 61 holds nine lists of integers, with no heading. By computation each list is attached to
one congruence for $\lambda_n$, for instance $\lambda_n\equiv-1$ modulo $a_2$; here "modulo
$a_2$" means that the difference is divisible by $a_2$ in the ring of Laurent polynomials in $x$
with integer coefficients. Six of the nine lists equal the computed set for $n\le320$
(`p061-01`, `-02`, `-04`, `-06`, `-07`, `-09`; agreement on a finite range). Three do not as left
on the page: `p061-03` lacks 214, and in `p061-05` and `p061-08` numbers that belong to the set
are struck out (section 4). **[Layer-0]** [BCCL2005b] describes page 61 as rougher drafts of nine
of its ten tables (Table 6 is missing), and records the omission of 214. **[Literature]** The
nine lists were put in correspondence with Tables 1 to 5 and 7 to 10 of that source on the counts
and on the values the text names only, because the tables themselves were not legible in the copy
read. **[Layer-0]** (comparison recorded in `IDENTIFICATIONS.md`, section 1)

A *dissection* splits a series by the residue of the exponent. Page 20 defines (`p020-01`,
`p020-02`, with $n=1$ or $2$)
$$F(q) = \prod_{k\ge1}\frac{1-q^k}{1-2q^k\cos\frac{2n\pi}{5}+q^{2k}},\qquad f_{\mathrm{rank}}(q) = \sum_{m\ge0}\frac{q^{m^2}}{\prod_{k=1}^m\big(1-2q^k\cos\frac{2n\pi}{5}+q^{2k}\big)}$$
(the page writes $f$ for the second; the second factor is written on the page with the angle
$4n\pi/5$, which the readers treat as a slip, see the note of `p020-01`). $F$ is the product
above at $x=e^{2\pi in/5}$, and $f_{\mathrm{rank}}$ is the generating function of the rank at
the same point. Page 20 also defines (`p020-05` to `p020-10`)
$$A(q)=\frac{\sum_{m\in\mathbb Z}(-1)^mq^{m(5m+1)/2}}{(q,q^4;q^5)_\infty^2},\quad B(q)=\frac{(q^5;q^5)_\infty}{(q,q^4;q^5)_\infty},\quad C(q)=\frac{(q^5;q^5)_\infty}{(q^2,q^3;q^5)_\infty},\quad D(q)=\frac{\sum_{m\in\mathbb Z}(-1)^mq^{m(5m+3)/2}}{(q^2,q^3;q^5)_\infty^2},$$
the series $\Phi$ of `p019-05` above, and
$\Psi(q) = -1+\sum_{m\ge0}q^{5m^2}/((q^2;q^5)_{m+1}(q^3;q^5)_m)$. `p020-03` gives the
5-dissection
$F(q^{1/5}) = A - 4q^{1/5}\cos^2\frac{2n\pi}{5}B + 2q^{2/5}\cos\frac{4n\pi}{5}C - 2q^{3/5}\cos\frac{2n\pi}{5}D$,
with $A,B,C,D$ taken at $q$, and `p020-04` the component of $f_{\mathrm{rank}}(q^{1/5})$ in
integer powers of $q$, $A(q) - 4\sin^2\frac{n\pi}{5}\Phi(q)$. Each component agrees with the
computed one on 60 packed coefficients (30 exponents, two integer coordinates each), at $n=1$.
**[Layer-0]** Both lines were found, by algebra, to be the same as Entries 2.1.1 and 2.1.2 of
[AndrewsBerndtIII]. **[Layer-0]** (comparison recorded in `IDENTIFICATIONS.md`, sections 2 and
3) The proofs are in that book. **[Literature]**

### Letters and loose sheets, manuscript pages 97 to 126

Those on the coefficients of $1/E_6$ and similar quotients are pages 97 to 106, 114 to 120 and
123 to 126. The range also holds Euler products for powers of $\pi$ and over Gaussian primes
(107 to 109), loose sheets on a zeta function of the Gaussian integers (110 to 112), a letter of
28 June 1918 about proofs (113) and a letter on the congruences of $p(n)$ (121 and 122).
**[Layer-0]** (`LEDGER_SUMMARY.md`; topics as read)

With $E_6 = 1 - 504\sum_{n\ge1}\sigma_5(n)x^n$, where $\sigma_5(n)$ is the sum of the fifth
powers of the divisors of $n$, Ramanujan studies $\sum p_n x^n = 1/E_6$ and states a series for
$p_n$ as a sum of exponentials, which the page treats as exact (`p102-03`: "If $n$ is 0 or a
positive integer, then $\tfrac12 C p_n = \dots$"). **[Interpretation]** That a series of this
kind for the coefficients of $1/E_6$ is exact, not only asymptotic, is a published theorem
[HardyRamanujan1918Modular]; the lost-notebook formulas of this family are treated in [BBY2002].
**[Literature]** (neither source was opened for this document, and the series of page 102 was not
compared with them) Page 104, `p104-01`, tabulates
$p_0=1,\ p_1=504,\ p_2=270648,\dots,\ p_{12}=524663917940510191509934144603104$; the 13 values
as read equal the exact coefficients; two faint digit groups (the last digit of $p_2$, the digits
504 of $p_6$) were read with the computed values in hand. **[Layer-0]** Below it (`p104-02`) he
adds six terms of the series for $n=12$ and obtains $p_{12}$ exactly; the addition is exact as
written. Recomputed at 60 digits, the terms agree with the page except that two are off by one
unit in the last place ($.329$ for $.328$, $-.003$ for $-.002$); the two deviations cancel.
**[Layer-0]** The first three terms were recomputed from the constants on page 102. The last
three use a formula for $c_\mu(n)$ derived by the second reader, not read from the page and not
checked against a source; the deviation $-.003$ / $-.002$ rests on that derivation.
**[Interpretation]** This is a numerical test of six terms of the series, not a check of the
series; the row is "not checked". Page 117, `p117-01`, is of another kind:
$15(1-2x+2x^4-\cdots)^8 = -Q(x) + 16\,Q(x^2)$ with $Q(x) = 1+240\sum_{n\ge1} n^3x^n/(1-x^n)$
(agrees to 60 terms). **[Layer-0]**

### Letter on sums of fourth powers (manuscript pages 93 to 96)

Ramanujan proposes to replace $1+2x+2x^{16}+2x^{81}+\cdots$ by a series built on the form
$\mu^2+\mu\nu+\nu^2$. **[Interpretation]** (a reading of the prose of page 93) `p093-04`:
$\sum x^{\mu^2+\mu\nu+\nu^2} = 1 + 6\big(\frac{x}{1-x} - \frac{x^2}{1-x^2} + \frac{x^4}{1-x^4} - \frac{x^5}{1-x^5} + \cdots\big)$
(agrees to 60 terms). **[Layer-0]** `p094-02`: $\mu^4+\nu^4+(\mu+\nu)^4 = 2(\mu^2+\mu\nu+\nu^2)^2$,
expanded by hand in the ledger note (ledger status NOT_CHECKED) and expanded again with `sympy`
for this document (one line, not kept as a script): the difference of the two sides is 0.
**[Layer-0]** The rest is a conditional argument and asymptotic terms
$T_1,\dots,T_{12}$; the terms $T_2$ to $T_6$ pass a numerical test, and $T_{12}$ as read does not
(`p094-09`: $(13/48)^{s/2}$ and $\tan^{-1}(2/3)$ on the page, $(5/24)^{s/2}$ and $\tan^{-1}(1/3)$
computed). **[Layer-0]** Whether that is a slip or a misreading of a struck line is open.
**[Interpretation]**

### Residue tables of $p(n)$ (manuscript pages 87 to 89)

A five-column table of the partition function $p(n)$ modulo 2, 3, 5, 7, 11, for $n$ up to 200,
with tallies of how often each residue occurs. Every legible cell of pages 87 and 88 (left table)
equals the computed residue, e.g. 42 of 47 cells legible in `p087-01`, all in agreement.
**[Layer-0]** A comparison restricted to legible cells confirms the identification of the table;
it says nothing about the cells that could not be read. On page 89 only 27 cells of 250 could be
read (`p089-01`), and the column of `p088-01` was first transcribed with the computed table
already available. **[Layer-0]** No published discussion of this table was found in the few
sources that could be opened (most of the Andrews-Berndt volumes were not accessible, and
`IDENTIFICATIONS.md` covers pages 1 to 88 only); this says nothing about whether one exists.
**[Interpretation]**

## 3. What came next in the literature

- **Mock theta functions.** Watson proved the third order relations of the last letter
  [Watson1936] and treated the fifth order [Watson1937]. Andrews described the lost notebook
  after finding it in 1976 [Andrews1979]. The fifth order statements of pages 19 to 23, known as
  the mock theta conjectures, were shown equivalent to one another in two groups
  [AndrewsGarvan1989] and proved by Hickerson [Hickerson1988]; the sixth order functions are
  treated in [AndrewsHickerson1991] and [BerndtChan2007], the tenth order in [Choi1999] and
  [Zwegers2010]. **[Literature]**
- **The structural answer.** Zwegers showed that, after multiplication by a suitable rational
  power of $q$ and addition of a specific non-holomorphic function (its *completion*), a mock
  theta function becomes a real-analytic modular form of weight $1/2$ on a congruence subgroup,
  or a component of a vector of such functions [Zwegers2002]. **[Literature]** A real-analytic
  function that is annihilated by the weight-$k$ hyperbolic Laplacian, transforms like a modular
  form of weight $k$ and has at most a prescribed growth at the cusps is a *harmonic Maass form*;
  mock theta functions, multiplied by the power of $q$ just mentioned, are holomorphic parts of
  such forms [Zagier2009]. **[Literature]** With this theory Bringmann and Ono proved an exact
  formula for the coefficients of the third order function $f_3(q)$ [BringmannOno2006].
  **[Literature]** They also showed that the rank generating function at a root of unity other
  than 1, again after multiplication by a power of $q$, is the holomorphic part of a harmonic
  Maass form [BringmannOno2010]; this is the kind of series worked on pages 18 to 20 and 74 to
  80. **[Literature]** Folsom gave a proof of the mock theta conjectures by the same method
  [Folsom2008]. **[Literature]**
- **Rank, crank, congruences.** Dyson conjectured that the rank explains $p(5n+4)\equiv0$ (mod 5)
  and $p(7n+5)\equiv0$ (mod 7), and asked for a "crank" for 11 [Dyson1944]; Atkin and
  Swinnerton-Dyer proved the rank statements [AtkinSwinnertonDyer1954]; Andrews and Garvan found
  the crank [AndrewsGarvan1988], [Garvan1988]; Mahlburg proved that the crank counts satisfy
  infinitely many congruences modulo powers of every prime at least 5 [Mahlburg2005]. **[Literature]** The tables of pages 58 to
  61 concern the same generating function, and were written decades before the crank was
  defined [BCCL2005b]. **[Literature]** Whether Ramanujan attached a combinatorial meaning to it is not
  shown by the pages. **[Interpretation]**
- **Rogers-Ramanujan.** The identities of this type were catalogued by Slater [Slater1952].
  **[Literature]** According to [BaruahSarma2025], the formulas of page 50 for
  $\sum c(5n+j)q^n$, the 5-dissection of the coefficients of the continued fraction, were proved
  in [Andrews1981LN3]. **[Literature]** (second-hand: the Andrews paper was not opened, and its
  formulas were not compared with `p050-05` and the entries that follow)
- **Partition asymptotics.** The Hardy-Ramanujan series for $p(n)$ [HardyRamanujan1918] is
  asymptotic; Rademacher replaced it by a convergent exact series [Rademacher1937].
  **[Literature]** The series for the coefficients of $1/E_6$ is of the same family and is exact
  [HardyRamanujan1918Modular]; Rademacher's work concerns $p(n)$, not this series.
  **[Literature]** The letters and sheets of the lost notebook on quotients of Eisenstein series
  are the subject of [BBY2002]. **[Literature]** (these two sources were not opened for this
  document; what they contain is stated from their titles and from the standard description)
- **One remark on physics.** In [DMZ2012] the generating functions that count the microstates of
  certain supersymmetric black holes in a string-theory model are shown to be mock modular.
  **[Literature]** (source not opened for this project; standard description) These are not
  astrophysical black holes. This is a mathematical derivation inside a theory that has no
  experimental confirmation; nothing on these pages concerns physics. **[Interpretation]**

## 4. The errors

The table shows a selection of the mismatch rows. Each row is "a slip on the page as read by two
AI readers", unless the last column says otherwise. "Recorded" refers to what `IDENTIFICATIONS.md` could read in the
sources; "not found" means only that, since most of the Andrews-Berndt commentary was not
accessible.

| Entry | On the page, as read | What the computation shows | In the literature |
|---|---|---|---|
| `p061-03` | list for $\lambda_n\equiv-1$ mod $a_2$ lacks 214 | 214 belongs (computed to $n=320$) | Recorded exactly in [BCCL2005b] |
| `p058-18` | fifth factor of $\lambda_{21}$: $a_5+a_4+a_2+a_1+1$ | exact with $a_3$ restored | Recorded in general terms in [BCCL2005b], [Saikia2015] |
| `p059-17` | brackets $(a_1+1)$ | agrees to 60 terms with $(a_1+2)$, that is $a_0=2$ | [Saikia2015] (2.20) prints the series with $a_0:=1$; its proof uses the value 2 at $n=0$, and [BCCL2005] Theorem 1.3 has $A_0=2$. The original statement in [BCCL2005] was not read, so whether the convention is discussed there is not known |
| `p049-06` | $v_{94}=-123$ | coefficient is $-137$ | Not found |
| `p049-05` | $u_{98}=-59$ | coefficient is $-58$ | Not found; reading disputed between the readers |
| `p053-06`, `-07`, `-08` | denominator $f(-x^7)$, three times | agrees to 60 terms with $f(-x)$ | Not found |
| `p056-04` | $5\phi^2(-x)-\phi^2(-x^5)$, where in this row $\phi(x)=\sum_{n\in\mathbb Z}x^{n^2}$ is Ramanujan's theta function | agrees to 60 terms with the arguments exchanged | Not found |
| `p057-15` | $P_n(a)=P_{n-1}(a)+ax^nP_{n-2}(ax)$ | fails at $(n,a)=(8,2)$ (first difference at $x^9$); with $P_{n-2}(a)$ the two sides are equal at $(n,a)=(8,2)$. Only this case was computed | Not found |
| `p050-17` | subscripts 0, 1, 2 | agrees to 60 terms with 0, 2, 4 | Not found |
| `p033-08`, `-09` | $(1\pm x^3)(1\pm x^6)$ | agrees to 60 terms with $(1\pm x^3)(1\pm x^9)$ | Not found; reading disputed between the readers |
| `p014-06` | no factor $q$ on the right | agrees to 60 terms with it | Not found; the right side is faint in the facsimile, so a fault of the reproduction is not excluded |
| `p006-03` | extra factor $1+q+q^3+q^6+\cdots$ | agrees to 60 terms without it | Not found |
| `p048-06` | closed form for a zero, no error term | agrees to $1/a^{10}$, differs at $1/a^{11}$ (97760 against 97763) | An approximation, not a slip; not found |

The third column is **[Layer-0]** (ledger entries named). In the fourth column, the remarks
quoted from [BCCL2005b], [Saikia2015] and [BCCL2005] in the first three rows are **[Literature]**
as read in `IDENTIFICATIONS.md`; "not found" is a statement about the few sources opened and
nothing more. For `p057-15`, the corrected form is called the standard recurrence of the
convergents in the ledger note; that general statement was not computed here. **[Interpretation]**

`IDENTIFICATIONS.md` lists 26 of the 35 mismatch rows under "judged slips on the page" and 9 as
open readings. **[Layer-0]** (count against the ledger) Of the 26, four have a reading disputed
between the two readers (`p049-05`, `p033-08`, `p033-09`, `p051-09`), one is a line corrected by
Ramanujan himself (`p062-03`), two are deletions of correct numbers and not wrong statements
(`p061-05`, `p061-08`), and one may be a fault of the facsimile (`p014-06`). So "26 slips" would
overstate what is known. **[Interpretation]**

The four letter items that are legible and numerically false as written (`T2_QUEUE.md`):

| Letter image, item | What the ink says | What the numbers say |
|---|---|---|
| 70/71, III (3) | a divisor sum with the $\tfrac12 d(n)$ term, as an equality | residual 0.35, 1.5, 7.8, 68 at $n=1,10^2,10^4,10^6$: an approximation |
| 73, (7) | $\sinh$ in all three denominators | differs by $2.3\times10^{-10}$; agrees to 40 digits with $\cosh((2k+1)\pi)-\cosh\pi$ |
| 73, (8) | $\frac{\pi}{8}\coth^2\frac{5\pi}{2} - \frac{4689}{11890}$ | equal in magnitude to 40 digits, opposite in sign |
| 75, (7) | the coefficient of $1/(1-2x+2x^4-\cdots)$ is the *nearest integer* to $\frac{1}{4n}\big(\cosh\pi\sqrt n - \frac{\sinh\pi\sqrt n}{\pi\sqrt n}\big)$ | first fails at $n=20$ (coefficient 7336, expression $7336.516\ldots$, nearest integer 7337); for $20\le n\le59$ it fails except when $n\equiv1$ modulo 3 (it holds again at $n=22, 25, 28, \dots$) |

**[Layer-0]** (`T2_QUEUE.md`; the last row was recomputed for this document with `mpmath` for
$1\le n\le59$) The last one is also a theorem: **[Lean ✓]**
`ono75_item7_nearest_integer_literal_false`, in
`dualscale/lean/DualScale/Elenchus/Candidates/RamanujanOno75.lean`, proves the negation of the
literal reading using $n=36$, where the coefficient is 504886 and the expression is below
504885.5. It refutes the literal sentence only; an asymptotic meaning is not excluded.
**[Interpretation]**

Why include these. First, the errors are part of the evidence: a transcription in which every
line checks would suggest that the readers corrected the page from the computation, and in
several rows (`p049-05`, `p033-08`) the first reader did exactly that and the second reader
restored the ink. Second, the slips are of a recognisable kind (a term carried down from the line
above, a subscript, one cell in a table of 200) and none touches a method: in almost every case
the corrected form agrees to 60 terms. Third, an account that hides them describes an oracle, not
a mathematician working by hand on scratch paper. **[Interpretation]**

## 5. What a machine can and cannot certify here

Three different things are in play.

1. **Reading**: that the ink says X. Supported by two readers and, indirectly, by a computation
   that would fail for most misreadings. Never certified.
2. **Truth to finite order**: that X holds for 60 coefficients. Certified by exact arithmetic
   (Layer-0), for the reading.
3. **Proof**: that X holds. Certified only by a kernel-checked proof, or cited from the
   literature.

What is kernel-checked today from this re-reading, all in
`dualscale/lean/DualScale/Elenchus/Candidates/` and all about the *letter images*: **[Lean ✓]**

- `RamanujanOno75.lean`: `ono75_item7_nearest_integer_literal_false` (above);
  `ono75_item2_case_one`, `_two`, `_three` (item (2) at $x=1,2,3$ only); `ono75Theta_spec`;
  `ono75CF_ge`, `ono75CF_pos`, `ono75CF_zero_bounds` (every truncation of the continued fraction
  of item (6) lies in $[2a, 2a+1/a]$). The candidates `ono75_item2_theta_bounds`,
  `ono75_item3_fifth_power_series`, `ono75_item4_lambert_square_three_terms`,
  `ono75_item6_erf_continued_fraction` are definitions of type `Prop`, not theorems: they are
  open.
- `RamanujanOno70.lean`: `ono70_item2b_sum_sq_proof` and `ono70_item2c_sum_fourth_proof`: the sum
  of $1/n^2$, respectively $1/n^4$, over squarefree $n$ with an odd number of prime factors is
  $9/(2\pi^2)$, respectively $15/(2\pi^4)$.
- `RamanujanOno67.lean`: `ramanujan67_abel_one_minus_two_plus_proof`,
  `ramanujan67_zeta_natural_sum_proof`, `ramanujan67_zeta_cube_sum_proof` (the regularised
  readings $1/4$, $\zeta(-1)=-1/12$, $\zeta(-3)=1/120$).

No theorem in this repository is stated from a ledger entry `pNNN-xx`. **[Layer-0]** (`grep`
for entry ids in the Lean sources) Other Lean files contain finite-order or single-case
statements about objects that also occur on manuscript pages 13, 19 to 23 and 58 to 61; they
predate this re-reading, are not tied to ledger entries, and were not re-audited here (names,
docstrings and file headers were read, the statements were not audited, the build was not run):

- `dualscale/lean/DualScale/QSeries/MockTheta.lean`: truncated series for the third, fifth, sixth
  and seventh order functions, with theorems on their first 10 coefficients, for instance
  `f0_q_leading` and `chi0_q_leading`.
- `dualscale/lean/DualScale/Discovery/RamanujanHorizon2Core.lean`: statements that, by their names and the file header, hold to 16 coefficients,
  such as `mock5_chi0_eq_2F0_sub_phi0_neg_16` and
  `mock6_lost_notebook_q_rho_sub_lam_neg_eq_psi_q2_16`, and statements about the crank of the
  partitions of a few fixed integers such as `crank_equidist_mod5_p4_p9_p14` and
  `crank_equidist_mod11_p6`.

**[Layer-0]** (names found with `grep`) None of these is one of the identities quoted in section
2, and an agreement on 10 or 16 coefficients is, like the 60 of the ledger, not a proof of an
identity. **[Interpretation]**

Next proofs that look tractable, each a finite or special statement:

1. `p094-02`: for all $\mu,\nu$ in a commutative ring,
   $\mu^4+\nu^4+(\mu+\nu)^4 = 2(\mu^2+\mu\nu+\nu^2)^2$.
2. `p104-01`: if $p_0=1$ and $p_n = 504\sum_{k=1}^{n}\sigma_5(k)\,p_{n-k}$, then
   $p_{12}=524663917940510191509934144603104$ (and the eleven values before it).
3. `p087`, `p088`: for each legible cell $(n,m)$ with $n\le100$ and $m\in\{2,3,5,7,11\}$,
   $p(n)\bmod m$ equals the cell, $p(n)$ being defined by Euler's pentagonal recurrence.
4. `p058-01` to `-18`: for each $n\le21$, the coefficient of $q^n$ in
   $\prod_{k=1}^{21}(1-q^k)/((1-xq^k)(1-q^k/x))$, a Laurent polynomial in $x$, equals the written
   product of polynomials in $a_k=x^k+x^{-k}$ (with $a_3$ restored for $n=21$), and differs from
   it as inked.
5. `p049-06`: the coefficient of $q^{94}$ in the reciprocal of
   $\prod_{k\ge1}\frac{(1-q^{5k-1})(1-q^{5k-4})}{(1-q^{5k-2})(1-q^{5k-3})}$ is $-137$, not $-123$.
6. For any row verified to 60 terms, e.g. `p019-05`: the two sides agree modulo $q^{60}$. This would move the
   Layer-0 check into the kernel; it would still not prove the identity. The 16-coefficient
   theorems of `RamanujanHorizon2Core.lean` are statements of this kind for other relations.
7. Letter image 75, item (2), at $x=4,5,6$, by the method of the three proved cases.
8. `p121-02`: $p(5n+4)\equiv0$ (mod 5) for all $n$. This is a theorem of Ramanujan with a
   classical proof (no key in the bib for the proof; not cited); it is the natural first infinite
   statement.

The whole list is a judgement of tractability. **[Interpretation]** None of the eight is stated
in Lean from a ledger entry; related finite statements exist in `MockTheta.lean` and
`RamanujanHorizon2Core.lean` (they bear on items 4 and 6) and were not compared with the ledger.
**[Layer-0]** (`grep`)

## 6. Sequences

`SEQUENCES.md` (manuscript pages 1 to 88 only) took the left side of the rows verified to $N$,
skipped 136 rows that repeat an identity at another parameter value and 81 left sides with a
non-integer coefficient, kept the first 40 coefficients of the others, and obtained 546
sequences, 451 distinct, 357 of them non-trivial. **[Layer-0]**
(`tools/lost_notebook/extract_sequences.py`)

- A local catalog of 33 classical series matched 10 of them on 30 terms. **[Layer-0]**
- 76 sequences were sent to the OEIS (integers only). 29 matched an entry on every term
  available: 38 to 40 terms, and 20 for two series that the check stores in packed form. Examples:
  `p019-05` and A053256 ($f_0$), `p003-02` and A053270 (sixth order $\rho$), `p020-11`
  ($\chi_0-1$: 39 terms after our leading zero) and A053262 ($\chi_0$). **[Layer-0]** for the
  local term-by-term comparison; the lookup itself (`tools/lost_notebook/oeis_lookup.py`) used
  the network and is not Layer 0. Such an agreement is evidence that the series as read is the
  OEIS series. It is not a proof. **[Interpretation]** In `p003-02` one exponent on the page was
  ambiguous and the computation decided it (ledger note), so for that exponent the match supports
  a reconstruction, not a reading. **[Interpretation]**
- The lookup also showed that the local catalog attaches the label $\psi_0$ to A053259 while the
  OEIS entry with those terms and that name is A053260; the catalog was not edited. **[Layer-0]**
- 47 sequences had no match in the lookups made; 281 non-trivial sequences were not looked up at
  all. "No match found" is not novelty. One search on 16 absolute values was made per sequence,
  so a sequence present in the OEIS shifted, scaled or bisected is missed. Most of these left
  sides are sums or products of classical functions: three of the unmatched ones equal a matched
  one up to a constant factor on all 40 terms (`p023-07` $= 3\times$`p023-08`; this equality is
  the content of the identity `p023-07` itself, so it is not independent information). Others are rows of a
  table, residues modulo 7, or coefficients of a polynomial, and are not sequences attached to a
  function. **[Interpretation]**

No sequence in this project is claimed to be new.

## References that have no key in the bib

At the time of writing `dualscale/refs/bib/dualscale.bib` has no entry for the following; they
are named here so that a reader knows what was not cited.

- Ramanujan's proof of $p(5n+4)\equiv0$ (mod 5) and $p(7n+5)\equiv0$ (mod 7) (S. Ramanujan,
  "Some properties of $p(n)$, the number of partitions of $n$", Proc. Cambridge Philos. Soc. 19,
  1919), needed for item 8 of section 5.

Two references that an earlier draft of this document listed as missing are now in the bib and
are cited in sections 2 and 3: [HardyRamanujan1918Modular] and [BBY2002]. Neither was opened.
