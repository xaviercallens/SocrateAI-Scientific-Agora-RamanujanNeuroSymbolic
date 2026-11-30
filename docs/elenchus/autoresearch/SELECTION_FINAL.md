# Final selection: 8 round-2 hypotheses -> 5 Lean 4 targets

Status: written by an AI agent from `results/H04,H06,H07,H10,H11,H12,H14,H21.json` and `deep/*.md`
(plus the scratch files `deep/H04,H11,H12,H21_scratch.lean`). No human review. I did not recompute
anything; scores and verdicts are those recorded in the result files. "Known" means found in the
sources the round-2 agents searched, not an independent verification of the literature. A finite
agreement is evidence, never a proof. Nothing here is claimed new: the prior is that almost everything
is known (Kim 2008, Swinnerton-Dyer 1973, Kiming-Olsson 1992, Waldherr, Miezaki-Waldherr, quintuple
product literature). Lean targets are chosen for formal value (an exact, kernel-checked statement), not
for novelty. Mathlib facts below were checked by grep in `dualscale/lean/.lake/packages/mathlib`:
present = `Pentagonal.pentagonalSeries`, `PowerSeries.expand`, `legendreSym`, `ZMod.euler_criterion`,
`Nat.Prime.sum_divisors`, `SumFourSquares` (Lagrange existence only); absent = Jacobi triple/quintuple
product, Jacobi four-square count r4 = 8 sigma, Jacobi eta^3 identity, Jacobi forms, Sturm bounds.

## 1. The 8 and the verdicts

| id | statement (round 2 form) | status after round 2 | correct? | real Lean theorem? | Mathlib-feasible | verdict |
|---|---|---|---|---|---|---|
| H06 | coeff of q^(l n+b) in prod(1-q^m)^(-k) = 0 mod l, k = -3 mod l, 8b+1 = 0 mod l | known (Kiming-Olsson 1992, corollary of Jacobi), full hand proof, 48142 cases 0 failures | yes, proved on paper | yes: general theorem for all odd l, all j | yes, conditional on eta^3 (R1 hypothesis) | **SELECT** |
| H07 | pbar(n) = 8 sigma(n) mod 128 for n = 7 mod 8 (prime form 64/0 by N mod 16) | known (corollary of Kim 2008), hand proof, 750000 cases to 6e6, 0 failures | yes, proved on paper | yes: general theorem for all n | conditional on Jacobi r4 = 8 sigma; mod-8 steps fully elementary | **SELECT** |
| H21 | tau(n) = n^a sigma_b(n) mod l has no solution, l in 11..31 | false as an hypothesis, i.e. the negative result is true; known (Swinnerton-Dyer) | yes (refutation is exact) | yes: finite but nontrivial, kernel witness at n = 2,3,4 for all 7 primes and ALL (a,b) | yes, already compiled for l = 11, 13 (`decide +kernel`) | **SELECT** |
| H04 | for prime m >= 5, a = +-2b, f = (q^a,q^(m-a);q^m)/(q^b,q^(m-b);q^m): c(n) = sum eps p((n-E)/m); trivial zeros finite; Z(m) = (m^3+2m+3)/6 | original false; corrected structure follows from quintuple product, closed form Z(m) tested to m = 103, finiteness of ALL zeros unproven | yes for the corrected parts, rule R and Z(m) are observations | yes for the coefficient formula and trivial-zero finiteness (conditional on the quintuple product as an R1 hypothesis); Z(m) only as finite check | partly (scratch compiled, finite) | **SELECT** (conditional + finite) |
| H14 | K3 c(D): (a) 5 \| D => 5 \| c(D); (b)-(d) 3- and 2-adic laws | keep, (a) hand-proved modulo heat identity and Ramanujan identity, (b)-(d) finite only | (a) yes modulo standard facts | (a) conditional on two explicit identities | hard: 2-4 weeks, no Jacobi forms | **SELECT (riskiest, has weaker fallback)** |
| H12 | omega(q) coefficients: l \| c(n) on Legendre classes, l = 5 (Waldherr), 7, 11 | keep, unproved, 600000 terms | evidence only | no general theorem feasible (mock modularity, Sturm bound absent) | finite `decide` only (kernel below n about 100) | reserve (finite exercise) |
| H10 | Mathieu moonshine h_n: p \| h_n on Legendre class -1, p in {3,5,7,11,23} | KNOWN (Miezaki 2012; Miezaki-Waldherr; Kokyuroku 1872 read) | evidence for a known theorem | no (mock-modular mod p absent) | no | drop |
| H11 | Rademacher term count K_min(n) <= ceil((8 pi/13) sqrt n / ln n) | inconclusive: no violation, ratio creeps to 0.969 at 1e8, uncertified model suggests it may fail near 1e15..1e20 | not established; may be false asymptotically | no (analytic, certified Bessel/Kloosterman, F = 0) | no | drop |

## 2. Why these five

Ranking rule: (i) correct (not falsified); (ii) a general theorem or a substantial finite-but-nontrivial
statement that is a genuine non-vacuous Lean theorem (R3); (iii) feasible with Mathlib plus the compiled
files in `dualscale/lean/DualScale/Elenchus/LostNotebook/` (`RogersRamanujan.lean`,
`PartitionMod5.lean`, `PartitionResidues.lean`, `MockThetaOrder5.lean`, ...); (iv) interest.

- H06: the only item with an elementary, complete proof of a statement valid for all primes l and all
  j. It is the best general theorem we can formalise; the only imported fact is the Jacobi eta^3 identity,
  carried as an explicit hypothesis (R1). Known result: formalisation value only.
- H07: general theorem, complete proof, most of it elementary and partly already compiled in scratch
  (mod-8 non-existence lemmas, sigma step). Conditional on Jacobi r4 = 8 sigma and the Mahlburg
  expansion (hypotheses). Known (Kim 2008 corollary).
- H21: the only target that can be proved unconditionally in the kernel for a whole family (7 primes x all
  exponent pairs). It is a negative control, which is exactly why it keeps the loop honest.
- H04: the only item that turns a falsified original into a precise, provable structural statement
  (coefficient formula and finiteness of trivial zeros) and a finite check of the observed Z(m). It
  covers a different subject (theta quotients) from H06/H07/H21.
- H14: widest interest (K3 elliptic genus, moonshine) and (a) has a proof sketch. It is selected as the
  fifth because H12 and H10 cannot give any general or substantial finite Lean theorem. Honest warning:
  this is the likeliest to end at its fallback.

Not selected: H12 (no non-trivial Lean content beyond `decide` on n < 100; kept as reserve), H10
(known theorem, same obstacle), H11 (unsettled, possibly false asymptotically, no formal route).
Reserve order if a target collapses: H12 finite exercise, then H16 (Eisenstein gcd bound, round 1 reserve).

## 3. The five, with exact Lean statements

Conventions for all: R1 no `axiom`; conditional theorems take the imported classical facts as
explicit hypotheses (and must use them, R3); R2 no `sorry` in repo files; no `native_decide`; use
`decide +kernel` and keep kernel work below about 60 s per lemma; serialise builds with
`flock /mnt/data/xdev-cache/tmp/lean.lock lake env lean`. Target directory
`dualscale/lean/DualScale/Elenchus/LostNotebook/` (one file per target). Statements are sketches
copied from the round-2 docs; names of Mathlib lemmas must be confirmed by the prover.

### 3.1 H06 (file `EtaPowerCongruence.lean`)

Statement (conditional on Jacobi; compiles with `sorry` in scratch `h06_stmt.lean`, not in repo):
```lean
def jacobiCube (R : Type*) [CommRing R] : PowerSeries R :=
  PowerSeries.mk fun n => ∑ m ∈ Finset.range (n+1),
    if m*(m+1)/2 = n then ((-1:R)^m * (2*m+1:R)) else 0

theorem H06_conditional (l : ℕ) [hl : Fact l.Prime] (hl2 : l ≠ 2) (j : ℕ) (hj : 0 < j)
    (hjl : 3 ≤ j*l) (E : PowerSeries (ZMod l))
    (hE0 : PowerSeries.constantCoeff E = 1) (hE3 : E^3 = jacobiCube (ZMod l))
    (hFrob : E^l = PowerSeries.expand l hl.out.ne_zero E)   -- or prove as a lemma, see below
    (b : ℕ) (hb : 8*b+1 ≡ 0 [MOD l]) (n : ℕ) :
    PowerSeries.coeff (l*n+b) ((E^(j*l-3))⁻¹) = 0
```
(`⁻¹` on `PowerSeries (ZMod l)` is the field-style inverse, fine with constant coefficient 1; or use
`invOfUnit`.) To make it non-vacuous, also add a lemma instantiating `E` with the genuine
`prod (1-X^(m+1))` via `Pentagonal.pentagonalSeries` and the three hypotheses.

Proof route: (1) lemma `E^l = expand l E` in char l (use `add_pow_char`, `map_expand`, or ring
homomorphism `frobenius` on coefficients: remove hFrob from the hypotheses); (2) `(E^(j l))⁻¹ =
expand l G`; (3) `coeff_mul` over `antidiagonal`, `coeff_expand_of_not_dvd` restricts to indices lt;
(4) for each term m(m+1)/2 + l t = l n + b gives (2m+1)^2 = 8b+1 = 0 in `ZMod l`, hence `(2m+1 : ZMod l) = 0`
(`pow_eq_zero_iff`), term zero. Companion lemma: classes c with `legendreSym l (8c+1) = -1` also vanish
(no m exists), matching the observed 623 of 1246.
Fallback (weaker, unconditional): fix l in {3,5,7,11,13} and k = l-3 or 2l-3, truncated product on `Int`
lists mod l for n <= 150, `decide +kernel`; labelled "finite check". Intermediate fallback: keep
hypotheses hE3 but state only j = 1.
Unconditional upgrade (weeks, only if time): Jacobi eta^3 via the Mathlib pentagonal machinery does not
exist; skip.

### 3.2 H07 (file `OverpartitionMod128.lean`)

Definitions (honest, no `True`): `pbar n := coeff n (∏ k ∈ range (n+1), (1+X^(k+1)) * (1-X^(k+1))⁻¹)`
over `PowerSeries ℤ` (truncation exact for coeff n), `r4 n := Nat.card {x : Fin 4 → ℤ // ∑ i, (x i)^2 = n}`,
`sigma1 n := ∑ d ∈ n.divisors, d`, `c k n` = number of ordered k-tuples of positive integers with square
sum n.
```lean
-- unconditional pieces (already compiled in scratch)
lemma no_three_sq_mod8 : ∀ a b c : ZMod 8, a^2 + b^2 + c^2 ≠ 7 := by decide
lemma no_x2_2y2_2z2_mod8 : ∀ x y z : ZMod 8, x^2 + 2*y^2 + 2*z^2 ≠ 7 := by decide
lemma eight_dvd_sigma (n : ℕ) (h : n % 8 = 7) : 8 ∣ sigma1 n   -- divisor pairing d <-> n/d

-- main conditional theorem
theorem H07_S2 (hMahlburg : ∀ n, n % 2 = 1 → (pbar n : ZMod 128) = -∑ k ∈ Finset.Icc 1 6, (-2)^k * c k n)
    (hJacobi4 : ∀ n, n % 2 = 1 → (r4 n : ℤ) = 8 * sigma1 n)
    (n : ℕ) (hn : n % 8 = 7) : (pbar n : ZMod 128) = 8 * sigma1 n

-- prime corollary
theorem H07_prime (N : ℕ) (hN : N.Prime) (h : N % 8 = 7) (H : <hypotheses of H07_S2>) :
    (pbar N : ZMod 128) = if N % 16 = 7 then 64 else 0
```
Proof route: c1=c2=c3=0 (reduce mod 8, `no_three_sq_mod8`); r4 = sum C(4,k) 2^k c_k gives 16 c4 = r4 = 8 sigma
(hJacobi4); c5 = 0 mod 4 (phi^4 = phi(q^2)^2 mod 4 via Frobenius in `ZMod 4`/`ZMod 2`, then
`no_x2_2y2_2z2_mod8`); c6 even (phi^6 = phi(q^2)^3 mod 2, n odd); combine to -8 sigma, then
`eight_dvd_sigma` and `omega`; prime form by `Nat.Prime.sum_divisors` (sigma N = N+1) and `omega`.
The Mahlburg expansion hypothesis is itself provable (1/theta_4 = sum (-2)^j x^j in `PowerSeries (ZMod 128)`,
terms j >= 7 vanish); doing this removes one hypothesis and is the stretch goal. Jacobi four squares stays a
hypothesis (absent from Mathlib; unconditional 2-4 weeks).
Fallback: drop the power series entirely; state the purely arithmetic theorem "for all integers P, s, with
8 | s and P = -8 s mod 128, P = 8 s mod 128" plus the prime corollary and the two mod-8 lemmas (this is the
already compiled scratch content). Label: "arithmetic skeleton of the proof".

### 3.3 H21 (file `TauNoCongruence.lean`)

Definitions: `tauT n := coefficient n of q * prod_{k<=5}(1-q^k)^24` on `Int` lists (compiled in
`deep/H21_scratch.lean`; `tauT 1..4 = 1,-24,252,-1472` by `decide +kernel`). Bridge lemma (stretch): the list
computation equals `PowerSeries.coeff ℤ n (X * ∏ k ∈ range n, (1 - X^(k+1))^24)` for n <= 4 (the
truncation at degree 5 is exact for n <= 4), so the definition is the genuine Delta, not a shadow (R3).
```lean
def Cong (l a b n : ℕ) : Prop := (tauT n - (n:ℤ)^a * sigma b n) % l = 0   -- sigma b n = ∑ d^b

theorem H21_no_congruence (l : ℕ) (hl : l ∈ ({11,13,17,19,23,29,31} : Finset ℕ)) :
    ∀ a < l, ∀ b < 2*l, ¬ (Cong l a b 2 ∧ Cong l a b 3 ∧ Cong l a b 4)
```
Proof: `fin_cases`/`decide +kernel` per prime (about 30 s for l = 11, 13 already; expect more for 29, 31:
split by a). Stretch (unbounded exponents): theorem over all `a b : ℕ` via Fermat periodicity
(`n^a ≡ n^(a % (l-1))` for l not dividing n, and for d^b with b >= 1, period l-1), reducing to the bounded
statement; also add the positive control, i.e. `∀ n ∈ range 5, tauT n ≡ n * sigma 11 n [mod 691]`-type
checks are NOT to be used (691 needs tau up to n = 4 only for a pass, ok as a sanity lemma:
tau(n) = sigma_11(n) mod 691 for n in 1..4, plus l=2,3,5,7 controls) so the statement is shown to discriminate.
Optional second layer (pair-free Hecke argument): `p = 2`: `tau(4) = tau(2)^2 - 2^11` as a decide fact and
the squareness criterion mod l; only the finite 7-prime version is required.
Fallback: l in {11, 13} only (already compiled), with the three-value witness stated explicitly.
Label: a finite certificate for 7 primes, NOT a proof of Swinnerton-Dyer's theorem (all l).

### 3.4 H04 (file `QuintupleQuotientZeros.lean`)

Definitions over `PowerSeries ℤ`: for m, a, b let `f m a b := (∏_{k} (1-X^(m k+a))(1-X^(m k+m-a))) *
(∏_{k} (1-X^(m k+b))(1-X^(m k+m-b)))⁻¹` (truncated products, exact to the degree used) and
`lac m b : PowerSeries ℤ` the lacunary series sum_n (-1)^n [X^(m n(3n+1)/2 + 3nb + b) + X^(m n(3n+1)/2 - (3n+1)b + b)]
(sum over n in ℤ, via `Finset.Icc (-N) N`, with exponents >= 0).
```lean
-- conditional on the quintuple product identity (Watson 1929) in the specialised form
theorem H04_formula (m b : ℕ) [Fact m.Prime] (hm : 5 ≤ m) (hb : 0 < b) (hbm : b < m) (a : ℕ) (ha : a = 2*b % m ∨ a = m - 2*b % m)
    (hQP : f m a b * qPochhammer m = lac m b) (n : ℕ) :
    coeff n (f m a b) = ∑ E ∈ exps m b n, eps m b E * (Nat.partition_count ((n - E)/m))
theorem H04_trivial_zeros_finite (…same hypotheses…) :
    {n : ℕ | n < E1 m b (n % m)} .Finite ∧ ∀ n, n < E1 m b (n % m) → coeff n (f m a b) = 0
```
where `qPochhammer m := ∏ (1 - X^(m (k+1)))` and partition counts come from `1/qPochhammer` (use
the repo's partition files for p). Plus finite checks (`decide +kernel`, scratch `deep/H04_scratch.lean`
already compiled for m = 11, b = 5, class 6: c_j = 0 for j < 19, c_19 = -1, c_20 = 0, c_j != 0 for
21 <= j < 30, p monotone): `largest zero for m = 5,7,11,13 = 23, 60, 226, 371` as explicit lists
(only m = 5, 7, 11 are kernel-feasible; m = 13 needs about 400 coefficients, try `decide +kernel` with
sparse lists, else report as not done), together with the formula (m^3+2m+3)/6 as a numeric check
for those m. Note: all zeros being finite (no zero at large n) is NOT claimed and NOT provable here
(needs Rademacher asymptotics); say so in the file header.
Proof route: hQP -> `f = lac * (1/qPochhammer m)`; `coeff_mul` over `antidiagonal`; lac is supported on
exponents E; `coeff` of 1/qPochhammer m (X^m-expansion) vanishes off multiples of m and equals p(j) at
m j; trivial zero statement then holds because the sum is empty when n < first exponent of its class.
For prime m >= 5, exponents `m n(3n+1)/2 + 3nb + b` cover all residues mod m (needs
`ZMod m` invertibility of 3b, `Nat.Prime.coprime_iff_not_dvd`), so every class has an E1.
Fallback: finite checks only for m = 5, 7, 11 (zero sets exactly as in `results/H04.json`), with the
false original (m = 11, (a,b) = (1,5), zeros at 160, 171, 182, 193, 204) as a kernel-checked
counterexample (`coeff 160 = 0`). This counterexample alone is a valid, honest negative Lean result.

### 3.5 H14 (file `K3EllipticGenusMod5.lean`; riskiest)

```lean
-- c(D): coefficient table of 2 phi_{0,1} = X + Y type decomposition, as PowerSeries over LaurentPolynomial ℤ
def ClaimA (c : ℤ → ℤ) : Prop := ∀ D : ℤ, 0 < D → 5 ∣ D → 5 ∣ c D

theorem H14_a_conditional (X Y E2 E4 : PowerSeries (ZMod 5)) -- formal series, genuinely defined
    (hHeat1 : 6 • L X = -E2 * X - 5 • E4 * Y) (hHeat2 : 6 • L Y = -5 • E2 * Y - X)
    (hRamanujan : θ E2 = (E2^2 - E4) / 12) (hE4 : E4 = 1)  -- mod 5
    : L^4 X = X
```
(`L` = heat operator on the theta-coefficient decomposition; exact normalisations must be taken from
`deep/H14.md` section 3 and re-derived by the prover; mod 5, `6 = 1`, `12 = 2`, `5 = 0`, `E4 = 1`,
so hHeat1 becomes `L X = -E2 X`.) The statement must be refined by the prover before work starts; the
conclusion ties to ClaimA via the c(D) = coefficient extraction lemma. Proof route (mod-5 algebra,
hours): `ZMod 5` polynomial computation with `ring`/`decide`, as in Step 2 of the doc. Hypotheses
hHeat1/hHeat2/hRamanujan carry the hard parts (q-product identity and divisor-sum identity), each 1-3
weeks to prove, not in scope.
Fallback 1 (weaker, unconditional): finite statement, c(D) defined genuinely from the product formula
of Y and Weierstrass form for X on `Int` lists, `5 ∣ D → 5 ∣ c(D)` for D <= 100 by `decide +kernel`
(finite only, no general content; labelled so). Fallback 2: swap in H12 finite exercise
(`5 | c(27)`, `5 | c(35)` already compiled in `deep/H12_scratch.lean`, N = 60).
If the prover finds hHeat1 cannot be stated faithfully in Lean, escalate to T2 (math-statement
validity), do not weaken silently.

## 4. Order of work and escalation

1. H21 (hours, almost done), 2. H07 mod-8 skeleton plus conditional theorem, 3. H06 conditional,
4. H04 formula (conditional) and finite checks, 5. H14.
T1 may implement from this spec; T1 must escalate to T2 if a hypothesis cannot be stated faithfully,
if proof strategy changes, or if a certificate disagrees. Every file must pass `audit_lean.py` and
`mathesis_gate.py` (R1-R5) before any claim; results stay Tier B/C (known results, conditional) and are
never described as discoveries.

## 5. Caveats

- H11's ratio drifting toward 1 means its status is open; if anyone returns to it, certified interval
  arithmetic is required (no float evidence).
- H14 (a) rests on a heat identity "fitted exactly and checked to q^7, then standard"; it was not
  re-proved, and the mod-5 reduction was checked only by hand.
- The prime-form statement of H07 and the Z(m) formula of H04 were found after inspecting the data
  (hold-out tested only for m up to 103); both stay finite/conditional in Lean.
- Mathlib lemma names in the sketches are unverified; sketches may need adjustment to elaborate.

## 6. Adversarial review addendum (2026-11-30, AI reviewer, no human review)

- Scores: H06 corrected 6 -> 5 (V must be 0 for a known result); H14 corrected 6 -> 5 (N=0: (a) is a short corollary
  of known results per `deep/H14.md` section 4). H04 N=1 and H12 N=1/V=1 flagged as generous in their result files.
  Selection is unchanged because these five were chosen for formal value, not novelty.
- "Known" for H06 (Kiming-Olsson 1992), H07 (Kim 2008) and H21 (Swinnerton-Dyer) records what the round-2 agents
  report; the reviewer did not re-read those papers. For H07 the agent states Kim's paper was fetched and read.
- Section 3 sketches are superseded where the compiled files differ: files live in
  `dualscale/lean/DualScale/Elenchus/Autoresearch/H04,H06,H07,H14,H21.lean` (not `LostNotebook/`). H06 drops the
  unused hypotheses `l != 2` and `0 < j` and PROVES the Frobenius step instead of assuming it. H14 (a) is now formalised
  conditional on the heat identity and Ramanujan's E2 identity (two explicit hypotheses, not proved); the caveat in
  section 5 that the mod-5 algebra was checked only by hand is superseded for that algebra, not for the two identities.
- Reproduction by the reviewer: `h21_round2.py` (all 21 primes, 0 survivors, both tau algorithms agree, 15 s) and
  `round2/h04_r2_holdout.py` (Z(m) formula and rule R exact for m = 73..103, 10 s) reproduce. `h14_r2_heat.py` is NOT
  standalone: it needs `B500.json` written by `h14_r2_algo2.py` in the working directory.
- No file named REPORT.md existed in this directory at review time; `SELECTION_FINAL.md` and `LITERATURE_REVIEW.md`
  were reviewed in its place.
