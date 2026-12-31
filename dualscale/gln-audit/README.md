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
