# Lost notebook and letters: what the mathematics means for physics, and what it does not

Scope: the 133 pages of the "lost notebook" facsimile [Narosa1988] and the 8 photographed letter
pages, as re-read from the images by AI agents (two independent readers per page). Entry ids
such as `p130-08` refer to `ledger/pNNN.json` and `pages/pNNN.md` in this directory. No human
has confirmed the readings.

## How to read this file

Every claim carries one tag.

| Tag | Meaning |
|---|---|
| **[Lean ✓]** | Proved in this repository in Lean 4 with Mathlib; theorem and file are named. The tag covers the exact statement, never the physics around it. |
| **[Layer-0]** | Exact or numerical computation done in this repository; the entry id is given. "Agrees to 60 terms" means that the first 60 power-series coefficients of both sides are equal. It supports a reading of the page. It is not a proof of the identity. |
| **[Literature]** | A published theorem or published derivation, cited by a key of `dualscale/refs/bib/dualscale.bib`. See "Sources opened" below for which texts were read. |
| **[Interpretation]** | A reading, a physical interpretation, or a statement made from memory without a source that was read. Not a theorem. |
| **[Conjecture]** | Stated as open or conjectural in the source named. |

Three statements of established fact (observational tests of black holes in section 1, the
$E_8$ lattice in string theory in section 6) have no reference in the bibliography. They are
marked "reference not in the bibliography" in place of a tag and must not be read as
**[Literature]**.

**The Lean modules.** The theorems cited are in
`dualscale/lean/DualScale/Physics/RamanujanBridge.lean`,
`dualscale/lean/DualScale/Elenchus/Candidates/RamanujanOno67.lean` and
`dualscale/lean/DualScale/HoloAlg/NewmanModular.lean`. None of these modules is imported from
the library root `dualscale/lean/DualScale.lean`, so the default `lake build` does not compile
them. They were built explicitly for this file with
`lake build DualScale.Physics.RamanujanBridge DualScale.HoloAlg.NewmanModular DualScale.Elenchus.Candidates.RamanujanOno67`
(build completed). The tag **[Lean ✓]** holds in that sense.

**Sources opened.** A **[Literature]** tag does not mean that the source was read for this file.

- Read for this file (arXiv versions): [StromingerVafa1996] (abstract; equations (1.1), (1.2),
  (2.11), (3.1) to (3.4)); [GPPV2020] (abstract; section 2.2, equations (2.11), (2.12), (2.16);
  section 3.4.1, equation (3.145)); [DMZ2012] (abstract; sections 1.1 and 1.2, with footnote 1;
  section 11.1).
- Compared with the arXiv texts by the reviewer of this file, not read again here: [DMZ2012]
  section 1.2 item 5 and section 9.5; [CDH2014] section 4.7, equations (4.36) and (4.39), and
  the names of the groups.
- Read for `IDENTIFICATIONS.md`: [BCCL2005b], [HickersonMortenson2014], the reading sample of
  [AndrewsBerndtIII].
- Every other key is cited **from memory**: the bibliographic data were confirmed, the text was
  not opened. This applies to [HardyRamanujan1918], [Rademacher1937], [Cardy1986],
  [Bekenstein1973], [Hawking1975], [Sen2008], [GHSS2009], [DVV1997], [Zwegers2002],
  [Zagier2009], [BringmannOno2006], [Hickerson1988], [Polchinski1998], [Lovelace1971],
  [RochaCaridi1985], [KKMM1993], [LepowskyWilson1984], [EOT2011], [Gannon2016], [Baxter1980],
  [ABF1984], [Dyson1944], [AtkinSwinnertonDyer1954], [AndrewsGarvan1988], [Mahlburg2005],
  [ConwaySloane1988]. For these, **[Literature]** means: the standard description of a published
  result, not checked against the text.

Physics statements are also sorted into four classes:
(a) mathematics that physicists use; (b) established physics; (c) results derived inside string
theory, mathematically controlled but without experimental confirmation; (d) speculation.

One sentence applies to everything in class (c) and (d) below: **string theory has no
experimental confirmation to date.** Nothing here suggests that Ramanujan anticipated physics.
He studied $q$-series for their own sake; decades later, physicists met some of the same series
(the partition generating function, $\Delta$, the Rogers–Ramanujan functions) and, for mock
theta functions, series of the same family, when they counted quantum states.

## 1. Counting states: partitions, Hardy–Ramanujan, Cardy, black-hole entropy

**The pages.** The printed title on page 133 defines the two counting functions of this story
(`p133-01`, `p133-02`):

$$\sum_{n\ge0} p(n)x^n = \frac{1}{(1-x)(1-x^2)(1-x^3)\cdots},\qquad \sum_{n\ge1}\tau(n)x^n = x\{(1-x)(1-x^2)(1-x^3)\cdots\}^{24}.$$

Here $p(n)$ is the number of *partitions* of $n$ (ways to write $n$ as a sum of positive
integers, order ignored). Pages 87 to 89 are a table of $p(n)$ modulo 2, 3, 5, 7, 11 for $n$ up
to 200 (page 87 also modulo 13, 17, 19, 23 for $n=5$ to $17$, and tallies of residues). Where
cells could be read (`p087-01` to `-08`, `p088-01` to `-05`, `p089-01`), every legible cell
agrees with the exact value **[Layer-0]**. The limits: for the left table of page 88
(`p088-01` to `-05`) the first reader had the computed table at hand, and the second reader
wrote the cells down before comparing; `p089-01` covers 20 cells of rows 151 to 160; the right
half of page 88 ($n=101$ to $150$) and rows 161 to 200 of page 89 could not be read
independently of the computed values and are not checked (`p088-06`, `p089-02`). The postcard
of page 132 discusses how many terms of the Hardy–Ramanujan series are needed for $p(n)$ to be
the nearest integer (`p132-04`; order-of-magnitude statements, not checked)
**[Interpretation]**.

**The growth law.** $p(n)\sim \dfrac{1}{4n\sqrt3}\,e^{\pi\sqrt{2n/3}}$ **[Literature]**
[HardyRamanujan1918], with an exact convergent series due to Rademacher **[Literature]**
[Rademacher1937]. The first sheet of the last letter states the analytic fact behind it. With
$q=e^{-t}$, $t\to0$ (`p127-03`, `p127-04`; the footnote marks of the page are omitted here, see
below):

$$(A)=\sqrt{\frac{t}{2\pi}}\,e^{\pi^2/(6t)-t/24}+o(1),\qquad (B)=\frac{e^{\pi^2/(15t)-t/60}}{\sqrt{(5-\sqrt5)/2}}+o(1),$$

where $(A)=\sum q^{n^2}/(q;q)_n^2$ (which equals $1/(q;q)_\infty$, a remark of the reader, not on
the page) and $(B)=\sum q^{n^2}/(q;q)_n$ is the first Rogers–Ramanujan sum. On the page each
formula carries two marks, explained in `p127-05`: there may be finitely many terms of this
kind, not only one, and $o(1)$ may turn out to be $O(1)$. Numerically the two sides of the first
statement differ by less than $10^{-33}$ at $t=0.3$ and at $t=0.1$; those of the second differ
by $1.7\times10^{-11}$ at $t=0.3$ and by $1.9\times10^{-32}$ at $t=0.1$ (the error is
exponentially small in $1/t$) **[Layer-0]** (notes of `p127-03`, `p127-04`; numerical agreement,
not a proof).

**Cardy's formula.** A two-dimensional conformal field theory is a quantum field theory with
scale and angle-preserving symmetry; its *central charge* $c$ is a number that measures how many
degrees of freedom it has, and its states are sorted by a *level* $n$ (the eigenvalue of the
operator $L_0$) for each of the two directions of motion ("chiralities"). For a unitary theory
with a unique vacuum, the logarithm of the number of states of one chirality at level $n$ is
asymptotic to $2\pi\sqrt{cn/6}$ as $n\to\infty$ **[Literature]** [Cardy1986] (the formula is
quoted in this form, for unitary theories, in [StromingerVafa1996], equation (3.2)). Only the
exponent is meant; nothing is said about the factor in front. In non-unitary theories $c$ is
replaced by the *effective central charge* $c_{\rm eff}=c-24h_{\min}$, where $h_{\min}$ is the
lowest eigenvalue of $L_0$ **[Interpretation]** (standard, from memory). This is class (a)/(b):
it is a consequence of modular invariance and is used well outside string theory. For
$c_{\rm eff}=1$ the exponent is $\pi\sqrt{2n/3}$, the Hardy–Ramanujan exponent: **[Lean ✓]**
`cardy_c1_eq_hardy_ramanujan` in `dualscale/lean/DualScale/Physics/RamanujanBridge.lean` (an
algebraic identity between two expressions, not a proof of either asymptotic law; the argument
of the Lean definition `macroscopicEntropy` is called `c_eff`).

Reading the two lines of page 127 in this language: the exponents are
$\pi^2 c_{\rm eff}/(6t)-c_{\rm eff}\,t/24$ with $c_{\rm eff}=1$ for $(A)$ and $c_{\rm eff}=2/5$
for $(B)$ **[Interpretation]**. The value $2/5$ is the effective central charge of the Lee–Yang
model of section 3, which has $c=-22/5$ and $h_{\min}=-1/5$, so that $c_{\rm eff}=-22/5+24/5=2/5$
**[Interpretation]** (values from memory); the corresponding Cardy exponent
$2\pi\sqrt{n/15}$ is **[Lean ✓]** `cardy_lee_yang` (same file).

**Black holes.** A black hole has an entropy proportional to the area $A$ of its horizon,
$S=A/4G$ in units $c=\hbar=k_B=1$ **[Literature]** [Bekenstein1973], [Hawking1975]. This is a
semiclassical result of general relativity and quantum field theory, class (b) as theory; the
Hawking radiation of an astrophysical black hole has not been observed **[Interpretation]**.
For a Schwarzschild black hole of mass $M$ it gives $S=4\pi GM^2$: **[Lean ✓]**
`schwarzschild_entropy` (same file; $S=A/4G$ is the definition of the entropy used,
`bekensteinHawkingEntropy` in `Asymptotics/BPSEntropy.lean`, and the Schwarzschild area
$A=16\pi G^2M^2$ is a hypothesis of the theorem; the theorem is the resulting algebra).

Entropy in statistical mechanics is the logarithm of a number of microscopic states. Strominger
and Vafa counted such states for one family of five-dimensional extremal black holes in string
theory, which carry two charges $Q_F$ and $Q_H$. Their count gives
$S_{\rm stat}=2\pi\sqrt{Q_H(\tfrac12Q_F^2+1)}$ for large $Q_H$; the area law gives
$S_{BH}=2\pi\sqrt{Q_HQ_F^2/2}$; the two agree for large charges **[Literature]**
[StromingerVafa1996] (equations (1.1), (1.2), (3.4)), class (c). The count is a Cardy count with
$c=6(\tfrac12Q_F^2+1)$ and $n=Q_H$ (equations (3.2), (3.3) there), and the quantity whose growth
is estimated is the elliptic genus, a sum in which states are counted with signs $\pm1$
**[Literature]** [StromingerVafa1996] (section 3). The form usually quoted,
$S=2\pi\sqrt{Q_1Q_5n}$ with $c=6Q_1Q_5$ for three charges $Q_1,Q_5,n$, is a later reformulation
and is not in the 1996 paper; no source for it in the bibliography was opened
**[Interpretation]**. The theorem **[Lean ✓]** `cardy_strominger_vafa` is the algebra of that
later form, $2\pi\sqrt{6Q_1Q_5\,n/6}=2\pi\sqrt{Q_1Q_5n}$ for real $Q_1,Q_5,n$; with the product
$Q_1Q_5$ replaced by $\tfrac12Q_F^2+1$ it is the algebra of equation (3.4) of the paper. That the
microstates form such a theory is physics, not formalized. Precision versions of the counting
exist **[Literature]** [Sen2008].

**For which black holes?** The counting has been done for supersymmetric, extremal black holes
in string theory: objects with charges, in five or four dimensions, at zero temperature
**[Literature]** [StromingerVafa1996], [Sen2008], [DMZ2012]. Extensions to slightly non-extremal
black holes, which are neither supersymmetric nor at zero temperature, exist but are less
controlled **[Interpretation]** (no reference in the bibliography). The black holes of
astrophysics (stellar-mass and supermassive) are neither supersymmetric nor charged in this
sense. The same area law is believed to apply to them, giving an entropy of order $10^{77}$ for
one solar mass, but **no microscopic counting of their states exists**, and no observation so
far probes the microscopic states of an astrophysical black hole **[Interpretation]**. Such
black holes are observed with gravitational-wave detectors and by horizon-scale imaging, and two
published tests concern classical statements: that the horizon area does not decrease in a
merger, and that the final black hole rings down at the frequencies of a Kerr black hole
(established observational results, class (b); references not in the bibliography: the
LIGO–Virgo tests of the area law and of the ringdown, and the Event Horizon Telescope images).
A proposal to extend the Cardy counting to extremal rotating black holes is conjectural
**[Conjecture]** [GHSS2009], class (d).

## 2. Mock theta functions and quantum black holes

**Terms.** A *modular form* is a function of $\tau$ (with $q=e^{2\pi i\tau}$) that transforms
simply under $\tau\mapsto(a\tau+b)/(c\tau+d)$. A *mock modular form* fails to do so, but becomes
modular after adding a specific non-holomorphic correction built from a second modular form, its
*shadow*; the sum is called the *completion* **[Literature]** [Zwegers2002], [Zagier2009].
Ramanujan's *mock theta functions* are the first examples.

**The pages.** The last letter (pages 127 to 131) introduces them. Page 129 defines
$f(q)=1+\dfrac{q}{(1+q)^2}+\dfrac{q^4}{(1+q)^2(1+q^2)^2}+\cdots$ (`p129-02`), and page 130 gives,
as read, with $\phi(q)=\sum_{n\ge0}q^{n^2}/(-q^2;q^2)_n$ (`p130-04`) and $\psi$ the next function
defined on that page,

$$2\phi(-q)-f(q)=f(q)+4\psi(-q)=\frac{1-2q+2q^4-2q^9+\cdots}{(1+q)(1+q^2)(1+q^3)\cdots}$$

(`p130-08`, `p130-09`): both equalities agree to 60 terms **[Layer-0]**. Where the families
occur:

| Order | Pages 1 to 88, status from `IDENTIFICATIONS.md`, sections 4 to 7 | Pages 129 to 131 **[Interpretation]** |
|---|---|---|
| 3 | 17 (`p017-02`), 31 (`p031-02`), 69 (`p069-01`: table of coefficients of $\chi(q)$ to $q^{63}$): attributed or from memory | 129–130 (`p129-02`, `p130-04` to `-10`); heading "These are of the 3rd order" read in `p130-11` |
| 5 | 19 (`p019-01` to `-06`) and 60 (`p060-03-id`): matched; 21–23, 62, 79: attributed | 130–131 (`p130-11` to `-15`, `p131-01` to `-11`); heading "Mock theta-functions (of 5th order)" read in `p130-11` and `p131-07` |
| 6 | 13 (`p013-07`, `p013-08`): definitions matched; 1–8, 17 (`p017-01`): attributed | none |
| 7 | none | 131 (`p131-12` to `-14`); heading "Mock theta functions (of 7th order)" read in `p131-12` |
| 10 | 9 (`p009-01` to `-04`: the four functions $\phi,\psi,X,\chi$): definitions matched; the eight relations of the page: attributed | none |

For pages 129 to 131 the orders are those written by Ramanujan in the headings read on the page;
the names of the functions are from memory and were not compared with a source (ledger notes of
`p129-02`, `p130-04`, `p130-11`, `p131-01`, `p131-07`, `p131-12`), and the order-7 row has no
literature comparison in this repository **[Interpretation]**. For pages 1 to 88: for orders 6
and 10 the definitions (`p013-07`, `-08`; `p009-01` to `-04`) were matched term by term with
[HickersonMortenson2014]; for order 5, seven identities of pages 19 and 60 were matched with
the same source; everything else in the table (pages 1–8, 21–23, 62, 79, all of order 3 except
the definition of $f$) is "attributed" or "from memory" in the sense of `IDENTIFICATIONS.md`
**[Interpretation]**. The ledger notes of these entries still say "identification from memory".
Note that the letters $\phi$, $\psi$, $\chi$ name different functions in each order.

An example from page 19, `p019-05`:

$$\sum_{n\ge0}\frac{q^{n^2}}{(-q;q)_n}=\frac{\sum_{m\in\mathbb Z}(-1)^mq^{5m^2}}{(q,q^4;q^5)_\infty}-2\Phi(q^2),\qquad \Phi(q)=-1+\sum_{n\ge0}\frac{q^{5n^2}}{(q;q^5)_{n+1}(q^4;q^5)_n}.$$

Here $\Phi$ is the function defined on page 20, written $\phi$ on the page; it is not the
third-order $\phi$ of `p130-04`. The two sides agree to 60 terms **[Layer-0]**. The statement is
one of the mock theta conjectures, proved by Hickerson **[Literature]** [Hickerson1988]; the
page and equation (0.1) of [HickersonMortenson2014] state the same thing (`IDENTIFICATIONS.md`,
section 4).

**A growth law of the same kind.** Page 130 states that the coefficient of $q^n$ in $f(q)$ is
$(-1)^{n-1}\dfrac{e^{\pi\sqrt{n/6-1/144}}}{2\sqrt{n-1/24}}$ up to a smaller exponential
(`p130-02`). Exact coefficients against this main term: $-18520$ against $-18532.89$ at $n=100$,
$-2660008$ against $-2660175.04$ at $n=200$ **[Layer-0]** (a comparison, not a proof). An exact
formula of Rademacher type was proved by Bringmann and Ono, so at least for $f(q)$ the
coefficients obey a law as sharp as that of $p(n)$ **[Literature]** [BringmannOno2006]. In the
physical applications below what is used is the modular behaviour of the completed function
[Zwegers2002] **[Interpretation]**.

**The black-hole result.** In a string theory with $N=4$ supersymmetry, consider "quarter-BPS"
states (states preserving a quarter of the supersymmetry) with given charges. What is computed
is a *supersymmetric index*: a count in which states enter with signs, so that it does not
change when parameters vary; this file calls its values *indexed degeneracies*. Under certain
conditions the index equals the absolute number of states **[Literature]** [DMZ2012] (section
1.2, footnote 1). The indexed degeneracies of quarter-BPS states are given by the Fourier
coefficients of $1/\Phi_{10}$, the reciprocal of the Igusa cusp form; this was proposed in
[DVV1997] and is taken as the starting point in [DMZ2012] (section 1.1; the later derivations
that paper cites are not in the bibliography) **[Literature]**. Dabholkar, Murthy and Zagier
showed that each coefficient function $\psi_m$ splits canonically into a *mock Jacobi form*,
whose coefficients are the indexed degeneracies of single-centred black holes, and an
Appell–Lerch sum, which counts two-centred configurations that appear or decay when parameters
cross a wall ("wall-crossing") **[Literature]** [DMZ2012] (abstract; sections 1.1, 11.1), class
(c).

**Exact relation to Ramanujan's functions.** The functions in this black-hole count are mock
modular forms of the same family, **not the series on Ramanujan's pages**. In the case relevant
to black holes (weight 2, double pole) the optimal mock Jacobi forms are built, for prime $m$,
from the generating function of Hurwitz–Kronecker class numbers; for other $m$ further mock
Jacobi forms $\mathcal Q_M$ occur that are not class-number generating functions
**[Literature]** [DMZ2012] (section 1.2 item 5; section 1.1). Ramanujan's own functions appear
in the same paper in a second, closely related family (weight 1, simple pole), which is not the
black-hole count: there $\mathcal Q_{30}$ and $\mathcal Q_{42}$ are "essentially equal" to the
mock theta functions of order 5 and of order 7 of the letter to Hardy **[Literature]** [DMZ2012]
(section 1.1). According to section 9.5 of that paper the components of $\mathcal Q_{30}$ are
the order-5 pair $\chi$ and those of $\mathcal Q_{42}$ the three order-7 functions, and a
footnote adds that the order-3 $f$ and the order-10 functions are related to $\mathcal Q_3$ and
$\mathcal Q_5$ but not exactly **[Literature]** [DMZ2012] (section 9.5, as compared by the
reviewer). In the ledger these are the $\chi$ of `p130-14` and of `p131-10` and the three
functions of `p131-12` to `-14`, up to powers of $q$, signs and constants **[Interpretation]**
(this match with the ledger readings was not computed here). In short: the theory that
Ramanujan's examples started is used for black holes in string theory; none of the series of
pages 9, 13, 19 or 129–131 is itself a black-hole degeneracy generating function in the sources
cited here **[Interpretation]**.

## 3. String theory

**$1/\eta^{24}$ and the bosonic string.** With $\eta(\tau)=q^{1/24}\prod(1-q^n)$, the function
of `p133-02` is $\Delta=\eta^{24}$. Its weight 12 is computed from the exponent list:
**[Lean ✓]** `ramanujan_delta_weight` in `dualscale/lean/DualScale/HoloAlg/NewmanModular.lean`.
The statement is $24/2=12$ for the exponent list $[(1,24)]$: an arithmetic computation, not a
proof of modularity. The file has open T2 remarks on other definitions (`T2_QUEUE.md`, rows 24
and 25), which this theorem does not use; a second theorem of the same name and content is in
`dualscale/lean/DualScale/Math/EtaQuotient.lean`. The oscillator states of the open bosonic
string in light-cone gauge (equivalently, one chirality of the closed string before the two
chiralities are matched) are counted, level by level, by
$1/\eta^{24}=q^{-1}\prod(1-q^n)^{-24}$: one factor $\prod(1-q^n)^{-1}$, that is one copy of the
partition generating function, for each of the $24$ transverse directions **[Literature]**
[Polchinski1998], class (c). The Cardy exponent for $c=24$ is $4\pi\sqrt n$: **[Lean ✓]**
`cardy_c24` (`Physics/RamanujanBridge.lean`). The coefficients of $1/\Delta$ also enter the
black-hole count of section 2, as the prefactor $p_{24}(m+1)/\Delta$ of the Appell–Lerch part
**[Literature]** [DMZ2012] (equation (1.2)).

**The critical dimension.** The number 24 comes with $D-2=24$. In this repository:
$\tfrac12\zeta(-1)=-\tfrac1{24}$ (**[Lean ✓]** `zero_point_boson`); the equation
$-\tfrac{D-2}{2}\zeta(-1)=1$ holds if and only if $D=26$ (**[Lean ✓]**
`bosonic_critical_dimension`); the equation
$\tfrac{D-2}{2}\bigl(\zeta(-1,\tfrac12)-\zeta(-1)\bigr)=\tfrac12$, with $\zeta(s,a)$ the Hurwitz
zeta function, holds if and only if $D=10$ (**[Lean ✓]** `superstring_critical_dimension`; all
three in `Physics/RamanujanBridge.lean`). What is proved is the arithmetic. That consistency of
the string requires these equations is physics **[Literature]** [Lovelace1971],
[Polchinski1998], class (c); it is not formalized. Item (c) of the first letter (on the
photographed page numbered 67) writes $1+2+3+\cdots=-\tfrac1{12}$. Read as the value
$\zeta(-1)$ this is **[Lean ✓]** `ramanujan67_zeta_natural_sum_proof` in
`dualscale/lean/DualScale/Elenchus/Candidates/RamanujanOno67.lean`. The theorem is
$\zeta(-1)=-\tfrac1{12}$ and says nothing about the divergent sum; reading the sum as a zeta
value is an **[Interpretation]** (adopted in `T2_QUEUE.md`, item 163; the Lean docstring still
calls the regularization a T2 question).

**Characters and the Rogers–Ramanujan identities.** Write

$$G(x)=\sum_{n\ge0}\frac{x^{n^2}}{(x;x)_n},\qquad H(x)=\sum_{n\ge0}\frac{x^{n^2+n}}{(x;x)_n}$$

for the two Rogers–Ramanujan functions; the Rogers–Ramanujan identities say that
$G(x)=1/(x,x^4;x^5)_\infty$ and $H(x)=1/(x^2,x^3;x^5)_\infty$. The Virasoro algebra is the
symmetry algebra of two-dimensional conformal field theory; a *character* is the generating
function of the number of states of one of its representations, level by level. For the simplest
"minimal model" (the Lee–Yang model, $c_{\rm eff}=2/5$ as defined in section 1) the two
characters are, up to a power of $q$, the two products $1/(q,q^4;q^5)_\infty$ and
$1/(q^2,q^3;q^5)_\infty$ **[Literature]** [RochaCaridi1985]; the sum sides $G(q)$ and $H(q)$ are
"fermionic" forms of the same characters **[Literature]** [KKMM1993]; the identities also follow
from the representation theory of an affine Lie algebra **[Literature]** [LepowskyWilson1984].
This is class (a)/(b): conformal field theory describes critical phenomena independently of
string theory. On the pages: the sum $(B)$ of `p127-02`; the product
$(q;q^5)_\infty(q^4;q^5)_\infty$ in the denominator of `p131-05`; the series
$\phi(a)=\sum a^kx^{mk^2+nk}/(x;x)_k$ of `p057-01`; identities of the same type on page 24, for
example `p024-04`,

$$\sum_{n\ge0}\frac{q^{2n^2}}{(-q;q^2)_n(q^4;q^4)_n}=\frac{\sum_{m\in\mathbb Z}(-1)^mq^{m(7m+1)/2}}{(q^2;q^2)_\infty}$$

(agreement to 60 terms **[Layer-0]**). The labels "modulus 5" for `p024-01` and "Rogers–Selberg,
modulus 7" for `p024-04` are from memory (`IDENTIFICATIONS.md`, section 10), and which conformal
field theory, if any, corresponds to each identity of page 24 is not established here
**[Interpretation]**.

**Moonshine.** The elliptic genus of a K3 surface (a generating function attached to strings
moving on K3) decomposes into characters with a mock modular form
$H^{(2)}(\tau)=2q^{-1/8}(-1+45q+231q^2+770q^3+\cdots)$ whose coefficients are dimensions of
representations of the Mathieu group $M_{24}$ **[Literature]** [EOT2011]; that these
coefficients are characters of genuine $M_{24}$-modules was proved by Gannon **[Literature]**
[Gannon2016]. This function is not on Ramanujan's pages. In the extension called umbral
moonshine, some of his functions do appear, for group elements other than the identity: the
source proposes, for instance,

$$H^{(3)}_{2B,1}(\tau)=-2q^{-1/12}f(q^2),\qquad H^{(5)}_{2BC,1}(\tau)=-2q^{-1/20}X(q^2),$$

with $f$ the order-3 function of `p129-02` and $X$ the order-10 function of `p009-03`, and
similar formulas for the order-3 $\phi,\chi$ and the order-10 $\phi,\psi,\chi$ **[Conjecture]**
[CDH2014] (section 4.7, equations (4.36), (4.39), as compared by the reviewer). The groups in
these two cases are $2.M_{12}$ and $GL_2(5)/2$; the second is not a sporadic group. Status:
conjectural in [CDH2014]; the existence of the modules was proved later (Duncan, Griffin and
Ono, 2015; not in the bibliography, hence not cited as **[Literature]**). Like Gannon's theorem,
that proof shows that modules exist; it gives no construction and no physics
**[Interpretation]**. Why the Mathieu group $M_{24}$ (and the other umbral groups, which are not
all sporadic) should be related to these functions has no agreed physical explanation; no
physical state space carrying the action is known in the sources cited: class (d)
**[Interpretation]**.

**A further use.** A paper of Gukov, Pei, Putrov and Vafa gives a physical definition, through
spaces of BPS states of a system of fivebranes, of invariants $\widehat Z_a(q)$ of
three-dimensional manifolds that are $q$-series with integer coefficients; the paper itself says
that a mathematical definition "is waiting to be discovered" **[Literature]** [GPPV2020]
(abstract; section 2.2), class (c)/(d). That for some manifolds these $q$-series are false or
partial theta series, the kind of series that fills pages 29 and 37 (for example `p029-01`,
agreement to 60 terms at $a=2$ **[Layer-0]**), is stated here from memory; it was not found in
the parts of the paper that were read **[Interpretation]**. The link, if it holds, is of the
same kind as in section 2 (same family, not the same series).

## 4. Statistical mechanics: hard hexagons

The hard hexagon model is a lattice gas on the triangular lattice in which two particles may not
occupy neighbouring sites. Baxter solved it exactly; the Rogers–Ramanujan functions $G$, $H$ of
section 3 and their quotient appear in the solution, and the critical activity is
$z_c=\tfrac{11+5\sqrt5}{2}=\bigl(\tfrac{1+\sqrt5}{2}\bigr)^5$ **[Literature]** [Baxter1980],
class (a)/(b): an exact solution of a lattice model of statistical mechanics. "Exact solution"
is meant in the physicist's sense (the derivation uses corner transfer matrices and analyticity
assumptions); it is not claimed here to be a theorem, and the experimental relevance of the
model (adsorbed layers of atoms on a surface) has no reference in the bibliography
**[Interpretation]**. Generalisations lead to further identities of Rogers–Ramanujan type
**[Literature]** [ABF1984].

The quotient is the Rogers–Ramanujan continued fraction
$R(x)=\dfrac{x^{1/5}}{1+\dfrac{x}{1+\dfrac{x^2}{1+\cdots}}}=x^{1/5}H(x)/G(x)$, a main subject of
the notebook:

- `p047-12`: the continued fraction against $H/G$, agreement to 60 terms **[Layer-0]**;
- `p050-01`: $\dfrac{1}{1+\frac{x}{1+\frac{x^2}{1+\cdots}}}$ as a quotient of theta series,
  agreement to 60 terms **[Layer-0]**;
- `p046-01`: $R(x)=\dfrac{\sqrt5-1}{2}\exp\Bigl(-\dfrac15\displaystyle\int_x^1\dfrac{(1-t)^5(1-t^2)^5\cdots}{(1-t^5)(1-t^{10})\cdots}\dfrac{dt}{t}\Bigr)$,
  both sides equal to 12 digits at $x=1/2$ and $x=1/10$ **[Layer-0]** (numerical);
- `p026-06`: with $\varphi(x)=\sum_{n\in\mathbb Z}x^{n^2}$ (Ramanujan's theta function), the
  product $v=R(x)R(x^4)$ satisfies $(1-v)/(1+v)=\varphi(x^5)/\varphi(x)$, agreement to 60 terms
  for the reading with exponents $x^4,x^8$ **[Layer-0]**;
- `p049-03`: the table of the numbers $u_n$, where $u_n$ and $v_n$ are the power-series
  coefficients of the continued fraction without the factor $x^{1/5}$ and of its reciprocal, as
  defined in `pages/p049.md`. Two cells, `p049-05` ($u_{98}$) and `p049-06` ($v_{94}=-123$ in
  the ink, $-137$ computed), are slips on the page as read by two AI readers;
  `IDENTIFICATIONS.md` did not find them recorded in the literature it could read ("not known to
  me"), and the reading of $u_{98}$ is disputed between the readers;
- letters, page 76 item (4): the same continued fraction, residual $2\times10^{-52}$ **[Layer-0]**
  (`T2_QUEUE.md`, image re-read).

One relation of the notebook has the same arithmetic as Baxter's constant. The entry `p055-12`
reads $u^{11}v=1+11xu^6v^6+x^2uv^{11}$, with $u=G(x)$, $v=H(x)$ in the notation of that page
(these $u,v$ are not the $u_n,v_n$ of page 49 nor the $v$ of `p026-06`); the two sides agree to
60 terms **[Layer-0]**. The numbers $z_c$ and $-1/z_c$ are the roots of $z^2-11z-1=0$
(arithmetic on the published value). The same quadratic follows from the relation of `p055-12`
divided by $x(GH)^6$, which gives $R^{-5}-11-R^{5}=1/(x(GH)^6)$, in the limit $x\to1$, where the
right side tends to $0$; this is consistent with $R(1)=\tfrac{\sqrt5-1}{2}$ in `p046-01`, since
$R(1)^{-5}=z_c$ **[Interpretation]**. The limit is not checked here, and how $x$ parametrises
the activity in [Baxter1980] was not verified, so no statement about the model is made.

## 5. The crank and the rank

The *rank* of a partition is its largest part minus its number of parts; the *crank* is a
second statistic of the same kind. Each was introduced to explain congruences of Ramanujan for
$p(n)$ by sorting the partitions of $n$ into classes of equal size. The rank does this for the
congruences modulo 5 and 7 (conjectured in [Dyson1944], proved in [AtkinSwinnertonDyer1954]) and
fails for 11; the crank, whose existence was conjectured in [Dyson1944] and which was found in
[AndrewsGarvan1988], does it for 5, 7 and 11; [Mahlburg2005] proves congruences for crank
counts for other prime moduli, which is not a statement about classes of equal size
**[Literature]**. On the pages: page 58 is the expansion of the crank generating function,

$$\prod_{k\ge1}\frac{1-q^k}{(1-xq^k)(1-q^k/x)}=1+q(a_1-1)+q^2a_2+q^3(a_3+1)+\cdots,\qquad a_k=x^k+x^{-k}$$

(`p058-01`, agreement to 60 terms **[Layer-0]**; the identification is matched with
[BCCL2005b]). The entry `p020-04` gives the part with exponents divisible by 5 of the rank
generating function at a fifth root of unity (agreement to 60 terms **[Layer-0]**; matched with
[AndrewsBerndtIII], equation (2.1.17), in `IDENTIFICATIONS.md`, section 3). One slip of these
pages, as read by two AI readers, is recorded in the literature exactly: the list `p061-03`
lacks $n=214$ ("Ramanujan missed one value, namely, n = 214", [BCCL2005b]).

Physical use: **none is established here.** The rank generating function at $x=-1$ is the mock
theta function $f(q)$ **[Literature]** [BringmannOno2006], and the crank product is, up to
elementary factors, a quotient $\eta^2/\theta_1$ of the kind that occurs in the Jacobi forms of
section 2 **[Interpretation]**. That is a family resemblance. No source in the bibliography
uses the rank or the crank of a partition as a physical observable.

## 6. Sequences as a meeting point

A power series with integer coefficients is an integer sequence, and an integer sequence can be
compared across fields without agreeing on notation. `SEQUENCES.md` extracted 546 sequences from
the checks of pages 1 to 88 that agree to 60 terms (451 distinct) **[Layer-0]**, sent 76 to the
OEIS and found 29 matches on every available term. The OEIS lookup used the network and is
outside the tag system; the comparison of the returned terms with the local series is exact. A
match says that the series *as transcribed and checked* begins like the OEIS entry; it is not a
proof of equality. Three examples (one OEIS match and two matches with the local catalog of 33
classical series; for these two the catalog's A-numbers were not checked against the OEIS):

- **A053256** (fifth-order $f_0$): `p019-05`, $1,1,-1,1,0,0,-1,1,0,1,-2,1,\dots$, OEIS match on
  40 of 40 terms. This is the family of section 2.
- Euler's product $(q;q)_\infty$ (catalog label A010815): `p061-11`,
  $1-q-q^2+q^5+q^7-q^{12}-q^{15}+\cdots$, catalog match on 30 terms; not looked up in the OEIS.
  The page has ten written terms; the series compared is the one computed from the reading. Its
  reciprocal is the partition count of section 1 and, to the 24th power, the string count of
  section 3.
- Eisenstein series $E_4$ (catalog label A004009): `p050-22`, $1,240,2160,6720,\dots$, catalog
  match on 30 terms; not looked up in the OEIS. The same integers count the vectors of the $E_8$
  lattice by length **[Literature]** [ConwaySloane1988]. That lattice is used in the heterotic
  string (established within string theory, class (c); reference not in the bibliography:
  Gross, Harvey, Martinec and Rohm, 1985).

Two cautions from `SEQUENCES.md`: 47 looked-up sequences had "no match found", which is no
evidence of novelty; and the labels of the local catalog disagree with the OEIS for several
fifth-order functions: the catalog labels its $\psi_0$ series A053259 where the OEIS entry is
A053260, and the OEIS names of A053257, A053258, A053262 and A053264 differ from the catalog
labels attached to those numbers.

## 7. Summary

| Claim | Status | Tag | Source |
|---|---|---|---|
| Cardy exponent at $c=1$ equals the Hardy–Ramanujan exponent | proved (algebra) | [Lean ✓] | `cardy_c1_eq_hardy_ramanujan` |
| $p(n)\sim e^{\pi\sqrt{2n/3}}/(4n\sqrt3)$ | theorem | [Literature] | [HardyRamanujan1918] |
| Table of $p(n)$ modulo 2, 3, 5, 7, 11 on pages 87–89 | legible cells agree; right half of page 88 and rows 161–200 not checked | [Layer-0] | `p087-01` to `-08`, `p088-01` to `-05`, `p089-01` |
| Asymptotics of $(A)$, $(B)$ as $q\to1$ | numerical agreement | [Layer-0] | `p127-03`, `p127-04` |
| $(A)$, $(B)$ have effective central charges $1$ and $2/5$ | reading | [Interpretation] | section 1 |
| $S=A/4G$ | semiclassical theory (b) | [Literature] | [Bekenstein1973], [Hawking1975] |
| Microscopic count of $S$ for supersymmetric extremal black holes | derived in string theory (c) | [Literature] | [StromingerVafa1996], [Sen2008] |
| Microscopic count for astrophysical black holes | does not exist | [Interpretation] | section 1 |
| Cardy counting for extremal Kerr | conjectural (d) | [Conjecture] | [GHSS2009] |
| $2\phi(-q)-f(q)=f(q)+4\psi(-q)=$ theta quotient | agreement to 60 terms | [Layer-0] | `p130-08`, `p130-09` |
| Coefficient growth of $f(q)$ | comparison to $n=200$; exact formula published | [Layer-0], [Literature] | `p130-02`, [BringmannOno2006] |
| Indexed degeneracies of quarter-BPS states are coefficients of $1/\Phi_{10}$ | proposed, then taken as starting point (c) | [Literature] | [DVV1997], [DMZ2012] |
| Indexed degeneracies of single-centred black holes are coefficients of mock Jacobi forms | derived in string theory (c) | [Literature] | [DMZ2012] |
| Those forms are Ramanujan's own series | no; for prime $m$, class-number generating functions; for other $m$, further mock Jacobi forms | [Literature] | [DMZ2012] |
| Weight-one forms $\mathcal Q_{30}$, $\mathcal Q_{42}$ "essentially equal" to the order-5 and order-7 functions of the letter | stated in the source; match with ledger entries not computed | [Literature], [Interpretation] | [DMZ2012]; `p130-14`, `p131-10`, `p131-12` to `-14` |
| $-\tfrac{D-2}{2}\zeta(-1)=1\iff D=26$; $\tfrac{D-2}{2}(\zeta(-1,\tfrac12)-\zeta(-1))=\tfrac12\iff D=10$ | proved (arithmetic) | [Lean ✓] | `bosonic_critical_dimension`, `superstring_critical_dimension` |
| Open bosonic string oscillator states counted by $1/\eta^{24}$ | derived in string theory (c) | [Literature] | [Polchinski1998] |
| Rogers–Ramanujan products are Lee–Yang characters | published (a)/(b) | [Literature] | [RochaCaridi1985], [KKMM1993] |
| $M_{24}$ and the K3 elliptic genus | theorem (module exists) | [Literature] | [EOT2011], [Gannon2016] |
| Order-3 and order-10 functions as umbral McKay–Thompson series | conjectural in the source; later existence proof not in the bibliography | [Conjecture] | [CDH2014]; `p129-02`, `p009-03` |
| Hard hexagons solved with Rogers–Ramanujan functions; $z_c=(11+5\sqrt5)/2$ | exact solution (a)/(b) | [Literature] | [Baxter1980] |
| Continued fraction $=H/G$; theta-quotient form | agreement to 60 terms | [Layer-0] | `p047-12`, `p050-01` |
| Page 58 is the crank generating function | agreement to 60 terms; matched | [Layer-0], [Literature] | `p058-01`, [BCCL2005b] |
| Physical use of rank or crank | none established here | [Interpretation] | section 5 |
| 29 OEIS matches among 76 lookups | exact comparison of available terms; lookup outside the tag system | [Layer-0] (extraction) | `SEQUENCES.md` |

**What is not claimed.** That any identity on these pages is proved here: agreement of 60
coefficients supports a reading and nothing more, and the readings are by AI agents without
human confirmation. That any reading, slip or sequence is new: the slips are slips on the page
as read by two AI readers, and for most of them `IDENTIFICATIONS.md` could not see the relevant
commentary. That Ramanujan's mock theta functions are the black-hole counting functions: they
belong to the same family, and among the sources cited here his mock theta functions themselves
appear only in umbral moonshine [CDH2014] and in the weight-one family of [DMZ2012]. (His
partition function, $\Delta$, the Rogers–Ramanujan functions and the continued fraction do
appear directly, in sections 1, 3 and 4.) That astrophysical black holes have had their states
counted: they have not. That string theory is confirmed: it is not. That Ramanujan foresaw any
of this: the pages contain mathematics only. And the Lean theorems cited certify arithmetic and
algebra, not the physical assumptions that give those equations their meaning.
