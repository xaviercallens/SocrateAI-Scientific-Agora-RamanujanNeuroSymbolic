# The algebra of the theta mirror (Lean 4)

**Status (2026-12-31): written by an AI (Claude); compiled by `.github/workflows/lean_mirror.yml`; no other model
family and no human has read it. Verification asked: `docs/elenchus/autoresearch/verification/round17/REQUEST_AGY.md`.**

`Mirror.lean` proves what follows, by algebra and elementary analysis, from the mirror relation
`theta_L*(1/s) = s^(n/2) theta_L(s)` (Poisson's summation formula for a lattice of covolume 1), taken as a
**hypothesis**. Poisson's formula for lattices is not formalised here.

| theorem | says | register |
|---|---|---|
| `delta_antisymm`, `balance_at_one` | the difference between a lattice and its dual is antisymmetric; they balance at s = 1 | H176 |
| `dual_minimises`, `isodual_minimises_both` | the optimum changes sides at the fixed point unless it is isodual | H176 |
| `mellin_antisymm`, `mellin_zero_at_half` | M(-s) = -M(s + a); zero of the Mellin transform at a/2 (Riesz exponent p = n/2) | H177 |
| `exists_balance`, `exists_balance'` | opposite signs at two scales force a balance point in between | H179, H180 |
| `slope_at_fixed_point` | the slope of the difference at s = 1 is 2 theta'(1) + a theta(1) | H180 |
| `quartic_reciprocal`, `quartic_of_fixed_point`, `golden_cube` | the quartic of z*, given Ramanujan's relation at tau = i as a hypothesis | H171 |

Not proved: Poisson's formula; any optimality of a lattice; the numerical results of H171 to H180; that the Mellin
integral converges (Mathlib's `mellin` is 0 when it does not, so `mellin_zero_at_half` has content only when it does).

```
cd dualscale/lean-mirror && lake exe cache get && lake build && lake env lean Axioms.lean
```
