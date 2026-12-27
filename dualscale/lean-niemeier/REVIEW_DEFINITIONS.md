# Review of TauCeti's definitions of the 23 Niemeier lattices with roots

**Status (2026-12-25): read by two AI agents, not by a human.** The first paragraph of each
section says who checked what. A human reading is still missing; this file is meant to make
that reading short.

TauCeti commit `d91980bdc255e6e50506be147ad9bcb88eb9fcc0` (bib key `TauCeti2026`). Paths are
relative to `TauCeti/LinearAlgebra/IntegralLattice/`.

## 1. Why the 23 glue codes matter less than they seem

This is an argument by the AI that wrote this package, not a theorem of Lean and not checked
by anyone else.

Lean proves, with standard axioms only (`Niemeier/Shells.lean`, `Niemeier/Complete.lean`):

- every row of TauCeti's table of 24 is a positive definite even unimodular lattice of rank 24
  (`niemeier_row`);
- the 24 rows are pairwise non-isometric (`niemeier_isometry_iff`, which is TauCeti's
  `NiemeierType.nonempty_isometry_lattice_iff`), and there are 24 of them (`niemeier_card`);
- **if** there are at most 24 isometry classes of such lattices, **then** every such lattice is
  isometric to a row (`complete_of_atMost`).

The hypothesis of the last line is the upper bound in Niemeier's theorem (`Niemeier1973`,
`Venkov1978`). It is not formalised. If one accepts it, the table is the full list whatever
the glue codes are: a wrong glue code that still gave an even unimodular lattice would give
one of the 24 lattices anyway. What a human then has to read is the generic vocabulary, not 23
constructions:

| notion | where |
|---|---|
| `IsEven` | `Even.lean:65` |
| `IsUnimodular` (carrier equals dual) | `Unimodular.lean:60` |
| `IsPosDef` | `Signature.lean:165` |
| `Isometry` | `Isometry/Basic.lean:79` |
| norm `x·x` (not half of it), `representationNumber` | `Norm.lean:76, 99, 219`, `PosDef/RepresentationNumber.lean:80` |

`IntegralLattice V` requires the carrier to span `V` (`isFullLattice`, `Basic.lean:64`; read by
the orchestrating agent). So an isometry in TauCeti's sense, an isometry of the ambient
rational spaces that carries one lattice onto the other, is the usual isometry of lattices.
Without that field the hypothesis `AtMost 24` would be false for a silly reason (the same
lattice in two ambient spaces of different dimension).

Which row carries which root system is a separate question. Lean gives the number of roots of
each row (`24 h`, `rootCount_eq` with TauCeti's `representationNumber_lattice_two`), and
TauCeti states that the vectors of norm 2 of a row are those of the root lattice it was glued
from. Five pairs of rows share a Coxeter number (for instance `E₈³` and `D₁₆E₈`); they are
told apart by the root lattice, not by the theta series (`e8Cubed_d16e8`).

## 2. The tables against a printed source

Checked by the orchestrating agent (the AI that wrote this package) on 2026-12-25: TauCeti's
tables `gluePatterns`, `glueOrder` (`Rank24/Glue/Table.lean:158-213`), `coxeterNumber` and
`rootCount` (`Rank24/RootSystems.lean:175-214`) were read line by line against the text of
Table 6 of `ManningCoe2023` (arXiv:2304.05394v2, page 46), which states that it reproduces
Conway and Sloane, page 407 (`ConwaySloane1988`). Checked independently by a second AI agent
the same day, from the same secondary source read through a summariser, and from the Wikipedia
article "Niemeier lattice" for the Coxeter numbers.

Result: the 23 rows agree on glue generators, order of the glue group and number of roots,
with one difference. The printed source gives 628 roots for `D₁₂²`; TauCeti has 528, and
`24 · 22 = 528`, so the printed number is a misprint. The printed source has no Coxeter
numbers; they were compared with Wikipedia (22 rows; the `D₈³` row was not visible) and with
`roots = 24 h`.

| Row | h | roots | glue generators (TauCeti) | order |
|---|---|---|---|---|
| D24 | 46 | 1104 | [1] | 2 |
| D16 E8 | 30 | 720 | [10] | 2 |
| E8^3 | 30 | 720 | [000] | 1 |
| A24 | 25 | 600 | [5] | 5 |
| D12^2 | 22 | 528 | [12], [21] | 4 |
| A17 E7 | 18 | 432 | [31] | 6 |
| D10 E7^2 | 18 | 432 | [110], [301] | 4 |
| A15 D9 | 16 | 384 | [21] | 8 |
| D8^3 | 14 | 336 | [(122)] | 8 |
| A12^2 | 13 | 312 | [15] | 13 |
| A11 D7 E6 | 12 | 288 | [111] | 12 |
| E6^4 | 12 | 288 | [1(012)] | 9 |
| A9^2 D6 | 10 | 240 | [240], [501], [053] | 20 |
| D6^4 | 10 | 240 | even permutations of [0123] | 16 |
| A8^3 | 9 | 216 | [(114)] | 27 |
| A7^2 D5^2 | 8 | 192 | [1112], [1721] | 32 |
| A6^4 | 7 | 168 | [1(216)] | 49 |
| A5^4 D4 | 6 | 144 | [2(024)0], [33001], [30302], [30033] | 72 |
| D4^6 | 6 | 144 | [111111], [0(02332)], F4-linear span | 64 |
| A4^6 | 5 | 120 | [1(01441)] | 125 |
| A3^8 | 4 | 96 | [3(2001011)] | 256 |
| A2^12 | 3 | 72 | [2(11211122212)] | 729 |
| A1^24 | 2 | 48 | [1(00000101001100110101111)] | 4096 |

A block in parentheses is rotated cyclically. `D₁₂²` is written with two words where the
printed source has `[(12)]`: the same set.

## 3. What the second agent read (static reading, nothing compiled by it)

- **List.** The 23 root systems appear once each as constructors (`Rank24/RootSystems.lean:45-92`),
  components at `:147-171`, total rank 24 (`sum_rank_components`, `:217`).
- **Glue labels.** `A_n [i]` has norm `i(n+1-i)/(n+1)`; `D_n`: 1 spinor, 2 vector, 3 cospinor;
  `E₆` 4/3; `E₇` 3/2 (`RootLattice/GlueAlphabet/Labels.lean:36-64`). These agree with Table 5 of
  `ManningCoe2023`.
- **`D₄⁶`.** TauCeti takes the F4-linear span of the two printed words. The printed source does
  not say this. The second agent computed that the additive span has at most 32 elements, so
  the order 64 forces that reading. Not checked against Conway and Sloane.
- **`A₁²⁴`, `A₂¹²`, `D₄⁶`.** TauCeti states equality of the glue code with its own binary Golay
  code, ternary Golay code and hexacode after an explicit change of coordinates
  (`Rank24/A1TwentyFour.lean:251`, `A2Twelfth.lean:233`, `D4Six/Glue.lean:212`).
- **Definition.** `RootfulNiemeierType.lattice` (`Rank24/Niemeier.lean:105`) is the inverse image
  of the glue group in the dual of the orthogonal sum of root lattices (`RootLattice/Glued.lean:89`,
  `Overlattice/Isotropic.lean:411`). The root lattices are `ℤ^rank` with Mathlib's Cartan matrix
  as Gram matrix (`RootLattice/Dynkin.lean:84`). Lattices are defined by construction, not by
  a property.
- **Stated with proofs in TauCeti.** Even, positive definite, rank 24, unimodular
  (`Niemeier.lean:193, 197, 202, 250`); vectors of norm 2 of `N_r` equal those of `R_r` (`:256`),
  their span is `R_r` (`:266`), their number (`:299`), the index is the glue order (`:310`);
  pairwise non-isometry of the 23 (`:328`) and of the 24 (`Rank24/ReferenceLattices.lean:176`).
- **Red flags.** None found: no unfinished proof, no added axiom, no `native_decide`, no
  `implemented_by`, `unsafe` or `opaque` in `Rank24`, `RootLattice`, `Overlattice`,
  `ConstructionA`, `PosDef`. `decide +kernel` at four places (kernel-checked).
  `representationNumber` returns 0 on an infinite shell; harmless for positive definite lattices.

## 4. What Lean adds to that reading (this package, same day)

The second agent compiled nothing. Since then: the 145 TauCeti modules of these lattices and
`Rank24/ReferenceLattices.lean` were compiled from source (rc 0, no warning) and replayed
through the kernel (see `REPLAY.md`); the statements used here print standard axioms only
(`AXIOMS.txt`: `niemeier_row`, `niemeier_isometry_iff`, `niemeier_card`,
`niemeier_isNiemeierTheta`, `rootCount_eq`-based results). So "a proof script is present" in
section 3 became "the kernel accepted it" for those statements.

## 5. Not checked by anyone

- Conway and Sloane, Table 16.1, in the book itself; Niemeier 1973; Venkov 1978.
- The Coxeter number of `D₈³` against an opened source (it follows from `h(D_n) = 2n - 2`).
- The printed convention for `D₄⁶` (F4-linear span).
- Mathlib's Cartan matrices `A`, `D`, `E`.
- The generator matrices of TauCeti's Golay codes and hexacode against the literature.
- The definition of the Leech lattice (read and accepted in SocrateAI-Scientific-FrustratedOptimality,
  not here).
- That the root system of each row is isomorphic, as an abstract root system, to the one in
  its name: TauCeti has no single statement of this.
- Uniqueness of the lattice with a given root system, and the upper bound 24 (the hypothesis
  `AtMost 24` of `Niemeier/Complete.lean`).
- Any human reading.

## 6. The statements of this package, read by a third agent (2026-12-25, night)

Sections 1 to 5 are about TauCeti's definitions. This section is about the statements written
in this package. A third AI agent, which had written none of them, read every statement (not
the proofs) of `Ramanujan.lean`, `Shells.lean`, `Hecke.lean`, `Zeros.lean` and `Complete.lean`
against the README and the docstrings, and recomputed the arithmetic with exact integers in
Python. It compiled nothing. Its report is model output, not a human review.

Its verdict: no statement is wrong, vacuous, or true because of a Lean convention (division by
zero, truncated subtraction, a series that does not converge). It found three places where
the prose omitted a hypothesis or said more than the statement, and six smaller points. All
were in comments or in the README; no Lean statement was changed.

| what the prose said | what the Lean statement says | action |
|---|---|---|
| `niemeier_parity`, `int_mod_thirtysix` without a range for `m` | `m ≠ 0`; both fail at `m = 0` | prose corrected |
| `tau_prime_pow` without "`p` prime" in the README | `p.Prime`; false for `p = 4` (`τ(16) = 987136`, `τ(4)² − 4¹¹ = −2027520`) | README corrected |
| `leech_zero_not_shared`: "the zero ... is not a zero of `Z_N`" | there exists `s` in the box with `Z_Λ(s) = 0` and `Z_N(s) ≠ 0` for the 23 rows; nothing says the box holds one zero | prose corrected; `niemeier_ne_zero_of_leech_zero` added to the README |
| `not_atMost_twentyThree`: "`AtMost 24` cannot be weakened to 23" | `AtMost 23` is the stronger statement, and it is false | docstring corrected |
| README: `L(Δ, s)` built on the integer `tau` | `LSeries FrustratedOptimality.Leech.tau` (equal values, by `frustrated_tau`) | stated in both places |
| "nothing for `Re s ≤ 12`" | for `L(Δ, s)` the line `Re s = 12` is included | prose corrected |
| "the true non-vanishing region of `L(Δ, s)` is `Re s > 13/2`" | (comment only) that is the region given by the Euler product; the full zero-free region is not known | comment corrected |
| `Rank24` | `V : Type`, universe 0 | limit stated in `Complete.lean` and the README |
| `neg_ctrl_card_coxeterNumber` called a control | it follows from `card_coxeterNumber` | docstring corrected |

The first three rows were checked again by the orchestrating agent (by reading the statements
and by redoing the two computations by hand). The rest of the report was not re-derived.

What that agent verified numerically, by its own account: the three differential equations,
the five-term identity and `1728 Δ = Q³ − R²` to 400 coefficients; `tau_mod36` for `n ≤ 400`
and the failure of the modulus 72 at `n = 2`; both convolution formulas for `n ≤ 400`; the
shell statements for the 18 Coxeter numbers and `m ≤ 400`; `niemeier_mul` and `leech_mul` on
ten coprime pairs; the count of 18 Coxeter numbers in TauCeti's table. On `AtMost`: it
expresses "at most `N` isometry classes"; TauCeti's lattices span their ambient space, and an
isometry may go between two ambient types, so the same lattice in two ambient spaces is one
class; `complete_of_atMost` is a correct count over 25 lattices.

Two floating-point remarks of that agent, **not rigorous and not re-run by anyone**: the zero
of the Leech series lies near `12.384015 + 23.329960 i`; and the series of the lattice with
Coxeter number 2 seems to have a zero near `12.1004 + 168.991 i`, which would mean that
`niemeier_zero_iff` is not about an empty set. No such zero is proved.

Not read by that agent: the proofs; Mathlib's own definitions; the 23 glue constructions; the
certificate of the Leech zero beyond its final statement; `Bridge.lean`, `Rootful.lean` and
`Frustrated.lean` (read for their definitions only).

## 7. The statements of the four files of 2026-12-26, read by another agent

`Congruences.lean`, `RealZeros.lean`, `ComplexZero.lean` and `RootSystems.lean` were written on
2026-12-26 by the orchestrating agent. An AI agent of another model, which had written none of
them, then read every statement (not the proofs) against the README and the docstrings. It
compiled nothing and changed no file. Its report is model output, not a human review.

Its verdict: no Lean statement is wrong or vacuous, and none is true because of a Lean
convention (the subtractions are in `ℤ`, there is no division, `n = 0` is allowed and trivial;
the hypotheses are satisfiable; the five controls it saw are concrete non-divisibilities). It
found one false sentence in the prose, one statement weaker than its docstring, and seven
smaller points. Actions, all taken the same day:

| what the prose said | what is the case | action |
|---|---|---|
| not proved: "that these two are the only zeros of `A₁²⁴` in `Re s > 12`" | false, not open: the coefficients are real, so the conjugates of the two zeros are zeros | prose corrected (README, docstring); no Lean statement about the conjugates was added |
| `niemeier_zero_of_cert`: "the disk lies in the half-plane of absolute convergence" | the statement had dropped that conjunct of `zero_of_certH`; Mathlib's `LSeries` is 0 where the series diverges, so the inclusion matters for the reading | three theorems added: `cert_disk_re`, `a1_disk_re`, `a1_high_disk_re`; docstring corrected |
| not proved: "every power of 2 beyond the factor 4 of 36" | `8 ∣ τ(2n)` is proved in `../lean` (`TauDerivative.tau_even`) | README corrected |
| not proved: "the rule modulo 23" | the non-residue case is proved in `../lean` (`TauCongruences.tau_mod23`) | README corrected: "on the residues" |
| "`7²` on the residues (false there)"; "nothing for `n ≡ 1, 2, 4 (mod 7)`" | the class `n ≡ 0` is not covered either; Lean proves the failure at `n = 2` only; what fails is `τ ≡ n σ₉ (mod 49)`, first at `n = 7, 8, 2, 4` in the four classes | README and docstring corrected |
| the classical forms "modulo powers of 3 agree with the forms above" | the agreement is modulo 27 only (`n² σ₇(n)` fails modulo 81 at `n = 2`) | README corrected |
| `niemeier_real_zero`: "the continuation of the Dirichlet series has a real zero" | the statement is about `zExt r.coxeterNumber`; the lattice enters through `niemeier_LSeries_eq_zExt`, and `niemeier_any_continuation_real_zero` is the statement that carries it | docstring and README corrected |
| "the 23 root systems by enumeration" | TauCeti's `numRoots` is a table of formulas on type labels, so the count is of multisets of labels | stated in the docstring and the README |
| "exactly one zero" | one point; the multiplicity is not in the statement | stated in the docstring and the README |
| controls | no control showed that 49 is the right modulus on the non-residues, nor that `5 ∤ n` is needed | two controls added: `neg_ctrl_343` (`n = 3`), `neg_ctrl_125_five` (`n = 5`) |

The first, second, fifth and last rows were checked again by the orchestrating agent (by
reading the statements and by an exact computation of `τ(n) - n σ₉(n)` and of the form modulo
125 for `n ≤ 60`). The five added theorems were compiled and replayed with the rest
(`AXIOMS.txt`, `REPLAY.md`). The corrected sources were not read again by the reviewing agent.

What that agent verified numerically, by its own account (pure Python, exact integers): the
seven congruences for `n ≤ 2000`, with gcds of the differences 540, 1050, `14700 = 2²·3·5²·7²`
on the non-residues and `1500 = 12 · 125` for `5 ∤ n`; `E₄ E₆ = E₁₀` and the two series
identities to 2000 coefficients; the classical forms modulo `5³`, `3⁶`, `3⁷` for `n ≤ 2000`;
the rational side conditions of the two certificates and the two boxes, in exact fractions; an
independent enumeration of the ADE multisets of rank 24 with a common Coxeter number (23
multisets, 18 values of `h`, 21 with `h ≥ 4`, the same list as TauCeti's table). In floating
point only, hence not evidence: a Newton iteration from each centre, and the signs of `zExt` at
the integers 9 to 12.

Not read by that agent: the proofs; the ball arithmetic, the Euler-Maclaurin files and the
evaluation of `certOKH` in FrustratedOptimality (only the certificate shape and its rational
side conditions); TauCeti's glue words and `gluedLattice`; the other files of this package
beyond the statements the four files use; the experiment scripts. It ran no literature check.
