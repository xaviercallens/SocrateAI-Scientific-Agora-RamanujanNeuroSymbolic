# Round 11: what RAMA missed, and six proposals for the next version

Written 2026-12-28 by an AI agent (Claude). No human review. Proposals are plans, not results; each says how it
would be tested and what would refute it. The results they rest on are those of round 11 (H144 to H149,
`docs/elenchus/autoresearch/hypotheses/`), which are exact finite checks of statements that are, for the most part,
already in the literature (Rogers, Slater, Andrews, Hirschhorn): no novelty is claimed.

## What round 11 looked at

RAMA (`scripts/rama_search.py`) searched the 451 sequences of the lost-notebook ledger for infinite products with
periodic exponents of period at most 12. It left 25 *near misses*: sequences without a candidate in which at least
three quarters of the residue classes were consistent. Round 11 read the pages behind those near misses and asked
why the search missed them. Six statements were frozen before any run (H144 to H149); four were true on their
ranges and are Ramanujan's own entries or known results (`known`), two were false as stated (`false`):

- **Period above the limit** (H144): the four sums of page 54 are products whose exponents have smallest period 20
  (checked to x^1000).
- **Too few coefficients** (H145, H146): the two mock-theta-type identities of page 22 that RAMA missed are series
  in q^2 of period 10 in x = q^2. With the 40 coefficients of the ledger RAMA sees only 20 terms in x; with 200
  computed coefficients it finds them even with its present limit of 12. This was not predicted (H146 is `false`
  for that reason, and because its decoy class D, true products of period 13 to 18, must be accepted by a search
  with period 20: a design error of the statement).
- **Not a product** (H147, H148): the five page-50 near misses are components of the 5-dissection of the
  Rogers-Ramanujan continued fraction, sums of two theta functions over f(-x) (checked to m = 400). Multiplying by
  f(-x) gives a ternary series for them, but also for the Rogers-Slater sums of page 54 (theta series over f(-x)
  as well): the stage detects "theta over f(-x)", not "not a product" (H148 is `false` for that reason). On the
  ledger it accepts 27 of 224 sequences, three of them other near misses (p014-06b, p033-04, p060-08): leads for
  the next round, not results.
- **Signs and zeros** (H149): in each residue class modulo 5 the coefficients of the continued fraction and of
  its inverse have one sign, with seven zeros in all, to m = 2000.

## Proposals

Revised after the reading by a model of another family (`../autoresearch/verification/round11/REPORT.md`,
findings 4 to 7 and 9); the revision was not read again. Order suggested by that reading, which we follow: P1 with
P6 first, then P2, P3, P4, P5. P2 to P5 need the coefficients that P1 provides.

**P1. A series compiler for the ledger.** The ledger stores 40 coefficients per sequence. With the held-out share
of `rama_search.py` (max(6, L/3) coefficients), a product of period P needs L >= 3P + 4 coefficients before RAMA
can see it (64 for P = 20, checked on p054-20; 67 in q for p022-03, a series in q^2 of period 10). Most ledger
entries come with a written left side. A compiler from that written form (stored as a structured term list, read
once from the page) to exact coefficients would give RAMA as many as it needs. Gates: every compiled left side must
reproduce the 40 coefficients of the ledger (so that a compiler that copied a right side by mistake is caught);
the decoy class D must be rebuilt with periods above the new limit (H146). *Test:* RAMA with max_period 24 on
compiled series of 400 terms; every new candidate checked against the compiled left side to 2000 terms. *Refuted
if* a candidate disagrees with its compiled side, or if any seeded decoy is accepted.

**P2. A theta-sum stage.** Many entries are a theta function, or a sum of two, over f(-x) = (x;x)_inf: the page-50
components (H147), and also the Rogers-Slater sums of page 54, whose numerators are quintuple products
f(x^a1, x^b1) - x^e f(x^a2, x^b2) with POSITIVE arguments (found by the reader). Multiplying by f(-x) and asking
for a ternary series is a one-line test (H148), which accepts both kinds. The next step is to identify the
support: Ramanujan's f(s_a x^a, s_b x^b) with signs s_a, s_b in {+1, -1}, recognised from the first non-zero terms
and checked on all the others. On 40 coefficients the supports are mostly invisible (the second theta function of
every page-50 formula starts beyond x^40), so P2 needs P1. *Refuted if* any seeded decoy (a ternary series that is
not a sum of at most two theta functions) is accepted.

**P3. A dissection stage.** Ramanujan often wrote the m-dissection of a series (page 50: five components of u, five
of 1/u). A stage that splits a series and its reciprocal into residue classes modulo m = 2, 3, 5, 7 and runs the
product and theta-sum stages on each component would have found page 50. *Test:* given u = (q,q^4;q^5)/(q^2,q^3;q^5)
and 1/u, the stage must return the ten formulas of H147; given decoys, nothing. On 40 coefficients a component
modulo 5 has 8 terms, below the minimum of the search: P3 also needs P1 (about 2000 terms).

**P4. A mock theta residual stage.** The page-22 entries of the ledger are already differences of two fifth-order
mock theta functions, one in q and one in -q^2 or q^2, and RAMA finds them as products once it has enough
coefficients (H145, H146). A residual stage is for entries that are a single mock theta function plus a product: it
must try the dilations and twists q -> +-q^2 and shifts, and the orders that occur on the near-miss pages (third
and sixth on page 13, tenth on page 9), not only fifth and seventh. *Refuted if* the residuals of seeded decoys pass.

**P5. Signs and zeros, then Lean.** H45 (three seventh-order mock theta functions) and H03/H149 (the Rogers-Ramanujan
continued fraction, proved by Andrews 1981 and Hirschhorn 1998) have the same shape: one sign per residue class,
finitely many listed zeros. A miner of such patterns must first look in the register (H149 repeated H03 without
noticing). For a Lean route on page 50 the reader points out that in the seven classes with a plus sign inside the
braces, f(-x^a, -x^b)/f(-x) is, by the triple product, a product of factors (1 - x^m)^(-1), with positive coefficients;
only u_(5m+3), v_(5m+2), v_(5m+4) need Hirschhorn's rearrangement. The triple product is not in Mathlib, so this is
a plan, not a claim of feasibility. *Refuted if* a mined pattern fails beyond the range where it was found.

**P6. A second family on RAMA's output.** Candidates that leave the status OPEN should be recomputed by a program
written by a model of another family, from the page, before they enter the register. *Test:* a canary, a seeded
transcription error in one page reading, must be caught.

## What is not proposed

No physical interpretation is attached to these series. RAMA's candidates stay OPEN until a proof is found in the
literature or written and checked; a finite agreement is not a proof.
