# Open item O6b (revised): the 240 roots of E₈ form a spherical 7-design, in Lean

Written 2026-12-27 by an AI agent (Claude). Everything here was compiled; nothing was reviewed by a human. A model
of another family (agy, Gemini) read it the same night, verdict "accept with notes" (section "Reading by a model
of another family" at the end). A sub-agent of the same family read the two Lean
files twice; what it found is in the sections "First reading, by a sub-agent of the same family" and "Second
reading, by the same sub-agent". No novelty is claimed:
the statement is classical. Nossek (2013, arXiv:1111.0772v2) records both halves. Its Theorem 2.1, a
classification that the text says is known from Martinet (2001), lists E₈ among the integral "7-design lattices"
of minimum at most 5; by its Definition 1.1 these are the lattices whose shortest vectors form a spherical
7-design. The sentence after the theorem says that the lattices of the list other than the Leech lattice "do not
yield 8-designs". The criterion used here for strength 7 is the case t = 3 of Theorem 2.2 of that text, which
refers to Venkov (2001, théorème 3.2), with the constants of its Lemma 3.1 and not the product printed in its
Theorem 2.2 (see below). Of these texts only that of Nossek was opened. The year 2013 and the word "théorème" are
those of the entries `Nossek2013` and `Venkov2001` of the bibliography of the repository: the text of Nossek
writes "(see [9, th. 3.2])", and its arXiv number is of November 2011.

What was searched for an existing formalisation. The source files of the Mathlib revision of the package were
searched for "spherical design" and "t-design": no file contains them. They were searched for "E₈" and "E8": four
files contain one of the two. Three hold the Cartan matrix (`LinearAlgebra/Matrix/Cartan.lean`), the Coxeter
matrix (`GroupTheory/Coxeter/Matrix.lean`) and the ADE inequality (`NumberTheory/ADEInequality.lean`); the
fourth has the string in the address of a Stacks tag. The file that constructs the Lie algebra writes `e₈` in
lower case (`Algebra/Lie/SerreConstruction.lean`). None defines the 240 roots as vectors. One web search for a formalisation of spherical designs, or of
this statement, in Lean, Isabelle or Coq returned none. One search is not an exhaustive search.

**Added later the same day: the statement is already formalised elsewhere.** A search of public code on GitHub
(`gh search code`, 27 December 2026, after the files of this folder were written) found Lean formalisations of
spherical designs and of this very statement, none of them in Mathlib:

- `google-deepmind/formal-papers-2022`, file `arxiv/2210.04295/Papers/arxiv_2210_04295/E8Main.lean`: a theorem
  `e8Set_isSphericalDesign_seven`, whose statement reads "a 7-design and not an 8-design" for the 240 roots of E₈,
  with the definition `Quadrature.IsSphericalDesign` of `PaperLib` (file
  `PaperLib/NumericalAnalysis/SphericalDesign/Basic.lean` of `google-deepmind/formal-papers`, points given as a
  family `Fin N → UnitSphere d`, normalised surface measure).
- `cslib-community/cslib-frontier`, file
  `CslibFrontier/Foundations/Analysis/Lattice/ClassicalSphericalDesigns.lean` (marked "upstream: candidate", last
  change 20 December 2026): every non-empty shell of E₈ is a 7-design, the 240 roots are a 7-design and not an
  8-design; also D₄, and in other files of the same folder the minimal shells of the Barnes–Wall lattice (strength
  7) and of the Leech lattice (strength 11).
- `TauCetiProject/TauCeti`, file `TauCeti/Geometry/Euclidean/SphericalDesign.lean` (last change 20 December 2026,
  after the commit of TauCeti pinned in this repository): the definition `TauCeti.IsSphericalDesign t Y r` and the
  Delsarte–Goethals–Seidel bounds; the TauCeti roadmap lists Venkov's theorem on the shells of extremal lattices as
  a target.
- `CBirkbeck/LeanBridge`: definitions `EuclideanSpace.IsSphericalDesign` and `ZLattice.IsSphericalDesign` in a
  folder `ForMathlib`.

These files were read only in part (headers and statements), and nothing of them is used here. The files of this
folder are therefore an independent formalisation of a statement that was formalised before, with another
definition; they are not a first formalisation. The search of pull requests of Mathlib for "spherical design"
found none.

## Thesis

On the branch main (commit `6ec79aa`, read on 27 December 2026), the table "Open, as statements" of
[../programme/PRINCIPLES.md](../programme/PRINCIPLES.md) has a row "O6b (revised)". Its text is "The 240 roots
of E₈, divided by their norm, are a spherical 7-design, as a Lean statement with the definition of
`SphericalDesign.lean`. The part on A₂ᵏ is settled (see below)", and its kind of work is "Lean; needs the roots
of E₈ and a criterion for strength 7".

Two new modules of `dualscale/lean/DualScale/Elenchus/Autoresearch/` do this. `SphericalDesignSeven.lean` holds
the criterion; `E8SphericalDesign.lean` holds the roots. The statement asked for is
`E8SphericalDesign.isSphericalDesign_seven_unitRoots`, with the definition `IsSphericalDesign` of
`SphericalDesign.lean`, unchanged. The second file proves more:

- the 240 roots are not a spherical 8-design (`not_isSphericalDesign_eight_unitRoots`), so they form a spherical
  `t`-design exactly when `t ≤ 7` (`isSphericalDesign_unitRoots_iff`);
- the set of the statement is the set of the shortest non-zero vectors of a lattice given by coordinates
  (`mem_rootsDoubled_iff_minimal`);
- that lattice is a subgroup of ℤ⁸, in doubled coordinates. For two of its vectors `Σ vᵢwᵢ` is divisible by 4,
  and for one of them `Σ vᵢ²` is divisible by 8. It is generated by its 240 roots. Eight of them generate it, are
  independent over ℤ and have the Gram matrix `4 • CartanMatrix.E 8`, of determinant `4⁸`. Read in the
  coordinates `x = v/2`, in which no statement of the file is written, this is an even integral lattice with a
  basis whose Gram matrix is the matrix that Mathlib names `CartanMatrix.E 8`, of determinant 1 (the section "Why
  the set is the set of roots of E₈" gives the names and the limits).

Both modules compile with no error, no warning, no `sorry`, and the three standard axioms only. The numbers are
in [RESULTS.md](RESULTS.md), which is written from the files of `outputs/`.

## What `SphericalDesignSeven.lean` proves

`E` is a real inner product space of finite dimension `n`; the file continues `SphericalDesign.lean` in the same
namespace and adds no definition.

- The average over the unit sphere of the sixth power of the scalar product with `a` is `15‖a‖⁶/(n(n + 2)(n + 4))`
  (`sphereMean_inner_pow_six`), when `E` is not reduced to zero.
- In a design of strength at least 6, the sum over the set of these sixth powers is
  `(15|X|/(n(n + 2)(n + 4)))‖a‖⁶` (`IsSphericalDesign.sum_inner_pow_six`).
- Strength 7 for a finite non-empty set `X` of unit vectors equal to its opposite, as an equivalence
  (`isSphericalDesign_seven_iff_of_symmetric`): `X` is a 7-design exactly when the sums over `X` of the second,
  fourth and sixth powers of the scalar products with `a` are `(|X|/n)‖a‖²`, `(3|X|/(n(n + 2)))‖a‖⁴` and
  `(15|X|/(n(n + 2)(n + 4)))‖a‖⁶`. The direction used for E₈ is `isSphericalDesign_seven_of_symmetric`. For such
  a set a 6-design is a 7-design (`IsSphericalDesign.seven_of_six_of_symmetric`).

The equivalence is, for unit vectors, the case t = 3 of Theorem 2.2 of Nossek (2013), which refers to théorème
3.2 of Venkov (2001). The constants are not those printed in that Theorem 2.2. The product printed in the arXiv
copy has n − 2k in its denominators, which gives 3/(n(n − 2)) and 15/(n(n − 2)(n − 4)) in the degrees 4 and 6;
Lemma 3.1 of the same text uses 1/n, 3/(n(n + 2)), 15/(n(n + 2)(n + 4)). The Lean constants are those of Lemma
3.1, and they are the ones that the averages over the sphere give (`sphereMean_inner_sq`,
`sphereMean_inner_pow_four`, `sphereMean_inner_pow_six`). The header and the docstring of the criterion say so.
The README of `open_item_o6b` says the same of the criterion for strength 5. In `SphericalDesign.lean`, a file
that this folder does not change, the header names Lemma 3.1 for its two constants without saying that the
printed product differs, and the docstring of the criterion for strength 5 names Theorem 2.2 only.

The three conditions on the moments are kept as in the quoted theorem. They are not independent: for unit
vectors the condition on the sixth powers implies the one on the fourth powers, which implies the one on the
squares (apply the Laplacian in `a`). This is a computation of the sub-agent that read the files, not a Lean
statement.

How the proofs go. No integral is evaluated. On the sphere the squares of the scalar products with the vectors
of an orthonormal basis sum to 1, so the average of `⟪a, x⟫⁴` is the sum over the basis of the averages of
`⟪a, x⟫⁴ ⟪e, x⟫²`. Each of these is a combination of six averages of sixth powers
(`sphereMean_inner_pow_four_mul_inner_sq`), and the average of a sixth power is a constant `c` times the sixth
power of the norm, by the invariance under isometries proved in the first file. For unit vectors `a` and `e` the
mixed average is `c(1/5 + (4/5)⟪a, e⟫²)`; the sum over the basis is `c(n + 4)/5`, and it must be `3/(n(n + 2))`,
the fourth moment of the first file. For the criterion, a product of six linear forms is a combination of sixth
powers of linear forms (`prodForm_six_mem_span`, in two steps, with 8 and 13 terms), so the condition on the
sixth powers gives every polynomial of degree 6; the products of seven forms are odd, and both averages vanish
for a set equal to its opposite; the degrees up to 5 are the criterion of the first file.

## What `E8SphericalDesign.lean` proves

The space is ℝ⁸ with its Euclidean norm. A root `x` is written in doubled coordinates `v = 2x`, which are
integers. The set `rootsDoubled` is built from two families: the vectors with two coordinates ±2 and six
coordinates 0 (`vecA`), and the vectors with eight coordinates ±1 whose product is +1 (`vecB`). The set
`unitRoots` is the set of the points `v/(2√2)` of ℝ⁸: the roots `v/2`, of square norm 2, divided by their norm
√2 (`norm_halfVec_sq`, `toSpace_eq_smul_halfVec`).

- The set has 240 elements, of norm 1, and is equal to its opposite (`card_unitRoots`, `norm_of_mem_unitRoots`,
  `neg_mem_unitRoots`).
- For every real vector `y`, the sums over the 240 doubled roots of the second, fourth and sixth powers of
  `v · y` are `240|y|²`, `576|y|⁴` and `1920|y|⁶` (`moment_two`, `moment_four`, `moment_six`). Each family alone
  gives, in the degrees 4 and 6, terms that are not powers of `|y|²` (`momentA_four`, `momentB_four`,
  `momentA_six`, `momentB_six`); they cancel in the sum.
- Over the unit roots, the sums of the second, fourth and sixth powers of the scalar products with `a` are
  `30‖a‖²`, `9‖a‖⁴` and `(15/4)‖a‖⁶` (`sum_unitRoots_sq`, `sum_unitRoots_pow_four`, `sum_unitRoots_pow_six`).
  These are `|X|/n`, `3|X|/(n(n + 2))` and `15|X|/(n(n + 2)(n + 4))` for `|X| = 240` and `n = 8`.
- So the set is a spherical 7-design (`isSphericalDesign_seven_unitRoots`).
- It is not a spherical 8-design (`not_isSphericalDesign_eight_unitRoots`). In a `t`-design, for `j ≤ t`, the
  sum of the `j`-th powers of the scalar products with `a` depends on the norm of `a` only
  (`IsSphericalDesign.sum_pow_eq_of_norm_eq`, in `SphericalDesign.lean`). The vectors (2, 2, 0, 0, 0, 0, 0, 0)
  and (2, 1, 1, 1, 1, 0, 0, 0) have the same norm, and the sums of the eighth powers are 9984 and 7464
  (`sum_unitRoots_pow_eight_witnessA`, `sum_unitRoots_pow_eight_witnessB`).
- Both together: `unitRoots_seven_not_eight`; a `t`-design exactly when `t ≤ 7`
  (`isSphericalDesign_unitRoots_iff`).

How the moments are computed. For the first family Lean expands the sum over the 28 pairs of coordinates and the
four choices of signs. For the second family the 128 terms are never written out: the scalar product is the sum
of two "halves", one for the first four coordinates and one for the last four (`dot_vecB`), a binomial expansion
turns the sum over the product of the two sets of signs into products of sums of powers of the halves
(`sum_sum_add_pow`, `momentB_eq`), and these sums are polynomial identities in four variables (`halfSum_zero` to
`halfSum_six`). The two eighth moments are computed at the two points only, as numbers.

## Why the set is the set of roots of E₈

The lattice is given by a definition on doubled coordinates, `InE8`: the coordinates of `v` are all even or all
odd, and their sum is divisible by 4. For `x = v/2` this reads: the coordinates are all integers or all
half-integers, and their sum is even. `latticeE8` is the subgroup of ℤ⁸ of these vectors. No text was opened for
this description; it is the one the author knows as the usual one, and the kernel cannot check a definition
against a name. What the kernel checks about it:

- the roots: an integer vector is in `rootsDoubled` exactly when it is in the lattice and has `Σ vᵢ² = 8`, that
  is square norm 2 (`mem_rootsDoubled_iff`; `mem_unitRoots_iff` for the points of the sphere);
- the minimum: a non-zero vector of the lattice has `Σ vᵢ² ≥ 8` (`eight_le_sum_sq_of_inE8`), so the 240 roots are
  exactly the shortest non-zero vectors of the lattice (`mem_rootsDoubled_iff_minimal`). Up to scale, this is the
  set that the text of Nossek calls S(Λ) in its definition of a `t`-design lattice: `rootsDoubled` is S(Λ) times
  2, and `unitRoots` is S(Λ) divided by its norm, where the text takes the sphere whose radius is that norm;
- two divisibilities: for two vectors of the lattice `Σ vᵢwᵢ` is divisible by 4, and for one vector `Σ vᵢ²` is
  divisible by 8 (`four_dvd_sum_mul_of_inE8`, `eight_dvd_sum_sq_of_inE8`). Read in the coordinates `x`: the
  scalar products are integers and the square norms are even integers, so the lattice is integral and even;
- eight roots that generate: eight of the 240 roots, `simpleRoots` (`simpleRoots_mem`), generate the lattice
  (`latticeE8_eq_closure_simpleRoots`; `exists_coeff_of_inE8` says that eight integer coefficients exist for
  every vector of the lattice, and its proof writes them) and are linearly independent over ℤ
  (`linearIndependent_simpleRoots`). The two statements together say that the eight vectors are a basis of the
  lattice over ℤ; no Lean term of type `Basis` is built. So the lattice is generated by its 240 roots
  (`latticeE8_eq_closure_rootsDoubled`);
- the Cartan matrix: the Gram matrix of these eight vectors is 4 times the matrix `CartanMatrix.E 8` of Mathlib
  (`gram_simpleRoots`; the factor 4 is that of the doubled coordinates), and its determinant is `4⁸`
  (`det_gram_simpleRoots`, from the theorem `CartanMatrix.E₈_det` of Mathlib). Read in the coordinates `x`: the
  eight vectors have the Gram matrix `CartanMatrix.E 8`, of determinant `4⁸ / 4⁸ = 1`;
- the roots span ℝ⁸ (`span_unitRoots`).

The sentences that begin with "Read in the coordinates `x`" are not Lean statements. Every statement of the file
on the lattice is written in doubled coordinates, on a subgroup of ℤ⁸; the step between the two is
`x · y = (Σ vᵢwᵢ)/4`.

So "E₈" means here: the subgroup `latticeE8` of ℤ⁸ given in doubled coordinates by the definition above. Lean
proves the two divisibilities, that eight of its vectors generate it, are independent over ℤ and have the Gram
matrix `4 • CartanMatrix.E 8`, of determinant `4⁸`, and that the 240 vectors are its shortest non-zero vectors
and generate it. That its half is an even integral lattice of ℝ⁸ with a basis whose Gram matrix is the matrix
that Mathlib names `CartanMatrix.E 8`, of determinant 1, is the reading in words given above. The limits of this:
there is no Lean definition of "unimodular" here, and no theorem that an even unimodular lattice of rank 8 is
unique. The eight vectors are the simple roots as the author recalls them from Bourbaki's plate; the book was
not opened, and no Lean statement says that they are a base of the root system (every root a combination with
coefficients of one sign). No Lean statement says that the 240 vectors are stable under the reflections they
define.

## Controls

Inside Lean:

- `control_parity`: (½, ½, ½, ½, ½, ½, ½, −½) has square norm 2 and is not in the set; the condition on the sum
  cannot be dropped. `control_norm`: (1, 1, 1, 1, 0, 0, 0, 0) is in the lattice and is not in the set. (Here in
  halved coordinates; the Lean statements are on the doubled vectors `![1, 1, 1, 1, 1, 1, 1, -1]` and
  `![2, 2, 2, 2, 0, 0, 0, 0]`, like every statement of the file on the lattice.) Both are
  consequences of `mem_rootsDoubled_iff`: they show what the conditions of that equivalence exclude, and they
  are not a second test of the two families;
- the statement "not an 8-design" shows that the definition of a design is not satisfied by every strength, and
  the two controls of `open_item_o6b` on the definition itself (a 0-design, one point) are unchanged;
- the eight vectors `simpleRoots` are tied by two statements, and both are needed: with the last sign of the
  first vector changed, the Gram matrix is the same and the vector is outside the lattice, so `gram_simpleRoots`
  alone would accept it and `simpleRoots_mem` refuses it.

Outside Lean, in [RESULTS.md](RESULTS.md):

- `e8_exact.py`: a second computation of the numbers, with Python integers and fractions and with code that
  shares nothing with the Lean files. The 240 vectors are compared with the lattice vectors of square norm 2
  found by a search in a box; the moments of degree 2, 4, 6 are compared as polynomials in eight variables,
  coefficient by coefficient; the eighth moment is shown not to be a multiple of `|y|⁸`; the polarisation
  identities, the sums of powers of the halves, the two witnesses and the Gram matrix are recomputed. For the
  lattice: the divisibilities on all the pairs of classes modulo 4, the determinant of the eight vectors against
  the index of the lattice in ℤ⁸, and the coefficients written in the Lean proof on every lattice vector of the
  box. Altered copies (one family alone, no condition on the signs, the second family without one of its signs,
  a wrong constant, one root removed) must be refused. Four rows were added for the mutants written after the
  second reading: the other convention for the signs (the same 240 vectors, and three statements of the Lean
  file on its helper `sgn` that become false), a vector outside the lattice, the vectors of the first kind
  alone, and the regular heptagon in exact arithmetic (a 6-design of the circle that is not its own opposite and
  is not a 7-design);
- mutants: copies of the two files with one statement or one definition changed and every proof kept. Each must
  be refused, with its first error, by position in the file, in the expected declaration; two unchanged copies
  must be accepted. For each mutant the table says why the changed statement is false;
- the ledger of axioms: what Lean prints for every theorem and lemma of the two files, compared with a ledger by
  the script of the package `dualscale/lean-niemeier`, and three altered copies that this comparison must refuse;
- a replay of the two modules by the kernel (`leanchecker`, without `--fresh`: Mathlib is not replayed).

What a refused mutant shows. A refusal shows that the kept proof no longer applies; it does not show that the
changed statement is false. So the list holds only changes for which a computation, or for a few rows a short
argument written in the row, shows that the changed statement is false, or, for a changed definition, that a
statement of the file becomes false; the table gives it. For a changed definition the first error can fall in a lemma whose statement stays true and
whose proof no longer applies; the table then says which statement becomes false, and RESULTS.md lists every
declaration in which Lean found an error.

For some copies the first error is Lean's limit of heartbeats, reached while Lean tried the kept proof on the
changed statement, and not a mismatch; RESULTS.md names them after the table. A time limit shows that the kept
proof was not accepted within the limit, which is a weaker refusal than a mismatch. For these copies too the
last column says why the changed statement is false, and RESULTS.md lists the later declarations of the copy in
which Lean found an error.

Changes that leave every statement true are not in the list. The sub-agent that read the files found these: a
changed constant inside a hypothesis of the one-way criterion `isSphericalDesign_seven_of_symmetric` (the
hypothesis can then hold for no non-empty set of unit vectors, so the statement is true for an empty reason: the
constants of the criterion are tested through the equivalence `isSphericalDesign_seven_iff_of_symmetric` and
through the instance); the same criterion without its conditions on the second and fourth powers (for unit
vectors they follow from the condition on the sixth powers); `sphereMean_inner_pow_six` without the hypothesis
that `E` is not reduced to zero; a permutation of the coordinates of a witness; another vector in
`control_norm`; and, in `mem_rootsDoubled_iff`, the condition on the sum asked of the odd vectors only (the 112
even vectors with `Σ vᵢ² = 8` all have a sum divisible by 4). It gave Lean none of them, and neither did this
session. For the permutation of a witness the sub-agent expects a refusal all the same: the vector is written
again in a statement and in a proof that the change would leave as they are.

Two changes stood in this list after the first reading and were wrong there; the second reading corrected them,
and both are now mutants. The criterion without "unit vectors" is false: in a space of dimension 0 the set `{0}`
satisfies the other hypotheses and is not a design. The other convention for the signs in `sgn` gives the same
240 vectors, and three statements of the file on that helper become false.

## How to check

All four commands are run from the root of the repository.

```bash
(cd dualscale/lean && lake build DualScale.Elenchus.Autoresearch.SphericalDesignSeven && lake build DualScale.Elenchus.Autoresearch.E8SphericalDesign)
```

```bash
python3 docs/elenchus/autoresearch/open_item_o6b_e8/run_checks.py --root . --out docs/elenchus/autoresearch/open_item_o6b_e8/outputs
```

```bash
python3 docs/elenchus/autoresearch/open_item_o6b_e8/mutants.py --package dualscale/lean --out docs/elenchus/autoresearch/open_item_o6b_e8/outputs/mutants_output.jsonl
```

```bash
python3 docs/elenchus/autoresearch/open_item_o6b_e8/make_report.py --root .
```

`run_checks.py` runs `e8_exact.py`, builds the two modules, checks the audit file against the sources, compares
the axioms with the ledger and replays the kernel; it needs `dualscale/ci/e8_spherical_design_audit.py`, the
audit file `E8SphericalDesignAudit.lean` and the ledger `E8_SPHERICAL_DESIGN_AXIOMS.txt` of the package.
`mutants.py` needs the two modules and `SphericalDesign` to be built. Both write the sha256 of the Lean files
they read. `make_report.py` writes RESULTS.md from `outputs/` and exits with an error if anything is not as
expected, if those sha256 are not those of the Lean files it reads, or if the file of the mutants does not list
every mutant of `mutants.py`.

In this session the commands ran on one machine, with the variable `LEAN_WRAP` set to a lock and a set of two
cores, and `run_checks.py` ran with `--write-ledger`, since the ledger is new. The ledger was therefore written
from the same output that the step `ledger` then compares with it: on that run the comparison checks the format
of the entries and the axioms, not a difference. The three altered copies test the comparison itself.

## What went wrong on the way

- The audit script stopped on a comment. After a correction of the header of `SphericalDesignSeven.lean`, a line
  of that comment began with the word "theorem". The function that lists the declarations (in
  `dualscale/ci/round5_audit.py`; the audit script of this work imports it) reads the lines of the file, comments
  included: it took the line for a declaration outside any namespace and stopped with an error. The comment was
  wrapped differently. The same line inside a namespace would have been listed as a theorem, and Lean would then
  have stopped on an unknown name when it compiled the audit file. RESULTS.md counts the theorems and lemmas on
  the code without its comments and compares that count with the number of entries of the ledger.
- The checks ran four times. A first run, on the first version of the two files, served to test the scripts;
  its outputs are not in this folder. A second run, on the final files, was stopped by its author during the
  replay of the second module, the last step but one of `run_checks.py`, and so before the mutants: the eleven
  steps it had finished were as expected. The reason was to try first the mutants for which the declaration of
  the first error cannot be read off the change: one that removes a hypothesis of the criterion and five that
  change a definition (two of these, the list of the eight vectors). For all six the declaration had been
  written before the trial, and the trial agreed; for `definition_lattice_sum` it had been a guess (the unnamed
  instance that restates the definition). The six rows are kept in `outputs/mutants_trials_output.jsonl`; they
  were written by the script before its last two additions (the sha256 of the script in each row, several
  names after `--only`) and are not used in RESULTS.md. A third run, on the files as they were before the second
  reading (sha256 `1386b3e61a6b...` and `3bba1985ba2e...`), passed the thirteen steps of `run_checks.py`; its
  author stopped it after 21 of its 37 mutants, all as expected, because the second reading asked for corrected
  comments and for more mutants. Its 21 rows are kept in `outputs/mutants_run3_stopped_output.jsonl` and are not
  used in RESULTS.md. The fourth run, on the final files, is the one of RESULTS.md.
  Before its mutants, the fourth run tried alone the one new mutant for which the declaration of the first error
  cannot be read off the change, `definition_sign_convention`. The declaration had been written before the
  trial: `sgn_decide_of_sq_eq_one`, the first in the file of the three statements that become false. The trial
  agreed. Its row is kept in `outputs/mutants_trial_run4_output.jsonl` and is not used in RESULTS.md; the full
  run tries the mutant again.
- While the proofs were written, Lean refused proof scripts a number of times (goals left open, a tactic that
  made no progress, a lemma of Mathlib with other arguments than expected). These refusals are not listed here.
- The first version of `e8_exact.py` divided by factorials with integer division. The divisions were exact, but
  nothing in the code showed it. The function was rewritten with binomial coefficients; the two versions wrote
  the same output, byte for byte.
- The first version of the two Lean files had comments that said more than the statements; see the next section.

## First reading, by a sub-agent of the same family

A reading by a sub-agent of the same family is a first filter. It is not the reading by another family of
models, which came later (last section).

**What was read.** On 27 December 2026 a sub-agent (Claude), with read access only, read the first version of the
two Lean files (sha256 `c798f2f1a5d1...` for `SphericalDesignSeven.lean`, 279 lines, and `ba334cf5157e...` for
`E8SphericalDesign.lean`, 1065 lines) and, of `SphericalDesign.lean`, the definitions and the statements that
they use. It was asked to refute them. It did not run Lean and did not read the scripts of this folder. It wrote
seven scripts of its own, with Python integers and fractions: 167 checks, all passing in its last runs (one of
them had failed in a first run because of the test vectors it had chosen). Among them: the 240 vectors by a
search in a box, and the lattice vectors of the boxes `{-2..2}⁸` and `{-3..3}⁸` in full; the moments of degree
2, 4 and 6 as polynomials, by expansion and by their values on the integer points of a simplex; the two eighth
moments; the three polarisation identities, each of which it also saw fail with one coefficient changed; the
constant `15/(n(n+2)(n+4))` by three routes; the Gram matrix of the eight vectors against the matrix of Mathlib;
and the design property by another route, with sums of Gegenbauer polynomials over the pairs of points.

**What it found.** No statement that is wrong or vacuous. Ten places where a comment said more than the Lean
statement, or something other than the source, and eight smaller remarks. Each of the ten was compared with the
statement or with the source by the author of the files, found right, and corrected in the comments; no
statement was changed for them.

- Three were about the literature. Two of them, which the sub-agent called the ones with weight, are one remark
  made on the docstring of the criterion and on the header of its file: they gave Theorem 2.2 of Nossek as the
  source, with the constants `3/(n(n+2))` and `15/(n(n+2)(n+4))`; the product printed in that theorem gives
  `3/(n(n-2))` and `15/(n(n-2)(n-4))`, and the constants used are those of Lemma 3.1 of the same text. The
  third: the header of the E₈ file described Theorem 2.1 as a list of lattices "whose minimal vectors form a
  spherical 7-design", without the definition that says so, without the words "of minimum at most 5", and
  with "which quotes Martinet" where the text says that the classification is known from Martinet.
- One header sentence stated the equivalence without two of its hypotheses, unit vectors and a non-empty set;
  as it was worded it was false for the empty set.
- The sentence that calls `InE8` the usual description of the lattice stood under "What the kernel checks"; it
  is a definition, and that it is the lattice E₈ is a reading.
- The eight vectors were called "the simple roots of E₈ in the numbering of Bourbaki". No statement says that
  they are a base of the root system (the sub-agent computed that they are: every root is a combination of them
  with integer coefficients of one sign), and the numbering is the author's memory of the plate; no text was
  opened.
- Four findings were about seven docstrings that said a little more than their statement: two named the kind of
  root where the statement says only that the vector is in the set; a lower bound stood under the title "the
  minimum of the lattice"; "the same" stood under a statement that is the image of another one; and three gave
  numbers that are in the proof and not in the statement.

Of the smaller remarks: a quotation that was cut, the missing identifier of the text of Nossek and the two uses
of the word "half" were corrected; the redundancy of the hypotheses of the criterion is now said in its
docstring and above; the remark that `gram_simpleRoots` does not see the last sign of the first vector became
a control, a row of `e8_exact.py` and a mutant; the remark that no control tested the moments on a wrong set
became a row of `e8_exact.py` (the second family without one of its signs) and the mutant
`definition_second_family`. The same remark on the constants holds for the docstring of the criterion for
strength 5 in `SphericalDesign.lean`, which this folder does not change.

It proposed eleven changed statements that a computation of its own shows to be false. Ten are in the list of
mutants with the same change; the eleventh, on the factor of `toSpace`, is there with another factor
(`definition_normalisation`). It also listed changes that, by its account, leave every statement true; they are
under "Controls", and two of them were wrong (see the second reading). It named one computation that it had not
made: a 6-design that is not its own opposite and is not a 7-design. It made it in its second reading, and the
mutant that removes the symmetry from `IsSphericalDesign.seven_of_six_of_symmetric` is now in the list.

The 167 checks counted above are those of its first report. It extended one of the seven scripts afterwards, and
its second report gives 177 for the seven.

**What it did not read.** The files changed after that reading: the comments were corrected, and the section on
the lattice received seven theorems (the two divisibilities, the determinant, the coefficients on the eight
vectors, the two statements on generation and the independence). The same sub-agent was asked for a second
reading, of the files as they then were and of this README.

## Second reading, by the same sub-agent

This is again a first filter by the same family, and Lean was not run.

**What was read.** On 27 December 2026 the same sub-agent, with read access only, read the second version of the
two Lean files (sha256 `1386b3e61a6b...` for `SphericalDesignSeven.lean`, 288 lines, and `3bba1985ba2e...` for
`E8SphericalDesign.lean`, 1197 lines), `mutants.py` as it then was (37 rows) and this README as it then was. It
was asked four things: whether the seven new theorems say what their docstrings say, whether the findings of the
first reading were resolved, whether this README says what the statements say, and whether the reason given for
each of the twelve rows of mutants added after the first reading is right. It wrote three new scripts, 106
checks, all passing. Among them: the two divisibilities on all the pairs of classes modulo 4 and on 36 049
vectors of the lattice, the coefficients written in the proof of `exists_coeff_of_inE8` on the same vectors, the
generation by another route (the inverse of the matrix of the eight vectors), and the determinant.

**What it found.** No statement that is wrong or vacuous; the seven new statements say what their docstrings
say. The thirteen findings of the first reading that it was asked about are resolved. Five places where a text
said more than a statement, or something other than the source or than its own first report, and ten smaller
remarks. Each was compared by the author of the files with the statement, the source or the report, and found
right.

- The list of the changes that leave every statement true had two wrong entries (see "Controls"). The first, the
  criterion without "unit vectors", was an error of the sub-agent's first report, which this README had copied.
  The second, the other convention for the signs, stood in a table of the first report whose title says that
  the statements stay true, with the remark that one statement on the helper becomes false; this README had
  copied the title and not the remark, and the second reading counts three false statements. Both are now mutants (`seven_without_unit_norm`, `definition_sign_convention`), with a third
  that the sub-agent named in passing, the criterion without "non-empty" (`seven_without_nonempty`).
- The row of PRINCIPLES.md quoted in the thesis was not in the copy that the sub-agent could read, an old copy
  in the working folder of the author; it does not use git. The row is on the branch main. The thesis now names
  the commit and gives the whole text of the row.
- The header of the E₈ file and this README said "in the coordinates `x`" and "a basis" among the things that
  the kernel checks. The statements are in doubled coordinates, on a subgroup of ℤ⁸, and no term of type `Basis`
  is built. The header, the docstrings concerned and three places of this README were reworded.
- This README said that `exists_coeff_of_inE8` "gives" eight coefficients; the statement says that they exist.

Of the ten smaller remarks, six were on comments of the Lean files and were corrected there: which statements
check the eight vectors, `√2` called a norm under a statement that does not say so, a name given for another,
"that text" after the name of Venkov where the text of Nossek is meant, the scale of the set S(Λ), and a line
`#print axioms exists_coeff_of_inE8` that was missing at the end of the file (the audit file and the ledger had
the name). The other four are corrected in this README or in `mutants.py`: the year and the word "théorème", the
account of the search of Mathlib, the count "eleven", and one word in the reason of the row `integral_eight`.

**What changed after it, and what it has not read.** The two Lean files differ from the ones it read by comment
lines and by that one `#print axioms` line: the author compared the two versions with their comments removed,
and that line is the only difference. Nine mutants were added: the three named above,
`seven_from_six_without_symmetry` (the heptagon), `even_without_membership` and `integral_without_membership`
(a hypothesis of each divisibility removed), `coefficients_without_membership`, `independent_with_zero_vector`
and `generated_by_first_kind`, the last three on the three new theorems that had no mutant of their own. For
the independence the sub-agent proposed other changes (the vectors modulo 2, or one vector replaced by the
opposite of another); the row uses a family with a zero vector. Four rows of `e8_exact.py` were added for these
mutants. The sub-agent has read none of these nine rows and none of these four checks, nor the final wording of
the comments and of this README.

**Its corrections to its own first report.** Seven. Two of its "changes that leave every statement true" were
wrong or incomplete, as said above. For the permutation of a witness it had written that Lean would probably
accept the file; it now expects a refusal. The computation it had not made is made (the heptagon). One change
stood in the wrong table of its report; this README had not followed it there. The labels of its tables are not
those of its output file. One of its scripts was extended after the report was written.

**What it did not check.** Lean: nothing was compiled, so in `mutants.py` the declarations of the first errors
are the author's. The scripts `e8_exact.py`, `run_checks.py`, `make_report.py` and the folder `outputs/`: the
sentences of this README that describe them, and the section "What went wrong on the way", were compared with
nothing. RESULTS.md, which did not exist yet. The rows of `mutants.py` other than the twelve: read, not
recomputed. The literature beyond the quotations given to it. The web search.

## Deliberately not done

- No reading by a human or by a model of another family. The standing of these statements is: accepted by the
  Lean kernel on one machine, read by nobody but its producer and a sub-agent of the same family.
- `leanchecker --fresh` was not run.
- The texts of Martinet, of Venkov and of Delsarte, Goethals and Seidel were not opened, nor a text for the
  description of the lattice by coordinates or for the simple roots. The keys `Nossek2013` and `Venkov2001` are
  in the bibliography of the repository (`dualscale/refs/bib/dualscale.bib`); the text of Martinet has no entry
  there, and none was added, since it was not opened.
- Not proved: the lower bound of Delsarte, Goethals and Seidel on the size of a 7-design, so nothing on the word
  "tight"; the uniqueness of this design; the uniqueness of the even unimodular lattice of rank 8; that the
  eight vectors are a base of the root system; that the lattice contains A₂⁴ with index 9, as section 4 of
  PRINCIPLES.md says; the Weyl group; any other lattice of Theorem 2.1 of Nossek. The eighth moment is computed
  at two points, and no average of degree 8 over the sphere is computed. The criterion for the strengths above 7
  is not here.
- This folder changes no other file. Until they are edited, these texts describe the state before this work:
  in PRINCIPLES.md, the row O6b (revised) of the table "Open, as statements", the words "nothing on E₈ is" of
  section 4, the sentence of the same section that says the degrees 2, 4, 6 for E₈ "were checked here in
  floating point", and the words "and nothing on E₈" of the overview table; the sentence "In particular nothing
  is proved on E₈." of the README of `open_item_o6b`; the index `PrinciplesOpenItems.lean`; the research
  journal. The workflow `lean-autoresearch` does not build the two modules.

## Reading by a model of another family

A model of another family (agy, "Gemini Carbon (High)", Gemini family) read this folder, the thread and H45 on 27
December 2026, in an isolated copy of `main` with these files added, with the brief to refute them. Verdict:
**accept with notes**. For E₈ it checked that the 240 vectors are the roots (both families, the sign condition),
that the design statements are for the unit vectors of ℝ⁸, that "not an 8-design" is for the same set; it ran
`#print axioms` on four theorems (standard axioms only), recomputed the moments of degree 2, 4, 6 and the two
values of degree 8 with its own code, and wrote one mutant of its own (`sum_unitRoots_pow_four` with 10 for 9),
refused by Lean. Its notes on this folder: `make_report.py` trusted the flags of the output files and did not
hash `SphericalDesign.lean` (corrected, with a second reading of the outputs, and the run made again), and the
two controls are written in doubled coordinates in Lean (said now in "Controls"). Report and what was done for
each note: [../verification/thread_e8_h45/README.md](../verification/thread_e8_h45/README.md). Not covered by it:
the paragraph on other formalisations added near the top after its reading, and the corrections above.
