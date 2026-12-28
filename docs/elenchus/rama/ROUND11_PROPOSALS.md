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

**P1. A series compiler for the ledger.** The ledger stores 40 coefficients per sequence; a product of period P
needs about 2P + 6 of them before RAMA can see it. Most ledger entries come with a written left side (a sum of
q-Pochhammer quotients). A small compiler from that written form (the `latex` field, read once by a human or a
model and stored as a structured term list) to exact coefficients would give RAMA as many coefficients as it needs.
*Test:* rerun RAMA with max_period 24 on compiled series of 400 terms; every new candidate is checked against the
compiled left side to 2000 terms. *Refuted if* new candidates disagree with the compiled sides, or if decoys of
period > 24 are accepted.

**P2. A theta-sum stage.** Many entries are not products but a theta function, or a sum of two, divided by
f(-x) = (x;x)_inf (the page-50 dissections, Rogers-Ramanujan type sums). Multiplying by f(-x) and asking for a
ternary series is a one-line test (H148). The next step is to identify the support: a sum of theta functions
f(-x^a, -x^b) has its support on quadratic progressions, which can be recognised exactly from the first nonzero
terms and then checked on all the others. *Refuted if* the stage accepts many sequences whose numerators are not
theta functions (H148 (c) counts this on the ledger).

**P3. A dissection stage.** RAMA reads a sequence as one series. Ramanujan often wrote its m-dissection
(page 50: five components). A stage that splits a series into its residue classes modulo m = 2, 3, 5, 7 and runs
the product and theta-sum stages on each component would have found page 50 from u alone. *Test:* the stage, given
only u = (q,q^4;q^5)/(q^2,q^3;q^5), must return the ten formulas of H147; given decoys, nothing.

**P4. A mock theta residual stage.** For a sequence that is a mock theta function plus a product (page 22), subtract
each fifth- and seventh-order mock theta function of a fixed list, with small shifts and integer multipliers, and
run the product stage on the residual. *Refuted if* the residuals of random sequences pass at a rate above that
of the decoys.

**P5. A sign-and-zero miner, then Lean.** H45 (three seventh-order mock theta functions) and H149 (the
Rogers-Ramanujan continued fraction) have the same shape: in each residue class the coefficients have one sign,
with finitely many listed zeros. H45 is proved in Lean for every index. A miner that reports, for every component
of every candidate, the sign pattern and the list of zeros on a long range would produce statements of exactly the
kind that can go to Lean. *For H149*, the route would be the theta-sum form of H147: each component is a sum of two
theta series over f(-x), and its sign needs a positivity argument on the quotient, not available in Mathlib today.
This is a plan, not a claim that it is feasible.

**P6. A second family on RAMA's output.** The batch gate (KGE) checks each candidate against its own coefficients.
Candidates that leave the status OPEN should also be recomputed by a program written by a model of another family,
from the page, before they enter the register.

## What is not proposed

No physical interpretation is attached to these series. RAMA's candidates stay OPEN until a proof is found in the
literature or written and checked; a finite agreement is not a proof.
