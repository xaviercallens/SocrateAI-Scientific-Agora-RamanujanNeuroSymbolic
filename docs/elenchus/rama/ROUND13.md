# RAMA v3 and round 13 (29 December 2026)

Written by an AI agent. No human review; the reading by a model of another family is in
`../autoresearch/verification/round13/` once it is done. Nothing in Lean. Every closed form below is OPEN.

## What changed in RAMA (`scripts/rama_v3.py`, `scripts/prior_art.py`)

- **P7, two-product stage.** A component refused by the product and theta stages is tested for
  C = c x^s X + Y, with X in a pool and Y any product accepted by the product search (held-out third included).
  The pool: each product B found at the same modulus (series and reciprocal), and each B t_a / t_b, where the t_r
  are the generalised eta atoms of B's period. X carries the leading term, or a later term x^e (e <= 12). A cheap
  integer filter on 72 Euler exponents runs before the full search; it is narrower than the product search (leading
  coefficient at most 8 in absolute value, exponents at most 12, no dilation), so a remainder of the form
  x^s Y(x^d) with d >= 2 and dP above the period limit is not seen (reading of round 13, finding 4). When m does not
  divide the length, the components are cut to the shortest one (finding 1, fixed after the reading). A sum of two products whose terms are both
  outside the pool is not seen (the self-test requires that an acceptance of such a sum at least rebuild it exactly; with seed 4181 all six are refused).
- **P8, Cramer stage.** For the 3-dissections u = A0 + q A1 + q^2 A2, 1/u = B0 + q B1 + q^2 B2, two of the three
  convolution identities of u (1/u) = 1 are linear in (A0, B1); the stage returns the determinant
  D = A1 B0 - x A2 B2 and the two numerators.
- Families RC (cubic continued fraction), GG (Goellnitz-Gordon), R_(7,t) (McLaughlin's septic quotients); exact
  Kronecker multiplication; period limit 30.
- `prior_art.py`: OEIS (by terms) and zbMATH Open (by keywords) lookups, cached in `prior_art/` with the
  search record of the round (`prior_art/README.md`).

Self-test (`python3 scripts/rama_v3.py --selftest`, 600 coefficients, seed 4181): 12 of 12 synthetic sums of two
products found and rebuilt; 6 of 6 late placements; 0 of 12 decoys, 0 of 12 canaries and 0 of 6 sums outside the
pool accepted; Kronecker product equal to the schoolbook product. Unit tests: `tests/test_rama_v3.py`.

## Prior art (searched before the statements were fixed)

No 3-dissection of R(q) located: the OEIS has none of the six components; zbMATH Open, alphaXiv and the papers
read (Berndt-Rebák survey, Chern-Tang, McLaughlin, Hirschhorn-Roselin, Somos) give the 2-, 4- and 5-dissections
of R(q), m-dissections for m prime to 6, and 3-dissections of the cubic continued fraction. Not opened:
MathSciNet, Andrews-Berndt (Lost Notebook I), Hirschhorn (The Power of q). Details: `prior_art/README.md`.

## Round 13 (H153 to H161), frozen with its scripts (commits 0e2f2b2, and 19541bc for H161)

| id | status | what happened |
|---|---|---|
| H153 | known | control: the 2- and 3-dissections of the cubic continued fraction and its reciprocal (Hirschhorn-Roselin) found as products and equal to the paper; for m = 4 the two-product stage misses the one sum of two products, as predicted |
| H154 | inconclusive | the two components left refused in round 12 are sums of two products of period 15 (2000 coefficients each); but control K3 is true: 50 coefficients per component suffice for period 15, a design error of the control |
| H155 | inconclusive | the Cramer determinant D = -(x^3;x^3)(x^15;x^15)/(x^5;x^5)^2, an eta quotient; same control error |
| H156 | false | Goellnitz-Gordon: two single products of six (period 24), one sum of two, three refused |
| H157 | false | R_(7,t): three single products of six for each t, but 17 of the 18 components are a product or a sum of two |
| H158 | false | 6-dissection of u: two single products of twelve (period 30), two sums of two, eight refused |
| H159 | known | the round-12 2-dissection products are Ramanujan's page-50 2-dissections (3000 coefficients each): a correction of "consistent with" |
| H160 | known | p031-06 = f(x^3,x^5)/f(-x), p031-07 = f(x,x^7)/f(-x) (1200 coefficients); the Slater references are the reader's, not opened |
| H161 | keep | frozen after H154 and H155: the six closed forms and D hold to 3000 coefficients per component, u computed from the Rogers-Ramanujan sums, closed forms built factor by factor; 1000 coefficients per component new |

## The conjectured 3-dissection (H161, OPEN)

x = q^3, [r] = (x^r; x^15)_inf, u = (q,q^4;q^5)_inf/(q^2,q^3;q^5)_inf = A0(x) + q A1(x) + q^2 A2(x),
1/u = B0(x) + q B1(x) + q^2 B2(x), Da = [1][4][5]^2[6][9][10]^2[11][14], Db = [2][3][5]^2[7][8][10]^2[12][13]:

- A0 = [2][3]^2[7][8][12]^2[13] ([7][8] - x [2][13]) / Da
- A1 = -[2]^2[3][7]^2[8]^2[12][13]^2 / Da
- A2 = [2][3]^3[7][8][12]^3[13] / Da
- B0 = [1][4][6]^3[9]^3[11][14] / Db
- B1 = B0 [2][13] / ([3][12]) + x [1][6][9][14] / ([5][7][8][10])
- B2 = x [1]^2[4]^2[6][9][11]^2[14]^2 / Db
- A1 B0 - x A2 B2 = -(x^3;x^3)_inf (x^15;x^15)_inf / (x^5;x^5)_inf^2

Checked on 3000 coefficients of each series, exact, by two methods. Not proved by us. The reader of another
family (`../autoresearch/verification/round13/`) gave a proof sketch: Jacobi's triple product splits the numerator
and denominator thetas of u modulo 3 as f(-q,-q^4) = j6 - q(j4 + x j1) and f(-q^2,-q^3) = (j7 - x j2) - q^2 j3
(j_r = [r][15-r][15]); rationalising by the conjugates under q -> wq (w^3 = 1) gives A0, A2, B0 and a second form
B1 = B0([4][11] + x[1][14])/([6][9]); five instances of Weierstrass's three-term relation give the rest and D.
We checked the ten identities it rests on to x^1199 with separate code (all true). Two of them (the cube norms)
are derived by the reader, not quoted; the sketch has not been read by a human, so H161 stays OPEN. After the run (not frozen, an
observation): [7][8] - x[2][13] is not a single product of period at most 60; it is (j7 - x j2)/[15], the
0-component of f(-q^2,-q^3) (the reader). 
## The reading by a model of another family

Gemini Carbon (High) through agy, report copied unchanged in `../autoresearch/verification/round13/`: ACCEPT WITH
NOTES, 7 findings (3 errors, 3 imprecisions, 1 style), each confirmed by a command and corrected in separate commits
(see the README there). The reader re-ran h155, h156, h159 and h161 (identical outputs) and recomputed the seven
series to 3000 coefficients with its own code.

## Not done

A second reading of the fixes; any Lean; human review; the books not opened;
the refused components of GG, R_(7,2) and the 6-dissection.
