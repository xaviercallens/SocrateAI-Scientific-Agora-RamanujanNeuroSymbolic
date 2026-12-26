# lean-niemeier: the formal τ meets the Leech lattice and the 23 Niemeier lattices with roots

Second Lake package, separate from `../lean` (Lean v4.34.0-rc2). It uses Lean v4.36.0 because
TauCeti needs it. The pin of `../lean` does not move, and no statement or proof of `../lean` is
changed for it (two comments there now point to results proved here).

**Status (2026-12-25): compiled and replayed through the kernel; read by AI agents only.**
Written by an AI (Claude Code) in one working session (2026-12-25 and the night that followed).
No human has read the statements.
A second AI agent read TauCeti's definitions of the 23 lattices, and a third read the
statements of `Ramanujan`, `Shells`, `Hecke`, `Zeros` and `Complete` against this file
(`REVIEW_DEFINITIONS.md`, sections 1 to 5 and section 6). The statements of `Bridge`, `Rootful`
and `Frustrated` were read by their author only. The mathematics is classical (Ramanujan 1916, bib
key `Ramanujan1916`; Mordell 1917, `Mordell1917`; Niemeier 1973, `Niemeier1973`; Conway and
Sloane, `ConwaySloane1988`): **no novelty claim**.

## Why this package exists

`../lean/DualScale/Elenchus/Autoresearch/Tau691Corollaries.lean` reduced every statement about
Niemeier lattices to one missing input: *the theta series of an even unimodular lattice of rank
24 is a level-one modular form of weight 12*. No lattice was defined there.

That input exists in **TauCeti** (https://github.com/TauCetiProject/TauCeti, commit
`d91980bdc255e6e50506be147ad9bcb88eb9fcc0`, Apache-2.0, bib key `TauCeti2026`), a third-party
library implemented by AI contributors under human-reviewed roadmaps (its own description), already
used as a named trust base by milestone M5 of
[SocrateAI-Scientific-FrustratedOptimality](https://github.com/xaviercallens/SocrateAI-Scientific-FrustratedOptimality)
(`lean-m5`, LL-14 of that repository). This package follows the same route and the same pins, and
imports four things:

| from | what |
|---|---|
| `../lean` | the integer `tau` (coefficients of `X ∏ (1 - Xⁿ)^24`), `IsNiemeierTheta`, the congruences |
| TauCeti | the Leech lattice, the 23 Niemeier lattices with roots, modularity of theta series, the rank-24 formula over `ℂ`, pairwise non-isometry of the 24, the Hecke relations for the discriminant |
| FrustratedOptimality | `leechCoeff`, the analytic `tau`, the Hecke bound `‖τ(n)‖ ≤ (6/5) n⁶` (M2e), the Leech Dirichlet series (M2), the certified zero (M3), the bridge M5 |
| Mathlib (November 2026) | Ramanujan's differential equations for `E₂, E₄, E₆` on the upper half-plane |

None of the imported sources is copied here, except one file of `../lean` (see "compat").

## Statements

`r_L(n)` is the number of vectors `x` of the lattice with `B(x, x) = n`. `τ` is the integer
`tau` of `../lean`. `h` is the Coxeter number of a row of TauCeti's table `RootfulNiemeierType`,
`Λ` the Leech lattice. `Z_N(s) = ∑ r_N(2m) m^{-s}`, `L(Δ, s) = ∑ τ(m) m^{-s}`.

### `Niemeier/Bridge.lean` (general lattices and Leech)

- `representationNumber_two_mul`, `int_representationNumber`: for an even unimodular lattice of
  rank 24 and `m ≥ 1`, `691 r_L(2m) = 65520 σ₁₁(m) + (691 r_L(2) - 65520) τ(m)` in `ℤ`.
- `representationNumber_sub_dvd`, `int_sub_dvd`: `r_L(2m) ≡ r_L(2) τ(m) (mod 65520)`.
- `int_mod_five`, `int_mod_seven`: `r_L(2m) ≡ r_L(2) · m σ₁(m) (mod 5)` and
  `≡ r_L(2) · m σ₃(m) (mod 7)`.
- `isNiemeierTheta`: if `r_L(2) = 24 h`, the integer series `Θ_L = ∑ r_L(2m) Xᵐ` satisfies
  `IsNiemeierTheta h Θ_L` of `Tau691.lean`, that is `691 Θ_L = 691 E₁₂ + (691·24h - 65520) Δ`.
- `leech_isNiemeierTheta` (`h = 0`), `leech_dvd` (`65520 ∣ r(2m)`), `leech_four` (`r(4) = 196560`).

### `Niemeier/Rootful.lean` (the 23 lattices with roots)

- `niemeier_isNiemeierTheta`: every row has the Niemeier shape with its Coxeter number.
- `niemeier_four`: `r(4) = 196560 - 576 h`; `e8Cubed_four`: `179280` for `E₈³`;
  `niemeier_four_lt_leech`.
- `niemeier_sub_dvd`, `niemeier_mod_five`, `niemeier_mod_seven`: the congruences above with
  `r(2) = 24 h`.
- `niemeier_eq_leech_add`, `niemeier_representationNumber`: `Θ_N = Θ_Λ + 24 h Δ`, shell by
  shell `r_N(2m) = r_Λ(2m) + (number of roots) · τ(m)`.

### `Niemeier/Frustrated.lean` (joined to FrustratedOptimality)

- `frustrated_tau`: `FrustratedOptimality.Leech.tau n = (tau n : ℂ)`. The analytic τ of that
  repository is the integer coefficient of the formal product, for every `n`.
- `abs_tau_le`: `|τ(n)| ≤ (6/5) n⁶` for the integer `tau` (M2e transported).
- `leechCoeff_eq_coeff`: `leechCoeff m` is the coefficient of `Θ_Λ` (M5 restated).
- `niemeier_coeff`: `r_N(2m) = leechCoeff m + (number of roots) · τ(m)` for `m ≥ 1`.
- `niemeier_LSeries`: for `Re s > 12`,
  `Z_N(s) = (65520/691) ζ(s) ζ(s-11) + (24h - 65520/691) L(Δ, s)`.
- `int_representationNumber_pos`: an even unimodular positive definite lattice of rank 24 with at
  most 2623 roots has vectors of every even norm `2m ≥ 4`. `leech_pos` (`m ≥ 2`),
  `niemeier_pos` (`m ≥ 1`, all 23 rows).

### `Niemeier/Ramanujan.lean` (Ramanujan's differential equations, `τ` modulo 36)

`θ = X d/dX`, `P = 1 - 24 ∑ σ₁(n) Xⁿ`, `Q = E₄`, `R = E₆`, `A = ∑ σ₁(n) Xⁿ`.

- `ramanujan_E2`, `ramanujan_E4`, `ramanujan_E6`: in `ℤ⟦X⟧`, `12 θP + Q = P²`,
  `3 θQ + R = P Q`, `2 θR + Q² = P R`. Mathlib has these for functions on the upper half-plane;
  the step proved here is the passage to coefficients (`qExpansion_E2` and the transfer through
  the cusp function).
- `tauSeries_five_terms`: `Δ = P³ θ²A + 36 P² (θA)² + 13824 (θA)³ + 432 P θA θ²A - 432 (θ²A)²`.
- **`tau_mod36`: `36 ∣ τ(n) - n² σ₁(n)` for every `n`.** Hence `tau_mod3_full`, the congruence
  modulo 3 including the class `n ≡ 1 (mod 3)` that `../lean` could not reach, `tau_mod9_full`,
  `tau_mod4_full`. `neg_ctrl_72`: the modulus 72 fails at `n = 2`.
- `sigma_one_convolution` (Besge's formula) and `sigma_one_three_convolution`:
  `12 ∑ σ₁(i) σ₁(j) = 5 σ₃(n) + σ₁(n) - 6 n σ₁(n)`,
  `240 ∑ σ₁(i) σ₃(j) = 21 σ₅(n) + 10 σ₃(n) - σ₁(n) - 30 n σ₃(n)`, sums over `i + j = n`.

The congruence modulo 9 is classical: it is equation (1.2) of `BalakrishnanCraigOno2020`,
attributed there to Ramanujan and to Berndt and Ono.

### `Niemeier/Shells.lean` (divisors of the shells, same theta series, the 24 are distinct)

- `tau_three`, `leech_six`, `niemeier_six`: `τ(3) = 252`, `r_Λ(6) = 16773120`,
  `r_N(6) = 16773120 + 6048 h`.
- `leech_dvd_iff`: an integer divides every `r_Λ(2m)`, `m ≥ 1`, iff it divides `65520`.
- `niemeier_dvd_iff`: an integer divides every `r_N(2m)`, `m ≥ 1`, iff it divides
  `24 · gcd(h, 2730)`. `niemeier_dvd24`.
- `niemeier_parity`: for `m ≥ 1`, `48 ∣ r_N(2m)` unless `h` is odd and `m` is an odd square.
- `int_mod_thirtysix`: for every positive definite even unimodular lattice of rank 24 and
  `m ≥ 1`, `r(2m) ≡ r(2) · m² σ₁(m) (mod 36)`. `niemeier_sub_leech_mod`.
- `thetaZ_eq_iff`: two rows have the same theta series iff they have the same Coxeter number.
  `e8Cubed_d16e8`: `E₈³` and `D₁₆E₈` have the same theta series and are not isometric.
  `card_coxeterNumber`: 18 Coxeter numbers for 23 rows.
- `niemeier_isometry_iff`, `niemeier_card`, `niemeier_row`: the 24 rows are positive definite
  even unimodular of rank 24 and pairwise non-isometric. These are TauCeti's theorems, restated
  so that their axioms are printed here.

### `Niemeier/Hecke.lean` (Hecke relations for the integer `τ`)

- `tau_mul_coprime`: `τ(mn) = τ(m) τ(n)` for coprime `m, n`. `tau_prime_pow`: for `p` prime,
  `τ(p^(r+2)) = τ(p) τ(p^(r+1)) - p¹¹ τ(p^r)`. `tau_prime_sq`, `tau_four`. Source: TauCeti's
  level-one Hecke theory (two statements about Mathlib's discriminant only); what is added here
  is the transfer to the integer `tau`.
- `niemeier_mul`: for coprime `m, n ≥ 1`,
  `65520 (24 h · r_N(2mn) - r_N(2m) r_N(2n)) = (691 · 24 h - 65520) · r_Λ(2m) r_Λ(2n)`.
  `leech_mul`: `691 r_Λ(2mn) = 65520 (σ₁₁(m) σ₁₁(n) - τ(m) τ(n))`.

### `Niemeier/Zeros.lean` (zeros of the Dirichlet series, `Re s > 12` only)

In this file `L(Δ, s)` is `LSeries FrustratedOptimality.Leech.tau s`. That function takes the
value of the integer `tau` at every `n` (`frustrated_tau`), but no theorem of the file is
stated with the integer `tau` itself.

- `norm_LSeries_tau_sub_one_le`: `‖L(Δ, s) - 1‖ ≤ 6/25` for `Re s ≥ 12`.
  `LSeries_tau_ne_zero`: `L(Δ, s) ≠ 0` there.
- `niemeier_LSeries_eq_leech_add`: `Z_N(s) = Z_Λ(s) + 24 h L(Δ, s)`.
- `niemeier_zero_iff`: `Z_N(s) = 0` iff `-Z_Λ(s) / (24 L(Δ, s)) = h`.
  `niemeier_no_common_zero`: rows with different Coxeter numbers have no common zero.
- `niemeier_ne_zero_of_leech_zero`: at a zero of `Z_Λ` with `Re s > 12`, no `Z_N` of a row
  with roots vanishes.
- `leech_zero_not_shared`: there is `s` with `12.384 < Re s < 12.385`,
  `23.3299 < Im s < 23.3300` and `Z_Λ(s) = 0` (the certificate of FrustratedOptimality) such
  that `Z_N(s) ≠ 0` for each of the 23 rows with roots. This is an existence statement:
  nothing says that the box contains one zero only.

### `Niemeier/Complete.lean` (is the table complete? conditional answer)

`AtMost N`: a finite family of pairwise non-isometric positive definite even unimodular
lattices of rank 24 has at most `N` members. `AtMost 24` is the upper bound in Niemeier's
theorem. It is a hypothesis of the theorems below, not an axiom.

- `not_atMost_twentyThree`: `AtMost 23` is false (the 24 rows). `Rank24` bundles an ambient
  space `V : Type`; a lattice in a higher universe must be transported first.
- `complete_of_atMost`: under `AtMost 24`, every such lattice is isometric to a row.
- Under `AtMost 24`: `leech_of_no_roots` (no roots implies isometric to `Λ`),
  `roots_le_of_atMost` (at most 1104 roots; `roots_d24`: attained),
  `represents_of_atMost` (every even norm `2m ≥ 4` is represented),
  `thetaZ_of_atMost` (the theta series is that of a row).
- `thetaZ_congr`: isometric lattices have the same theta series (no hypothesis).

### `Niemeier/Audit.lean`

One `#print axioms` line for each of the 75 theorems printed by the eight files above.
`AXIOMS.txt` is its output.

## What must be trusted

- The Lean kernel, `propext`, `Classical.choice`, `Quot.sound` (see `AXIOMS.txt`).
- That TauCeti's **definitions** are the intended objects: `leechLattice`, the 23 glue
  constructions behind `RootfulNiemeierType.lattice`, `IsEven`, `IsUnimodular`, `IsPosDef`,
  `Isometry`, `representationNumber`. State of the reading: `REVIEW_DEFINITIONS.md`. In short:
  two AI agents compared TauCeti's tables with a printed secondary source and found one
  misprint, in the source; **no human has read them**. (The Leech definitions were read and
  accepted in FrustratedOptimality.)
- That `tau`, `E12num`, `IsNiemeierTheta` of `../lean` say what their docstrings say.
- For `Zeros.lean`: the certificate of FrustratedOptimality's milestone M3, compiled here from
  its sources.

## What is NOT proved

- **Completeness of the table of 24** (Niemeier's classification). `Complete.lean` proves it
  only from the hypothesis `AtMost 24`. An earlier version of this file also said that
  nothing proves the 23 lattices distinct: that was wrong. TauCeti proves that the 24 rows are
  pairwise non-isometric, and `Shells.lean` restates it.
- That the root system of a row is, as an abstract root system, the one in its name; and the
  uniqueness of the lattice with a given root system.
- A bound on the number of roots of a general even unimodular lattice of rank 24 without the
  hypothesis `AtMost 24`: this is why `int_representationNumber_pos` carries `r_L(2) ≤ 2623`.
- Anything about `Z_N` or `Z_Λ` for `Re s ≤ 12`; the existence of a zero of `Z_N` for a
  row `N` with roots (so `niemeier_zero_iff` and `niemeier_no_common_zero` could, as far as
  this package knows, be about an empty set of zeros); a non-vanishing region for `L(Δ, s)`
  better than `Re s ≥ 12`.
- Congruences for `τ` modulo higher powers (27, 2¹¹, 5³, 7²).

## compat

`compat/DualScale/Elenchus/Autoresearch/JacobiCube.lean` is a copy of the file of `../lean` with
four proof-only edits, needed because the constant `Polynomial.coeff` is no longer accepted in
function position by the newer Mathlib. No statement changes. The exact difference is
`compat.patch`. The nine other files of `../lean` compile unchanged under Lean v4.36.0.

The files of FrustratedOptimality that need repairs are taken from that repository's own
`lean-m5/compat`.

## Build

Two routes were run on 2026-12-25. Neither downloads anything.

### Route 1: `build_local.py` (one `lean` per module)

`build_local.py` runs `lean` on each module inside `bwrap` (no network, no home directory,
read-only sources, one writable output directory), against the TauCeti checkout and compiled
Mathlib that FrustratedOptimality's M5 already uses:

```bash
NIEMEIER_OUT=/path/to/empty/dir python3 build_local.py --jobs 3 Niemeier.Audit
NIEMEIER_OUT=/path/to/that/dir python3 build_local.py --replay Niemeier.Bridge Niemeier.Rootful
```

Environment: `TAUCETI_DIR` (built TauCeti checkout), `FRUSTRATED_DIR` (checkout of
FrustratedOptimality, read only), `ELAN_HOME`. The script compiles into `NIEMEIER_OUT` the
TauCeti modules that the existing TauCeti build directory does not hold: 145 modules for the
Niemeier lattices (about 25 minutes with `--jobs 3` on the 8-core machine used; the slowest
took 629 s), 231 for the level-one Hecke theory, and `Rank24/ReferenceLattices`. The TauCeti
directory is never written.

Result: every module rc 0. `AXIOMS.txt`: 75 names, standard axioms only. Warnings: two linter
warnings in `Tau691Corollaries.lean` of `../lean` (line 101) under Lean v4.36.0; none in the
`Niemeier` files.

### Route 2: `lake build` with `lakefile.toml`, offline (`lake_local.py`)

`lakefile.toml` declares three requirements at fixed commits: TauCeti, Mathlib, and the package
`lean-m5` of SocrateAI-Scientific-FrustratedOptimality (commit
`c4df5a5cb0c892c1e34e7c42b5c33a58e43be2fa`, its public `main` on 2026-12-25).
`lake-manifest.json` was written by `lake update` itself, offline.

`lake_local.py` runs Lake in a `bwrap` sandbox without network. It mounts existing checkouts
where Lake expects its packages, through overlays, so that nothing is written to this
repository, to the TauCeti checkout or to the user's FrustratedOptimality checkout:

```bash
python3 lake_local.py update --keep-toolchain
python3 lake_local.py build
```

Lake does not fetch a git dependency whose checkout is already at the required commit; this is
why both commands work offline. The checkout of FrustratedOptimality used is a separate one,
fetched from the local repository at the pinned commit.

Results (8-core machine, Lake restricted to 4 cores, Mathlib taken as already compiled):

| command | rc | wall time | what it did |
|---|---|---|---|
| `lake update --keep-toolchain` | 0 | 9 s | wrote `lake-manifest.json` (11 packages); fetched nothing |
| `lake build`, first run | 0 | 38 min 58 s | 19572 jobs; compiled 377 TauCeti modules and 27 modules of `../lean`, FrustratedOptimality, `lean-m5` and this package |
| `lake build`, second run | 0 | 2 min 6 s | 19576 jobs; compiled the 7 modules added or edited during the first run (`Complete`, `Audit`, `Ramanujan`, `Hecke`, `Zeros`, and two files of `../lean` whose comments changed) |
| `lake build`, third run | 0 | 25 s | compiled nothing |

No error. Warnings: 102 lines of Lake's notice that a file without a `module` header imports
Mathlib; one unused variable in `compat/.../JacobiCube.lean` (line 214); the two linter lines of
`Tau691Corollaries.lean` already seen in route 1. Every `#print axioms` line printed during the
build (155, counting those of FrustratedOptimality's files) lists `propext`,
`Classical.choice`, `Quot.sound` and nothing else.

**Not run:** `lake build` on a fresh clone with network access, which fetches TauCeti, Mathlib
and FrustratedOptimality from GitHub. What was checked instead, through the GitHub API on
2026-12-25: the three pinned commits exist in the three repositories, the three repositories
are public, and `c4df5a5` is the head of `main` of FrustratedOptimality and contains `lean-m5`.
The manifest pins the same commits as the checkouts used here, so a networked build should
resolve to the same sources; that build itself has not been tested, and without a Mathlib
cache it would compile Mathlib.

### Kernel replay

`build_local.py --replay` runs `leanchecker -v` of the same toolchain, one module per call, in
the same sandbox, imports trusted. Results (`REPLAY.md`): the 29 modules that are not
TauCeti's and the 377 TauCeti modules compiled here, all rc 0. One TauCeti module made
`leanchecker` crash at the first call because the tool also picked up its sub-module; replayed
alone, it passes. Not done: `leanchecker --fresh` (imports replayed too); a replay of the
`.olean` files written by `lake build` (the replay is on those of route 1); a replay of the
TauCeti modules that were already compiled, and of Mathlib.

### Other checks

Run after the last source change: `python3 dualscale/ci/audit_lean.py` on `Niemeier/` (passed,
9 files, no open target) and on `../lean/DualScale` (passed, 103 files; the 22 open targets it
counts are older files of the repository, none of them used here); the mathesis gate, report
only, on `Niemeier/` and on `../lean/DualScale/Elenchus/Autoresearch` (all checks pass);
`python3 dualscale/ci/validate_refs.py` (passed). Under the main toolchain (Lean v4.34.0-rc2),
`lake build` of `TauDerivative` and `TauStabilisation` in `../lean`, which recompiles the two
files whose comments changed and everything that imports them: rc 0, no new warning.

Sources read on 2026-12-25: TauCeti at `d91980bd`; FrustratedOptimality at `c4df5a5` (the files
used are identical in the working tree used by `build_local.py`).
