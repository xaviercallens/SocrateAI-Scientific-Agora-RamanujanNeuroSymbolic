# Open item O6b: a spherical design in Lean, and the roots of A₂ᵏ

Written 2026-12-27 by an AI agent (Claude). Everything here was compiled; nothing was reviewed by a human, and no
model of another family had read it when it was written (a later reading of the Lean files by another family is
recorded in the last section). A sub-agent of the same family read the two Lean files and this text once; what it
found is in the section "First reading, by a sub-agent of the same family". No novelty is claimed. The definition goes back to Delsarte, Goethals and
Seidel (1977). For a set equal to its opposite, the criteria for the strengths 3 and 5 are two cases of a theorem
of Venkov (2001) as Nossek (2013) quotes it. The facts on the roots of A₂ are classical. Of these texts only that
of Nossek was opened. The source files of the Mathlib revision of the package were searched for the words
"spherical design": no file contains them. No search was made for a formalisation elsewhere.

## Thesis

Before this work, the table of open items of [../programme/PRINCIPLES.md](../programme/PRINCIPLES.md) asked,
under O6b, for the definition of a spherical design in Lean and for the two steps of its section 4 that were
written and not formalised, "so that 'the roots of A₂ᵏ are a 3-design and, for k ≥ 2, not a 4-design' is one
Lean statement".

Two new modules of `dualscale/lean/DualScale/Elenchus/Autoresearch/` do this. `SphericalDesign.lean` holds the
definition and the general theory; `A2SphericalDesign.lean` applies it to the roots. The statement asked for is
`A2SphericalDesign.unitRoots_three_not_four`. The second file proves more: for every `k` and every `t`, the roots
of A₂ᵏ form a spherical `t`-design exactly when `k = 1` and `t ≤ 5`, or `k ≥ 2` and `t ≤ 3`
(`isSphericalDesign_unitRoots_classification`).

Both modules compile with no error, no warning, no `sorry`, and the three standard axioms only. The numbers are
in [RESULTS.md](RESULTS.md), which is written from the files of `outputs/`.

## The definition, and why it is the usual one

`E` is a real inner product space of finite dimension. A finite set `X` of vectors of `E` is a spherical
`t`-design (`IsSphericalDesign t X`) when its vectors have norm 1, it is not empty, and for every polynomial
function `f` of degree at most `t` the average of `f` over `X` equals the average of `f` over the unit sphere.

Three choices have to be checked against the usual definition.

- **The polynomial functions.** They are defined without coordinates, as the linear span of the products of at
  most `t` linear forms (`polyFun E t`). For every orthonormal basis, these are exactly the functions given by a
  polynomial of total degree at most `t` in the coordinates (`mem_polyFun_iff_mvPolynomial`). The definition is
  restated in that form (`isSphericalDesign_iff_mvPolynomial`, and `isSphericalDesign_euclideanSpace_iff` for ℝⁿ
  with its standard coordinates).
- **The average over the sphere.** It is the average for the surface measure of Mathlib
  (`MeasureTheory.Measure.toSphere` of the volume of `E`). By `sphereMeasure_eq_addHaar` it is also the surface
  measure built from the Haar measure that Mathlib attaches to any orthonormal basis of `E` and normalises by the
  volume 1 of the cube on that basis. `E` may be a subspace, as the root space below: the measure is then that of
  the subspace itself, not a restriction of the measure of the space around it. The file proves that this
  surface measure is finite, is not zero when `E` is not reduced to zero, and is preserved by every linear
  isometry (`sphereMeasure_measurePreserving`). It does not prove that these properties determine the measure up
  to a factor; the identification with the usual surface measure rests on Mathlib's definition.
- **The empty set and the radius.** The set must not be empty, and its vectors have norm 1. The definition in
  the text of Nossek has no clause on the empty set and takes a sphere of any radius. The clause decides one case
  below: for `k = 0` the set of roots is empty, so it is not a design.

A design lives on the sphere of the space it spans. For the roots of A₂ᵏ that space is `rootSpace k`, the
subspace of ℝ³ᵏ where each block of three coordinates sums to zero: the roots span it (`span_unitRoots`) and it
has dimension 2k (`finrank_rootSpace`). The roots are divided by their norm √2.

## What `SphericalDesign.lean` proves

Averages over the sphere, with `n` the dimension of `E`:

- the average of an odd function is zero (`sphereMean_odd`);
- the average of a function of the scalar product with `a` depends on the norm of `a` only (`sphereMean_radial`);
- the average of the square of the scalar product with `a` is `‖a‖²/n` (`sphereMean_inner_sq`);
- the average of its fourth power is `3‖a‖⁴/(n(n + 2))` (`sphereMean_inner_pow_four`).

Designs, for a finite non-empty set `X` of unit vectors:

- strength 3, as an equivalence (`isSphericalDesign_three_iff`): the sums over `X` of the scalar products with
  `a` and of their cubes vanish, and the sum of their squares is `(|X|/n)‖a‖²`. For a set equal to its opposite
  only the condition on the squares remains (`isSphericalDesign_three_iff_of_symmetric`);
- strength 5 for a set equal to its opposite, as an equivalence (`isSphericalDesign_five_iff_of_symmetric`):
  moreover the sum of the fourth powers is `(3|X|/(n(n + 2)))‖a‖⁴`. For such a set a 4-design is a 5-design
  (`IsSphericalDesign.five_of_four_of_symmetric`);
- a necessary condition for every strength (`IsSphericalDesign.sum_pow_eq_of_norm_eq`): in a `t`-design, for
  `j ≤ t`, the sum of the `j`-th powers of the scalar products with `a` depends on the norm of `a` only.

The two equivalences for a set equal to its opposite are, for unit vectors, the row of section 4 of PRINCIPLES.md
that was taken from the literature: the cases t = 1 and t = 2 of Theorem 2.2 of Nossek (2013), which refers to
théorème 3.2 of Venkov (2001). The constants are 1/n and 3/(n(n + 2)), as in Lemma 3.1 of the same text. In the
text extracted from its arXiv copy (1111.0772v2), the product printed in Theorem 2.2 has n − 2k in its
denominators where Lemma 3.1 has n, n + 2, n + 4; the Lean constant is that of Lemma 3.1, and it is the one
that the average over the sphere gives (`sphereMean_inner_pow_four`). The equivalence at strength 3 for a set
that is not equal to its opposite was not taken from a text. The criterion for the other strengths is not here.

How the proofs go. Everything on the sphere comes from the invariance under isometries: the map `x ↦ -x` gives
the odd functions, the reflection that exchanges two vectors of the same norm gives the dependence on the norm,
and the sum over an orthonormal basis, which is 1 on the sphere, gives the constants `1/n` and `3/(n(n + 2))`. No
integral is evaluated. A product of two, three or four linear forms is a combination of powers of linear forms
(polarisation, written out with 3, 7 and 8 terms), so a criterion on powers is a criterion on all polynomials of
that degree.

## What `A2SphericalDesign.lean` proves

- The set `unitRoots k` has 6k elements, of norm 1, and is equal to its opposite (`card_unitRoots`,
  `norm_of_mem_unitRoots`, `neg_mem_unitRoots`).
- The sums of powers of scalar products over this set are the exact moments of `A2Design.lean`, up to the power
  of √2 (`sum_unitRoots_pow`). So the identities proved there over any commutative ring are used here over ℝ.
- The sum of the squares is `3‖a‖²` (`sum_unitRoots_sq`). Two facts are read off it and are not assumed: the
  dimension of `rootSpace k` is 6k/3 = 2k (`finrank_rootSpace`), and the roots span `rootSpace k`, since a vector
  orthogonal to all of them is zero (`span_unitRoots`).
- For `k ≥ 1` the set is a 3-design (`isSphericalDesign_three_unitRoots`): 3 = 6k/2k.
- For `k ≥ 2` it is not a 4-design (`not_isSphericalDesign_four_unitRoots`): two vectors of the same norm have
  different fourth moments (`A2Design.moment_four_not_radial_real`).
- Both together: `unitRoots_three_not_four`; for `k ≥ 2`, a `t`-design exactly when `t ≤ 3`
  (`isSphericalDesign_unitRoots_iff`).

## Controls

Inside Lean:

- every finite non-empty set of unit vectors is a 0-design (`isSphericalDesign_zero`), and one point is not a
  1-design (`not_isSphericalDesign_one_singleton`): the definition is neither empty nor satisfied by everything;
- for `k = 1` the six roots, a regular hexagon, form a 5-design (`isSphericalDesign_five_hexagon`) and not a
  6-design (`not_isSphericalDesign_six_hexagon`). The second statement rests on `moment_six_not_radial`: two
  vectors of the plane have the same norm and different sixth moments. The proof takes `7(e₀ − e₁)` and
  `8e₀ − 5e₁ − 3e₂`, both of squared norm 98. Their sixth moments over the six roots of squared norm 2 are
  15529668 and 13196868; these two numbers are in the docstring, not in the statement, and Lean evaluates them
  inside the proof. By hand: for a unit vector at the angle θ from a root, the sum of the sixth powers of the
  scalar products with the six unit roots is (60 + 6 cos 6θ)/32, which depends on θ. The two vectors are at
  θ = 0 and at cos θ = 13/14, and the two integers are 98³·2³ times that value;
- the bounds on `k` are the right ones: a 4-design exactly when `k = 1`
  (`isSphericalDesign_four_unitRoots_iff`), so `k ≥ 2` cannot be replaced by `k ≥ 1`; a 3-design exactly when
  `k ≥ 1` (`isSphericalDesign_three_unitRoots_iff`), since for `k = 0` the set is empty.

Outside Lean, in [RESULTS.md](RESULTS.md):

- mutants: copies of the two files with one statement or one definition changed and every proof kept. Each must
  be refused, with its first error, by position in the file, in the expected declaration; two unchanged copies
  must be accepted. For each mutant the table says why the changed statement is false;
- the ledger of axioms: what Lean prints for every theorem and lemma of the two files, compared with a ledger by
  the script of the package `dualscale/lean-niemeier`, and three altered copies that this comparison must refuse;
- a replay of the two modules by the kernel (`leanchecker`, without `--fresh`: Mathlib is not replayed).

## How to check

All four commands are run from the root of the repository.

```bash
(cd dualscale/lean && lake build DualScale.Elenchus.Autoresearch.SphericalDesign && lake build DualScale.Elenchus.Autoresearch.A2SphericalDesign)
```

```bash
python3 docs/elenchus/autoresearch/open_item_o6b/run_checks.py --root . --out docs/elenchus/autoresearch/open_item_o6b/outputs
```

```bash
python3 docs/elenchus/autoresearch/open_item_o6b/mutants.py --package dualscale/lean --out docs/elenchus/autoresearch/open_item_o6b/outputs/mutants_output.jsonl
```

```bash
python3 docs/elenchus/autoresearch/open_item_o6b/make_report.py --root .
```

`run_checks.py` builds the two modules, checks the audit file against the sources, compares the axioms with the
ledger and replays the kernel; it needs `dualscale/ci/spherical_design_audit.py`, the audit file
`SphericalDesignAudit.lean` and the ledger `SPHERICAL_DESIGN_AXIOMS.txt` of the package. `mutants.py` needs the
two modules and `A2Design` to be built. Both write the sha256 of the Lean files they read. `make_report.py`
writes RESULTS.md from `outputs/` and exits with an error if anything is not as expected, or if those sha256 are
not those of the Lean files it reads.

In this session the commands ran on one machine, with the variable `LEAN_WRAP` set to a lock and a set of two
cores, and `run_checks.py` ran with `--write-ledger`, since the ledger is new. The ledger was therefore written
from the same output that the step `ledger` then compares with it: on that run the comparison checks the format
of the entries and the axioms, not a difference. The three altered copies test the comparison itself.

## What went wrong on the way

- The first run of `mutants.py` was stopped after 12 of its 22 copies and is not used in RESULTS.md. Its rows
  are kept in `outputs/mutants_first_run_output.jsonl`. Two of them were marked as not as expected, and both
  marks were defects of the script, not of the Lean files. For `three_without_symmetry` the first errors were of
  a kind that Lean prints with the name of the error in brackets, which the script did not recognise, so it took
  a later error in another declaration for the first one. For `necessary_condition_one_degree_more` Lean stopped
  on its limit of heartbeats and placed the error on the first line of the declaration, a docstring, which the
  script attributed to the declaration above. The script now reads both forms of error line, orders the errors by
  position, and counts a docstring with the declaration that follows it.
- Some mutants are refused by Lean's limit of heartbeats and not by a mismatch: with the changed statement, Lean
  spends its budget of 200000 heartbeats reducing or comparing terms before it reaches a verdict on the kept
  proof. RESULTS.md names them and gives the first error of each. Such a refusal shows that the kept proof no
  longer goes through within that budget; like every refusal, it does not show that the changed statement is
  false, which is what the last column of the table is for.
- The Lean files changed after that first run: comments, and one new theorem (`span_unitRoots`). Every check of
  RESULTS.md was run again on the final files.

## Deliberately not done

- No reading by a human or by a model of another family. The standing of these statements is: accepted by the
  Lean kernel on one machine, read by nobody but its producer and a sub-agent of the same family.
- `leanchecker --fresh` was not run.
- The texts of Delsarte, Goethals and Seidel and of Venkov were not opened; the bibliography of the repository
  (`dualscale/refs/bib/dualscale.bib`, keys `DelsarteGoethalsSeidel1977`, `Venkov2001`, `Nossek2013`) says the
  same.
- The criterion for strengths other than 3 and 5, strengths 4 and 5 for a set that is not equal to its
  opposite, and every root system other than A₂ᵏ are not treated. In particular nothing is proved on E₈.
- This folder changes no other file: the workflow `lean-autoresearch`, PRINCIPLES.md and the research journal
  are not edited here.

## First reading, by a sub-agent of the same family

A sub-agent of the same model family as the author was asked to refute the statements and this text, without
running Lean. It is a first filter, not an independent check.

- It recomputed with its own code the two averages over the sphere (dimensions 1 to 12), the second, fourth and
  sixth moments of the hexagon, the two integers above, the moments for two copies, and the three polarisation
  identities, and found them as stated. Its scripts are not part of this folder.
- It found no false Lean statement, and every name quoted here in the file where this text puts it.
- It found one false sentence here: "the two hypotheses on `k` cannot be weakened". The hypothesis `k ≥ 2` can
  be weakened to `k ≠ 1`. The sentence was replaced.
- It found loose wording, corrected since: the attribution of the criteria (the form without symmetry is not in
  the text that was read, and the constant printed in its Theorem 2.2 differs from that of its Lemma 3.1); the
  words "nothing else from analysis" in a header; the two integers presented as part of a Lean statement; the
  docstring of `not_isSphericalDesign_one_singleton`, silent on vectors that are not unit vectors; and the words
  "the real span of the roots", which no Lean statement supported. The last one is now the theorem
  `span_unitRoots`.
- It noted that in `isSphericalDesign_five_iff_of_symmetric` the hypothesis "unit vectors" follows from the two
  conditions on the moments. The hypothesis was kept: the statement is about sets of unit vectors.

## Added at integration (27 December 2026, later)

This folder was committed by the session that integrated O6b into version 1.1 of the research journal
(`../paper_principles/`), unchanged except for this section; the sha256 of its 23 files were checked against the
hand-over note of the session that wrote them. Since then a model of another family, Gemini Carbon (High), read
the two Lean files (the definition, the statements on A₂ᵏ and their restatements in `PrinciplesOpenItems.lean`),
recomputed the moments of the roots of A₂ᵏ for k = 1, 2, 3 in exact arithmetic, compiled two mutants of the index
(both refused) and compared the axioms of `SphericalDesignAudit.lean` with the ledger (PASS 105): report in
[../verification/journal_v11/](../verification/journal_v11/). It did not read this README, RESULTS.md or the
scripts of this folder, and it did not run `leanchecker`. The workflow `lean-autoresearch` now builds the two
modules and replays them in the kernel (run 52133718958 on commit 673291a).
