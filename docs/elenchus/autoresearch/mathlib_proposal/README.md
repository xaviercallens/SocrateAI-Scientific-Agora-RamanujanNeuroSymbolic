# Spherical designs and Mathlib: what could be proposed, and what exists already

Written 2026-12-27 by an AI agent (Claude), as a draft for the owner. **Nothing has been opened, posted or sent
anywhere**: no pull request, no Zulip message, no issue. Any of these needs the owner's word, and would be made
under the owner's account.

## The question

The owner asked whether the definition of a spherical design and its criterion, as written in
`dualscale/lean/DualScale/Elenchus/Autoresearch/SphericalDesign.lean` (strengths 3 and 5) and
`SphericalDesignSeven.lean` (strength 7), could be proposed to Mathlib, on the ground that one search had found no
formalisation of spherical designs in Lean, Isabelle or Coq.

## What a search of public code found (27 December 2026)

`gh search code` on GitHub for `IsSphericalDesign`, `SphericalDesign` (Lean files) and `spherical design`, then the
headers and statements of the files below, read through `gh api`. Proofs were not read.

| Where | What | Definition used |
|---|---|---|
| `TauCetiProject/TauCeti`, `TauCeti/Geometry/Euclidean/SphericalDesign.lean` (last change 2026-12-20; not in the commit `d91980bd` pinned in this repository) | the definition, `mono`, the Delsarte–Goethals–Seidel lower bound for `2e`-designs, the absolute bound for few-distance sets | `TauCeti.IsSphericalDesign t Y r`: a `Finset` on the sphere of radius `r`, polynomial functions `polynomialsOfDegreeLE E t`, coordinate-free; the file has a `module` header |
| `cslib-community/cslib-frontier`, `CslibFrontier/Foundations/Analysis/Lattice/ClassicalSphericalDesigns.lean` (marked `upstream: candidate`; last change 2026-12-20) and neighbours | every non-empty shell of E₈ is a 7-design; the 240 roots are a 7-design and not an 8-design; D₄ (strength 5, not 6); minimal shells of Barnes–Wall (7) and Leech (11) | its own `IsSphericalDesign` in `CslibFrontier/Foundations/Geometry/Euclidean/SphericalDesign.lean`, namespace `Cslib.ForMathlib` |
| `google-deepmind/formal-papers` (`PaperLib/NumericalAnalysis/SphericalDesign/Basic.lean`) and `formal-papers-2022` (`arxiv/2210.04295/.../E8Main.lean`) | the definition, DGS bounds, reproducing kernels; `e8Set_isSphericalDesign_seven`: the 240 normalised roots of E₈ are a 7-design and not an 8-design | `Quadrature.IsSphericalDesign d t x` for a family `x : Fin N → UnitSphere d`, normalised measure |
| `CBirkbeck/LeanBridge`, `LeanBridge/ForMathlib/Algebra/Module/ZLattice/SphericalDesign.lean` | `EuclideanSpace.IsSphericalDesign`, `ZLattice.IsSphericalDesign`, strongly eutactic / strongly perfect lattices | its own |

Mathlib itself (`leanprover-community/mathlib4`): no pull request found for "spherical design" or
"SphericalDesign"; the code search returned no file. The Mathlib revision used by this repository (`85e3a25e`)
contains neither string. This is not proof that no discussion exists on the Lean Zulip, which was not searched.

So the premise of the question is wrong: spherical designs, and the 7-design of E₈, are already formalised in
Lean, at least four times, with four different definitions, and at least two groups prepare them for Mathlib.

## What this changes

- A pull request to Mathlib with a fifth definition would duplicate work in progress and is not recommended.
- What this repository has that the files above do not seem to have (from their headers only): the moment
  criteria written as equivalences for antipodal sets at strengths 3, 5 and 7 with the constants
  `1/n`, `3/(n(n+2))`, `15/(n(n+2)(n+4))` obtained without evaluating an integral; and the statements on the 23
  Niemeier lattices (`dualscale/lean-niemeier/Niemeier/RootDesign*.lean`: root sum `= 2h` times the form, roots a
  3-design and not a 4-design). The second depends on TauCeti and is not Mathlib material. The first may overlap
  with the shell-averaging files of cslib-frontier; that was not checked.
- The honest wording for the repository and its texts is "an independent formalisation of classical statements,
  some of which were formalised before", not "a first formalisation".

## If the owner wants to go on

1. Read the definitions of TauCeti and cslib-frontier in full and compare them with ours (finite set or family;
   unit sphere or radius `r`; measure normalised or not; polynomial functions with or without coordinates).
2. Ask on the Lean Zulip (channel `#mathlib4`) which definition is meant to go into Mathlib and whether the
   moment criteria would be welcome there. This is a public post under the owner's name: owner's decision.
3. If a contribution is welcome, port the criteria to the chosen definition. What our file would need for
   Mathlib in any case: a `module` header and explicit imports instead of `import Mathlib.Tactic`; lines of at
   most 100 characters (88 lines of `SphericalDesign.lean` are longer); Mathlib's naming and docstring
   conventions; no project namespace; and Mathlib's current rules on AI-written contributions, to be read before
   anything is opened.

Sources read: the four repositories above, through the GitHub API, on 27 December 2026; two web searches
("spherical design" formalisation Lean / Isabelle / Coq; mathlib4 spherical design), which found none of them.

## Follow-up, same night: are the moment criteria already there?

The owner asked to check whether the criteria for the strengths 3, 5 and 7 (for a set equal to its opposite,
as equivalences on the moments of degree 2, 4 and 6, with the constants of the sphere obtained without an
integral) exist in TauCeti or in cslib-frontier. Files read through `gh api` on 27 December 2026 (statements and
headers; proofs not read):

- **cslib-frontier**, `CslibFrontier/Foundations/Geometry/Euclidean/SphericalDesign.lean`, theorem
  `Cslib.ForMathlib.SphericalDesign.isSphericalDesign_iff_zonalMoments`: for a finite non-empty set `X` on the
  sphere of radius `r > 0` in `EuclideanSpace ℝ (Fin d)`, `IsSphericalDesign X t` holds if and only if, for
  every `m ≤ t` and every `u`, `∑ v ∈ X, ⟪u, v⟫^m = sphericalZonalCoeff d m r * |X| * ‖u‖^m`, with
  `sphericalZonalCoeff d m r = r^m ∏_{i < m/2} (2i + 1) / ∏_{i < m/2} (d + 2i)` for even `m` and `0` for odd `m`.
  This is the criterion for **every** strength `t`, without the hypothesis `X = -X`; our criteria for 3, 5 and 7
  are special cases of it. Its definition is not ours: there, a design is a set on which every homogeneous
  harmonic polynomial of degree `1 ≤ m ≤ t` sums to zero, so no measure and no integral appear at all.
- **TauCeti**, `TauCeti/Geometry/Euclidean/SphericalDesign.lean`: the definition `TauCeti.IsSphericalDesign t X r`
  is the one of this repository up to the radius `r` (a finite non-empty set; for every polynomial function of
  degree at most `t`, written without coordinates, the average over `X` equals the average over the sphere for
  `(volume).toSphere`). The file proves `mono` and the two bounds of Delsarte, Goethals and Seidel; no
  criterion by moments was found in it, nor in `TauCeti/Analysis/MvPolynomial/Sphere.lean` (headers read).

**Conclusion.** The criteria are not new as formal statements: cslib-frontier has the general equivalence, for
another (equivalent) definition. What does not seem to exist yet is the criterion for the definition by averages
over the sphere, the one of TauCeti and of this repository: our files give it for the strengths 3, 5, 7 of an
antipodal set, and the bridge between the two definitions (average over the sphere against sums of harmonic
polynomials) was not found either. A contribution would therefore more naturally go to TauCeti (criteria for its
definition), or be a question on Zulip about which of the two definitions Mathlib should take. Both are the
owner's decision; nothing was drafted for publication yet.
