# The mathematics of the lost notebook and of Ramanujan's known work: one framework

Scope. This document places every family of entries found on the 133 manuscript pages
(`pages/pNNN.md`, `ledger/pNNN.json`, `checks/pNNN.py`) in one framework with one notation, and
maps the main lines of Ramanujan's other work onto the same framework. It builds on the student
book `docs/book/etudiant/en/main.md` (chapters 4, 6, 7 and 8: partitions, $\eta$ and $\Delta$,
the Rogers-Ramanujan identities, the last letter) and does not repeat it.

"Complete" has one meaning here: every family present in the ledger is placed (section 3, and
the list of what could not be placed in section 7). Nothing is claimed complete as mathematics:
no identity of the lost notebook is proved in this document, the readings were made by AI agents
and no human has read them, and the proofs are in the literature cited. Nothing here is new.

## Tags

| Tag | Meaning |
|---|---|
| **[Lean ✓]** | Proved in Lean 4 in this repository. The theorem is named; names were checked with `grep`, the build was not re-run for this document. |
| **[Layer-0]** | Exact computation in this repository: a ledger entry (`pNNN-xx`, 60 coefficients unless stated) or a test `Cnn` of `tools/lost_notebook/coherence.py`. |
| **[Literature]** | Published theorem. A key in square brackets resolves in `dualscale/refs/bib/dualscale.bib`; a work that has no key there is named in words and listed at the end. |
| **[Interpretation]** | A reading of the ink, a choice of notation, or a judgement. Not a theorem. |
| **[Conjecture]** | A mathematical statement that is not proved. |

"Agrees to 60 terms" means that two power series, expanded by exact rational arithmetic, have
the same first 60 coefficients. It is evidence for a reading. It is never a proof, and it is
never shortened here to "verified" or "proved".

## 1. Notation, fixed once

### 1.1 Fixed notation

$q$ is the variable of every power series. For $n \ge 0$,
$(a;q)_n = \prod_{k=0}^{n-1}(1-aq^k)$, $(a;q)_\infty = \prod_{k\ge0}(1-aq^k)$,
$(a_1,\dots,a_r;q)_\infty = \prod_i (a_i;q)_\infty$.

| Symbol | Definition |
|---|---|
| $f(a,b)$ | $\sum_{n\in\mathbb Z} a^{n(n+1)/2} b^{n(n-1)/2}$ (Ramanujan's theta function) |
| $\varphi(q)$ | $f(q,q) = \sum_{n\in\mathbb Z} q^{n^2}$ |
| $\psi(q)$ | $f(q,q^3) = \sum_{n\ge0} q^{n(n+1)/2}$ |
| $f(-q)$ | $f(-q,-q^2) = (q;q)_\infty$ |
| $\chi(q)$ | $(-q;q^2)_\infty$ |
| $\eta(\tau)$ | $q^{1/24} f(-q)$ with $q = e^{2\pi i\tau}$ |
| $P, Q, R$ | $E_2 = 1 - 24\sum \sigma_1(n)q^n$, $E_4 = 1 + 240\sum\sigma_3(n)q^n$, $E_6 = 1 - 504\sum\sigma_5(n)q^n$ |
| $G(q), H(q)$ | $\sum_{n\ge0} q^{n^2}/(q;q)_n$, $\sum_{n\ge0} q^{n^2+n}/(q;q)_n$ (Rogers-Ramanujan functions) |
| $\rho(q)$ | $q^{1/5}H(q)/G(q)$, the Rogers-Ramanujan continued fraction (the letter is Ramanujan's, page 48) |
| $\mathcal C(z;q)$ | $(q;q)_\infty / ((zq;q)_\infty (q/z;q)_\infty)$, generating function of the crank |
| $\mathcal R(z;q)$ | $\sum_{n\ge0} q^{n^2}/((zq;q)_n (q/z;q)_n)$, generating function of the rank |
| $A, B, C, D$ | $A = f(-q^2,-q^3)/(q,q^4;q^5)_\infty^2$, $B = f(-q^5)/(q,q^4;q^5)_\infty$, $C = f(-q^5)/(q^2,q^3;q^5)_\infty$, $D = f(-q,-q^4)/(q^2,q^3;q^5)_\infty^2$ (page 20, entries `p020-05` to `-08`; the page writes $B$, $C$ as products, and $B = f(-q^5)G$, $C = f(-q^5)H$ is the Rogers-Ramanujan identities) |
| $\Phi, \Psi$ | $\Phi(q) = -1 + \sum_{n\ge0} \dfrac{q^{5n^2}}{(q;q^5)_{n+1}(q^4;q^5)_n}$, $\Psi(q) = -1 + \sum_{n\ge0} \dfrac{q^{5n^2}}{(q^2;q^5)_{n+1}(q^3;q^5)_n}$ (page 20) |

Mock theta functions carry their order as a subscript, or the subscripts 0, 1 of the fifth
order: $f_3, \phi_3, \psi_3, \chi_3$; $f_0, \phi_0, \psi_0, \chi_0, F_0$ and
$f_1, \phi_1, \psi_1, \chi_1, F_1$; $\phi_6, \psi_6, \rho_6, \sigma_6$;
$\phi_{10}, \psi_{10}, X_{10}, \chi_{10}$. Their definitions are in section 3.4. The subscripts
and the capitals $\Phi$, $\Psi$ are not on the pages. **[Interpretation]**

Two classical facts are used throughout: $Q^3 - R^2 = 1728\,q\,f^{24}(-q)$ (book, chapter 6),
and the Rogers-Ramanujan identities $G(q) = 1/(q,q^4;q^5)_\infty$, $H(q) = 1/(q^2,q^3;q^5)_\infty$
(book, chapter 7), which turn the products $B$, $C$ into $f(-q^5)G$, $f(-q^5)H$.
**[Literature]** [Ramanujan1916], [Slater1952] (a referee recomputed these two identities and
every definition of 1.1 and the definitions and page-19 relations of orders 3, 5, 6 in 3.4 by an independent expansion to 50 terms; orders 7 and 10 were compared with the transcriptions only: **[Layer-0]**)

### 1.2 Dictionary: symbol on the page, pages, meaning here

Built from the ledger. "Written out" means that the page writes the series or product and no
letter. The variable is $q$ on pages 1 to 25, 58 to 86, 114, 126 and 127 to 131, and $x$ on pages 26
to 57 (pages 28, 31 and 32 also contain some $q$) and on most of the letters and sheets 93 to 125
(pages without a formula in the ledger are not counted). **[Layer-0]** (count of
$q^{\cdot}$ and $x^{\cdot}$ in the ledger rows of each page; pages 114 and 126 have few rows)

| Symbol on the page | Pages (entries) | Meaning here |
|---|---|---|
| $\phi(\cdot)$ | 46, 50, 54, 56 (`p046-06`, `p050-15`, `p054-14`, `p056-03`) | $\varphi$ |
| $\phi(q)$ | 13 (`p013-07`) | $\phi_6$ |
| $\phi(q)$ | 9 (`p009-01`) | $\phi_{10}$ |
| $\phi(q)$ | 3 (`p003-01`) | $\sum_{n\ge0} q^{n+1}(-q;q)_{2n}/(q;q^2)_{n+1}^2$, used once (`p003-02`); no name given here |
| $\phi(q)$ | 18 (`p018-02`), 77 (`p077-08`) | $1 + \Phi(q)$ |
| $\phi(q)$ | 20 (`p020-09`), and 19 by use | $\Phi(q)$ |
| $\phi(q)$ | 130 (`p130-04`); 130 (`p130-12`); 131 (`p131-08`) | $\phi_3$; $\phi_0$; $\phi_1$ |
| $\phi(a,x)$, $\phi(a)$ | 28 (`p028-01`); 41 (`p041-01`); 57 (`p057-01`) | three different series with parameters, each defined on its page |
| $\phi(x)$ | 93 (`p093-05`) | $\sum_{n\ge1} x^{n^2} = (\varphi(x)-1)/2$ |
| $\phi(x)$ | 116 (`p116-01`) | $1 + 24\sum_{k\ \mathrm{odd}} kx^k/(1-x^k) = 2P(x^2) - P(x)$ |
| $\phi(x)$ | 119 (`p119-06`) | the reciprocal of the preceding function |
| $\phi(n)$ | 123 (`p123-06`) | a coefficient sequence |
| $d\phi$ | 51 to 53 | variable of integration |
| $\psi(\cdot)$ | 46, 50, 53, 54, 56 | $\psi$ |
| $\psi(q)$ | 13 (`p013-08`); 9 (`p009-02`) | $\psi_6$; $\psi_{10}$ |
| $\psi(q)$ | 18 (`p018-03`); 20 (`p020-10`) | $1 + \Psi$; $\Psi$ |
| $\psi(q)$ | 130 (`p130-05`, `p130-13`); 131 (`p131-09`) | $\psi_3$, $\psi_0$; $\psi_1$ |
| $\psi(x)$ | 38 (`p038-01`); 57 (`p057-02`) | $\sum a^nx^{n(n+1)/2}$; $\phi(ax)/\phi(a)$ of that page |
| $\chi(q)$ | 9 (`p009-04`); 130 (`p130-06`, `p130-14`); 131 (`p131-10`) | $\chi_{10}$; $\chi_3$, $\chi_0$; $\chi_1$. Never Ramanujan's $\chi(q) = (-q;q^2)_\infty$, which the pages write out |
| $f(-x)$, $f(a,b)$ | 44 to 56 | as in 1.1 |
| $f(q)$ | 129 (`p129-02`); 130 (`p130-11`); 131 (`p131-07`) | $f_3$; $f_0$; $f_1$ |
| $f(q)$ | 20 (`p020-02`), 19 (`p019-08`) | $\mathcal R(z;q)$ at a fifth, seventh root of unity |
| $f_a(q)$ | 2 (`p002-03`) | $\mathcal R(z;q)$ with $z + 1/z = -a$ |
| $F(q)$ | 18 (`p018-01`) | $\mathcal R(\zeta_5^n;q)$: the series that page 20 calls $f$ |
| $F(q)$ | 20 (`p020-01`), 19 (`p019-07`) | $\mathcal C(\zeta_5^n;q)$, $\mathcal C(\zeta_7^n;q)$ |
| $F(q)$ | 131 (`p131-01`, `p131-11`) | $F_0$, $F_1$ |
| $F(\lambda)$, $\lambda$ | 44 (`p044-01` to `-03`) | a function defined by the line; $\lambda = x f^6(-x^5)/f^6(-x)$ |
| $X(q)$ | 9 (`p009-03`) | $X_{10}$ |
| $A, B, C, D$ | 20 (`p020-05` to `-08`) | as in 1.1 |
| $A, B$ | 54 (`p054-01`); 54 (`p054-06`) | $f(-x^7,-x^8)$, $x f(-x^2,-x^{13})$; then $f(-x^4,-x^{11})$, $x f(-x,-x^{14})$: two pairs under the same letters |
| $A, B$ | 51 (`p051-13`, `p051-15`) | $Q(x), Q(x^5)$; then $R(x), R(x^5)$ |
| (A), (B), (C) | 127 (`p127-01`, `-02`, `-06`) | three Eulerian series of the last letter; (A) $= 1/(q;q)_\infty$, (B) $= G(q)$ |
| $u, v$ | 47, 48 (`p047-02`) | $G$, $H$ |
| $u_n, v_n$ | 49, 50 | coefficients of $q^{-1/5}\rho(q)$ and of its reciprocal |
| $u, v$ | 53 (`p053-05`) | $\rho(x)$, $\rho(x^2)$ |
| $u, v$ | 55; 51 (`p051-01`) | eta quotients of levels 5 and $n$; $v = x f^3(-x)f^3(-x^{15})/(f^3(-x^3)f^3(-x^5))$ |
| $\rho$ | 48 (`p048-10`) | $\rho(x)$ |
| $k$ | 53, 56 (`p053-10`, `p056-05`); 46 (`p046-04`) | $\rho(x)\rho^2(x^2)$; a free parameter |
| $a_k$ | 58, 59 | $x^k + x^{-k}$ ($x$ is here the second variable of $\mathcal C(x;q)$) |
| $a_n$ | 23, 80 (`p023-01`, `p080-05`); 117 | coefficients of $\mathcal R(\zeta_5^2;q)$; coefficients of $Q/R$ |
| $\lambda_n$ | 119 (`p119-01`) | coefficients of $Q/R$. The name $\lambda_n$ for the coefficients of $\mathcal C$ is the literature's and the readers', not the page's |
| $\lambda$ | 97 to 99, 115, 123, 124 | an integer that is a sum of two coprime squares |
| $p_n$; $p(n)$ | 104, 119, 124; 87 to 89, 121 | coefficients of $1/R$; the partition function |
| $Q, R$ | 51 (`p051-07`, `-08`), and written out on 44, 50, 53, 116 to 119 | as in 1.1 |
| $P(a)/Q(a)$, $P_n(a)$ | 46 (`p046-05`); 57 (`p057-15`) | convergents of a continued fraction, not Eisenstein series |
| $(11)$, $(a,11-a)$ | 70; likewise $(7)$ on 71 | $(q^{11};q^{11})_\infty$, $(q^a,q^{11-a};q^{11})_\infty$ |

Rows of this table that a computation tests, and not only a reading: the three conventions for
$\Phi$ (control K01 of section 4 shows that the $-1$ matters); $u, v = G, H$ and
$B, C$ (C26); $\chi$ of page 130 and the series of pages 20, 23, 60 (C01); the two pairs $A, B$
of page 54 (C38); $\phi$ of page 116 (C31); $F$ of pages 18 and 20 (C15, C21). **[Layer-0]**

The dictionary also identifies the left sides of the four last lines of page 20. In the fixed
notation the left sides of `p020-11`, `p020-12`, `p020-13`, `p020-14` agree to 60 terms with
$\chi_0 - 1$, $q\chi_1$, $F_0 - 1$, $qF_1$, the fifth order functions of the last letter (pages
130, 131); the first note of `p020-13` called its left side "a tenth-order type series" and the
second reader corrected it. The exponents of `p020-14` (a blotted digit) were settled by the
computation. **[Layer-0]** (C01, C04, C05) So the four identities at the foot of page 20 are the statements of mock-theta-conjecture
type for $\chi_0, \chi_1, F_0, F_1$. **[Interpretation]**

## 2. The four engines

### 2.1 Jacobi triple product

$$f(a,b) = (-a;ab)_\infty (-b;ab)_\infty (ab;ab)_\infty .$$

Hypotheses: $a, b \ne 0$ and $|ab| < 1$ (numerically), or $a$, $b$ monomials in $q$ with
$ab$ of positive order (as formal Laurent series, the case used on the pages).
**[Literature]** (Jacobi; no key in the bib) Idea: both sides satisfy the same functional
equation under $a \to a^2b$, $b \to 1/a$, which fixes the Laurent coefficients up to a constant.
Special cases: $f(-q) = (q;q)_\infty$ (Euler), $\varphi(-q) = (q;q)_\infty/(-q;q)_\infty$,
$\psi(q) = (q^2;q^2)_\infty/(q;q^2)_\infty$ (Gauss). In Lean the pentagonal recurrence for
$p(n)$ is proved for every $n$: **[Lean ✓]** `partition_pentagonal_recurrence_all_n`
(`Discovery/RamanujanElenchusCanon.lean`). By its statement this is the recurrence for the
inverse of the pentagonal series; it is not Euler's theorem that the product equals the series.

Instances: every line whose right side is "a theta series over a product". The numerators of
$A$ and $D$ (they are $f(-q^2,-q^3)$ and $f(-q,-q^4)$ by the definition of $f$); `p056-08` to
`-11`; `p054-18`, `-19`; `p006-03e`; the passage from page 19 (theta over product) to page 79
(product), tests C08 to C10. **[Layer-0]** (the triple product itself was also expanded directly at
$(a,b) = (q^2,q^3)$ to 50 terms by a referee)

### 2.2 Quintuple product

$$\sum_{n\in\mathbb Z} (-1)^n q^{n(3n-1)/2} z^{3n}(1 + zq^n) = (q;q)_\infty \frac{(z^2, q/z^2; q)_\infty}{(z, q/z; q)_\infty}.$$

Hypotheses: $z \ne 0$, $|q| < 1$ (or formal in $q$ with the factors of the denominator of
non-zero constant term). **[Literature]** (attributed to Watson and others; no key in the bib; the
statement as printed here was also expanded at $z = 2$ to 50 terms by a referee, **[Layer-0]**)
Idea: the right side is a quotient of
two triple products, and the left side is its Laurent expansion in $z$. At $(q,z) = (x^5, x)$
and $(x^5, x^2)$ the two sides, as stated here, agree to 60 terms, and the left sides are
$f(-x^7,-x^8) + x f(-x^2,-x^{13})$ and $f(-x^4,-x^{11}) - x f(-x,-x^{14})$. **[Layer-0]** (C38)

Instances: `p054-01` and `p054-07` ($A + B$ and $A - B$ for the two pairs of page 54); the
numerators of the two forms of the continued fraction on page 50 (`p050-01`, `p050-02`); the
second form of $A(q)$ on page 60 (`p060-06`). **[Layer-0]** (C38, C11, C25) The two-term shapes
$f(\cdot) + x^k f(\cdot)$ of `p048-08`, `-09`, `-19`, `-20` and of the 5-dissection of page 50
have the same look; that they are instances was not tested. **[Interpretation]**

### 2.3 Heine's transformation and Bailey pairs

Heine: with ${}_2\phi_1(a,b;c;q,z) = \sum_{n\ge0} \frac{(a;q)_n(b;q)_n}{(q;q)_n(c;q)_n} z^n$,

$${}_2\phi_1(a,b;c;q,z) = \frac{(b,az;q)_\infty}{(c,z;q)_\infty}\, {}_2\phi_1(c/b, z; az; q, b),$$

valid for $|q|, |z|, |b| < 1$ and $c$ not a non-positive power of $q$ (or as formal power series in
$q$ when $b$ and $z$ have positive order). 
**[Literature]** (Heine; no key in the bib) Idea: expand $(c q^n;q)_\infty/(bq^n;q)_\infty$ by
the $q$-binomial theorem and exchange the two sums. The statement as printed here agrees to 60
terms at one numerical point. **[Layer-0]** (C40)

Bailey pair, stated plainly. Two sequences $(\alpha_n)$, $(\beta_n)$ form a Bailey pair
relative to $a$ if $\beta_n = \sum_{r=0}^{n} \alpha_r / ((q;q)_{n-r}(aq;q)_{n+r})$ for all $n$.
Bailey's lemma, in its simplest limit (for $|aq| < 1$, when the sums converge), then says

$$\sum_{n\ge0} a^n q^{n^2}\beta_n = \frac{1}{(aq;q)_\infty}\sum_{n\ge0} a^n q^{n^2}\alpha_n .$$

**[Literature]** (Bailey; no key in the bib; the systematic list of consequences is
[Slater1952]) The point: the left side is a sum of Rogers-Ramanujan type, the right side a
theta-like series over a product, and 2.1 finishes. With $a = 1$, $\alpha_0 = 1$,
$\alpha_n = (-1)^nq^{n(3n-1)/2}(1+q^n)$ one finds $\beta_n = 1/(q;q)_n$ (computed for $n < 8$;
this is the Rogers-Ramanujan pair of Slater's list, not the unit pair $\beta_n = \delta_{n0}$),
and the lemma is the first Rogers-Ramanujan identity. **[Layer-0]** (C39: the left side is the sum
of page 47, the right side is built from the $\alpha_n$, and they agree to 60 terms) When $\alpha_n$ is
itself a sum over an indefinite quadratic form, the right side is not a theta function and the
left side is a mock theta function; this is how the fifth and seventh orders are treated in
[Andrews1986Fifth]. **[Literature]** (title and standard description; not opened)

Instances: the identities of Rogers-Ramanujan type (pages 6, 10, 24, 31, 33, 54, 57), and the
transformations with parameters $a, b, c$ of pages 1, 5, 10 to 12, 15, 16, 30, 32, 40 to 42.
For the second group `IDENTIFICATIONS.md` found chapter titles of [AndrewsBerndtII] ("The Heine
transformation", "The Sears-Thomae transformation", "Bailey's lemma and theta expansions") and
matched no entry. **[Interpretation]** The partial and false theta evaluations (2.1 does not
apply to a sum over $n\ge0$) go through the Rogers-Fine identity, according to the chapter title
of [AndrewsBerndtI] quoted there. **[Literature]** (title only)

### 2.4 Modular transformation, and what fails

$$\eta(-1/\tau) = \sqrt{-i\tau}\,\eta(\tau),\qquad \varphi(e^{-\pi/t}) = \sqrt t\,\varphi(e^{-\pi t}).$$

**[Literature]** (classical; no key in the bib for a textbook proof; book, chapter 6) Idea:
Poisson summation applied to a Gaussian. In this repository
only a conditional statement is formal: **[Lean ✓]** `inverse_eta_s_transform_of_eta`
(`QSeries/ModularTransform.lean`) derives the transformation of $1/\eta$ from that of $\eta$,
taken as a hypothesis. The transformation turns $q \to 1$ into $q \to 0$, hence closed
exponential asymptotics: for $q = e^{-t}$ the transformation gives the exact relation
$1/(q;q)_\infty = \sqrt{t/2\pi}\,e^{\pi^2/6t - t/24}\,(1 + O(e^{-4\pi^2/t}))$, so the difference of
the two sides is exponentially small, and `p127-03` writes it as "$+\,o(1)$" (the ledger note
records a numerical difference below $10^{-33}$ at $t = 0.1$; the row is NOT_CHECKED, and the
identification of (A) with $1/(q;q)_\infty$ is a remark of the readers, not on the page).
**[Layer-0]** (numerical note) Applied at every
rational point it gives the circle method (section 3.9).

What fails. A mock theta function has an asymptotic expansion of this exponential kind at every
root of unity, but no single theta function removes all its singularities (`p129-03` to
`p130-03`, prose of the last letter). **[Interpretation]** Zwegers' theorem: after
multiplication by a rational power of $q$, a mock theta function $h$ becomes modular of weight
$1/2$ when a non-holomorphic function is added to it, namely an integral of a unary theta
function $g$ of weight $3/2$ (the shadow); equivalently $h$ transforms like a modular form up to
an explicit period integral of $g$ (a Mordell integral). **[Literature]** [Zwegers2002],
[Zagier2009] The error term is on a page: relations (7), (8) of page 9 (`p009-11`, `-12`)
express $\psi_{10}(-e^{-\pi/n})$ through $\phi_{10}(-e^{-\pi n})$ plus an integral
$\int_0^\infty e^{-\pi n x^2}/(\cosh(2\pi x/\sqrt5) + \ldots)\,dx$; they passed a numerical test
at 30 digits (at $n = 1$; for `p009-12` also at $n = 2, 1/2$), with one exponent sign and the
hidden factors chosen by that test, so the test is weak evidence for the ink; they are not
power-series identities and the rows are NOT_CHECKED. **[Layer-0]** (numerical note) That integral is the failure of
modularity, written out; the treatment is in [Andrews1981Mordell] and [Zwegers2010].
**[Literature]** (titles; not opened)

## 3. The families as consequences of the engines

Counts are ledger rows (verified to $N$ / mismatch / not checked); the whole ledger is
812 / 35 / 667. **[Layer-0]** (`LEDGER_SUMMARY.md`)

### 3.1 Theta functions and eta quotients

Engines 2.1, 2.2. Pages 34, 35, 46, 50, 54 to 56. Representative entries: `p050-19`
$f^2(-x)f^2(-x^5) = \{\psi^2(x) - x\psi^2(x^5)\}\{\psi^2(x) - 5x\psi^2(x^5)\}$; `p054-11`, the
sum of five fifth powers of theta functions; `p056-08`
$\varphi(x) + \varphi(x^5) = 2f(x,x^9)\,(x^8,x^{12};x^{20})_\infty/(x^4,x^{16};x^{20})_\infty$;
`p055-02` to `-21`, relations between eta quotients of levels 5 and $n$ (each agrees to 60
terms; `p055-09` and `p056-04` are mismatches as written). **[Layer-0]** Sources: [BCSS2000],
[Son1998], [BerndtEtAl2007Forty]. **[Literature]** (attributed in `IDENTIFICATIONS.md`, formulas
not compared) Connection: the same theta quotients are the right sides of the mock theta
conjectures. Eliminating the mock part between page 19 and page 131 (by hand; the elimination is not
mechanised) leaves
$\varphi(-q) + \varphi(-q^5) = 2 f(q^4,q^6)\,(q,q^4;q^5)_\infty/(q^4,q^{16};q^{20})_\infty$.
The two sides agree to 60 terms (C06), and the left side also agrees to 60 terms with the right side
of `p056-08` at $x = -q$, namely
$2f(-q,-q^9)(q^8,q^{12};q^{20})_\infty/(q^4,q^{16};q^{20})_\infty$ (C07); the two product forms are
not the same expression. **[Layer-0]**

### 3.2 Rogers-Ramanujan identities and the continued fraction

Engines 2.3 then 2.1 for the identities, 2.2 for the dissections. Identities of this type:
`p024-01` to `-05` (moduli 5 and 7), `p054-20` to `-23`, `p006-04` to `-07`; the
pair $u, v$ of page 47 are the sums $G, H$, and they agree to 60 terms with $B/f(-q^5)$,
$C/f(-q^5)$ of page 20. **[Layer-0]** (C26) Sources: [Slater1952], [AndrewsBerndtI].
**[Literature]**

The continued fraction $q^{-1/5}\rho(q) = 1/(1 + q/(1 + q^2/(1 + \cdots))) = H/G$ (`p044-07`,
`p047-12`). Pages 46 to 56 hold:

- two forms as quotients of theta functions, reciprocal to each other (`p050-01`, `p050-02`;
  C25);
- the table of its coefficients $u_n$ and of those $v_n$ of its reciprocal for $n \le 100$
  (`p049-03` to `-06`), and seven 13-digit values near $n = 1000$ (`p049-08`);
- the 5-dissection $\sum u_{5n+r}x^n$, $\sum v_{5n+r}x^n$ (`p050-05` to `-14`) and the
  2-dissection (`p050-15` to `-18`, three of them mismatches of sign or subscript as written);
- Lambert series for $f^2(-x^5)$ times $u, v, u^2/v, v^2/u, u^3/v^2, v^3/u^2$ (`p047-03` to
  `-14`, `p048-13`, `-14`);
- `p048-10`, `-11`: $(3/\rho^2 + \rho^3)x^{2/5}f^3(-x^5)$ and $(1/\rho^3 - 3\rho^2)x^{3/5}f^3(-x^5)$
  as series whose written coefficients are, in absolute value, congruent to $3, 7$ and to $1, 9$
modulo 10 ($3 + 7x - 13x^4 - 17x^7 + \cdots$, $1 + 9x^2 - 11x^3 - 19x^9 + \cdots$), and their
product `p048-12`, $3f^6(-x) + 25xf^6(-x^5)$;
- the relation $G^{11}H - x^2GH^{11} = 1 + 11xG^6H^6$ (`p055-12`);
- the parameter $k = \rho(x)\rho^2(x^2)$ (`p053-10` to `-12`, `p056-05`, `-06`);
- integral representations and two closed-form values (`p046-01`, `-02`, `-11`, `-12`;
  numerical tests only).

**[Layer-0]** Sources: [AndrewsBerndtI] (Entry 1.3.1 was compared with `p048-10`, `-11`),
[Andrews1981LN3], [BCHKSS1999], [BHSS2000], [Kang1999], [Hirschhorn1998], [Berndt1998Remaining].
**[Literature]** Cross-page facts: the table of page 49, as written, equals the 5-dissection of
page 50 on every cell with $n \le 100$ except $u_{98}$ and $v_{94}$ (C24); the two tables as
written are reciprocal series up to $x^{93}$, fail at $x^{94}$, and with $v_{94} = -137$ fail
next at $x^{98}$ (C23). **[Layer-0]** This locates the two recorded slips by a test that uses
only the page. **[Interpretation]** The three relations `p048-10`, `-11`, `-12` together are
equivalent to $1/\rho^5 - 11 - \rho^5 = f^6(-x)/(x f^6(-x^5))$, which is `p055-12`; this
implication agrees to 60 terms. **[Layer-0]** (C27)

In Lean: **[Lean ✓]** `rr_G_exact_16`, `rr_H_exact_16`, `rr_cf_6_matches_H_over_G_16` (the 6th convergent
against $H/G$, 16 coefficients), and `rr_cf_convergent_diff_vanishes_all_k` (for every $k$, the
coefficients below $q^{k(k+1)/2}$ of $P_{k+1}Q_k - P_kQ_{k+1}$ vanish, for the convergents of this
continued fraction as formal series), in `Discovery/RamanujanElenchusCanon.lean`. The identities
themselves are not proved there, nor the convergence of the fraction to $H/G$.

### 3.3 Partial and false theta functions

Engine 2.3 (Rogers-Fine). Pages 4, 5, 7, 12, 13, 16, 25 to 29, 34, 36 to 38, 40, 80, 82;
96 rows of kind `partial_theta` (82 / 0 / 14). **[Layer-0]** Representative: `p013-01` and
`p029-01`, two different Eulerian series for $1 - q + q^3 - q^6 + \cdots$; `p028` on products of
partial theta series; `p037-01`. Page 14 (`p014-02`, `-03`) is the series
$\sigma(q) = \sum q^{n(n+1)/2}/(-q;q)_n$ of [ADH1988], [Andrews1986LN5]. **[Literature]**
(attributed) Sources: [Andrews1981LN1], [Andrews2005LN9]. **[Literature]** Connections: the same
false theta series is the value of a continued fraction on page 44 (`p044-06`); pages 13, 29
and 44 give one series to 60 terms. **[Layer-0]** (C35) Pages 4 and 5 also hold "summable" divergent series (Ramanujan's averaging) beside the
partial theta evaluations; they are here read as identities of formal series. A partial theta series
is "half" of a theta function, and a completion of this kind is what `p080-02b` (supplied by the
readers, not on the page) uses to link a rank-type series to theta functions in the scratch work of
pages 74 to 82. **[Interpretation]**

### 3.4 Mock theta functions, by order

Unifying object: $\mathcal R(z;q)$. In the fixed notation $f_3(q) = \mathcal R(-1;q)$,
$\phi_3(q) = \mathcal R(i;q)$, $\chi_3(q) = \mathcal R(e^{\pi i/3};q)$, and $\Phi$, $\Psi$ are
the non-theta parts of $\mathcal R(\zeta_5;q)$ (section 3.5). **[Layer-0]** (the first three by
the definitions; the last is `p020-04`) In [HickersonMortenson2014], $\Phi(q) = q\,g(q;q^5)$ and
$\Psi(q) = q^2 g(q^2;q^5)$ for one function $g(x;q)$, and the classical mock theta functions
are expressed by $g$ and theta functions. **[Literature]** (as read in `IDENTIFICATIONS.md`,
section 4; see also [GordonMcIntosh2012])

**Order 3** (pages 129, 130; also 2, 17, 31, 39, 69, 78).
$f_3 = \sum q^{n^2}/(-q;q)_n^2$ (`p129-02`), $\phi_3 = \sum q^{n^2}/(-q^2;q^2)_n$ (`p130-04`),
$\psi_3 = \sum_{n\ge1} q^{n^2}/(q;q^2)_n$ (`p130-05`),
$\chi_3 = \sum q^{n^2}/\prod_{k\le n}(1 - q^k + q^{2k})$ (`p130-06`). Relations that agree to 60
terms: $2\phi_3(-q) - f_3(q) = f_3(q) + 4\psi_3(-q) = \varphi(-q)/(-q;q)_\infty$ (`p130-08`,
`-09`); $4\chi_3(q) - f_3(q) = 3\varphi^2(-q^3)/(q;q)_\infty$ (`p130-10`, with the factor 3
supplied, and `p017-02`); $\mathcal R(\omega;q) = \tfrac32\phi_6(q) - \tfrac12\varphi^2(-q)/f(q,q^2)$
with $\omega$ a cube root of unity (`p017-01`). **[Layer-0]** The bare table of page 69 is
$\chi_3$: its first 60 cells equal $\tfrac14 f_3 + \tfrac34\varphi^2(-q^3)/(q;q)_\infty$ built
from pages 17 and 129. **[Layer-0]** (C03) Proofs: [Watson1936]. **[Literature]** In Lean, to 16
coefficients: **[Lean ✓]** `mock3_f_plus_4psi_neg_eq_eta_16`, `mock3_2phi_neg_minus_f_eq_eta_16`.

**Order 5** (pages 19 to 23, 60, 62, 74 to 80, 130, 131). Definitions (pages 130, 131):

| First family | Second family |
|---|---|
| $f_0 = \sum q^{n^2}/(-q;q)_n$ | $f_1 = \sum q^{n^2+n}/(-q;q)_n$ |
| $\phi_0 = \sum q^{n^2}(-q;q^2)_n$ | $\phi_1 = \sum q^{(n+1)^2}(-q;q^2)_n$ |
| $\psi_0 = \sum q^{(n+1)(n+2)/2}(-q;q)_n$ | $\psi_1 = \sum q^{n(n+1)/2}(-q;q)_n$ |
| $\chi_0 = \sum q^n/(q^{n+1};q)_n$ | $\chi_1 = \sum q^n/(q^{n+1};q)_{n+1}$ |
| $F_0 = \sum q^{2n^2}/(q;q^2)_n$ | $F_1 = \sum q^{2n^2+2n}/(q;q^2)_{n+1}$ |

The ten statements of pages 19 and 20, each agreeing to 60 terms: **[Layer-0]**

| Entry | Statement in the fixed notation |
|---|---|
| `p019-05` | $f_0(q) = \varphi(-q^5)\,G(q) - 2\Phi(q^2)$ |
| `p019-01` | $\phi_0(-q) = f(q^2,q^3)/(q^2,q^8;q^{10})_\infty - \Phi(q)$ |
| `p019-03` | $\psi_0(q) = \Phi(q^2) + q\,f(-q,-q^9)\,H(q)$ |
| `p020-13` | $F_0(q) = 1 + \Phi(q) - q\,\psi(q^5)/(q^4,q^6;q^{10})_\infty$ |
| `p020-11` | $\chi_0(q) = 2 + 3\Phi(q) - A(q)$ |
| `p019-06` | $f_1(q) = \varphi(-q^5)\,H(q) - 2q^{-1}\Psi(q^2)$ |
| `p019-02` | $-\phi_1(-q) = q\,f(q,q^4)/(q^4,q^6;q^{10})_\infty - \Psi(q)$ |
| `p019-04` | $\psi_1(q) = q^{-1}\Psi(q^2) + f(-q^3,-q^7)\,G(q)$ |
| `p020-14` | $qF_1(q) = \Psi(q) + q\,\psi(q^5)/(q^2,q^8;q^{10})_\infty$ |
| `p020-12` | $q\chi_1(q) = 3\Psi(q) + qD(q)$ |

Six of these (`p019-01` to `-06`), and the statement for $\chi_0$ in the form of `p060-03-id`,
were compared with the equations of [HickersonMortenson2014] in `IDENTIFICATIONS.md`. **[Layer-0]**
They are the mock theta conjectures, stated and reduced to two in
[AndrewsGarvan1989], proved in [Hickerson1988], again in [Folsom2008]. **[Literature]** The
linear relations of the last letter (`p131-02` to `-06`: for instance
$\phi_0(-q) + \chi_0(q) = 2F_0(q)$) follow from the table by eliminating $\Phi$, provided some
relations between theta quotients hold; those relations agree to 60 terms (C04, C06), and the
corresponding one for the second family, $\chi_1(q) = 2F_1(q) + q^{-1}\phi_1(-q)$, which the
letter announces ("have got similar relations", `p131-11`) and does not write, agrees to 60
terms too (C05). **[Layer-0]** Page 22 holds the same relations as the letter: `p022-05` is
`p131-05`, `p022-06` is `p131-06`, `p022-04` is `p131-03` with $q \to -q$, and `p022-01` to
`-03` are the three second-family analogues. **[Layer-0]** (C12 to C14) That page 22 is the
notebook's version of the fifth-order section of the letter is a reading of this agreement.
**[Interpretation]** The relations are Watson's [Watson1937]. **[Literature]** Pages 60 and 79
are working sheets for the same statements: the closed forms supplied by the readers
(`p079-01b`, `-05b`, `-07b`, `p060-03-id`) equal the right sides of page 19 (C08 to C11), and
the short expansions that Ramanujan wrote there, which the ledger leaves "not checked", equal
them on every written coefficient (C37: 9, 10, 10 and 14 coefficients). **[Layer-0]** In Lean,
to 16 coefficients: **[Lean ✓]** `mock5_chi0_eq_2F0_sub_phi0_neg_16`,
`mock5_q_chi1_eq_2qF1_add_phi1_neg_16` (`Discovery/RamanujanHorizon2Core.lean`).

**Order 6** (pages 1 to 8, 13, 16). $\phi_6 = \sum (-1)^nq^{n^2}(q;q^2)_n/(-q;q)_{2n}$
(`p013-07`), $\psi_6 = \sum (-1)^nq^{(n+1)^2}(q;q^2)_n/(-q;q)_{2n+1}$ (`p013-08`),
$\rho_6 = \sum q^{n(n+1)/2}(-q;q)_n/(q;q^2)_{n+1}$, $\sigma_6 = \sum q^{(n+1)(n+2)/2}(-q;q)_n/(q;q^2)_{n+1}$.
Relations agreeing to 60 terms: $q^{-1}\psi_6(q^2) + \rho_6(q) = (-q;q^2)_\infty^2 f(q,q^5)$
(`p013-11`), $\tfrac12\phi_6(q^2) + \sigma_6(q) = \tfrac12(-q;q^2)_\infty^2\varphi(q^3)$
(`p013-12`), and the 3-dissections `p013-09`, `-10`. **[Layer-0]** Pages 2 and 4 give two
Lambert-series forms, $(q;q)_\infty\phi_6$ and $f(q,q^2)\phi_6$; they define the same series
(C33), and pages 6 and 16 repeat three identities (C34). **[Layer-0]** Sources:
[AndrewsHickerson1991], [BerndtChan2007]. **[Literature]** **[Lean ✓]**
`mock6_phi_psi_rho_sigma_exact_16`, `mock6_lost_notebook_q_rho_sub_lam_neg_eq_psi_q2_16`.

**Order 7** (page 131; definitions for a seventh root on page 19).
$\sum q^{n^2}/(q^{n+1};q)_n$, $\sum_{n\ge1} q^{n^2}/(q^n;q)_n$,
$\sum q^{n^2+n}/(q^{n+1};q)_{n+1}$ (`p131-12` to `-14`), "not related to each other". The
ledger has no relation for them: page 19 stops at $F(q^{1/7})$ with no right side (`p019-09`).
**[Layer-0]** The analogues of the mock theta conjectures are in [Hickerson1988b].
**[Literature]** **[Lean ✓]** `mock7_F0_F1_F2_exact_16` (coefficients only).

**Order 10** (page 9). $\phi_{10} = \sum q^{n(n+1)/2}/(q;q^2)_{n+1}$,
$\psi_{10} = \sum q^{(n+1)(n+2)/2}/(q;q^2)_{n+1}$, $X_{10} = \sum (-1)^nq^{n^2}/(-q;q)_{2n}$,
$\chi_{10} = \sum (-1)^nq^{(n+1)^2}/(-q;q)_{2n+1}$ (`p009-01` to `-04`). Six relations agree to
60 terms (`p009-05` to `-10`; parts of several right sides are hidden on the page and were fixed
by the computation), and two contain a Mordell integral (2.4). **[Layer-0]** Sources:
[Choi1999], [Choi2000], [Choi2002], [Choi2007], [Zwegers2010]. **[Literature]**

### 3.5 Rank, crank and the congruences modulo 5, 7, 11

Pages 18 to 20, 23, 58 to 64, 70, 71, 74 to 89. The crank coefficients
$\mathcal C(x;q) = \sum \lambda_n(x)q^n$ are written on page 58 up to $q^{21}$ as products of
polynomials in $a_k = x^k + x^{-k}$ (`p058-01` to `-18`, exact polynomial identities; the
$q^{21}$ line lacks an $a_3$). **[Layer-0]** At a root of unity $\zeta_p$ the series dissects:

- $p = 5$ (`p020-03`): $\mathcal C(\zeta_5;q) = A(q^5) - (a_2+2)\,qB(q^5) + a_2\,q^2C(q^5) - a_1\,q^3D(q^5)$,
  with no term in $q^{5m+4}$;
- $p = 7$ (page 71, written upside down): six quotients such as $(7)/(1,6)$;
- $p = 11$ (page 70): ten quotients such as $(11)/(1,10)$, none for the residue 6.

Each component agrees with the computed one (`p020-03` to `-03e`, `p071-18c` to `-23c`,
`p070-02a` to `-11a`). **[Layer-0]** Proofs: [Garvan1988], [BCCL2005], [BCCL2005b];
[AndrewsBerndtIII] Entry 2.1.1 was compared with `p020-03`. **[Literature]** The missing residue
is the congruence: at $z = \zeta_p$ the vanishing of the component $5m+4$ (or $7m+5$, $11m+6$)
says that the cranks of the partitions of $5m+4$ are equally distributed modulo 5, hence
$5 \mid p(5m+4)$ [AndrewsGarvan1988]. **[Literature]** The rank series has the same shape plus a
mock part (`p020-04`):

$$\mathcal R(\zeta_5^n;q)\ \text{has components}\quad A - 4\sin^2\tfrac{n\pi}{5}\,\Phi,\quad B,\quad 2\cos\tfrac{2n\pi}{5}\,C,\quad -2\cos\tfrac{2n\pi}{5}\Big\{D + 4\sin^2\tfrac{2n\pi}{5}\,\frac{\Psi}{q}\Big\},\quad 0 .$$

**[Layer-0]** (60 packed coefficients each, at $n = 1$) [AtkinSwinnertonDyer1954],
[AndrewsBerndtIII] Entry 2.1.2. **[Literature]**

This is the centre of the framework. The same four products $A, B, C, D$ carry the crank; the
rank differs from them only by $\Phi$ and $\Psi$; $B$ and $C$ are the Rogers-Ramanujan
functions; and every fifth order mock theta function is a theta quotient plus a multiple of
$\Phi$ or $\Psi$ (3.4). So crank dissection, Rogers-Ramanujan functions and fifth order mock
theta functions are three views of one set of objects. **[Interpretation]**

Cross-page tests. The polynomials of page 58, as written and evaluated at $\zeta_5$, $\zeta_7$,
$\zeta_{11}$, equal the coefficients given by the dissections of pages 20, 71 and 70 for all
$n \le 21$ (with $a_3$ restored at $n = 21$; the inked line differs at all three roots); the
small table of page 85 agrees at $\zeta_7$. **[Layer-0]** (C15 to C17) The rank components at
the second fifth root in $\mathbb Q(\sqrt5)$ on pages 23, 74 and 80 follow from page 20 and the
relations for $\chi_0$, $\chi_1$. **[Layer-0]** (C21, C22) The integers written beside the
quotients of pages 70 and 71 are $p(r) \bmod p$, and with them the quotients reproduce every
legible cell of the residue table of pages 87 and 88: 88 cells modulo 7 and 82 modulo 11, the
cells being those read from the page, not computed. **[Layer-0]** (C18, C19) The long
expansions of pages 63 and 64 are the terms $q^0$ and $q^{4/11}$ of page 70: all 101 and 34
written coefficients equal $p(11n)$ and $5^{-1}p(11n+4)$ modulo 11. **[Layer-0]** (C20)

Pages 77, 81, 82 hold sums $\sum (-1)^kq^{k(k+1)/2}\sin((2k+1)n\pi/5)$ and partial theta sums at a
fifth root of unity beside the rank dissection; they look like the partial theta part of the rank
dissection, a reading that was not tested. **[Interpretation]** Page 61 classifies $\lambda_n$ by residue modulo $a_2$, $a_1 - 1$, $a_1 + 1$ (nine lists,
matched with [BCCL2005b]). The letter of pages 121, 122 states $p(5n+4) \equiv 0$,
$p(7n+5) \equiv 0$ and reports methods (`p121-02`, `p122-01` to `-03`; not checked as
identities). **[Layer-0]** In Lean: **[Lean ✓]** `ramanujan_mod5_prefix_13`,
`ramanujan_mod7_prefix_9`, `ramanujan_mod11_prefix_6` (finite ranges),
`ramanujan_mod5_all_n_conditional` (all $n$, under the hypothesis `RamanujanMod5GenId`, the
identity for $\sum p(5n+4)q^n$ of chapter 4 of the book), `crank_equidist_mod5_p4_p9_p14`,
`crank_equidist_mod7_p5_p12`, `crank_equidist_mod11_p6`, `dysonRank_equidist_mod5_p4_p9`
(fixed integers). The congruences for all $n$ are not proved unconditionally in this repository.

### 3.6 Eisenstein series, and the coefficients of $1/E_4$, $1/E_6$

Engine 2.4. Two groups.

Level 5 and 7 formulas (pages 44, 50, 51, 53): $P(x)$, $P(x^5)$ with the radical
$\sqrt{1 + 22\lambda + 125\lambda^2}$ (`p044-01`, `-02`); $Q$, $R$ as polynomials in
$f(-x)$, $f(-x^5)$ (`p050-22`, `-23`, `p051-11`, `-12`) and in $f(-x)$, $f(-x^7)$ (`p053-06` to
`-09`, three of them with $f(-x^7)$ written for $f(-x)$). **[Layer-0]** [BCSS2000].
**[Literature]** (attributed) Three consistency tests tie them to the rest: the radical of page
44 equals $(G^{10} + x^2H^{10})\,f(-x^5)/f(-x)$, so that $5P(x^5) - P(x) = 4f^4(-x)(G^{10} + x^2H^{10})$
(C28); $Q$ of page 50 and $R$ of page 51 satisfy $Q^3 - R^2 = 1728\,x f^{24}(-x)$ (C29); the
same holds at level 7 with the corrected denominator and fails at $x^3$ with the inked one
(C30). **[Layer-0]** The last test supports the judgement "slip on the page" for `p053-06`,
`-08` by a criterion the page itself supplies. **[Interpretation]**

Letters and sheets (pages 97 to 106, 113 to 120, 123 to 126). For $1/R = \sum p_nx^n$ Ramanujan
writes $\tfrac12 C p_n = \sum_\lambda c_\lambda(n)\lambda^{-4}e^{2n\pi/\lambda}$, $\lambda$ over
sums of two coprime squares (`p102-03`, `p124-02`), with analogues for $1/Q$ in
$e^{n\pi\sqrt3/\mu}$ (page 103) and for $Q/R$, $P/R$, $P^2/R$. **[Interpretation]** (as read;
asymptotic or exact statements, tested numerically in the notes) The mechanism is 2.4 applied
to a meromorphic form: $R$ vanishes at $\tau = i$ and $Q$ at $\tau = e^{2\pi i/3}$, the function
has poles at their images, and each pole gives one exponential; asymptotic series of this kind for the coefficients of $1/R$ and $1/Q$ are in
[HardyRamanujan1918Modular]; that the formulas of the letters are exact (convergent) series is
treated in [BBY2002], [BerndtBialek2005], and in general in [BringmannKane2017].
**[Literature]** (titles only; not opened) Exact rows: the
table of $p_0, \dots, p_{12}$ (`p104-01`) and the same thirteen integers on page 126
(`p126-01`), equal cell by cell (C32); identities (1) to (8) of pages 116, 117, such as
$15\varphi^8(-x) = 16Q(x^2) - Q(x)$ (`p117-01`). **[Layer-0]** The function $\phi$ of that letter
is $2P(x^2) - P(x) = \varphi^4(x) + 16x\psi^4(x^2)$, and pages 116 and 117 combine to
$\phi^2 = 4Q(x^2) - 3\varphi^8(-x)$ (C31). **[Layer-0]**

Pages 107 to 112 (products over Gaussian primes for powers of $\Gamma(1/4)$; the sums
$Z(s) = \sum (a+bi)^{-s}$) are values at $\tau = i$ of Eisenstein series of weight $s$, the
point where $R$ vanishes. **[Interpretation]** The numbers $\lambda_s$ of `p110-02` are tied to
Hurwitz's numbers [Hurwitz1899] in `IDENTIFICATIONS.md`, section 23. **[Literature]**

### 3.7 Lambert series

Engine: logarithmic differentiation of 2.1, or partial fractions. Representative:
`p047-01` $f^3(-x^3)/f(-x) = \sum_{n\ge0}\big(\frac{x^n}{1-x^{3n+1}} - \frac{x^{2n+1}}{1-x^{3n+2}}\big)$;
`p047-03` to `-06` for $f^2(-x^5)$ times $u, v, u^2/v, v^2/u$; `p053-15` to `-17` at level 7;
`p093-04` $\sum x^{\mu^2+\mu\nu+\nu^2} = 1 + 6\big(\frac{x}{1-x} - \frac{x^2}{1-x^2} + \frac{x^4}{1-x^4} - \cdots\big)$;
`p004-01` for $\varphi^3(-q)$; `p085-01` (the series; `p085-01b` is its identification, not on the page), the bilateral series
$\sum_{n\in\mathbb Z} (-1)^nq^{5n(3n+1)/2}/(1-q^{5n+1}) = (q^5;q^5)_\infty(1 + \Phi(q))$.
**[Layer-0]** Connections. The last one writes the mock function $\Phi$ as an Appell-Lerch
sum, the form to which Zwegers' completion applies [Zwegers2002]; put into `p019-05` it gives
$f_0$ to 60 terms (C02). **[Layer-0]** The series of `p093-04` is the cubic theta function
$a(q)$, that of `p047-01` is $c(q)/(3q^{1/3})$, and with $b = f^3(-q)/f(-q^3)$ they satisfy
$a^3 = b^3 + c^3$, which is `p054-13`: a letter on sums of fourth powers and two notebook
pages meet in one identity (C36). **[Layer-0]** [BorweinBorwein1991], [Son1998].
**[Literature]**

### 3.8 Continued fractions other than Rogers-Ramanujan, elliptic integrals, modular equations

Pages 27, 42 to 45: the nine cases of `p044-04` to `-13` (orders 4, 5, 6, 8), the fraction with
three limit points and the asymptotics of page 45. [ABSYZ2003], [ABSYZ2005], [BerndtSohn2002].
**[Literature]** (attributed) Engine: a three-term recurrence between contiguous series of
2.3. **[Interpretation]** In Lean: **[Lean ✓]** `cubic_cf_matches_eta_quotient_16`,
`euler_wallis_det_int_all_k`. Pages 51 to 53: incomplete elliptic integrals of eta products of
levels 5, 14, 15, 35 [BCH2000]. **[Literature]** (attributed) The rows with an exact check,
for instance `p051-02` and `p053-04`, are checked in differentiated form, that is as identities
between power series of eta products. **[Layer-0]**
Pages 47, 55: singular moduli ($\sqrt{47}$, $\sqrt{39}$, $\sqrt{23}$, $\sqrt{31}$; numerical
tests only) and modular relations of degree 2, 3, 4, 5, 7 (3.1). **[Layer-0]**

### 3.9 Asymptotics and the circle method

Engine 2.4 at every rational point. In the manuscript: the last letter (`p127-03`, `-04`:
closed exponential forms for $1/(q;q)_\infty$ and $G(q)$; `p130-01`, `-02`: the limit of
$f_3$ at $q \to -1$ and the size of its coefficients); page 21 (three asymptotic formulas as
$q \to 1$, among them $\psi_0$ and $\psi_1$); the postcard of page 132 on how many terms of the
series for $p(n)$ give the nearest integer; the letters of 3.6; the letter on sums of fourth
powers (pages 93 to 96), where the generating function is replaced by one built on
$\mu^2+\mu\nu+\nu^2$ and terms $T_1, \dots, T_{12}$ are computed. **[Interpretation]** (as read)
Of the 101 rows of kind `asymptotic`, 97 are "not checked" as power series; the notes record
numerical tests. **[Layer-0]** [HardyRamanujan1918] and [Rademacher1937] for $p(n)$; [Dragonette1952],
[Andrews1966], [BringmannOno2006] for $f_3$; [HardyLittlewood1922PN4], [Davenport1939] for
fourth powers. **[Literature]** One exact identity sits in the fourth-power letter:
$\mu^4 + \nu^4 + (\mu+\nu)^4 = 2(\mu^2+\mu\nu+\nu^2)^2$ (`p094-02`; the ledger row is NOT_CHECKED;
it is a polynomial identity that expands directly). **[Interpretation]**

## 4. Coherence checks (Layer 0)

`tools/lost_notebook/coherence.py` runs 40 tests that are not ledger rows. Each combines
statements of at least two pages (three tests check the engines of section 2 as printed here).
Tables "as written" are imported from the existing `checks/pNNN.py`, so the readings tested are
the ledger's.

```bash
python3 tools/lost_notebook/coherence.py        # about 3 minutes; exit code 1 on any FAIL
```

Result of the run made for this document: **40 tests, 40 PASS, 0 FAIL; 4 negative controls, 4
rejected**. The script uses no randomness. A referee's independent run (146 s) gave the same
counts. **[Layer-0]**

History (as recorded by the author of the script; not re-run), kept because a FAIL is a finding. The first complete run had 37 tests, 33 PASS and
4 FAIL. All four were errors in the test script, none a finding about a page: C14 divided a
truncated series by $q$ and lost its last coefficient; C27 had the exponents of $u$ and $v$
exchanged in $\rho = x^{1/5}v/u$; C35 had the general term of `p029-01` with exponent
$n(n+1)/2$ for $n$; C37 passed a list where a series was expected. After correction 37 of 37
passed; three engine tests were then added. No test fails on a reading. **[Layer-0]** The
negative controls repeat four tests with one deliberate error (K01: $\Phi$ without the $-1$;
K02: modulus 10 for 20; K03: $u$ and $v$ exchanged; K04: the integers of page 71 shifted by one
place) and must be rejected; they are.

| Test | Entries | What is compared | Result |
|---|---|---|---|
| C01 | `p020-11` `p023-07` `p060-03` `p130-14` `-15` | $\chi_0$ of the last letter is the series of pages 20, 23, 60 | PASS, 60 |
| C02 | `p085-01` `p019-05` `p130-11` | Lambert series of page 85 for $1+\Phi$, put into page 19's formula for $f_0$ | PASS, 60 |
| C03 | `p017-02` `p069-01` `p129-02` `p130-06` `-10` | table of page 69 $= \tfrac14f_3 + \tfrac34\varphi^2(-q^3)/(q;q)_\infty$; margin of page 130 | PASS, 60 |
| C04 | `p019-01` `p020-11` `-13` `p131-01` `-02` | $\phi_0(-q) + \chi_0 = 2F_0$ leaves a theta relation for $A$ | PASS, 60 |
| C05 | `p019-02` `p020-12` `-14` `p131-08` `-10` `-11` | $\chi_1 = 2F_1 + q^{-1}\phi_1(-q)$ and its theta relation for $D$ | PASS, 60 |
| C06 | `p019-01` `-05` `p131-05` | $\varphi(-q) + \varphi(-q^5)$ as a product | PASS, 60 |
| C07 | `p056-08` and C06 | that product is `p056-08` with $x = -q$ | PASS, 60 |
| C08 | `p019-05` `p023-09` `p079-05b` | $f_0 + 2\Phi(q^2)$ on pages 19, 23, 79 | PASS, 60 |
| C09 | `p019-03` `p079-01b` | $\psi_0 - \Phi(q^2)$ on pages 19, 79 | PASS, 60 |
| C10 | `p019-01` `p023-10` `p079-07b` | $\phi_0(-q) + \Phi(q)$ on pages 19, 23, 79 | PASS, 60 |
| C11 | `p020-05` `-11` `p054-01` `p060-03` `-06` | $A$ of page 20 = quotient of page 60 = its second form; $\chi_0 = 2 + 3\Phi - A$ | PASS, 60 |
| C12 | `p022-05` `p131-05` | same relation on page 22 and in the letter | PASS, 60 |
| C13 | `p022-04` `-06` `p131-03` `-06` | `p022-06` = `p131-06`; `p022-04` = `p131-03` with $q \to -q$ | PASS, 60 |
| C14 | `p022-01` to `-03` `p131-07` to `-11` | page 22 holds the second-family relations | PASS, 60 |
| C15 | `p058-01` to `-18` `p018-04` `p020-03` | page 58 at $\zeta_5$ = 5-dissection | PASS, 22 coefficients |
| C16 | `p058-..` `p071-18c` to `-23c` `p085-03b` | page 58 at $\zeta_7$ = 7-dissection = table of page 85 | PASS, 22 |
| C17 | `p058-..` `p070-02a` to `-11a` | page 58 at $\zeta_{11}$ = 11-dissection | PASS, 22 |
| C18 | `p087-04` `p088-04` `p071-18d` to `-23d` | $p(n) \bmod 7$ as tabulated = integers $\times$ quotients of page 71 | PASS, 88 cells |
| C19 | `p087-05` `p088-05` `p070-03b` to `-11b` | $p(n) \bmod 11$ as tabulated = integers $\times$ quotients of page 70 | PASS, 82 cells |
| C20 | `p063-02` `p064-07` `p070-02a` `-06b` | expansions of pages 63, 64 against $p(11n)$, $p(11n+4)$ mod 11 | PASS, 101 + 34 |
| C21 | `p020-04` `-11` `p023-02` `p080-06` | rank at $\zeta_5^2$, component 0, in $\mathbb Q(\sqrt5)$ | PASS, 60 |
| C22 | `p020-04d` `-12` `p023-05` `p074-12b` | rank at $\zeta_5^2$, component 3 | PASS, 59 |
| C23 | `p049-03` to `-06` | tables $u_n$, $v_n$ as written are reciprocal; first failures at 94, then 98 | PASS |
| C24 | `p049-03` to `-06` `p050-05` to `-14` | table of page 49 as written = 5-dissection of page 50 | PASS; differ: $u_{98}$, $v_{94}$ |
| C25 | `p050-01` `-02` `p054-01` | the two theta quotients of page 50 are reciprocal | PASS, 60 |
| C26 | `p047-02` `p020-06` `-07` | $u, v$ (sums) $= B, C$ (products) over $f(-q^5)$ | PASS, 60 |
| C27 | `p048-10` to `-12` `p055-12` | page 48 implies $G^{11}H - x^2GH^{11} = 1 + 11xG^6H^6$ | PASS, 60 |
| C28 | `p044-01` `-02` `p048-12` `p055-12` | the radical of page 44 in $G, H$; $5P(x^5) - P(x)$ | PASS, 60 |
| C29 | `p050-22` `p051-11` | $Q^3 - R^2 = 1728xf^{24}(-x)$ at level 5 | PASS, 60 |
| C30 | `p053-06` `-08` | the same at level 7: holds corrected, fails as inked | PASS; inked differs at $x^3$ |
| C31 | `p116-01` `-04` `-05` `p117-01` `-02` `p044-01` | $\phi$ of page 116; pages 116 + 117 | PASS, 60 |
| C32 | `p104-01` `p126-01` | thirteen coefficients of $1/E_6$ on two pages | PASS, 13 integers |
| C33 | `p002-02` `p004-05` `p013-07` | two Lambert forms of $\phi_6$ | PASS, 60 |
| C34 | `p006-01` `-04` `-05` `p016-04` to `-06` | pages 6 and 16: the same three identities | PASS, 60 |
| C35 | `p013-01` `p029-01` `p044-06` | one false theta series, three shapes | PASS, 60 |
| C36 | `p093-04` `p047-01` `p054-13` | $a^3 = b^3 + c^3$ across pages 93, 47, 54 | PASS, 60 |
| C37 | `p060-13` `p079-01` `-05` `-07` `p019-01` `-03` `-05` | hand expansions of pages 60, 79 = closed forms of page 19 | PASS, 9 + 10 + 10 + 14 |
| C38 | `p054-01` `-07` `p050-01` `-02` `p060-06` | quintuple product at $(x^5,x)$, $(x^5,x^2)$ | PASS, 60 |
| C39 | `p047-02` `p020-06` | Bailey's lemma with the Rogers-Ramanujan pair ($\beta_n = 1/(q;q)_n$) | PASS, 60 |
| C40 | section 2.3 | Heine's transformation as printed | PASS, 60 |

What the tests do not show. A PASS says that statements of different pages, as read, are
consistent on a finite range. Several tests share inputs (C04 to C11 all use $\Phi$ and the
rows of page 19), so 40 is not 40 independent confirmations. C15 to C17 compare only 22
coefficients, C18 and C19 only legible cells. None proves an identity. The eliminations behind C04 to C07 and C27 were done by hand and
the tests check the resulting statements, not the elimination. A referee read every test of the
script and found none vacuous (no test has both sides built from the same expression).

## 5. Ramanujan's known work beyond the lost notebook: a map

**The three notebooks, and Berndt's edition.** Mostly written before 1914; edited with proofs by
B. C. Berndt, *Ramanujan's Notebooks*, Parts I to V (no key in the bib). **[Literature]** The
fixed notation of section 1 ($f(a,b)$, $\varphi$, $\psi$, $\chi$, $P$, $Q$, $R$) is the notation
of the chapters on theta functions and modular equations of the second notebook, and the
engines 2.1 and 2.2 are entries there. **[Interpretation]** (from memory; the edition was not
opened) The lost notebook is later work in the same notation; its edition is
[AndrewsBerndtI] to [AndrewsBerndtV], after [Andrews1979] and the facsimile [Narosa1988].
**[Literature]**

**Highly composite numbers** (Proc. London Math. Soc., 1915; no key in the bib). An elementary
study of the maxima of the divisor function; outside the $q$-series framework. **[Literature]**
**[Lean ✓]** `hcn_first_10_all_IsHighlyComposite`. Page 90 of the manuscript (the equation
$e^x = 10^6x^{10^6}$) is a numerical sheet of the same elementary kind; its purpose is not
stated. **[Interpretation]**

**The tau function.** [Ramanujan1916] studies $\Delta = q f^{24}(-q) = (Q^3-R^2)/1728 = \sum\tau(n)q^n$
and conjectures multiplicativity and $|\tau(p)| \le 2p^{11/2}$; Mordell proved the first (1917,
no key in the bib), Deligne the second [Deligne1974]. **[Literature]** **[Lean ✓]**
`tau_exact_1_to_16`, `tau_coprime_multiplicative_witnesses`, `tau_hecke_prime_power_witnesses`,
`tau_mod_691_witnesses_16`, `tau_deligne_squared_bounds` (finite ranges), and
`ramanujan_delta_weight` (weight 12 from the exponents). In the framework $\Delta$ is the
relation that ties 3.1 to 3.6; tests C29 and C30 are that relation at levels 5 and 7. Page 122 (`p122-01`, not checked) lists the powers $n$ for which the coefficients of
$(q;q)_\infty^n$ are multiplicative (2, 4, 6, 8, 12, 24, "proved by Mordell") and conjectures more; the
modern classification of multiplicative eta quotients (Dummit, Kisilevsky and McKay, no key in the
bib) was not compared. **[Interpretation]** The
printed title of page 133, "Properties of $p(n)$ and $\tau(n)$", belongs to the manuscript
edited in [BerndtOno2001]. **[Literature]**

**Partitions and the circle method, with Hardy.** [HardyRamanujan1918], made exact in
[Rademacher1937]; engine 2.4. **[Literature]** Book, chapter 4; **[Lean ✓]**
`cardy_c1_eq_hardy_ramanujan` (algebra only: an identity between two closed expressions in $n$;
the asymptotics of $p(n)$ is not proved in Lean, and no physical claim is made). Manuscript: pages 132, 113, and by extension
97 to 106, 123 to 126 (3.6, 3.9).

**The congruences.** "Some properties of $p(n)$" (1919) and "Congruence properties of
partitions" (1921) (no keys in the bib); the conjecture modulo powers of 5, 7, 11 was proved
for 5 and, in a corrected form, for 7 in [Watson1938], and for 11 in [Atkin1967].
**[Literature]** (standard description; not opened) Rank and crank
[Dyson1944], [AtkinSwinnertonDyer1954], [AndrewsGarvan1988], [Mahlburg2005]. **[Literature]**
Manuscript: 3.5. Lean: see 3.5.

**Modular equations and the series for $1/\pi$.** "Modular equations and approximations to
$\pi$" (1914; no key in the bib). The series come from relations for $P(q^n)$ and singular
moduli. **[Literature]** In the lost notebook the same material is `p044-01` to `-03` ($P$ at
level 5) and the singular moduli of page 47. **[Interpretation]** **[Lean ✓]**
`ramanujan_S0_bracket_7_digits`, `ramanujan_S1_bracket_14_digits`: by their names and the one
statement read, rational brackets at 7 and 14 digits for the first two partial sums of one
series; the series itself is not proved.

**Ramanujan sums.** "On certain trigonometrical sums" (1918; no key in the bib): $c_q(n)$,
the sum of the $n$-th powers of the primitive $q$-th roots of unity. **[Literature]**
**[Lean ✓]** `ramanujanSum_prime_all_n` (all $n$, prime modulus: $c_p(n) = p-1$ if $p \mid n$,
else $-1$) and `ramanujanSum_orthogonality_zero_sum` (moduli 2 to 12 only). They are the
arithmetic factors of the circle method: the cosine sums $c_\lambda(n)$ of pages 102, 124, 125
and the terms $T_k$ of the fourth-power letter resemble sums of this kind (not checked).
**[Interpretation]**

**Rogers-Ramanujan identities.** Rogers (1894), rediscovered by Ramanujan, proofs of 1919 (no
keys in the bib); [Slater1952]; in physics [Baxter1980], [LepowskyWilson1984].
**[Literature]** Book, chapter 7. Manuscript: 3.2. Lean: see 3.2.

**Continued fractions.** The first letter gives the value of the continued fraction at
$e^{-2\pi}$ and a companion with alternating signs at $e^{-\pi}$, in closed form; proofs in
[BCHKSS1999]. **[Literature]** In this repository these are
stated as `ono76_item5_rogers_ramanujan_2pi`, `ono76_item6_rogers_ramanujan_pi`, which are
definitions of type `Prop`, not theorems; the book (chapter 7) records a numerical agreement to
50 digits. **[Layer-0]**
**[Lean ✓]** `ono75CF_zero_bounds` bounds every truncation of the continued fraction of letter
image 75, item (6).

**The letters to Hardy** ([BerndtRankin1995], not opened). **[Literature]** What this repository
checked: eight letter images (67 to 76) were re-read by AI agents and every changed reading was
tested numerically at 40 digits (`T2_QUEUE.md`, last section); four items are legible and
numerically false as written (image 70/71 III (3), an approximation written as an equality;
73 (7); 73 (8), a sign; 75 (7), "nearest integer"). **[Layer-0]** **[Lean ✓]**
`ramanujan67_zeta_natural_sum_proof`, `ramanujan67_zeta_cube_sum_proof`,
`ramanujan67_abel_one_minus_two_plus_proof` (the divergent sums of the letter are proved as
zeta values or Abel limits, a regularised reading, not as sums); `ono70_item2b_sum_sq_proof`,
`ono70_item2c_sum_fourth_proof`, `ono70_hasSum_zeta_eight`; `ono75_item2_case_one`, `_two`,
`_three`; `ono75_item7_nearest_integer_literal_false` (a refutation of the literal sentence);
`taxicab_1729`, `taxicab_minimal`. Open candidates (type `Prop`, not proved) are listed in the
book, chapter 10. In the framework the letters hold divergent series and zeta values (book,
chapter 2), 2.4 in the form of formulas with $e^{-2\pi}$, and continued fractions.
**[Interpretation]**

**The last letter** (pages 127 to 131; 3.4, 3.9). Seventeen functions of orders 3, 5, 7.
[Watson1936], [Watson1937] proved the stated relations; [Zwegers2002] gave the structure;
[BringmannOno2006] the exact formula for the coefficients of $f_3$ that `p130-02` approximates.
**[Literature]** Coherence: the letter's $\chi$, $f$, $F$ are the series of notebook pages 20
to 23, 60 and 69 (C01, C03), and its fifth-order relations are page 22 (C12 to C14).
**[Layer-0]**

## 6. What is proved where

"Layer-0" gives ledger rows by `kind` (verified to $N$ / mismatch / not checked) and coherence
tests. A Lean entry "to 16" is a theorem about the first 16 coefficients, not the identity.

| Family | Literature | This repository |
|---|---|---|
| Theta and eta quotients, modular relations (3.1) | [BCSS2000], [Son1998], [BerndtEtAl2007Forty] | Layer-0: `modular_equation` 18 / 2 / 4; C06, C07, C25, C28 to C30, C36, C38. Lean: `partition_pentagonal_recurrence_all_n` (recurrence only); no page entry proved |
| Rogers-Ramanujan identities and type (3.2) | [Slater1952], [AndrewsBerndtI] | Layer-0: part of `q_series` 497 / 20 / 102; C26, C39. Lean: `rr_G_exact_16`, `rr_H_exact_16` (to 16) |
| Rogers-Ramanujan continued fraction (3.2) | [AndrewsBerndtI], [Andrews1981LN3], [BCHKSS1999] | Layer-0: `continued_fraction` 46 / 3 / 16; C23 to C25, C27. Lean: `rr_cf_6_matches_H_over_G_16`, `rr_cf_convergent_diff_vanishes_all_k`; candidates `ono76_item5_…`, `ono76_item6_…` open |
| Partial and false theta (3.3) | [Andrews1981LN1], [Andrews2005LN9], [ADH1988] | Layer-0: `partial_theta` 82 / 0 / 14; C35. Lean: none |
| Mock theta, order 3 | [Watson1936], [Zwegers2002], [BringmannOno2006] | Layer-0: C03. Lean: `mock3_f_plus_4psi_neg_eq_eta_16`, `mock3_2phi_neg_minus_f_eq_eta_16` (to 16) |
| Mock theta, order 5 | [AndrewsGarvan1989], [Hickerson1988], [Folsom2008], [Watson1937] | Layer-0: `mock_theta` 110 / 5 / 38 (all orders); C01, C02, C04 to C14, C37. Lean: `mock5_chi0_eq_2F0_sub_phi0_neg_16`, `mock5_q_chi1_eq_2qF1_add_phi1_neg_16` (to 16) |
| Mock theta, order 6 | [AndrewsHickerson1991], [BerndtChan2007] | Layer-0: C33, C34. Lean: `mock6_phi_psi_rho_sigma_exact_16` (to 16) |
| Mock theta, order 7 | [Hickerson1988b], [Andrews1986Fifth] | Layer-0: definitions only. Lean: `mock7_F0_F1_F2_exact_16` |
| Mock theta, order 10 | [Choi1999], [Zwegers2010] | Layer-0: `p009-05` to `-10` (60 terms), `p009-11`, `-12` (numerical). Lean: none |
| Rank and crank, dissections, congruences (3.5) | [Garvan1988], [AndrewsGarvan1988], [AtkinSwinnertonDyer1954], [BCCL2005b], [Watson1938], [Atkin1967] | Layer-0: C15 to C22; tables in `numeric` 47 / 3 / 150. Lean: `ramanujan_mod5_prefix_13`, `ramanujan_mod5_all_n_conditional` (conditional), `crank_equidist_mod5_p4_p9_p14` (fixed integers) |
| Eisenstein series; coefficients of $1/E_4$, $1/E_6$ (3.6) | [BCSS2000], [HardyRamanujan1918Modular], [BBY2002], [BringmannKane2017] | Layer-0: C28 to C32; `p104-01`, `p116-02` to `p119-11`; the exponential series only numerically. Lean: none on these pages |
| Lambert series (3.7) | [AndrewsBerndtI], [BorweinBorwein1991] | Layer-0: C02, C33, C36. Lean: none |
| Other continued fractions, elliptic integrals (3.8) | [ABSYZ2003], [ABSYZ2005], [BerndtSohn2002], [BCH2000] | Layer-0: `integral` 4 / 1 / 14. Lean: `cubic_cf_matches_eta_quotient_16` (to 16) |
| Asymptotics, circle method (3.9) | [HardyRamanujan1918], [Rademacher1937], [Dragonette1952], [Andrews1966] | Layer-0: `asymptotic` 3 / 1 / 97, numerical tests in the notes. Lean: `cardy_c1_eq_hardy_ramanujan` (algebra), `ono75_item7_nearest_integer_literal_false` |
| Letters (images 67 to 76) | [BerndtRankin1995], [Hardy1940] (general account) | Layer-0: `T2_QUEUE.md`. Lean: the theorems listed in section 5 |
| Tau function | [Ramanujan1916], [Deligne1974] | Lean: `tau_exact_1_to_16`, `tau_mod_691_witnesses_16` (finite) |

The rows of kind `other` (5 / 0 / 232) are definitions, prose, printed pages and scratch; they
are placed with the page they stand on (the definitions in 1.2 and 3.4, the scratch in section
7). **[Layer-0]**

### Lean results added after the re-reading (2026-11-30)

All are kernel-checked statements about the exact definitions in the named files; each compiles with `lake env lean` and uses only the standard axioms. None proves a Lost Notebook identity in full. **[Lean ✓]** for the statements, **[Interpretation]** for what they mean.

| Entries | Lean theorems | File under `dualscale/lean/DualScale/Elenchus/` | What is proved |
|---|---|---|---|
| p104-01 | `e6InvCoeff_recurrence`, `e6InvCoeff_table`, `e6InvCoeff_twelve` | `LostNotebook/FourthPowersAndE6.lean` | the recurrence $p_n = 504\sum_{k=1}^{n}\sigma_5(k)p_{n-k}$ and the thirteen values $p_0,\dots,p_{12}$, with $p_{12}=524663917940510191509934144603104$ |
| p094-02, p095-04 | `fourth_powers_identity`, `seventyNine_not_sum_18_fourth_powers`, `seventyEight_not_sum_le_17_fourth_powers` | idem | the quartic identity in any commutative ring; 79 is not a sum of 18 fourth powers of naturals, 78 not of 17 (the reduction to the values 0, 1, 2 is proved, not assumed) |
| p058-01 to -18 | `crank_1`, ..., `crank_21`, `crank_21_inked_false`, `crank_at_one`, `crank_logDeriv` | `LostNotebook/CrankCoefficients.lean` | the 21 lines of the page in the basis $a_k$; the $n=21$ line as inked is not the coefficient; at $x=1$ the coefficients are $p(n)$; the logarithmic-derivative recurrence holds for $n \le 21$ |
| p049-05, -06 | `rrU_table`, `rrV_table`, `rrU_inked_iff`, `rrV_inked_iff` | `LostNotebook/RRFractionCoefficients.lean` | $u_n$ and $v_n$ for $n\le100$ as coefficients of the infinite products (the truncation is proved exact); $u_{98}$ and $v_{94}$ are the only cells where the inked value differs |
| p019-03 to -06, p060-03-id | `p019_05_mod_q60`, `p019_06_mod_q60`, `p019_03_mod_q60`, `p019_04_mod_q60`, `p060_03_id_mod_q60` | `LostNotebook/MockThetaOrder5.lean` | equality of the first 60 coefficients of both sides (not the identities) |
| letter p. 75 (2) | `ono75_item2_case_one`, ..., `ono75_item2_case_six` | `Candidates/RamanujanOno75.lean` | the bounds on $\theta(x)$ for $x=1,\dots,6$ |
| letter p. 73 (8) | `ramanujan73_item8_literal_false` | `Candidates/RamanujanOno73.lean` | the literal reading is false |

Not done: the congruence $p(5n+4)\equiv0\pmod5$ for all $n$ (the agent assigned to it was interrupted; no file exists); the Rogers–Ramanujan theorem; any of the full identities of the pages. **[Interpretation]**

<!-- LEAN-RESULTS -->

## 7. Open questions and limits

1. **No human reading.** Every transcription, check, attribution and this document were made by
   AI agents. A 60-term agreement supports a reading and proves nothing.
2. **Readings settled by computation, not by ink.** Where a glyph was chosen because it makes
   the computation agree, the agreement cannot count as evidence for that glyph: `p009-05` to
   `-11` (hidden right sides, one exponent sign), `p130-09` (first factor), `p130-10` (the factor
   3), `p013-05`, `p022-07` (an exponent that is an ink blot), `p020-14` (a blotted exponent), `p003-02`, the supplied $(7)$ of
   `p071-23c`, the supplied $a_3$ of `p058-18-corr`. The coherence tests inherit these choices.
3. **Mismatches.** 35 rows; `IDENTIFICATIONS.md` judges 26 to be slips on the page and leaves 9
   open (among them the unresolved readings `p017-04`, `p018-05`, `p018-06`, `p060-01`, and the
   unexplained continued fraction `p044-14`). The
   coherence tests add independent support for four slips only: $u_{98}$, $v_{94}$ (C23), the
   $a_3$ of page 58 (C15 to C17), the denominators of page 53 (C30).
4. **Unidentified tables and scratch**, not placed in any family: page 86 (three rows of
   coefficients and 0/1 rows); pages 65 to 68, 72, 73, 83, 84 (integers with multiplicities,
   signed sums; pages 66, 72, 84 also contain combinations of the $a_k$ of page 58, so they are
   probably crank scratch, not tested); the marginal numbers `p059-15`; `p049-07`; `p052-03`; page 90. Pages 91, 92
   and 133 are printed, not manuscript.
5. **Families placed by attribution only.** The parameter transformations of pages 1, 5, 10 to
   12, 15, 16, 30, 32, 40 to 42 are put under engine 2.3 on the strength of chapter titles; no
   entry was derived from Heine's transformation or from a Bailey pair here.
6. **Seventh order.** No relation is in the ledger; whether the unfinished $F(q^{1/7})$ of page
   19 was meant to lead to the seventh-order functions of the letter as page 20 leads to the
   fifth is not shown by the pages. **[Conjecture]** (about the manuscript, not a mathematical
   statement that this document tests)
7. **The exponential series of 3.6** were tested on a few terms numerically; the statements on
   the number of terms needed for the nearest integer (pages 97 to 101, 132) are not checked.
8. **Literature not opened.** Most of [AndrewsBerndtI] to [AndrewsBerndtV] and Berndt's edition
   of the notebooks were not accessible; "attributed" and "from memory" in section 3 mean what
   they mean in `IDENTIFICATIONS.md`.

## Works named without a key in the bib

Jacobi's triple product; the transformation formulas of $\eta$ and of the theta functions;
Watson's quintuple product identity; Heine's transformation; Bailey's lemma (W. N. Bailey, 1947
to 1949); B. C. Berndt, *Ramanujan's Notebooks*, Parts I to V;
D. Dummit, H. Kisilevsky, J. McKay, "Multiplicative products of $\eta$-functions" (1985);
S. Ramanujan, "Highly composite numbers" (1915); "Modular equations and approximations to
$\pi$" (1914); "On certain trigonometrical sums and their applications in the theory of
numbers" (1918); "Some properties of $p(n)$, the number of partitions of $n$" (1919);
"Congruence properties of partitions" (1921); "Proof of certain identities in combinatory
analysis" (1919, with Rogers); L. J. Rogers, "Second memoir on the expansion of certain infinite
products" (1894); L. J. Mordell, "On Mr. Ramanujan's empirical expansions of modular functions"
(1917).

## Autoresearch loop (2026-11-30)
A literature review of novelty and a 21-hypothesis autoresearch loop were run; see `../autoresearch/REPORT.md`. Result: no established new mathematics; 13 of 21 hypotheses were already known, 5 were false, and five Lean 4 files (`DualScale/Elenchus/Autoresearch/`) record one unconditional negative result (H21) and four conditional theorems whose imported classical identities are explicit hypotheses.
