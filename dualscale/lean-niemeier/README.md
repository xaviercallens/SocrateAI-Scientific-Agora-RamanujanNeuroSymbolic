# lean-niemeier: the formal τ meets the Leech lattice and the 23 Niemeier lattices with roots

Second Lake package, separate from `../lean` (Lean v4.34.0-rc2). It uses Lean v4.36.0 because
TauCeti needs it. The pin of `../lean` does not move, and no statement or proof of `../lean` is
changed for it (two comments there now point to results proved here).

**Status (2026-12-26): compiled and replayed through the kernel; read by AI agents only.**
Written by an AI (Claude Code) in two working sessions (2026-12-25 and the night that followed;
2026-12-26 for `Congruences`, `RealZeros`, `ComplexZero` and `RootSystems`, and later that day
for `RealZeroIntervals` and `LevelTwoTrace`).
No human has read the statements. The statements (not the proofs) of the first four files of
2026-12-26 were read by a second AI agent of another model, which wrote none of them
(`REVIEW_DEFINITIONS.md`, section 7); its nine remarks were applied the same day. The statements
and definitions of `RealZeroIntervals` and `LevelTwoTrace`, and the two written proofs
(`docs/elenchus/autoresearch/deep/H71.md`, `H62.md`), were read by a second AI agent that wrote
none of them and recomputed the arithmetic with its own exact scripts: no wrong or vacuous
statement; one rounded bound corrected in `H71.md`; the header of `RealZeroIntervals` reworded
("a real zero", not "the real zero": uniqueness is not proved). Its report is summarised in
`docs/elenchus/autoresearch/DISCOVERIES.md`, section (viii.2).
Two files were added on 2026-12-27, `RootDesign` and `RootDesignSpherical` (the roots of the 23
lattices as a spherical design). Their checks, and what a model of another family read of them,
are in `docs/elenchus/autoresearch/thread_tau_designs/README.md`; the paragraphs of this file dated
2026-12-25 and 2026-12-26 do not cover them.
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
| `../lean` | the integer `tau` (coefficients of `X ∏ (1 - Xⁿ)^24`), `IsNiemeierTheta`, the congruences; since 2026-12-27 the definition of a spherical design (`SphericalDesign.lean`, used by `RootDesignSpherical.lean` only) |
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

### `Niemeier/Congruences.lean` (`τ` modulo 27, 25, 49 and 125; added 2026-12-26)

Same method as `Ramanujan.lean`: an identity between `q`-expansions in the ring generated by
`E₂, E₄, E₆` and the derivation `θ = q d/dq`, then a reduction of coefficients.

- `e10Identity`: `E₄ E₆ = 1 - 264 ∑ σ₉(n) qⁿ` (weight 10, by the Sturm bound of level one).
- `tau_mod540`: `540 ∣ τ(n) - n² σ₇(n)` for every `n`; `tau_mod27`: the same modulo 27.
  Controls: `neg_ctrl_1080` and `neg_ctrl_81` (both moduli fail at `n = 2`).
- `tau_mod175`, `tau_mod25`, `tau_mod1050`: `τ(n) ≡ n σ₉(n)` modulo 175, 25 and 1050, for every
  `n`. Control: `neg_ctrl_2100`.
- `tau_mod49`: `49 ∣ τ(n) - n σ₉(n)` when `n ≡ 3, 5, 6 (mod 7)` (the non-residues). Controls:
  `neg_ctrl_49` (it fails at `n = 2`, a residue) and `neg_ctrl_343` (on the non-residues the
  modulus 343 fails at `n = 3`).
- `tau_mod125`: `125 ∣ τ(n) - 5 n² σ₇(n) + 4 n σ₉(n)` when `5 ∤ n`. Controls: `neg_ctrl_625`
  (the modulus 625 fails at `n = 2`) and `neg_ctrl_125_five` (the hypothesis `5 ∤ n` cannot be
  dropped: the congruence fails at `n = 5`).

Each control is a concrete non-divisibility at one `n`; it refutes the perturbed statement it
names and nothing more. That 540 and 1050 are the largest moduli valid for every `n` follows
from the two differences at `n = 2`, which are exactly `-540` and `-1050`.

Not in this file: any congruence modulo a power of 2 (elsewhere in the repository: the factor 4
of `τ(n) ≡ n² σ₁(n) (mod 36)`, and `8 ∣ τ(2n)`, `TauDerivative.tau_even` of `../lean`);
`3⁴` and higher, in particular `3⁶` and `3⁷`; the classical forms `n⁻³⁰ σ₇₁(n)` modulo `5³` and
`n⁻⁶¹⁰ σ₁₂₃₁(n)` modulo `3⁶`, `3⁷` (experiment H72: they hold for `n ≤ 20000`, and they agree
there with the Lean forms modulo 125 and modulo 27; a computation, not a proof); the classes
`n ≡ 0, 1, 2, 4 (mod 7)` modulo `7²`, where `τ(n) ≡ n σ₉(n) (mod 49)` fails (first at
`n = 7, 8, 2, 4`; `n = 2` is the Lean control, the three others an exact computation); the rule
modulo 23 on the residues (the non-residue case, `23 ∣ τ(n)`, is `TauCongruences.tau_mod23` of
`../lean`).

### `Niemeier/RealZeros.lean` (a real zero in `(9, 12)` for 21 of the 23 lattices; added 2026-12-26)

`zExt h s = (65520/691) ζ(s) ζ(s - 11) + (24 h - 65520/691) L(Δ, s)`, with Mathlib's
`riemannZeta`. It is analytic on `{Re s > 7, s ≠ 12}` (`analyticOnNhd_zExt`) and equals the
Dirichlet series of the lattice for `Re s > 12` (`niemeier_LSeries_eq_zExt`), so it is the
analytic continuation of `Z_N` to that region.

- `norm_LSeries_tau_sub_one_le_of_nine`: `‖L(Δ, s) - 1‖ ≤ 3/5` for `Re s ≥ 9`.
- `zExt_nine_pos` (`h ≥ 4`) and `zExt_nine_neg` (`h ≤ 3`): the sign of `zExt h 9`, which is
  `(24 h - 65520/691) L(Δ, 9)` because `ζ(-2) = 0`.
- `zExt_real_zero`: for `h ≥ 4` there is a real `x` with `9 < x < 12` and `zExt h x = 0`
  (the sign at 9 against the pole at 12, intermediate value theorem).
- `niemeier_real_zero`: the same for `zExt h` with `h` the Coxeter number of a row, `h ≥ 4`.
  This statement mentions the row only through that number; the link with the lattice is
  `niemeier_LSeries_eq_zExt`. The statement that carries the lattice is
  `niemeier_any_continuation_real_zero`: ANY function analytic on `{Re s > 7, s ≠ 12}` that
  equals the Dirichlet series of the lattice for `Re s > 12` has a real zero in `(9, 12)`
  (identity theorem), so the result does not depend on the formula chosen for `zExt`.
- `card_coxeter_ge_four`: 21 rows have `h ≥ 4`. The two others are `A₁²⁴` (`h = 2`) and `A₂¹²`
  (`h = 3`); for them, and for the Leech lattice, no real zero is proved or disproved.

Not proved: uniqueness of the real zero. The finer location found by experiment H71 (`(9, 10)`
for `h = 4`, `(10, 11)` for `h = 5`, `(11, 12)` for `h ≥ 6`) is proved in
`RealZeroIntervals.lean`, below.

### `Niemeier/ComplexZero.lean` (two certified zeros of `A₁²⁴`, `Re s > 12`; added 2026-12-26)

The certificate machinery of FrustratedOptimality (`ZeroCert`, Euler-Maclaurin ball
arithmetic, a Newton-Kantorovich test, checked by `decide +kernel`) applied to
`zH cox s = Z_Λ(s) + 24 · cox · L(Δ, s)`. No `native_decide`.

- `zero_of_certH`: a certificate accepted by `certOKH cox` gives a closed disk inside
  `Re s > 12` that contains exactly one zero of `zH cox`. `niemeier_zero_of_cert`: existence
  and uniqueness of the zero in that disk for the Dirichlet series of a row; `cert_disk_re`:
  the disk lies in `Re s > 12` (a separate statement; it matters because Mathlib's `LSeries` is
  0 where the series does not converge).
- `certA1_ok`, `a1_zero`, `a1_disk_re`, `a1_zero_box`: the series of `A₁²⁴` has exactly one
  zero in the closed disk of centre `12.366224027679 + 14.008192766625 i` and radius `10⁻⁶`,
  and the disk lies in `Re s > 12`; `12.366222 < Re s < 12.366226`,
  `14.008191 < Im s < 14.008194`.
- `certA1High_ok`, `a1_zero_high`, `a1_high_disk_re`, `a1_zero_high_box`: exactly one zero in
  the closed disk of centre `12.100399082433666 + 168.991008299453984 i` and radius `10⁻⁷`,
  inside `Re s > 12`; `12.1003989 < Re s < 12.1003993`, `168.9910081 < Im s < 168.9910085`.
  This is the zero that a floating-point scan had reported near `12.1004 + 168.991 i`.
- "Exactly one zero" is a statement about points: the multiplicity of the zero is not in any
  of these statements. The statements are about the `LSeries` of the representation numbers
  of TauCeti's lattice directly, not about the auxiliary `zH 2`.
- `a1_zero_not_shared`: a zero of the series of `A₁²⁴` with `Re s > 12` is not a zero of the
  Leech series nor of the series of any row with `h ≠ 2`.

So `niemeier_zero_iff` and `niemeier_no_common_zero` of `Zeros.lean` are not about an empty
set for `h = 2`. Not proved: any zero with `Re s > 12` for a row other than `A₁²⁴` (in
particular none for `A₂¹²`); any non-real zero with `Re s ≤ 12`; the number of zeros of `A₁²⁴`
in any region larger than the two disks. (The coefficients are real, so the complex conjugates
of the two zeros are zeros too; Lean does not state it. The two zeros are therefore not "the
only ones" in `Re s > 12`.)

### `Niemeier/RootSystems.lean` (the 23 root systems by enumeration; added 2026-12-26)

Step 2 of the classical proof of Niemeier's theorem, and only that step.

- `shape`: a valid simply-laced Dynkin type `t` with `numRoots t = rank t · h` is `A_{h-1}`,
  `D_{h/2+1}` (`h` even, `h ≥ 6`), `E₆` (`h = 12`), `E₇` (`h = 18`) or `E₈` (`h = 30`).
- `components_classification`: a multiset of simply-laced components of total rank 24 in which
  every component has `numRoots = rank · h`, for one `h`, is the multiset of components of a
  row of TauCeti's table, with Coxeter number `h`.
- `row_rank_coxeter`: every row satisfies these two conditions. `components_iff`: the two
  conditions hold if and only if the multiset is that of a row. `existsUnique_row`: the row is
  unique. `ncard_root_systems`: there are exactly 23 such multisets.
- `not_row_a23_a1`: control, `A₂₃ A₁` has rank 24 and is not a row.
- Reading: TauCeti's `numRoots` is a table of formulas on type labels (`n(n+1)` for `A_n`,
  `2n(n-1)` for `D_n`, 72, 126, 240), not a count of the roots of a root system. The statements
  are about multisets of labels; they are about root systems through these classical formulas
  and through `|Φ| = rank · h` for an irreducible root system. Components: `A_n` (`n ≥ 1`),
  `D_n` (`n ≥ 4`), `E₆`, `E₇`, `E₈`.

**What this does not prove.** Nothing in this file is about a lattice. Missing, and not
formalised anywhere in this package or in TauCeti: (1) Venkov's lemma, that the roots of an even
unimodular lattice of rank 24 are empty or of full rank with all components of the same Coxeter
number (it needs theta series with a harmonic polynomial of degree 2 and the absence of cusp
forms of weight 14); (3) the uniqueness of the lattice with a given root system (glue codes;
for `A₁²⁴` the uniqueness of the Golay code) and the uniqueness of the Leech lattice (Conway).
Completeness of the table of 24 therefore still rests on the hypothesis `AtMost 24` of
`Complete.lean`. Experiment H70 checks the content of (1) on explicit roots, outside Lean.
Since 2026-12-27 `RootDesign.lean` (below) has the algebraic half of (1) for orthogonal sums of
root lattices: the sum over the roots is a multiple of the form exactly when all components
have one Coxeter number. The analytic half of (1), and the fact that the roots of a lattice
form such a sum, are still missing.

### `Niemeier/RealZeroIntervals.lean` (one unit interval that contains a real zero; hypothesis H71; added 2026-12-26)

Written proof: `docs/elenchus/autoresearch/deep/H71.md`. `zExt` is the function of
`RealZeros.lean`.

- `riemannZeta_neg_one_eq`, `riemannZeta_neg_three_eq`: `ζ(-1) = -1/12`, `ζ(-3) = 1/120`.
  `riemannZeta_nat_re_bounds`: `1 ≤ ζ(k) ≤ 1 + 2^{-(k-2)}` for a natural `k ≥ 3`.
- `zExt_eight_re`, `zExt_ten_re`, `zExt_eleven_re`: the values at 8, 10, 11 as
  `(546/691) ζ(8) + c L(Δ, 8)`, `-(5460/691) ζ(10) + c L(Δ, 10)`,
  `-(32760/691) ζ(11) + c L(Δ, 11)`, with `c = 24 h - 65520/691`.
- `LSeries_tau_eleven_re`, `LSeries_tau_eight_re`: lower bounds for `L(Δ, 11)` and `L(Δ, 8)`
  from the first two terms and the Hecke bound on the tail.
- `zExt_ten_neg_iff`: for every natural `h`, `zExt h 10 < 0` if and only if `h ≤ 4`.
  `zExt_eleven_neg_iff`: `zExt h 11 < 0` if and only if `h ≤ 5`. (Real parts; `zExt h` is real
  on the real axis, `zExt_ofReal_im` of `RealZeros.lean`.)
- `zExt_four_real_zero`: a real zero in `(9, 10)` for `h = 4`. `zExt_five_real_zero`: in
  `(10, 11)` for `h = 5`. `zExt_ge_six_real_zero`: in `(11, 12)` for every `h ≥ 6`.
- `zExt_neg_of_le_three`: for `h ≤ 3` the values at 8, 9, 10 and 11 are negative.
- `niemeier_real_zero_interval`: the three cases for the Coxeter number of a row.
  `niemeier_any_continuation_real_zero_interval`: the same for ANY function analytic on
  `{Re s > 7, s ≠ 12}` that equals the Dirichlet series of the lattice for `Re s > 12`.
- `card_coxeter_eq_four`, `card_coxeter_eq_five`, `card_coxeter_ge_six`: 1, 1 and 19 rows.

Not proved: uniqueness of the zero in its interval; the absence of other real zeros in
`(7, 12)`; a real zero or its absence for `h = 0, 2, 3` (four negative values prove nothing);
anything for `Re s ≤ 7`.

### `Niemeier/LevelTwoTrace.lean` (level-2 trace identities; hypothesis H62; added 2026-12-26)

Written proof: `docs/elenchus/autoresearch/deep/H62.md`. This file is about power series only;
it uses no lattice. It is in this package because Ramanujan's differential equations as
identities of integer power series (`ram_P`, `ram_Q`, `ram_R`) are in `Congruences.lean`.

`V f = f(x²)`, `U f = ∑ a_{2n} xⁿ`, `phi = 2·V(E₂) - E₂` in `ℤ⟦X⟧`.

- `coeff_phi`: for `n ≥ 1` the coefficient of `xⁿ` in `phi` is 24 times the sum of the odd
  divisors of `n`.
- `level_two_relations`: `E₆ = 4 φ³ - 3 E₄ φ`, `4 E₄(x²) = 5 φ² - E₄`,
  `2 E₆(x²) = 3 E₄(x²) φ - φ³`. Proof: the three differences satisfy a linear differential
  system (`ode_A`, `ode_B`, `ode_C`) whose only solution with two given vanishing coefficients
  is zero (`ode_unique`).
- `roots_vieta`: `-1/φ(x²)`, `2/φ(x)`, `2/φ(-x)`, read in `x = y²`, are three distinct roots of
  `E₆(y²) z³ - 3 E₄(y²) z² + 4`; `vieta_cubic` gives their sum and their second symmetric
  function.
- `trace_identity`: for every `k`, `E₆^k · Tr k = G k`, where
  `Tr k = (-1)^k φ^{-k} + 2^{k+1} U(φ^{-k})` and `G 0 = 3`, `G 1 = 3 E₄`, `G 2 = 9 E₄²`,
  `G (k+3) = 3 E₄ · G (k+2) - 4 E₆² · G k`. `trace_coeff`: for every `k` and `n`,
  `(-1)^k [xⁿ] φ^{-k} + 2^{k+1} [x^{2n}] φ^{-k} = [xⁿ] (G k · E₆^{-k})`, with `invPhi` and
  `invE6` the inverses of `φ` and `E₆` in `ℤ⟦X⟧` (both have constant term 1).
- `h62_i`, `h62_ii`: the two identities of H62 for `k = 1, 2`, for every `n`:
  `3 [xⁿ](E₄/E₆) + [xⁿ](1/φ) = 4 [x^{2n}](1/φ)` and
  `9 [xⁿ](E₄²/E₆²) = [xⁿ](1/φ²) + 8 [x^{2n}](1/φ²)`. `G_three` … `G_six`: the closed forms
  `27 E₄³ - 12 E₆²`, `81 E₄⁴ - 48 E₄ E₆²`, `243 E₄⁵ - 180 E₄² E₆²`,
  `729 E₄⁶ - 648 E₄³ E₆² + 48 E₆⁴`; with `trace_coeff` this is part (iii) of H62.
- `neg_ctrl_i`: control, the identity for `k = 1` with 2 in place of 4 fails (already at
  `n = 0`).

Not proved: that `phi` is a modular form for `Γ₀(2)`, and the reading of `Tr` as a trace from
`Γ₀(2)` to level 1. Not a novelty claim; the literature was not read.

### `Niemeier/Audit.lean`

One `#print axioms` line for each of the 169 theorems printed by the fourteen files above.
`AXIOMS.txt` is its output.

### `Niemeier/RootDesign.lean`, `Niemeier/RootDesignSpherical.lean` (the roots of the 23 lattices as a spherical design; added 2026-12-27)

The whole line from the congruence modulo 691 to these two files, the proofs in words, the
checks and what is missing: `docs/elenchus/autoresearch/thread_tau_designs/README.md`. A root is a
vector of norm 2; `h` is the Coxeter number of a row and `N` its lattice.

`RootDesign.lean` (lattices and bilinear forms over `ℚ`; no real space):

- `card_mul_rootForm`: for a symmetric non-degenerate bilinear form `B` over `ℚ` and a finite set
  `S` of vectors with `B(v, v) = 2` in a space of
  dimension `n`, closed under its reflections, that holds a basis whose vectors are pairwise at
  0 or -1 with a connected graph: `n ∑_{v ∈ S} B(v, x) B(v, y) = 2 |S| B(x, y)`.
- `rank_mul_rootSum_rootLattice`: for TauCeti's root lattice of a valid simply laced type,
  `rank · rootSum = 2 · numRoots · form`, where `rootSum L x y` is the sum of `(v, x)(v, y)`
  over the roots `v` of `L`.
- `rootSum_sumRootLattice_iff`: for a list of components, the root sum of the orthogonal sum of
  their root lattices is a multiple of the form if and only if all components have one Coxeter
  number. `rootSum_sumRootLattice_iff_row`: with total rank 24, if and only if the list is that
  of a row of the table (through `components_iff` of `RootSystems.lean`).
- `rootSum_lattice`: for each row, `rootSum N = 2h · form`. `tau_mul_rootSum_lattice`: for
  every `m` (both sides vanish at `m = 0`), `12 τ(m) · rootSum N = (r_N(2m) - r_Λ(2m)) · form`.

`RootDesignSpherical.lean` (the same in a real Euclidean space, with `IsSphericalDesign` of
`../lean`):

- `unitRoots L hL φ`: the finite set of the `φ(v)/√2`, `v` a root of the positive definite
  lattice `L`, for a `ℤ`-linear map `φ` from the lattice to a Euclidean space. The statements
  ask that `φ` keeps the scalar product ("a realisation").
- `isSphericalDesign_three_unitRoots`: for a positive definite lattice that has a root and
  whose root sum is a multiple of the form, in a realisation that spans the space, the unit
  roots are a spherical 3-design. `not_isSphericalDesign_four_unitRoots`: in a space of
  dimension 10 or more the unit roots of a positive definite integral lattice are not a
  4-design.
- `niemeier_isSphericalDesign_three`, `niemeier_not_isSphericalDesign_four`,
  `niemeier_isSphericalDesign_iff`: for each row, in every such realisation that spans, the unit
  roots are a `t`-design exactly for `t ≤ 3`. `niemeier_exists_design`: a realisation exists.
- `tau_to_root_design`: the congruence modulo 691, the divisibility by 65520, the relation
  between the theta series, the number of roots, the two design statements and the product of
  the two sides, in one statement.

Reading. The design property is proved from the root systems, row by row; no modular form is
used. The last part of `tau_to_root_design` is the conjunction of two facts proved separately:
it does not derive the design from `τ`. Venkov's argument, which gives the identity of
`rootSum_lattice` for every even unimodular lattice of rank 24 from the absence of cusp forms of
weight 14, is not formalised.

`Niemeier/RootDesignAudit.lean` holds one `#print axioms` line for each theorem and lemma of the
two files; it is written by `dualscale/ci/root_design_audit.py`, and `ROOT_DESIGN_AXIOMS.txt` is
its output. `Audit.lean` and `AXIOMS.txt` are unchanged and do not list these two files.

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
- For `ComplexZero.lean`: the general certificate checker `LeechZeroGen` of FrustratedOptimality
  (its `lean/` directory), compiled here from a copy with three added `set_option` lines (see
  "compat"), and the two `decide +kernel` evaluations, which the kernel replays.
- For `RootDesign.lean` and `RootDesignSpherical.lean`: the definitions `IsSphericalDesign`,
  `polyFun`, `sphereMean` of `../lean` (`SphericalDesign.lean`), and the definitions of the two
  files: `rootReflection`, `rootSet`, `rootSum`, `DiagramConnected`, `sumRootLattice`,
  `unitRoots`. `ROOT_DESIGN_AXIOMS.txt` lists their axioms.

## What is NOT proved

- **Completeness of the table of 24** (Niemeier's classification). `Complete.lean` proves it
  only from the hypothesis `AtMost 24`. `RootSystems.lean` proves the enumeration step (23
  root systems) and nothing else: Venkov's lemma and the uniqueness of the lattice for each
  root system are not formalised (since 2026-12-27 `RootDesign.lean` has the algebraic half of
  Venkov's lemma for orthogonal sums of root lattices, and not the analytic half). An earlier
  version of this file also said that
  nothing proves the 23 lattices distinct: that was wrong. TauCeti proves that the 24 rows are
  pairwise non-isometric, and `Shells.lean` restates it.
- That the root system of a row is, as an abstract root system, the one in its name; and the
  uniqueness of the lattice with a given root system.
- A bound on the number of roots of a general even unimodular lattice of rank 24 without the
  hypothesis `AtMost 24`: this is why `int_representationNumber_pos` carries `r_L(2) ≤ 2623`.
- About zeros (state of 2026-12-26): a real zero in `(9, 12)` is proved for the 21 rows with
  `h ≥ 4` (in `(9, 10)` for `h = 4`, `(10, 11)` for `h = 5`, `(11, 12)` for `h ≥ 6`), and two
  zeros with `Re s > 12` for `A₁²⁴`. Not proved: any zero for `A₂¹²`; a real
  zero for `A₁²⁴` or for the Leech lattice; any non-real zero with `Re s ≤ 12`; uniqueness or
  counts of zeros in any region beyond the certified disks; a non-vanishing region for
  `L(Δ, s)` better than `Re s ≥ 9` (`LSeries_tau_ne_zero_of_nine`).
- Congruences for `τ` modulo `2¹¹`. For powers of 2 the repository only has the factor 4 of 36
  for every `n`, and `8 ∣ τ(2n)` (`TauDerivative.tau_even` of `../lean`). Also not proved:
  anything modulo `3⁴` or higher (`3⁶`, `3⁷`); the classical form modulo `5³` in terms of
  `σ₇₁`, and any form for `5 ∣ n`; anything modulo `7²` for `n ≡ 0, 1, 2, 4 (mod 7)`, where
  `τ(n) ≡ n σ₉(n)` fails; the rule modulo 23 on the residues (the non-residue case is
  `TauCongruences.tau_mod23` of `../lean`). Proved on 2026-12-26: 27, 25, 49 on the
  non-residues, 125 for `5 ∤ n` (`Congruences.lean`).

## Related results in FrustratedOptimality (added 2026-12-30)

[SocrateAI-Scientific-FrustratedOptimality](https://github.com/xaviercallens/SocrateAI-Scientific-FrustratedOptimality)
studies the same series `Z_N` outside Lean, by hand proofs and Arb certificates. Nothing in this section is proved in Lean.

- `experiments/F9_frontier/H1/RESULT.md` (2026-12-14): certified brackets for `σ* = sup Re ρ` over the zeros with `Re s > 12`,
  for every Coxeter number `h`. `σ* = 12.5690747…` for `A₁²⁴` and `12.1941267…` for `A₂¹²`; between 12.002 and 12.035 for `h ≥ 4`.
  In particular each of the 23 series, `A₂¹²` included, has zeros with `Re s > 12`; that argument locates none of them.
- `experiments/NIEMEIER_SUP/` (2026-12-30): recomputes the two values, adds that `σ*` is not attained for `h = 2, 3`, and certifies
  in Arb a zero of `A₁²⁴` near `12.494304 + 231499.0508 i`, to the right of the two zeros of `ComplexZero.lean`.

Read both before opening a new task on the zeros of these series.

## compat

`compat/DualScale/Elenchus/Autoresearch/JacobiCube.lean` is a copy of the file of `../lean` with
four proof-only edits, needed because the constant `Polynomial.coeff` is no longer accepted in
function position by the newer Mathlib. No statement changes. The exact difference is
`compat.patch`. The other files of `../lean` named in `lakefile.toml` compile unchanged under
Lean v4.36.0: nine until 2026-12-26, and `SphericalDesign.lean` since 2026-12-27.

The files of FrustratedOptimality that need repairs are taken from that repository's own
`lean-m5/compat`.

One more copy, added on 2026-12-26: `compat/FrustratedOptimality/LeechZeroGen.lean`. The
original is `lean/FrustratedOptimality/LeechZeroGen.lean` of FrustratedOptimality (identical at
the pinned commit `c4df5a5` and in the working tree used here); it is not part of that
repository's `lean-m5` package and does not compile as it is under Lean v4.36.0 (a timeout and
two recursion-depth errors). The copy adds three lines and changes nothing else:
`set_option maxHeartbeats 1600000 in` before `emMain_eqN`, and `set_option maxRecDepth 20000 in`
before `norm_value_leG` and before `slope_dataG`. No statement changes. The difference is in
`compat.patch`.

## Build

Two routes were run on 2026-12-25 and again on 2026-12-26 after the four new files. Neither downloads anything.
Both were run again on 2026-12-27 for `RootDesign`, `RootDesignSpherical` and their audit file;
what ran and its numbers are in `docs/elenchus/autoresearch/thread_tau_designs/RESULTS.md` (sections "The
chain of modules" and "The second route"), and the results below are those of the earlier dates.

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

Result: every module rc 0. `AXIOMS.txt`: 169 names (75 on 2026-12-25, 129 in the morning of
2026-12-26), standard axioms only; one of them (`row_components`, proved by `rfl`) depends on
no axiom. Warnings: two linter
warnings in `Tau691Corollaries.lean` of `../lean` (line 101) under Lean v4.36.0; none in the
`Niemeier` files. Times of the four files of 2026-12-26, last run: `Congruences` 36 s,
`RealZeros` 33 s, `ComplexZero` 156 s (the two `decide +kernel` evaluations), `RootSystems`
117 s; the copy of `LeechZeroGen` 218 s. The two files added later that day:
`RealZeroIntervals` 40 s (last run, after its header was reworded), `LevelTwoTrace` 29 s, no warning.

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
| `lake build`, 2026-12-26, after the four new files and the review corrections | 0 | about 6 min 40 s (from the time stamps of the logs) | 19586 jobs; compiled `Congruences`, `RealZeros`, `RootSystems`, `ComplexZero`, `Audit` and the copy `FrustratedOptimality.LeechZeroGen` of the library `DualScaleCompat` |
| `lake build`, 2026-12-26 (later), after `RealZeroIntervals` and `LevelTwoTrace` | 0 | 2 min 55 s | 19590 jobs; compiled `LevelTwoTrace` (97 s), `RealZeroIntervals` (108 s) and `Audit` (21 s) |
| `lake build`, 2026-12-26 (last), after the header of `RealZeroIntervals` was reworded | 0 | 1 min 30 s | 19590 jobs; compiled `RealZeroIntervals` (45 s) and `Audit` (17 s) |

No error. Warnings: 102 lines of Lake's notice that a file without a `module` header imports
Mathlib; one unused variable in `compat/.../JacobiCube.lean` (line 214); the two linter lines of
`Tau691Corollaries.lean` already seen in route 1. Every `#print axioms` line printed during the
build (155, counting those of FrustratedOptimality's files) lists `propext`,
`Classical.choice`, `Quot.sound` and nothing else. In the run of 2026-12-26: no error; the same
warnings, plus Lake's notice for the Mathlib import of `RealZeros.lean`; 263 `#print axioms`
lines, 261 with the three standard axioms and 2 with none. In the two later runs of 2026-12-26:
no error; the same warnings, plus Lake's notice for the Mathlib import of `LevelTwoTrace.lean`;
343 `#print axioms` entries, 341 with the three standard axioms and 2 with none. After the
last run, `python3 lake_local.py lean Niemeier/Audit.lean` printed 169 entries, identical to
`AXIOMS.txt` (`check_axioms.py`: pass).

**Not run:** `lake build` on a fresh clone with network access, which fetches TauCeti, Mathlib
and FrustratedOptimality from GitHub. What was checked instead, through the GitHub API on
2026-12-25: the three pinned commits exist in the three repositories, the three repositories
are public, and `c4df5a5` is the head of `main` of FrustratedOptimality and contains `lean-m5`.
The manifest pins the same commits as the checkouts used here, so a networked build should
resolve to the same sources; that build itself has not been tested, and without a Mathlib
cache it would compile Mathlib.

### CI (`.github/workflows/lean_niemeier.yml`, added 2026-12-26)

One job, on pull requests and pushes to `main` that touch this package, `../lean/DualScale/Elenchus`
or the workflow file, and on manual dispatch: `lake exe cache get`, `lake build`, then
`lake lean Niemeier/Audit.lean` compared with `AXIOMS.txt` by `check_axioms.py`, and
`audit_lean.py` on `Niemeier/`. The build of TauCeti, `lean-m5` and this package is kept in the
Actions cache, keyed by `lean-toolchain` and `lake-manifest.json`.

**This workflow had not run when this was written.** It is the networked route described as
"Not run" above. Tested here: `check_axioms.py` on the output of
`python3 lake_local.py lean Niemeier/Audit.lean` (pass, 169 entries, identical to the ledger),
on the log of `lake build` (pass) and on six altered copies (a `sorryAx`, a custom axiom in an
entry printed on several lines, a missing entry, a new entry, two entries swapped, an empty
file: all rejected); the syntax of the workflow file. Not tested: `lake exe cache get` for the
pinned Mathlib commit; time, memory and disk on a GitHub runner; the restore of a build from the
Actions cache.

**First run, 2026-12-26, after the paragraph above was written.** Pull request #13, run
51957673105, GitHub-hosted runner: every step succeeded; the job took 23 min 35 s. Lines of its
log: `Build completed successfully (19590 jobs).`; `PASS: 169 entries, identical to the ledger;
168 with no axiom other than propext, Classical.choice, Quot.sound; 1 with no axiom`;
`Audit passed on 15 file(s).` So `lake exe cache get` works for the pinned Mathlib commit and the
job fits in a hosted runner. Still not tested: the restore of a build from the Actions cache
(a first run has no saved build); memory and disk were sufficient and were not measured.

**`check_axioms.py` was rewritten three times on 2026-12-26 (after the run above), each time
after a verifier of another model family had read it, and tightened once more after a fourth
reading.** First look, at commit `3a4377e`: (1) an entry whose name holds a prime (`'foo''`) was
not read at all, so a `sorryAx` there passed. No audited name has a prime, so the 169 entries of
the ledger were all read; the hole was for a future entry. (2) When the input is a build log, an
entry printed by a file other than `Niemeier/Audit.lean` was dropped before its axioms were looked
at; in CI the separate step that searches the build log for "sorry" covered `sorryAx` there, and
no other non-standard axiom. Second look, at the first correction: an empty list `[]`, an empty
place between two commas, text after the closing bracket and two kinds of entries cut in the
middle still passed, and the controls of that version still passed on a copy of the script that
allowed every custom axiom except `sorryAx`. Third look, at the second correction (which searched
for lines that look like an entry): a cut entry followed by another entry on its line, a list with
empty lines and a warning for `sorry` printed on two lines still passed, clean build logs were
refused, and nine altered copies of the script written by the verifier were seen by no case of
the controls. Fourth look, at the third version (described next): verdict `PASS WITH NOTES`, no
error. Against the real ledger the only bad inputs that passed held no entry (a status line with
digits of another script, a carriage return at the very end of the file); with an altered ledger,
a carriage return inside a comment and odd names between guillemets passed; ten altered copies of
the script written by the verifier were seen by no case.

The script now works the other way round. Every line of the output and of the ledger must be
part of an entry exactly as Lean prints it, an empty line, a status line of `build_local.py` or,
in the ledger, a comment; a line that is none of these is a failure. It no longer reads a build
log: the sentence above about the log of `lake build` describes the first version, and the step
of the workflow that searches the build log for "sorry" is a separate one. After the fourth look
the rules were tightened without a change of design (a carriage return only right before a line
feed, no control character in a name, ASCII digits in status lines, a clean failure on a file
that is not UTF-8) and controls were added; no second family has read these last changes. The
grammar of an entry and what the script does not do are in its docstring. `test_check_axioms.py`
holds cases (an output, a ledger, the verdict, the words of the message) and altered copies of
the script, each of which must be caught by at least one case; it prints their numbers. The
altered copies are examples: they do not show that every rule is tested. The workflow runs these
controls first.

The workflow ran with these changes on commit `9af16db` (run 51991368280, GitHub-hosted runner,
26 December 2026): every step succeeded, the controls first, in 5 min 34 s; the build was restored
from the cache of an earlier run. The workflow gives the script the standard output of
`lake lean Niemeier/Audit.lean`. In one local run with the pinned toolchain and in that hosted
run, Lake wrote its own messages and the messages of the other files to the standard error, and
the standard output held the entries only (`producer_checks/raw/lake_streams.txt` and
`producer_checks/raw/ci_run_51991368280.txt` in the folder named below). If anything else reached
the standard output (a message of Lake, or a warning of `Audit.lean` itself, which Lean prints on
the standard output), the step would fail and name the lines. The reports of the verifier and the
producer's checks: `docs/elenchus/autoresearch/verification/round5/`.

**2026-12-27.** Two steps were added for the two files of the root designs:
`python3 dualscale/ci/root_design_audit.py --check`, and `lake lean Niemeier/RootDesignAudit.lean`
compared with `ROOT_DESIGN_AXIOMS.txt` by `check_axioms.py`. The workflow had not run on a hosted
runner with these two steps when this was written. The same commands were run offline, through
`lake_local.py` (`docs/elenchus/autoresearch/thread_tau_designs/lake_route.py`).

`lake env lean Niemeier/Audit.lean` does not work in this package: the module
`FrustratedOptimality.LeechZeroGen` of the library `DualScaleCompat` is then looked up in the
build directory of `lean-m5`. `lake lean Niemeier/Audit.lean` works.

### Kernel replay

`build_local.py --replay` runs `leanchecker -v` of the same toolchain, one module per call, in
the same sandbox, imports trusted. Results (`REPLAY.md`): the 36 modules that are not
TauCeti's (the 29 of 2026-12-25, and on 2026-12-26 `Congruences`, `RealZeros`, `ComplexZero`,
`RootSystems`, the copy of `LeechZeroGen`, `RealZeroIntervals`, `LevelTwoTrace`, and `Audit`
again) and the 377 TauCeti modules
compiled here, all rc 0. The replay of `ComplexZero` (114 s) makes the kernel evaluate the two
certificates again. One TauCeti module made
`leanchecker` crash at the first call because the tool also picked up its sub-module; replayed
alone, it passes. Not done: `leanchecker --fresh` (imports replayed too); a replay of the
`.olean` files written by `lake build` (the replay is on those of route 1); a replay of the
TauCeti modules that were already compiled, and of Mathlib.

On 2026-12-27 `SphericalDesign` (of `../lean`), `RootDesign` and `RootDesignSpherical` were
replayed the same way; the lines are in `docs/elenchus/autoresearch/thread_tau_designs/RESULTS.md`, and
`REPLAY.md` does not list them.

### Other checks

Run after the last source change of 2026-12-26: `python3 dualscale/ci/audit_lean.py` on
`Niemeier/` (passed, 15 files, no open target); the mathesis gate, report only, on `Niemeier/`
(15 files, axiom hygiene and vacuity pass); `python3 dualscale/ci/validate_refs.py` (passed).
Run on 2026-12-25 and not again since (nothing there changed): `audit_lean.py` on
`../lean/DualScale` (passed, 103 files; the 22 open targets it counts are older files of the
repository, none of them used here) and the mathesis gate on
`../lean/DualScale/Elenchus/Autoresearch` (all checks pass). Under the main toolchain (Lean v4.34.0-rc2),
`lake build` of `TauDerivative` and `TauStabilisation` in `../lean`, which recompiles the two
files whose comments changed and everything that imports them: rc 0, no new warning.

Run on 2026-12-27 with the three new files: `python3 dualscale/ci/audit_lean.py` on `Niemeier/`
(the step `static_audit` of `docs/elenchus/autoresearch/thread_tau_designs/RESULTS.md`).

Sources read on 2026-12-25: TauCeti at `d91980bd`; FrustratedOptimality at `c4df5a5` (the files
used are identical in the working tree used by `build_local.py`).
