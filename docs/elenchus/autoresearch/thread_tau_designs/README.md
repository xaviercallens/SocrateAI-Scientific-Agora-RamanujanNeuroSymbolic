# One thread: from the congruences of τ to the designs of the Niemeier lattices, in Lean

Written 2026-12-27 by an AI agent (Claude). The Lean files were compiled and their theorems replayed through the
kernel; the numbers are in [RESULTS.md](RESULTS.md), which a script writes from the files of `outputs/`. No human
has read the statements. What a model of another family read, and what it found, is in the last section. The
mathematics is classical (Ramanujan 1916; Niemeier 1973; Venkov 1978, 2001; Delsarte, Goethals and Seidel 1977;
Conway and Sloane): **no novelty claim**. Of these texts none was opened for this work; the statements below are
the standard ones, and they were recomputed here in exact arithmetic.

## Why this file exists

The repository holds Lean results on the tau function, on the Niemeier lattices and on spherical designs, in
separate folders, written at different times. This file follows one line through them, from Ramanujan's
congruence modulo 691 to the design formed by the roots of a Niemeier lattice, and says for each step where the
Lean statement is, what it rests on, and what is still missing. Two Lean files were written to close the last
steps: `Niemeier/RootDesign.lean` and `Niemeier/RootDesignSpherical.lean`, in the package
`dualscale/lean-niemeier`. The last theorem of the second file, `tau_to_root_design`, states the whole chain.

## The thread

`τ(m)` is the coefficient of `qᵐ` in `q ∏ (1 - qⁿ)²⁴` (the integer `tau` of `dualscale/lean`). `r_L(n)` is the
number of vectors `x` of a lattice `L` with `(x, x) = n`. `Λ` is the Leech lattice. A row is one of the 23 root
systems of TauCeti's table `RootfulNiemeierType`; `h` is its Coxeter number and `N` the even unimodular lattice of
rank 24 that TauCeti builds for it. A root is a vector of norm 2.

| Step | Statement | Lean name | File | Before this work |
|---|---|---|---|---|
| 1 | `τ(m) ≡ σ₁₁(m) (mod 691)` for every `m` | `ramanujan_tau_691` | `dualscale/lean/.../Tau691Unconditional.lean` | yes |
| 2 | For a positive definite even unimodular lattice `L` of rank 24 and `m ≥ 1`: `691 r_L(2m) = 65520 σ₁₁(m) + (691 r_L(2) - 65520) τ(m)`; hence `r_L(2m) ≡ r_L(2) τ(m) (mod 65520)` and `65520` divides `r_Λ(2m)` | `int_representationNumber`, `int_sub_dvd`, `leech_dvd` | `Niemeier/Bridge.lean` | yes |
| 3 | For each row: `N` has `24 h` roots and `r_N(2m) = r_Λ(2m) + 24 h τ(m)` (`rootCount_eq` is `rootCount = 24 h` for the number `rootCount` of TauCeti's table; that it counts the vectors of norm 2 of `N` is TauCeti's `representationNumber_lattice_two`) | `rootCount_eq`, `niemeier_representationNumber` | `Niemeier/Rootful.lean` | yes |
| 4 | For a symmetric non-degenerate bilinear form over `ℚ` and a finite set `S` of vectors of norm 2, closed under its reflections, that holds a basis whose vectors are pairwise at 0 or -1 with a connected graph: `n ∑_{v ∈ S} (v, x)(v, y) = 2 \|S\| (x, y)`, `n` the dimension. For the root lattice of a type A, D or E: `rank · ∑ (v, x)(v, y) = 2 · (number of roots) · (x, y)` | `card_mul_rootForm`, `rank_mul_rootSum_rootLattice` | `Niemeier/RootDesign.lean` | no |
| 5 | For a list of components A, D, E: the sum over the roots of the orthogonal sum is a multiple of the form if and only if all components have one Coxeter number; with total rank 24, if and only if the list is one of the 23 rows | `rootSum_sumRootLattice_iff`, `rootSum_sumRootLattice_iff_row` (with `components_iff` of `Niemeier/RootSystems.lean`) | `Niemeier/RootDesign.lean` | no |
| 6 | For each row: `∑_{roots v of N} (v, x)(v, y) = 2 h (x, y)`, and `12 τ(m) ∑ (v, x)(v, y) = (r_N(2m) - r_Λ(2m)) (x, y)` | `rootSum_lattice`, `tau_mul_rootSum_lattice` | `Niemeier/RootDesign.lean` | no |
| 7 | For each row, in every Euclidean realisation of `N` that spans: the roots divided by `√2` are a spherical 3-design and not a spherical 4-design; they are a `t`-design exactly for `t ≤ 3`. Such a realisation exists | `niemeier_isSphericalDesign_three`, `niemeier_not_isSphericalDesign_four`, `niemeier_isSphericalDesign_iff`, `niemeier_exists_design` | `Niemeier/RootDesignSpherical.lean` | no |
| 8 | Steps 1, 2, 3, 6 and 7 in one statement | `tau_to_root_design` | `Niemeier/RootDesignSpherical.lean` | no |

The statements, copied from the sources by the script, are in the section "Statements" of
[RESULTS.md](RESULTS.md). The last one is:

```lean
theorem tau_to_root_design (r : RootfulNiemeierType) {m : ℕ} (hm : m ≠ 0) (φ : r.lattice →ₗ[ℤ] E)
    (hφ : ∀ x y : r.lattice, ⟪φ x, φ y⟫ = r.lattice.integralForm x y)
    (hspan : Submodule.span ℝ (Set.range φ) = ⊤) :
    (691 : ℤ) ∣ tau m - ((ArithmeticFunction.sigma 11 m : ℕ) : ℤ) ∧
    (65520 : ℤ) ∣ (leechLattice.representationNumber (2 * m) : ℤ) ∧
    (r.lattice.representationNumber (2 * m) : ℤ) =
      (leechLattice.representationNumber (2 * m) : ℤ) + 24 * r.coxeterNumber * tau m ∧
    (unitRoots r.lattice r.isPosDef_lattice φ).card = 24 * r.coxeterNumber ∧
    IsSphericalDesign 3 (unitRoots r.lattice r.isPosDef_lattice φ) ∧
    ¬ IsSphericalDesign 4 (unitRoots r.lattice r.isPosDef_lattice φ) ∧
    ∀ a : E, 24 * (tau m : ℝ) * ∑ x ∈ unitRoots r.lattice r.isPosDef_lattice φ, ⟪a, x⟫ ^ 2 =
```

(the right-hand side of the last line is `(r_N(2m) - r_Λ(2m)) ‖a‖²`; the whole statement is in RESULTS.md).
Here `E` is a real Euclidean space of finite dimension, `φ` a `ℤ`-linear map from the lattice to `E` that keeps
the scalar product, and `unitRoots` the finite set of the `φ(v) / √2`, `v` a root.

## What links τ to the designs here, and what does not

It is worth being exact about this, because the title could be read as more than what is proved.

- The same number `h` appears on both sides. On the side of τ, the theta series of `N` is that of the Leech
  lattice plus `24 h` times the series of τ (step 3). On the side of the roots, the sum of the squares of the
  scalar products with the unit roots is `h ‖a‖²` (step 6, divided by 2). The last part of `tau_to_root_design`
  multiplies one by the other. It is a true identity and it is the conjunction of two facts that are proved
  separately: it does not derive the design from τ, nor τ from the design.
- The design property is proved here **from the root systems, row by row**: each root system of type A, D or E
  satisfies the identity of step 4 with the constant `2 h`, and a row has one Coxeter number. No modular form is
  used in steps 4, 5 and 7, nor in `rootSum_lattice` of step 6: none in the proof of the design property. The
  second statement of step 6, `tau_mul_rootSum_lattice`, uses step 3, which rests on the modularity of theta
  series (TauCeti).
- In the literature the link is deeper, and it goes the other way: for ANY even unimodular lattice of rank 24,
  the theta series with a harmonic coefficient of degree 2 is a cusp form of weight 14, hence zero, and this
  gives the identity of step 6 without knowing the lattice (Venkov). The 23 root systems are then found from that
  identity. **That argument is not formalised here.** Step 5 is its algebraic half only: among the lists of
  components A, D, E of total rank 24, those whose root sum is a multiple of the form are exactly the 23 rows. The
  analytic half (the root sum of an even unimodular lattice of rank 24 is a multiple of its form) is missing, and
  so is the classical fact that the roots of a lattice form a sum of root lattices of types A, D, E.

## The new part, with its proofs in words

**Step 4.** Write `Q(x, y) = ∑_{v ∈ S} (v, x)(v, y)` and `s_a(x) = x - (x, a) a` for `a` in `S`. Since `(a, a) = 2`,
`s_a` is an involution that keeps the form, and it permutes `S`, so `Q(s_a x, s_a y) = Q(x, y)`. With `x = a`
this gives `Q(a, y) = (Q(a, a) / 2) (a, y)` for all `y`. For two vectors `a, b` of the basis with `(a, b) = -1`,
the symmetry of `Q` gives `Q(a, a) = Q(b, b)`; the graph is connected, so `Q(a, a) = 2c` for one `c` and all `a` of
the basis, and `Q = c · (form)` on the basis, hence everywhere. The value of `c` comes from the coordinates of the
dual basis: `n c = ∑_{v ∈ S} (v, v) = 2 |S|`. The root lattice of a type A, D or E has the simple roots as such a
basis (`diagramConnected_A`, `diagramConnected_D`, `diagramConnected_E`: the three graphs are connected, from rank
4 on for D and E as Mathlib numbers them), and its roots are closed under their reflections because a reflection
keeps the lattice and the norm. With `|S| = rank · h` this is `Q = 2 h · (form)`.

**Step 5.** The roots of an orthogonal sum are the roots of the summands (`rootSet_pi`), so the root sum is
`2 h_i (x_i, y_i)` on the summand `i` and 0 across summands. It is a multiple `c` of the form exactly when
`2 h_i = c` for every `i`. With total rank 24, `components_iff` of `RootSystems.lean` (an enumeration, in the
repository before this work) says that these lists are the 23 rows.

**Step 6.** The lattice `N` of a row lives in the same ambient space as the root lattice of the row, with the
same form (`lattice_form`), and has the same vectors of norm 2 (`image_vectorsOfNorm_two_lattice`); both are
theorems of TauCeti. So its root sum is that of the root lattice. The identity with τ is step 3 multiplied by
it.

**Step 7.** In a realisation that spans `E`, the identity of step 6 extends from the lattice to `E` by
linearity: `∑ ⟪a, x⟫² = h ‖a‖²` over the unit roots `x`. The set of roots is equal to its opposite, so the sums of
the odd powers vanish. A non-empty set of unit vectors, equal to its opposite, with `∑ ⟪a, x⟫²` a multiple of
`‖a‖²`, is a 3-design (`isSphericalDesign_three_of_moments` of `SphericalDesign.lean`). For strength 4: if `N`
unit vectors in dimension `n` are a 4-design then `∑ ⟪a, x⟫² = (N/n) ‖a‖²` and `∑ ⟪a, x⟫⁴ = 3N/(n(n+2)) ‖a‖⁴`.
Take for `a` a root. The scalar products `k = (a, v)` with the roots are integers, so `k² ≤ k⁴`, strictly for
`v = a` where `k = 2`. Summing, `4N/n < 48N/(n(n+2))`, that is `n < 10`. So the roots of a positive definite integral lattice,
divided by `√2`, are never a 4-design in dimension 10 or more (`not_isSphericalDesign_four_unitRoots`); here
`n = 24`.

The bound 10 is the one this argument gives. In dimension 9 the two identities force 594 roots, more than any
root system of rank 9 has (242): the statement is true there too, by the classification of root systems, and
that is not in Lean. In dimension 8 the statement would be false: the 240 roots of E₈ are a 7-design (see
"Companions in coordinates").

## Companions in coordinates

Two other files of the repository prove design statements for roots given by explicit coordinates, with the same
definition `IsSphericalDesign`, in the package `dualscale/lean`:

- `A2SphericalDesign.lean` (in the repository): the roots of A₂ᵏ are a `t`-design exactly when `k = 1` and
  `t ≤ 5`, or `k ≥ 2` and `t ≤ 3`. For `k = 12` this agrees with step 7 for the row A₂¹², in other coordinates
  and by another proof.
- `E8SphericalDesign.lean` (folder [../open_item_o6b_e8](../open_item_o6b_e8/README.md), handed over separately):
  the 240 roots of E₈ are a `t`-design exactly when `t ≤ 7`. E₈ occurs in two rows (E₈³ and D₁₆E₈); inside a
  Niemeier lattice the roots of the whole row are a 3-design only.

Neither file is linked in Lean to the lattices of TauCeti: that the root lattice `E8` of TauCeti's table is
isometric to the lattice of the coordinates is not stated here.

## What is not in Lean

- Venkov's argument (theta series with harmonic coefficients, no cusp form of weight 14), and any statement on
  an even unimodular lattice of rank 24 that is not one of the 24 that TauCeti constructs, beyond step 2.
- The vectors of norm 4, 6, ...: only the roots are treated. (In the literature the shells of the Leech lattice
  are designs of strength 11; nothing of this is here, and that statement was not checked for this file.)
  A search of public Lean code on GitHub, made after these files were written, found that the minimal shell of
  the Leech lattice is proved to be an 11-design, and every shell of E₈ a 7-design, in
  `cslib-community/cslib-frontier`, with another definition; spherical designs are also defined in TauCeti (after
  the commit pinned here), in `google-deepmind/formal-papers` and in `CBirkbeck/LeanBridge`. None of these files
  is used here; the list and what was read of them are in
  [../mathlib_proposal/README.md](../mathlib_proposal/README.md). No statement on the roots of the Niemeier
  lattices as designs was found there (search by the words "Niemeier" and "Venkov").
- That the roots of a lattice form a sum of root lattices of types A, D, E.
- Uniqueness of the lattice with a given root system, and completeness of the list of 24 (Niemeier's theorem).
  The package has it only from the hypothesis `AtMost 24` (`Niemeier/Complete.lean`).
- The statement of step 7 in dimension 9.
- A reading of TauCeti's `numRoots` as a count: it is a table of formulas on the labels of the types. Step 4
  proves, for each valid simply laced type, that the number of vectors of norm 2 of TauCeti's root lattice is that
  formula only through TauCeti's own theorem `representationNumber_rootLattice_two`.

## What must be trusted

The Lean kernel and the three standard axioms; TauCeti's definitions of the lattices (third-party library,
commit pinned in `lakefile.toml`; state of their reading: `dualscale/lean-niemeier/REVIEW_DEFINITIONS.md`); the
definitions `tau` of `dualscale/lean` and `IsSphericalDesign`, `polyFun`, `sphereMean` of `SphericalDesign.lean`
(discussed in [../open_item_o6b/README.md](../open_item_o6b/README.md)); and the definitions of the two new
files: `rootReflection`, `rootSet`, `rootSum`, `DiagramConnected`, `sumRootLattice`, `unitRoots`.

Two of them deserve a remark. `rootSum L x y` is a `finsum` over the set of roots: for a lattice with infinitely
many roots Lean's `finsum` is 0 by convention. Every statement that uses it is on a positive definite lattice,
where the set is finite (`rootSet_finite`), and `rootSum_eq_sum` rewrites it as a finite sum. `DiagramConnected C`
says that a function on the indices that is equal at the two ends of every edge (`C i j = -1`) is constant; this
is connectedness of the graph, stated without paths.

## How it was checked

All numbers are in [RESULTS.md](RESULTS.md). In words:

- **Compilation.** The chain of modules that the two files import from this repository, and the two files, were
  compiled one by one with `build_local.py` of the package (Lean v4.36.0 in a sandbox without network, against a
  TauCeti checkout already built). No `sorry`, no error; no warning in the two files. This is the first of the
  two routes of the package README.
- **The second route.** `lake build` with `lakefile.toml`, then the steps of the workflow `lean-niemeier` that
  need no network, in a sandbox without network (`lake_route.py`; section "The second route" of RESULTS.md). It
  needs the changes of "What the integration needs" below.
- **Axioms.** `Niemeier/RootDesignAudit.lean` holds one `#print axioms` line for each theorem and lemma of the
  two files; `dualscale/ci/root_design_audit.py --check` verifies that the list is that of the sources. What
  Lean prints is compared with the ledger `dualscale/lean-niemeier/ROOT_DESIGN_AXIOMS.txt` by `check_axioms.py`
  of the package. Three altered copies (an entry removed, `sorryAx` added, two entries exchanged) must be
  refused.
- **Kernel replay.** `leanchecker` replays the declarations of `SphericalDesign`, `RootDesign` and
  `RootDesignSpherical`.
- **Exact arithmetic, by other code.** `thread_exact.py` builds the root systems from the Cartan matrices in
  Python integers and recomputes: the identity of step 4 for every type of the table, the 23 rows, the degree 4,
  the numbers on the side of τ, and the small examples that the mutants quote. It shares nothing with the Lean
  files. It is a second computation, not a proof.
- **Mutants.** `mutants.py` changes one statement or one definition at a time and keeps the proofs; Lean must
  refuse each copy, with the first error in the declaration written beforehand. The last column of the table
  says why the changed statement is false, by a computed row, by a Lean theorem that contradicts it, or by an
  argument that is then named as an argument.

`python3 make_report.py --root <repository root>` writes RESULTS.md and exits with 0 only if every step, check
and mutant is as expected, the ledger matches the sources, each block of Lean quoted in this file is a
contiguous run of lines of one source, and a second reading of the outputs agrees (each step decided again from
its fields and its raw log, the ledger checked again by `check_axioms.py`; `dualscale/ci/evidence_check.py`).

To run everything again (the folder of compiled files must exist; see the package README for `TAUCETI_DIR`):

```bash
NIEMEIER_OUT=/path/to/compiled python3 docs/elenchus/autoresearch/thread_tau_designs/run_checks.py --root . --out docs/elenchus/autoresearch/thread_tau_designs/outputs
NIEMEIER_OUT=/path/to/compiled python3 docs/elenchus/autoresearch/thread_tau_designs/mutants.py --package dualscale/lean-niemeier --out docs/elenchus/autoresearch/thread_tau_designs/outputs/mutants_output.jsonl
NIEMEIER_LAKE=/path/to/a/work/directory python3 docs/elenchus/autoresearch/thread_tau_designs/lake_route.py --root . --out docs/elenchus/autoresearch/thread_tau_designs/outputs
python3 docs/elenchus/autoresearch/thread_tau_designs/make_report.py --root .
```

## What the integration needs

The two new files are in the package `dualscale/lean-niemeier`. For the package and its workflow to build them,
three files that the main branch already has must change. The changes are made in the worktree of this work and
handed over as a patch of their own, apart from the patch of the new files:

- `dualscale/lean-niemeier/lakefile.toml`: `DualScale.Elenchus.Autoresearch.SphericalDesign` becomes a root of
  the library `DualScaleUnchanged` (the file of `dualscale/lean` compiles unchanged under Lean v4.36.0), and
  `Niemeier.RootDesign`, `Niemeier.RootDesignSpherical`, `Niemeier.RootDesignAudit` become roots of `Niemeier`;
- `.github/workflows/lean_niemeier.yml`: `dualscale/ci/root_design_audit.py` in the two lists of paths, and two
  steps, the check of the audit file against its two sources and the comparison of what Lean prints for it with
  `ROOT_DESIGN_AXIOMS.txt`;
- `dualscale/lean-niemeier/README.md`: a section for the two files, and the sentences that they make false or
  incomplete (the number of files of `../lean` compiled unchanged, what is missing for Venkov's lemma, the
  description of the audit).

What ran with these changes is the second route above, offline. The workflow has not run on a hosted runner with
them, and the route that fetches the dependencies from GitHub has never been run.

Texts of the main branch that this folder does not change and that the thread makes incomplete: the row H70 of
the register (`docs/elenchus/autoresearch/REGISTER.md`, status `known`, no Lean file: step 5 is that statement
in the form "the root sum is a multiple of the form", not in the language of designs); and the paragraph
"Classical, not formalised" of section 1 of `docs/elenchus/autoresearch/programme/PRINCIPLES.md` (it stays true:
the statement for every shell of every even unimodular lattice of rank 24 is not formalised; steps 6 and 7 are
the case of the roots of the 23 lattices that TauCeti constructs, by another argument). The level of H70 in the
register is the owner's decision.

## References

Bib keys of `dualscale/refs/bib/dualscale.bib`: `Ramanujan1916` (the congruence modulo 691), `Niemeier1973` and
`ConwaySloane1988` (the 24 lattices, the table of root systems), `Venkov1978` (the proof of the classification by
the identity of step 6), `Venkov2001` and `DelsarteGoethalsSeidel1977` (spherical designs, lattices and designs),
`TauCeti2026` (the Lean library). None of the printed texts was opened for this work.

## Files

| File | What it is |
|---|---|
| `dualscale/lean-niemeier/Niemeier/RootDesign.lean` | steps 4, 5, 6 |
| `dualscale/lean-niemeier/Niemeier/RootDesignSpherical.lean` | steps 7 and 8 |
| `dualscale/lean-niemeier/Niemeier/RootDesignAudit.lean` | one `#print axioms` line for each theorem of the two files (generated) |
| `dualscale/lean-niemeier/ROOT_DESIGN_AXIOMS.txt` | the ledger: what Lean prints for the audit file |
| `dualscale/ci/root_design_audit.py` | writes the audit file, and checks it against the sources |
| `thread_exact.py`, `run_checks.py`, `mutants.py`, `lake_route.py`, `make_report.py` | the scripts of this folder |
| `outputs/` | what the scripts wrote; `RESULTS.md` is made from it |

## Reading by a model of another family

A model of another family (agy, "Gemini Carbon (High)", Gemini family) read the thread, the files on E₈ and H45 on
27 December 2026, in an isolated copy of `main` with these files added, with the brief to refute them. Verdict:
**accept with notes**: no error in a statement or a proof; its own recomputations and four mutants of its own
agree. Its notes were on the report scripts (they trusted the flags of the output files; corrected, with a second
reading of the outputs, `dualscale/ci/evidence_check.py`) and on wording (corrected). Report, its scripts and what
was done for each note: [../verification/thread_e8_h45/README.md](../verification/thread_e8_h45/README.md). The
runs of mutants of this folder and its RESULTS.md were not yet written when it read, and nothing changed after
its reading is covered by it.
