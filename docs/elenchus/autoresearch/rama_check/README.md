# rama-check candidates from the register (`keep` hypotheses)

Written 2026-12-30 by an AI agent, at the request of the node1 session, which relayed a request of the project owner.
Nothing here is a discovery claim, and no human has reviewed it.

## What is in `keep_lean_batch1.jsonl`

There are 13 candidates in the `Candidate` format of `src/lean/rama_check.py`. They cover 9 hypotheses from the register.

Each line has:
- `name`, `statement`, `imports`, `negative_statement`, `example` and `discovery_id`;
- two extra keys, `negative_how` (how the mutant was chosen) and `note`.

`load_candidates` now ignores extra keys. On an older checkout, drop the two extra keys first.

**Bounded versions only.** Except for H161, each statement is a finite instance of the hypothesis: coefficients up to q^29, q^40 or q^60, or n up to 300 or 400. The register tested the hypotheses much further. A proof of a candidate proves the bounded instance, and nothing beyond it.

The H161 entries are the polynomial certificates of the hand proof (sections 4 and 5), not H161 itself.

The definitions live in `imports`. They use core Lean only: integer power series truncated to `List Int`, and sums of norm squares through a Boolean reachability table. Every definition name starts with `rc`.

| candidate | id | bound | mutant (negative control) |
|---|---|---|---|
| H12_omega_congruences_lt60 | H12 | n < 60 | the modulus-11 class moved from n ≡ 3 to n ≡ 7 (mod 8) |
| H45_seventh_order_ordered_lt60 | H45 | n < 60 | n = 11 removed from the equality set a0 = a1 |
| H94_logconcave_lt29 | H94 | 2 ≤ n ≤ 28 | control K1: inequality also at n = 1 |
| H90_companion_mod_q40 | H90 | mod q^40, multiplied by phi(-q) | control K2: + phi_1(-q) |
| H76_loeschian_squares_le300 | H76 | n ≤ 300 | "eight always suffice" (the false H64) |
| H107_gaussian_norm_squares_le400 | H107 | n ≤ 400 | control K1: "five suffice" |
| H109_norm_squares_Qsqrt_m7_le300 | H109 | n ≤ 300 | control K1: "seven suffice" |
| H166_norm_squares_Zsqrt_m2_le300 | H166 | n ≤ 300 | control K1: "four suffice" |
| H161_cert_C1, C2, C3 | H161 | polynomial identities | the sign of one term flipped |
| H161_cert_numerator_u, numerator_inv_u | H161 | polynomial identities | one exponent changed |

## Checks run here (Windows, core Lean v4.33.0-rc2, no Mathlib)

**Statements.** All 13 statements elaborate. Each was proved, with these times:
- `decide +kernel`: H12 in 3 s; H76, H107, H109, H166 and H45 in 10 to 13 s; H94 in 11 s; H90 in 30 s.
- `grind` (`ring` with Mathlib): the H161 certificates, in about 1 s each.

**Mutants.**
- The negation of each of the 8 decidable mutants was proved by `decide +kernel`.
- The 5 H161 mutants are not polynomial identities: checked by sympy expansion (`chk161.py`).

**Not run here.** Nothing was checked against Mathlib, or against Lean v4.34.0-rc2 of node1. The node1 session will run the `sorry` elaboration check there.

**Tactic choice.** Plain `decide` is expected to fail or be slow on these statements, because the elaborator's reduction is much slower than the kernel's. That is why `decide +kernel` was added to the tactic battery.

**Earlier sizes.** H94 at n ≤ 58 and H90 at q^80 did not finish within 90 s and were made smaller.

**Reproduce.**
```
python make_keep_batch1.py
python split.py
python time_lean.py per 150
python time_lean.py neg 60
python chk161.py
```

## The 47 `keep` hypotheses: which ones can be written in Lean

**Batch 1 (this file), 9 hypotheses:** H12, H45, H76, H90, H94, H107, H109, H161 (certificates), H166.

**Can be written as bounded instances, not done yet, 13 hypotheses.** They need heavier definitions:

| id | what is needed |
|---|---|
| H14 | coefficients of the K3 elliptic genus |
| H27 | cyclotomic factors, with Mathlib `Polynomial.cyclotomic` |
| H42 | rank and crank: partition enumeration, small n only |
| H65 | an algebraic identity with cube roots; needs a minimal-polynomial certificate |
| H75 | irreducibility; not decidable by kernel evaluation, needs certificates |
| H82 | rank of a rational matrix |
| H97 | the range n ≥ 400 is too large for kernel evaluation as written |
| H115, H119, H123 | coefficient identities of Dirichlet series |
| H162, H163, H164 | closed forms of dissections; bounded coefficient checks once the forms are transcribed |

**Not for rama-check, 25 hypotheses.** These concern real or complex analysis, zeros, asymptotics, or energies at every scale:

| group | ids |
|---|---|
| Rademacher with Bessel functions | H11 |
| zeros of an entire function | H61 |
| numerical trace identities with π | H62 |
| real zeros of zeta functions | H71, H78, H80, H81 |
| zeros and zero-free half-planes | H83, H101, H102, H125, H126 |
| asymptotic tails | H87, H88, H89 |
| Gaussian energies at every scale | H103, H104, H105, H131, H132, H133, H135, H137, H138, H141 |

For some of these, an inequality at one fixed scale could be written in Lean. It would no longer be the hypothesis, so it is not proposed here.

Total: 9 + 13 + 25 = 47.

## "Round 15, 81 hypotheses"

The register has no round of 81 hypotheses. Round 15 holds 2 (H167 and H168): `results/*.json`, field `round`, on 2026-12-30. No round-15 file is provided here, pending the owner's answer.
