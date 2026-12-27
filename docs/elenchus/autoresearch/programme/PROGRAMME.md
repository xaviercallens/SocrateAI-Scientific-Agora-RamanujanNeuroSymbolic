# Programme: statements proposed as a continuation of four of Ramanujan's themes

Written by an AI agent on 2026-12-27. No human review. Nothing here is a novelty claim, and nothing here is a
"new mathematics": it is a list of precise statements that can be proved or refuted, each with the evidence
available today and with what I expect a specialist to say about it. Two of the three main statements are
probably classical in substance; I say so where I think so.

None of these statements is frozen. Under `../program.md` a statement gets an id and a frozen file before its
first certified run. The explorations quoted below have already looked at the data, so a later test has to use
points that the explorations did not touch.

Tiers: A = Lean kernel, B = certified or exact computation, L = literature, C = conjecture, X = floating or
uncontrolled multiprecision exploration.

A pasted text that presents five "principles" of a new mathematics is taken apart, one principle at a time, in
[PRINCIPLES.md](PRINCIPLES.md): the precise statements behind each principle, their standing, what is wrong as
written, and the open statements (those of this programme, plus a few short Lean tasks).

## Summary

| | statement | evidence today | what I expect | next step |
|---|---|---|---|---|
| P1 | The tail of H87 and H88 is a Mordell integral and the formula for ψ₁ closes exactly with φ₀ and φ₁ | X: 8 points to 124 digits; f64 probe in Rust at 9 points, 3 controls fail | classical: the main term is the transformation of Zwegers' thesis, Proposition 4.13 (read); the form of the correction term in Watson or Gordon and McIntosh was not read | compare the correction term with the sources; then a certified run on fresh points |
| P2a | The even coefficients forced by the law of H61 are polynomials with integer coefficients in the odd ones, in every degree | A in every degree since the revision of 2026-12-27 (`OddDeterminationChecks.O2`, compiled by its producer and read by nobody else); before that, A to degree 8 and B (exact) to degree 18 | the dependence is known over a field; integrality not found in the one source read | a reading by a human or by a second model family; a closed formula |
| P2b | The coefficient of d₁^(2n−3) d₃ in d₂ₙ is the Genocchi number G₂ₙ₋₂ | B (exact) for n = 2..9; a written proof for every n, read by nobody | a short consequence of the linearised law; no source searched | have the proof read; Lean |
| P3a | Every n > 137 outside the classes 0 and 8 modulo 16 is a sum of at most seven squares of Loeschian numbers | B: exact sieve to 10⁹ (Rust) | open here; no source found in the earlier searches | a proof, or a larger sieve |
| P3b | For x² + xy + cy² with c ≥ 11, the number of squares of norms needed is exactly 19 | A for the lower bound; L for the upper bound (g(4) = 19) | a remark, true given the literature theorem | write it in the notes; nothing to test |
| P4 | Three statements already written as `Prop` in Lean and not proved | B or L, see section 4 | classical or certified | Lean |
| P5 | Niemeier zeta functions and the table of η⁴⁶ | B, see section 5 | open here | Lean, or a structural proof |

## 1. P1: the tail is a Mordell integral, and the formula closes

Notation. ψ₁(q) = Σ q^(n(n+1)/2) (−q; q)ₙ, φ₀(q) = Σ q^(n²) (−q; q²)ₙ, φ₁(q) = Σ q^((n+1)²) (−q; q²)ₙ are three
of Ramanujan's fifth-order mock theta functions. For t > 0 put p = e^(−π²/t), w = (t/15)^(1/2),

    M(t) = (2/(5 − √5))^(1/2) (π/t)^(1/2) exp(π²/(60t) + 11t/60),
    J(t) = π^(−1/2) ∫ e^(−x²) cosh(3wx) / (2cosh(10wx) − 1) dx      (over the real line).

**Statement P1.** For every t > 0,

    ψ₁(e^(−t)) = M(t) [ φ₀(−p²) + ((√5 − 1)/2) p^(−4/5) φ₁(−p²) ] − e^(11t/60) J(t).

How it was found. H88 says that the tail T of M − G, G = ψ₁(e^(−t)), has the coefficients of
cosh(3y)/(2cosh(10y) − 1). Since ∫ e^(−x²) x^(2k) dx = π^(1/2) (2k)!/(4^k k!), the series
e^(11t/60) Σ g_k (t/60)^k/k! of H88 is term by term the expansion of e^(11t/60) J(t). So I compared M − G with
e^(11t/60) J(t) itself and looked at what was left: the difference is M p^(6/5) ((√5 − 1)/2 + p^(4/5) −
p^(14/5) − ((√5 − 1)/2) p⁶ + ...), and these are the first terms of 1 − φ₀(−p²) and of
−((√5 − 1)/2) p^(−4/5) φ₁(−p²).

Evidence, all of it exploratory.
- `explore_mordell.py` to `explore_mordell4.py`: the successive exponents 6/5, 2, 4, 36/5 and the constants in
  front, with 130-digit decimals.
- `explore_mordell5.py`, output `explore_mordell5_output.txt`: the two sides at t = 64, 32, 16, 8, 4, 2, 1, 1/2. The
  largest difference is 9.1 × 10⁻¹²⁵. At t = 64 one has p² = 0.73, so about thirty terms of φ₀ and of φ₁ count at that precision.
  The trapezoid rule has no certified error bound here; its expected error is e^(−330).
- `dualscale/rust/elenchus_checks/src/bin/mordell_probe.rs`, output `PROBE_OUTPUT.jsonl`: the same comparison
  in double precision at nine points; largest gap 1.1 × 10⁻¹⁵ relative to the sizes of the terms; three
  controls ((√5 + 1)/2 for (√5 − 1)/2, cosh(wx) for cosh(3wx), +p² for −p²) break it.

What I expect. Transformation laws of this shape for the fifth-order functions go back to Watson
(`Watson1937` in the bibliography) and are written with Mordell integrals by Gordon and McIntosh (Ramanujan
J. 7, 2003, and the survey `GordonMcIntosh2012`). I could not read any of the three in this session: two
searches returned the references and not the formulas. The kernel may be written differently there. Until
somebody compares, P1 is "found by computation, very probably classical", and **H88 should be read the same
way: its generating function is the kernel of a Mordell integral, so its novelty is probably nil.**

What was read afterwards (27 Dec 2026, through a tool that returns pages of the arXiv PDF). The main term of P1
**is** the classical transformation under τ → −1/τ. In Zwegers' thesis (`Zwegers2002`, Proposition 4.13 and the
definition of the vector F₅,₂ before it) the second component 2q^(11/60) ψ₁(q) is sent to
√(−iτ) · (2/√5) · (√2 sin(2π/5) · q^(−1/240) φ₀(−q^(1/2)) + √2 sin(π/5) · q^(−49/240) φ₁(−q^(1/2))), up to the
non-holomorphic part. With e^(−t) for the first nome one gets q = p⁴ for the second, and then, by a computation
of mine (checked in floating point, not in Lean): the constant is (2/(5 − √5))^(1/2) (π/t)^(1/2), the ratio of the
two entries is sin(π/5)/sin(2π/5) = (√5 − 1)/2, and the exponents are p^(−1/60) and p^(−1/60) · p^(−4/5). These
are the constant, the ratio and the exponents of P1, which the exploration had found by fitting. The thesis does
not write the correction term for the fifth order ("We omit this"); its Remark 4.7 says that such a term can be
given with Mordell's integral. So what is still owed is only the comparison of J(t) with the correction term as
Watson or Gordon and McIntosh write it. Since cosh(3y) cosh(5y)/cosh(15y) = (cosh 8y + cosh 2y)/(2 cosh 15y), J is
a sum of two integrals of Mordell's type, which is what the two terms of the non-holomorphic part in the thesis
suggest; I did not carry out that identification.

What P1 gives if it is the classical formula.
- H87 and H88 become corollaries (Watson's lemma applied to J), valid for all t and to all orders. The two
  runs then count as an independent numerical check of a classical formula, found without knowing it.
- The error of the asymptotic formula M(t) for ψ₁ is known exactly: the divergent series T(t), plus terms of
  size M p^(6/5).

What remains to do, in order.
1. Read Watson 1937 or Gordon and McIntosh 2003 for the correction term; write the change of variables that turns their kernel into
   cosh(3y) cosh(5y) / cosh(15y) (the identity 2cosh(10y) − 1 = cosh(15y)/cosh(5y) is in `H88Checks.lean`).
2. If it is there: set H88 to `known` in a new round, with the reference. If the formula differs, P1 becomes a
   hypothesis of its own.
3. A certified run on fresh points (draft, not frozen): at t = 3, 5, 1/3 and 1/5, both sides enclosed by
   interval arithmetic, the integral with an explicit bound for the trapezoid rule (the kernel is analytic in
   the strip |Im x| < π/(30w)), difference enclosed in an interval that contains 0 and is narrower than
   10⁻⁶⁰. Controls: the three of the Rust probe.
4. Lean. Done: the kernel identity, the recurrence of the g_k for k < 9, the nine values of c_k
   (`H88Checks.lean`). Not done: the recurrence for every k as an identity of power series; the expansion of
   J (Gaussian moments are in Mathlib; a statement of Watson's lemma is not); the formula itself, far away.

## 2. P2: the tower of the involution of H61

H61 says that the series D(u) attached to the zeros of Ramanujan's entire Rogers-Ramanujan function satisfies
D(u) D(−u/D(u)) = 1. Proved in Lean for every commutative ring (`H61Coefficients.lean`):

- the law holds if and only if φ(u) = −u/D(u) satisfies φ(φ(u)) = u (`law_involution`, `involution_law`);
- D = 1 − yu satisfies it for every y (`affine_branch`);
- if 2 is not a zero divisor, the law forces d₂ = 0, d₄ = −d₁d₃, d₆ = −2d₁d₅ − d₃² + d₁³d₃ and
  d₈ = −3d₁d₇ − 3d₃d₅ + 5d₁³d₅ + 6d₁²d₃² − 3d₁⁵d₃ (`coeff_tower`), where D = 1 + Σ d_k u^k.

`involution_tower.py` (output `involution_tower_output.txt`) continues the computation exactly to degree 18.

**Statement P2a (integrality).** For every n ≥ 1 there is a polynomial E₂ₙ with integer coefficients in d₁, d₃,
..., d₂ₙ₋₁ such that the law forces d₂ₙ = E₂ₙ in every commutative ring where 2 is not a zero divisor.
Checked for n ≤ 9: the division by 2 is exact each time; E₁₈ has 45 monomials, the largest coefficient is
3318870.

Revision of 2026-12-27, after this programme was written: P2a is proved in Lean, in every degree
(`OddDeterminationChecks.O2`, in `dualscale/lean/DualScale/Elenchus/Autoresearch/`; see section 3 of
[PRINCIPLES.md](PRINCIPLES.md) and its table "Closed by the revision"). The proof does not divide by 2: it builds,
over ℤ[x₀, x₁, …], a solution of the law whose odd coefficients are the variables. It was compiled by its producer
and read by nobody else.

**Statement P2b (Genocchi numbers).** The coefficient of d₁^(2n−3) d₃ in E₂ₙ is the Genocchi number G₂ₙ₋₂,
where 2t/(e^t + 1) = Σ G_n t^n/n! (so G₂, G₄, ... = −1, 1, −3, 17, −155, 2073, −38227, 929569). Checked for
n = 2..9. The coefficient of d₁ d₂ₙ₋₁ is −(n − 1), checked on the same range.

Written proof of P2b (this session; read by nobody else; it is the proposition "Genocchi numbers" of the
article in `../paper_round8/`). Write D = 1 + au + ε δ(u) and keep the terms of first order in ε. With
φ₀(u) = −u/(1 + au) the law becomes

    δ(u) + (1 + au) δ(−u/(1 + au)) = 0.

At an even order N the coefficient of δ_N in this equation is 2, so the even coefficients of δ are determined
by the odd ones. Take a = 1 and δ with odd part u³. The Genocchi numbers satisfy
Σ_k C(n, k) G_k + G_n = 2[n = 1], which for γ(u) = Σ G_n u^n reads
γ(u/(1 − u))/(1 − u) + γ(u) = 2u. Since γ(u) = u + γ_e(u) with γ_e even, replacing u by −u and multiplying
by u² gives exactly the linearised equation for δ(u) = u³ + u² γ_e(u). The coefficient of d₁ d₂ₙ₋₁ comes from
the same equation at order 2n with odd part u^(2n−1). The step from the linearised equation to the
coefficient of E₂ₙ uses that E₂ₙ is isobaric and that the odd coefficients are free over the rationals (see
the prior art below; since the revision of 2026-12-27 the freeness is in Lean, over every commutative ring:
`OddDetermination.exists_law_with_odd_coeffs`; that E₂ₙ is isobaric is not in Lean). The script checks the linearised equation modulo u¹⁹ with Genocchi numbers computed
from Bernoulli numbers, independently of this argument.

Prior art. That an involution with linear term −u is determined by half of its coefficients is known: A.
Schreiber, "On the power series of involutory functions" (arXiv 2308.02865, Enumer. Combin. Appl. 4:2, 2024)
proves it over a field of characteristic zero with partial Bell polynomials. As read for me by an agent from
the HTML version, that paper takes the other half as free, uses the exponential normalisation (where
denominators appear), and does not discuss integrality nor involutions of the form −u/D(u). I searched
nothing else. The inverse series of a formal group law over the integers is an integral involution of this
kind, so P2a is plausibly a known fact in that language.

**Question P2c (not tested).** Over the rationals φ is the inverse of the formal group law
F(u, v) = h⁻¹(h(u) + h(v)) with h(u) = (u − φ(u))/2 = (u/2)(1 + 1/D(u)). For the series D of H61, are the
coefficients of F in ℤ[[q]], or in ℤ[1/2][[q]]? A yes would give the zeros of the Rogers-Ramanujan function a
group law; a no costs one exact computation.

## 3. P3: sums of squares of norms

H76: the numbers that need at least 8 squares of Loeschian numbers (a² + ab + b²) are 16^j m with
m ≡ 8 (mod 16), m = 121 or m = 137, and only 137 needs 9.

**Statement P3a (the seven-squares hypothesis).** Every n > 137 with n ≢ 0, 8 (mod 16) is a sum of at most
seven squares of Loeschian numbers.

- In Lean, `H76.lean` proves the descent from 16n to n and that the three families need 8, and
  `eight_suffice_of_seven_eventually` (`ThreeTierChecks.lean`) proves that P3a and a finite check give
  "every n other than 137 is a sum of 8". For n outside the classes 0 and 8, P3a is the converse itself.
- The Rust program checks P3a exactly for n ≤ 10⁹ (and H76 on the same range): no violation; see
  `dualscale/rust/elenchus_checks/README.md`.
- Nothing proves it. It is the single open point between H76 and a theorem.

**Remark P3b (c ≥ 11).** For the form a² + ab + cb² with c ≥ 11 (this covers the discriminants −43, −67 and
−163), the norms below 9 are 0, 1 and 4 (`small_norms`, `ThreeTierChecks2.lean`), so the squares of norms
below 81 are 0, 1 and 16, and 79 needs 19 of them (`seventy_nine`). Every fourth power is the square of a
norm. So the number needed is exactly 19, **given** the theorem that every integer is a sum of 19 fourth
powers (Balasubramanian, Deshouillers and Dress; see `DeshouillersDress1993`), which is not formalised. For
odd c the classes modulo 16 are those of `norm_sq_mod_sixteen`; for even c that lemma is false
(`even_c_control`).

Not computed: the analogue of H76 for c = 2, 3, 5 (discriminants −7, −11, −19). A sieve like the Rust one
would give the exceptional sets; I have no prediction to offer, so there is no statement yet.

## 4. P4: three statements written in Lean and not proved

`IntuitionOpen.lean` states them as `Prop`, with definitions that the kernel has checked for type and that
were tested on small cases.

| `Prop` | what it says | standing | what a proof needs |
|---|---|---|---|
| `JacobiSixSigned` | the coefficients of the alternating theta series of ℤ⁶ are given by Jacobi's divisor formula | classical (Jacobi); checked by `decide` for n ≤ 12, by H83 for n ≤ 2000, by the Rust program for n ≤ 10⁶ | Jacobi's six-square theorem, absent from Mathlib |
| `HoneycombInequality`, `KagomeInequality` | H84 and H85 for every p in (0, 1) | certified by interval arithmetic given Poisson summation for the hexagonal lattice | Poisson summation for a lattice of rank 2, absent from Mathlib in that form |
| `MordellEntrySeven`, `MordellEntryEight` | entries (7) and (8) of page 9 of the lost notebook, as the ledger reads them (candidate I09) | the reading has status `NOT_CHECKED`; the tenth-order identities of the lost notebook are proved in the literature (`Choi1999` and the following papers), and I have not compared the two | the theory of Mordell integrals; the same tools as P1 |

P1 and the two Mordell entries need the same missing piece: a Lean development of
∫ e^(−ax²) cosh(bx)/cosh(cx) dx. That is the most useful single thing to formalise next.

## 5. P5: Niemeier zeta functions and η⁴⁶

- H71 is in Lean (a real zero in an explicit unit interval for the 21 lattices with h ≥ 4). H81 (exactly one
  zero in (9, 12)) and H78 (none in (0, 12) for h = 0, 2, 3) are certified by interval arithmetic and
  recomputed in floating point by the Rust program. In Lean they need explicit bounds for ζ′/ζ and for
  L(Δ, s) on (9, 12).
- H82: the rank of the table of η⁴⁶ is 8 on the doubled and on the tripled window. **Statement P5 (rank).**
  The rank is 8 on every window that contains the tripled one. I have no structural proof; a decomposition of
  η⁴⁶ into Hecke eigenforms would give an upper bound for the rank and should be tried first.

## 6. What this programme does not contain

- The narrative of the pasted texts ("three tiers", "anomaly ideal", "resurgent Ward identity", a single Euler
  product with zeros on the critical line): see `../../intuition/REVIEW_3.md` and `REVIEW_4.md`. The parts of
  it that are statements are in sections 2 and 3 above; the rest is not a statement.
- Any claim about physics.
- Any claim that a statement above is new. P1 and P2a are probably known; P2b and P3a I have not found, after
  a short search, which is weak evidence.

## Files

| file | content |
|---|---|
| `explore_mordell.py` ... `explore_mordell4.py` | successive explorations of the remainder M − G − e^(11t/60) J |
| `explore_mordell5.py`, `explore_mordell5_output.txt` | the two sides of P1 at eight points, 130-digit decimals |
| `involution_tower.py`, `involution_tower_output.txt` | E₂ to E₁₈, integrality, Genocchi coefficients, linearised law |
| `PRINCIPLES.md` | the five pasted principles and three rules of method, made precise; index in Lean: `Principles.lean` |
| `catalan_involution.py`, `catalan_involution_output.txt` | a solution of the law of H61 with d₃ ≠ 0 (exact, modulo u³⁰); it kills the mutant that drops d₃² from d₆; in Lean since the revision of 2026-12-27 (`CatalanInvolution.lean`) |
