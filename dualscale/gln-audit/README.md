# Witnesses for the definitions of constantterm/gln (Ramanujan–Selberg slice)

**Status (2026-12-31): trial, written by an AI (Claude). Compiled by the CI of this repository
(`.github/workflows/gln_audit.yml`, job 163868583078): the extract and the four witnesses build with
gln's pins, and each witness depends only on `propext`, `Classical.choice` and `Quot.sound`. No human
has read it. Nothing new is proved here.**

## Why

On 29 December 2026 the anonymous repository [constantterm/gln](https://github.com/constantterm/gln)
published about 18 million lines of Lean claiming, among other results, Ramanujan–Selberg for GLₙ over
number fields. A. V. Sutherland's independent checks (MIT) test that the library proves the statements of
its `Challenge.lean` with the three standard axioms. They do not test that the 37,779 lines of
definitions of that file mean what their names say. This folder starts that second test on one slice, the
one closest to this repository's work on τ: the cusp forms and the Satake parameters of the namespace
`RamanujanSelberg`.

The method is the one of `../lean-niemeier/comparator/`: positive and negative controls. A definition
that nothing satisfies would make "for every cusp form, ..." true with no content; one that everything
satisfies would sort nothing.

## What is here

| File | Content |
|---|---|
| `GlnAudit/RamanujanSlice.lean` | lines 3905–3976 of `Challenge.lean` (commit `9924a353`, parent `2e2c0bfdd88e`, the commit Sutherland checked), copied unchanged under Apache-2.0, except `blk_mul`, proved here instead of left without proof (header of the file) |
| `GlnAudit/Witnesses.lean` | four witnesses in rank 1 (below) |
| `Axioms.lean` | `#print axioms` of the four witnesses; the CI fails on any axiom beyond `propext`, `Classical.choice`, `Quot.sound` |
| `LICENSE-gln` | the Apache License 2.0 of gln |

Pins: Lean v4.34.1 and Mathlib `d13f23b`, those of gln.

| Witness | Says | Expected |
|---|---|---|
| `isCuspForm_one` | the constant function 1 on GL₁(𝔸_F) satisfies `IsCuspForm` | yes: Hecke characters are cuspidal by convention |
| `not_isCuspForm_zero` | the zero function satisfies it in no rank | yes |
| `sat_one_iff` | for that function, `Sat v {α}` holds iff `α = 1` | yes: the trivial character has parameter 1 |
| `not_sat_two` | `Sat v {2}` is refused | yes |

## What this does not say

- Rank 1 only. The content of Ramanujan–Selberg is in rank n ≥ 2, where these witnesses say nothing.
- It does not check that the theorem `Results.ramanujan_selberg` uses these definitions the intended way
  (it reaches them through several layers, e.g. `MainClauses.ArithmeticGeometry.Model.Ramanujan`).
- A reading note, not a proof: the conditional conjuncts of the main theorems assume
  `IsLocalLanglandsData a ε rec`; `Results.words` includes `LocalCorrespondence.LLC`, which asserts
  `∃ a ε r, IsLocalLanglandsData a ε r`. So that hypothesis is claimed inhabited inside the checked
  statements, whatever it means.

## Second slice: the Maass and Laplace clause (`MaassSlice.lean`, `MaassWitnesses.lean`)

`ramanujan_selberg` (line 37630 of `Challenge.lean`) contains the clause `GeneralLinearForms.Main.Laplace`:
for every Maass cusp function on `GL_n(ℝ)` of level `N`, its spectral parameters are purely imaginary, and
its Laplace eigenvalue is at least `(n³ − n)/24`. For n = 2 this bound is 1/4, Selberg's eigenvalue
conjecture. The second extract copies the definitions behind it, verbatim. The witnesses:

| Witness | Says |
|---|---|
| `cuspFn_one_const` | rank 1: the constant 1 is a cusp function of every level |
| `cuspFn_one_eq_const` | rank 1: every cusp function is constant |
| `maassFn_one_const_iff` | rank 1: the parameter of the constant 1 is `{0}` and nothing else |
| `lapFn_one_const` | rank 1: its Laplace eigenvalue is 0, the bound `(1³ − 1)/24` |
| `not_cuspFn_const`, `not_maassFn_const`, `not_lapFn_const` | rank n ≥ 2: the constant 1 is refused |
| `cuspFn_orthogonal_invariant` | `CuspFn` imposes invariance under all of `O(n)`, reflections included |

Reading notes, for a human to confirm:
- **Retracted (2027-01-01): "only even forms in the classical clause".** We had read `O(n)`-invariance on the
  right as evenness for n = 2. That is wrong. With `φ(g) = f(g·i)`, right multiplication by the reflection
  `J = diag(−1, 1)` fixes `g·i`, so it puts no condition on f. Parity is tested by multiplication by J on the
  *left*, and `CuspFn.inv` asks for left invariance only under a subgroup of `SL(n, ℤ)`. Odd forms are therefore
  not excluded. Pointed out by itzikgolo in constantterm/gln PR #284, which was prompted by our question in
  issue #281. The theorem `cuspFn_orthogonal_invariant` itself is correct; only our reading of it was not.
- **Content in rank 2 is not shown.** No Maass cusp form of rank 2 is known in closed form, so these
  witnesses cannot show that `Laplace` is non-vacuous for n = 2.

## Riemann clauses (reading only, nothing compiled)

- `riemann_hypothesis_standard_and_pairs` (line 37634) ends with `_root_.RiemannHypothesis`, which is
  Mathlib's statement about `riemannZeta`. Its meaning does not depend on any definition of the library. If
  the library's proof of that theorem is accepted by the kernel with the three standard axioms, the Riemann
  hypothesis as stated in Mathlib follows. That one conjunct is therefore the first thing to verify at the
  source (Sutherland's checks), before any of the library's own definitions.
- The grand Riemann clauses go through the library's predicate `Riemann ε ψ T` (line 23629). It quantifies
  over every entire `E` that agrees with the completed Euler product on `Re s > 1`. Its content depends on
  `Nice`, `Root`, `HasCompletedEulerProduct` and `IsIsobaricSum`. A useful bridge witness, not done: for the
  trivial character of ℚ, the clause implies Mathlib's `RiemannHypothesis`.

## Motive slice: is the shtuka positivity property about anything?

The fourth property of `AbelianMotives.Shtukas` (theorem `shtukas_definition`) quantifies over
`ShtukaTheory.Positive.Motive`. With no element of that structure the property would be vacuous.
`GlnAudit/MotiveSlice.lean` copies the 18 declarations it needs; `GlnAudit/MotiveWitnesses.lean` proves:

| Witness | Statement |
|---|---|
| `frob_spec` | the library's `frob`, defined by `Classical.epsilon`, is a Frobenius element at every place of ℚ̄ above a prime |
| `chi_frob` | the 2-adic cyclotomic character sends `frob` at p to p, for p ≠ 2 |
| `cyclotomicMotive`, `nonempty_motive` | the 2-adic cyclotomic character is a `Motive` (`O = ℤ₂`, `d = id`, `S = {2, 3}`) |
| `not_motive_of_trivial` | a `Motive` on all of Gal(ℚ̄/ℚ) is not the trivial representation |

Normalisation: the Frobenius condition is `ρ(Frob) · d(ρ(Frob)) = p²`, so this motive has rank 1 and ρ(Frob) = p.

Not shown: that `Motive.IsPositive` says anything non-trivial for this motive (its hypothesis `Motive.Fixed` could
still be unsatisfiable), that a motive of rank 2 or more exists, or that the definition is the intended one.

## Next witnesses (not done)

1. **Rank 2, negative:** the constant function 1 on GL₂(𝔸_ℚ) is not a cusp form. It needs a Haar measure
   and a fundamental domain of ℚ in 𝔸_ℚ (for example `[0, 1) × ∏ ℤ_p`). Note: if this failed, the
   constant 1, whose Satake parameters are `{√p, 1/√p}`, would contradict Ramanujan, so the library would
   be inconsistent; the witness turns that reasoning into a checked statement.
2. **Rank 2, positive:** Δ, through its adelic lift, satisfies `IsCuspForm`, and `Sat p` gives
   `α_p + β_p = τ(p) p^(-11/2)`. This links the slice to `../lean-niemeier` (τ) but is a project, not a PR.

## Running it

```
cd dualscale/gln-audit
lake exe cache get && lake build && lake env lean Axioms.lean
```

## Against the whole file (`../gln-audit-full`)

The extracts above are copies. `../gln-audit-full` compiles the same witness files, unedited, against the whole
`Challenge.lean` (downloaded at the pinned commit, SHA-256 checked), and adds the statement with the real
`Motive.Fixed`: `neg_square_not_short`. Status: see the workflow `gln-audit-full`.
