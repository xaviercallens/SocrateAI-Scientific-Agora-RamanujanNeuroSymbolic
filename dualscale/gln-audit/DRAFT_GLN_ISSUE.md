# Proposed contribution to constantterm/gln (posted as issue #281)

**Correction (2027-01-01):** item 3 below rests on a wrong reading. Right `O(n)`-invariance does not exclude odd
Maass forms for n = 2; see the retraction in `README.md` and constantterm/gln PR #284. The text is kept as posted.

**Status:** draft written by an AI (Claude) for Xavier Callens. To be posted on
https://github.com/constantterm/gln only on his decision, under his name, after he has read it and after the
CI of this folder is green. Contacting the repository's owner is his call.

---

**Title:** Positive and negative witnesses for the definitions behind `ramanujan_selberg` (rank 1, and the constant in rank ≥ 2)

Thank you for publishing `Challenge.lean`. The kernel checks reported so far test that the solution proves
the statements. This proposal tests something else: that some definitions sort functions as their names say,
so that the statements are neither empty nor trivial. Everything below compiles against your pins (Lean
v4.34.1, Mathlib `d13f23b`). Each witness uses only `propext`, `Classical.choice` and `Quot.sound`. The source
is [here](https://github.com/xaviercallens/socrateai-scientific-agora-ramanujanneurosymbolic/tree/claude/gln-audit-maass/dualscale/gln-audit).
It contains verbatim extracts of `Challenge.lean` (Apache-2.0, with attribution) and the witnesses.

1. `RamanujanSelberg.IsCuspForm` and `Sat`, rank 1: the constant 1 on `GL₁(𝔸_F)` is a cusp form, the zero
   function is not, and its Satake parameter is exactly `{1}`.
2. `ClassicalForms.CuspFn`, `MaassFn`, `LapFn` (behind `GeneralLinearForms.Main.Laplace`):
   - rank 1: every cusp function is constant, its parameter is exactly `{0}`, its eigenvalue is 0;
   - rank n ≥ 2: the constant 1 is refused, because its constant term is the volume of the box.
3. A question rather than a finding. `CuspFn.hn` asks for invariance under all of `O(n)`, reflections
   included (`cuspFn_orthogonal_invariant`). So for n = 2 the clause `Laplace` speaks only of even Maass
   forms, while `SelbergConj` uses `SO(n)`. Is that intended, with the odd forms covered by another clause?

We would be glad to go further if useful. Candidates are a negative witness in rank 2 for the adelic
`IsCuspForm`, which needs a fundamental domain of ℚ in 𝔸_ℚ, and Δ as a positive witness for `Sat` at p,
which links to τ(p). Happy to open a pull request instead, if you prefer.

— Xavier Callens (SocrateAI Lab). The Lean and this text were drafted with an AI assistant (Claude); the
witnesses are machine-checked, the reading notes are not.
