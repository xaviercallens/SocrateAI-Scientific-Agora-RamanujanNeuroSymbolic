# Intuition candidates I01 to I10 (lost notebook → lattice physics, strings, de Sitter)

Frozen on 2026-12-26 at 14:53 UTC, **before** any program was run on these statements.
Written by an AI agent for the owner. No human has read this file.

## What this file is

Ten statements proposed "in intuition mode": each one is a guess, written down so that it can be tested later.
**None has been tested by a program.** Where a formula was derived by hand in the session that wrote this file,
the line says "by hand"; a hand derivation is not a check. Where a number was compared by hand with a decimal
printed in one of the repositories, the line says to how many digits.

- The ids I01 to I10 are not hypothesis ids of the autoresearch loop (`../autoresearch/program.md`). A candidate
  becomes a hypothesis `Hnn` only when it is copied, unchanged, into `../autoresearch/hypotheses/` and tested under
  the rules of that loop. A statement that has to be changed after a test gets a new id.
- No claim of novelty. For most candidates the expected outcome of a literature search is "known"; the last line
  of each candidate says what we expect.
- "Source" quotes the ledger of the lost notebook (`../lost_notebook/ledger/pNNN.json`) with its status:
  `VERIFIED_TO_N` means that the two sides agree to 60 power-series coefficients, which is not a proof;
  `NOT_CHECKED` means that no exact check exists.
- "Hook" names the place in one of the four repositories where the statement would be used. Nothing was written
  to those repositories. Their descriptions come from a read-only survey made by an AI agent on 2026-12-26.

Notation. ζ is Riemann's zeta function; L(s, χ₋₃) and L(s, χ₋₄) are the Dirichlet L-functions of the odd
characters modulo 3 and 4. a(q) = Σ q^(m²+mn+n²) over all integers m, n (the theta series of the triangular
lattice); b(q) = Σ ω^(m−n) q^(m²+mn+n²) with ω = e^(2πi/3); c(q) = Σ q^((m+1/3)²+(m+1/3)(n+1/3)+(n+1/3)²).
"Frustration index" is the quantity φ(L) = sup Re ρ − d/2 of the FrustratedOptimality repository, where ρ runs
over the zeros of the (possibly charged) Epstein zeta function of a lattice of rank d.

## Summary

| Id | Domain | One line | Source in the notebook |
|---|---|---|---|
| I01 | frustrated optimisation | the alternating-charge sums of Z², Z⁴, Z⁸ and of E₈ have frustration index exactly 0 | p117-01 |
| I02 | frustrated optimisation | the triangular lattice with three charges 1, ω, ω² has frustration index exactly 0 | p054-13, p047-01 |
| I03 | frustrated optimisation | the alternating-charge sum of Z⁶ has zeros to the right of Re s = 3 | p117-01 (pattern), by contrast |
| I04 | universal optimality | honeycomb against triangular lattice: 2a(p³) < a(p²) + a(p⁶) for 0 < p < 1 | p054-13, p047-01 |
| I05 | universal optimality | kagome against triangular lattice: 3a(p⁴) < 2a(p³) + a(p¹²) for 0 < p < 1 | p054-13 |
| I06 | universal optimality | closed forms for two constants of the physicist guide: π³ζ(3)/9 and 3Γ(1/3)³/(2^(7/3)π²) − 1 | p114-08, p103-08 |
| I07 | de Sitter window | on a square torus the mirror point of the twisted Casimir sum moves above α/π = 1/2 on the edge | p117-01 (through I01) |
| I08 | string theory | Ramanujan's cubic theta functions are the three characters of the A₂ torus; two formal identities carry its modular invariance | p054-13, p047-01 |
| I09 | string theory | one 2×2 matrix (the Lee–Yang S matrix) governs the constants of p127-04 and the Mordell integrals of p009-11, p009-12 | p127-04, p009-11, p009-12 |
| I10 | string theory | the tail 1 − 3t + 57t²/2 of p021-02 is a series of L-values at negative integers | p021-02 |

---

## I01. Alternating charges on Z², Z⁴, Z⁸ and on E₈: exactly critical

**Source.** p117-01, `VERIFIED_TO_N`: `15(1 - 2x + 2x^4 - 2x^9 + ..)^8 = -{ 1 + 240( 1^3 x/(1-x) + 2^3 x^2/(1-x^2) + .. ) } + 16{ 1 + 240( 1^3 x^2/(1-x^2) + 2^3 x^4/(1-x^4) + .. ) }`.

**Statement.** For d = 2, 4, 8 put Z_d(s) = Σ over x in Z^d, x ≠ 0, of (−1)^(x₁+…+x_d) |x|^(−2s). Then

- Z₂(s) = −4 (1 − 2^(1−s)) ζ(s) L(s, χ₋₄),
- Z₄(s) = −8 (1 − 2^(1−s)) (1 − 2^(2−s)) ζ(s) ζ(s−1),
- Z₈(s) = −16 (1 − 2^(4−s)) ζ(s) ζ(s−3).

Consequently each Z_d has the zeros s = d/2 + 2πik/ln 2 (k a non-zero integer), has no zero with Re s > d/2, and
its frustration index is exactly 0, with no hypothesis on ζ. The same holds for E₈ with charge +1 on the
sublattice D₈ and −1 on its other coset: Σ ε(x) (|x|²/2)^(−s) = Z₈(s).

**Where it comes from.** By hand: p117-01 gives the coefficient of xⁿ in θ₄⁸ as −16σ₃(n) + 256σ₃(n/2); the Dirichlet
series of σ₃ is ζ(s)ζ(s−3). The cases d = 2 and d = 4 follow in the same way from Jacobi's formulas for sums of two and
four squares. E₈: 2θ(D₈) − θ(E₈) equals θ₄⁸ when θ(D₈) = (7Q(x) + 8Q(x²))/15 (by hand; first coefficient 112 − 128 = −16).

**Test later.** Exact: compare the coefficients of θ₄^d (direct count of lattice points) with the divisor-sum formulas
for n < 400; exact count of E₈ vectors by coset for n < 40. Control that must fail: replace 16 by 15 in p117-01.
Then, separately, a certified evaluation of Z_d on Re s = d/2 + 0.1 (no zero) for |Im s| < 100.

**Kill.** One coefficient that differs, or one certified zero with Re s > d/2.

**Hook.** FrustratedOptimality, direction "which low-dimensional lattices have φ ≤ 0" and the charged sums of
`experiments/F47_cristaux_charges/`. It would give three charged examples where φ is known exactly.

**Expected status.** The three product formulas are almost certainly known (lattice sums in 2, 4, 8 dimensions were
tabulated in the 1970s). The reading "frustration index exactly 0" may be a remark and nothing more.

## I02. Three charges on the triangular lattice: exactly critical

**Source.** p054-13, `VERIFIED_TO_N`: `{ f^9(-x)/f^3(-x^3) + 27 x f^9(-x^3)/f^3(-x) }^(1/3) = psi^3(x)/psi(x^3) + 3x psi^3(x^3)/psi(x)` (the ledger notes: both sides are a(x), identification from memory). p047-01, `VERIFIED_TO_N`: the Lambert series of `f^3(-x^3)/f(-x)`.

**Statement.** B(s) = Σ over (m, n) ≠ (0, 0) of ω^(m−n) (m²+mn+n²)^(−s) equals −3 (1 − 3^(1−s)) ζ(s) L(s, χ₋₃).
Its zeros of largest real part are s = 1 + 2πik/ln 3, k ≠ 0; the frustration index is exactly 0; and
B(1) = −π ln 3 / √3.

**Where it comes from.** By hand, from b(q) = (3a(q³) − a(q))/2 (which follows from a(q) = a(q³) + 2c(q³) and
b(q) = a(q³) − c(q³), quoted from memory) and Σ r(n) n^(−s) = 6ζ(s)L(s, χ₋₃).

**Test later.** Exact: b(q) by direct count against (3a(q³) − a(q))/2 for n < 600. Control that must fail: χ₋₄ in place
of χ₋₃. Numerical: B(1) by summation over shells against −π ln 3/√3.

**Kill.** One coefficient that differs.

**Hook.** FrustratedOptimality: the triangular lattice cannot carry two alternating charges (it is the standard
example of geometric frustration) but carries three. `lean/Harmonic/Triangular.lean` already has the hypothesis
`eisenstein` on r(n).

**Expected status.** Known as a lattice sum. The link with the frustration index is ours.

## I03. Alternating charges on Z⁶: frustrated

**Source.** No entry of the notebook states it; it is the first case where the pattern of p117-01 breaks.

**Statement.** Z₆(s) = −16 (1 − 2^(3−s)) L(s, χ₋₄) ζ(s−2) + 4 (1 − 2^(1−s)) ζ(s) L(s−2, χ₋₄), and Z₆ has zeros with
Re s > 3. More precisely, near s_k = 3 + 2πik/ln 2 there is a zero s_k + δ_k with, to first order,
δ_k ≈ 3 ζ(s_k) L(s_k − 2, χ₋₄) / (16 ln 2 · L(s_k, χ₋₄) ζ(s_k − 2)), and Re δ_k > 0 for at least one k with |k| ≤ 20.

**Where it comes from.** By hand, from r₆(n) = 16 Σ χ₋₄(n/d) d² − 4 Σ χ₋₄(d) d². The first term alone would give zeros on
Re s = 3; the second term does not vanish there and moves them. The sign of Re δ_k is a guess: nothing forces all the
displacements to the left.

**Test later.** Exact check of the formula on coefficients (n < 400). Then a zero search near each s_k, |k| ≤ 20, with
interval arithmetic. Control that must fail: the same search for d = 8 must find the zeros on the line.

**Kill.** All zeros found have Re s ≤ 3, or the first-order formula is off by more than 0.2 at k = 1.

**Hook.** FrustratedOptimality: a charged cubic lattice whose frustration is positive and comes from a sum of two
Eisenstein series, without any cusp form.

**Expected status.** Unknown to us. The decomposition is classical.

## I04. Honeycomb against triangular lattice at equal density

**Source.** p054-13 and p047-01 (the functions a and c).

**Statement.** For every 0 < p < 1: 2 a(p³) < a(p²) + a(p⁶).

**Where it comes from.** By hand. The honeycomb configuration is the union of the triangular lattice and one translate;
each point sees the theta series a(q) + c(q) = (a(q) + a(q^(1/3)))/2. The triangular lattice of the same density has
theta series a(q^(1/2)). Universal optimality for Gaussian potentials says that the triangular lattice has the lower
energy; with q = p⁶ this is the inequality. The two sides agree at first order when p → 1 and the first terms give
6p³ < 3p² + 3p⁶ when p → 0.

**Test later.** Evaluate both sides in interval arithmetic on a grid of 10⁴ values of p, with an explicit bound on the
tails, and at p → 1 through the transformation formula of a. Control that must fail: the same test with the square
lattice in place of the triangular one on the left.

**Kill.** One value of p where the inequality fails.

**Hook.** triangular-universal-optimality-lean, goal D8 (uniqueness among periodic configurations): an explicit
two-point competitor whose deficit is a one-variable inequality between values of one function.

**Expected status.** A consequence of the Cohn–Kumar conjecture in the plane. Whether this special case has a
published proof is not known to us.

## I05. Kagome against triangular lattice at equal density

**Source.** p054-13 (the function a).

**Statement.** For every 0 < p < 1: 3 a(p⁴) < 2 a(p³) + a(p¹²).

**Where it comes from.** By hand. The kagome configuration is the triangular lattice at half scale with one sublattice
of index 4 removed; each point sees (2a(q^(1/4)) + a(q))/3. The triangular lattice of the same density has a(q^(1/3)).
Put q = p¹².

**Test later, kill, hook, expected status.** As for I04.

## I06. Closed forms for two constants of the physicist guide

**Source.** p114-08, `NOT_CHECKED`: `= (2 sqrt3)^3 e^(-(1/2) pi sqrt3) {(1 + e^(-pi sqrt3))(1 - e^(-2 pi sqrt3))(1 + e^(-3 pi sqrt3)) ...}^12` (ledger note: the statement E₆ = 24√3 η¹² at the cubic point). p103-08, `NOT_CHECKED`: the value of 1 − 24 Σ n q^(2n)/(1 − q^(2n)) at the points equivalent to ω.

**Statement.** In `docs/physicist_guide/numbers.tex` of triangular-universal-optimality-lean:

- `\LatRieszSix` = 4.141256547 is π³ ζ(3) / 9;
- `\LatRieszFour` = 5.7833593 is (3π²/4) L(2, χ₋₃);
- `\LatGaussOne` = 0.159595267 is 3 Γ(1/3)³ / (2^(7/3) π²) − 1.

**Where it comes from.** By hand, assuming the conventions that the numbers suggest (covolume 1, squared minimal
distance 2/√3, potentials r^(−s) and exp(−π α r²)). The first two follow from Σ r(n) n^(−s) = 6ζ(s)L(s, χ₋₃) and
L(3, χ₋₃) = 4π³/(81√3). The third was found by matching the printed decimal to 6 digits with a product of powers of 2
and 3; α = 1 is the self-dual point of the lattice, where a value in terms of Γ(1/3) is expected.
Compared by hand with the printed decimals: 6 digits each.

**Test later.** 30 digits with a multiprecision library, from the lattice sums themselves. Control that must fail:
2^(4/3) in place of 2^(7/3).

**Kill.** A difference at the tenth digit.

**Hook.** The table of numbers of the physicist guide; a Lean statement about a closed form is checkable where a
decimal is not.

**Expected status.** Known (values of Epstein zeta functions and of theta functions at a complex-multiplication point).

## I07. Twisted Casimir sums on a square torus

**Source.** p117-01 through I01 (case d = 2). The link with the notebook is indirect.

**Statement.** For C(α₁, α₂) = −Σ over (m, n) ≠ (0, 0) of cos(mα₁ + nα₂) / (m² + n²)²:

- C(0, 0) = −4 ζ(2) L(2, χ₋₄) < 0, C(π, π) = 2 ζ(2) L(2, χ₋₄) > 0, C(π, 0) = ζ(2) L(2, χ₋₄)/2 > 0;
- on the edge α₂ = 0 the function α ↦ C(α, 0) has exactly one zero, and it lies in π/2 < α < π;
- on the diagonal α₁ = α₂ the zero lies above the value α₀/π = 0.480670 of the one-dimensional sum.

**Where it comes from.** By hand. The three values follow from I01 with d = 2 and from θ₃θ₄(q) = θ₄²(q²). On the edge,
the terms with m = 0 are not twisted and add −2ζ(4); on the diagonal the terms with m + n = 0 are not twisted. Both push
the zero to larger twists than on a circle.

**Test later.** Evaluate C on a grid with Ewald summation and interval bounds; exact check of the three values.
Control that must fail: the one-dimensional sum must give back 0.480670.

**Kill.** A zero on the edge below π/2, or a second zero on the edge.

**Hook.** De Sitter window, experiment E3 ("double miroir"), which uses the one-dimensional sum −Σ cos(nα)/n⁴. This
candidate is outside the preregistered scope of that repository: it asks what happens when the circle is replaced by a
torus. It changes no preregistered statement.

**Expected status.** Unknown to us; elementary.

## I08. The cubic theta functions as characters of the A₂ torus

**Source.** p054-13 and p047-01, both `VERIFIED_TO_N`.

**Statement.** (i) a(q) = a(q³) + 2c(q³) and (ii) b(q) = a(q³) − c(q³) hold as identities of power series in q^(1/3),
and each can be proved by matching lattice points coset by coset, with no analysis. Together with a³ = b³ + c³ they are
the power-series content of the modular invariance of |a/η²|² + 2|c/(3η²)|², the partition function of two free bosons
on the A₂ torus.

**Where it comes from.** From memory: a/η² and c/(3η²) are the characters of the level-1 representations of the affine
algebra of type A₂. The proposal is a formalisation target, not a new identity.

**Test later.** Exact: (i) and (ii) for exponents < 600 by direct count. Then one Lean file in the style of
`dualscale/lean-niemeier/Niemeier/LevelTwoTrace.lean`. Control that must fail: (i) with the coefficient 3 in place of 2.

**Kill.** One coefficient that differs.

**Hook.** StringTheoryFormalization: its own audit says that no partition function is defined yet. This would be a
first statement about one, with a proof that needs only counting. The duality u ↦ 3/u of that repository would
exchange b and c.

**Expected status.** Known.

## I09. One matrix for p127-04 and for the Mordell integrals of page 9

**Source.** p127-04, `NOT_CHECKED`: `(B) = e^{pi^2/(15t) - t/60} / sqrt((5 - sqrt 5)/2) [*] + o(1) [+]`. p009-11 and p009-12, `NOT_CHECKED`: two integrals of e^(−πnx²) / (cosh(2πx/√5) + (1 ± √5)/4) expressed with φ and ψ at e^(−πn) and e^(−π/n); the ledger fixed two exponent signs by a numerical test.

**Statement.** Let S = (2/√5) [[−sin(π/5), sin(2π/5)], [sin(2π/5), sin(π/5)]]. (a) The constant of p127-04 is the entry
(2/√5) sin(2π/5) of S, and the companion series Σ q^(n²+n)/(q;q)_n has the constant (2/√5) sin(π/5). (b) The two
integrals J₊(n), J₋(n) of page 9 satisfy (J₊, J₋)(1/n) = √n · M · (J₊, J₋)(n) + (theta terms), where M is S up to the
order and the signs of its rows and columns. (c) Under (b) the exponent signs that the ledger chose numerically are the
only ones compatible with a transformation of order 2.

**Where it comes from.** (a) by hand: √(2/(5 − √5)) = (2/√5) sin(2π/5) = 0.850651. The constants of page 9 are
2 sin(π/5), 2 sin(2π/5), 2 cos(π/5), 2 cos(2π/5), and (1 ± √5)/4 = cos(π/5), cos(3π/5). (b) and (c) are guesses.

**Test later.** 40-digit quadrature of J± at n = 2, 3, 1/2, 1/3; solve for M; compare with the 8 signed arrangements
of S. Control that must fail: S with sin and cos exchanged.

**Kill.** No signed arrangement of S fits to 30 digits.

**Hook.** StringTheoryFormalization: the Lee–Yang model is the smallest example of a modular S matrix; the Mordell
integrals are the terms that complete a mock theta function, as in the counting functions of K3.

**Expected status.** (a) known. (b) probably known in the literature on fifth-order mock theta functions.

## I10. The tail of p021-02 as a series of L-values

**Source.** p021-02, `NOT_CHECKED`: `\sum_{n\ge0}q^{n(n+1)/2}(-q;q)_n = \frac{1}{\sqrt{(5-\sqrt5)/2}}\sqrt{\frac{\pi}{t}}\,e^{\frac{\pi^2}{60t}+\frac{11t}{60}} - \{1-3t+\frac{57t^2}{2}+O(t^3)\},\quad q=e^{-t}\to1`.

**Statement.** Write the tail as Σ c_k (−t)^k. Then k!·c_k = λ^k · L(−2k, χ) · κ for one real character χ of conductor
dividing 120, one rational λ and one rational κ, for every k ≥ 0.

**Where it comes from.** A guess by analogy: expansions at q → 1 of series of this kind are known to be generating
series of L-values at negative integers. The numbers 1, 3, 57 are the only data.

**Test later.** Compute c₃, …, c₁₀ exactly from the q-series (they are rational); compute L(−2k, χ) with generalised
Bernoulli numbers for every real character of conductor dividing 120; solve for λ and κ on k = 0, 1 and predict
k = 2, …, 10. Control that must fail: the same fit with a character of conductor 7.

**Kill.** No character fits c₂ = 57/2; or one fits c₂ and fails c₃.

**Hook.** StringTheoryFormalization and the file `src/physics/wrt_radial_extractor.py` of this repository: series of
this shape are perturbative expansions attached to 3-manifolds.

**Expected status.** Unknown to us for this series.

---

## Overlap with H01 to H76

- H67 (page 110, lattice sums over the Gaussian integers, kept as known) is the uncharged companion of I01 for d = 2.
- H62 proves relation (C), 4Q(x²) = 5φ² − Q, which is p116-04; I01 uses its neighbour p117-01.
- H13, H17 and H54 concern asymptotic formulas of pages 97 to 132 for other series; I09 and I10 do not repeat them.
- H71 and H60 concern zeros of lattice sums of rank 24; I01 to I03 concern ranks 2 to 8 with charges.

---

## Addendum, 2026-12-26, after the freeze (the statements above were not changed)

The new intuition mode of the engine was run once (`ENGINE_RUN.md`, generated). It computes 160 coefficients per
target, fits on 40 and compares the other 120. What that run touched:

| Candidate | Part touched by the run | Outcome | Part not touched |
|---|---|---|---|
| I01 | the three coefficient formulas (d = 2, 4, 8) | agree on 160 coefficients | E₈ by cosets; every statement about zeros |
| I02 | b(q) = 1 − 3 Σχ₋₃(d) qⁿ + 9 Σχ₋₃(d) q³ⁿ, by direct count | agree on 160 coefficients | B(1); every statement about zeros |
| I03 | the decomposition of the alternating sum of Z⁶ | agree on 160 coefficients | the zeros to the right of Re s = 3, which are the content of the candidate |
| I08 | identity (i) | agree on 160 coefficients | identity (ii) in this form; any proof |
| I04, I05, I06, I07, I09, I10 | nothing | not run | everything |

Agreement on 160 coefficients is not a proof. The line "frustration index exactly 0" printed by the engine is a
reading of the elementary factor; no L-function was evaluated and no zero was computed.

---

## Second addendum, 2026-12-26, after two pasted analyses (the statements above were not changed)

Two texts by another AI system were checked against this file. The numbers are in `REVIEW_2.md` (generated);
only what concerns the wording of the candidates is said here.

- **I08, correction.** The sentence "|a/η²|² + 2|c/(3η²)|²" has a wrong normalisation. The matrix read from (i) and
  (ii) preserves |a|² + 2|c|², not |a|² + 2|c/3|²: the invariant combination is |a/η²|² + 2|c/η²|². Identities (i)
  and (ii) are not affected. Proved in Lean for the matrix only (`cubicMThird_not_preserves_one_two`,
  `cubicM_preserves_one_two`); that this matrix is the modular S matrix is still taken from memory.
- **I10.** The ratio test on the three coefficients of the ledger has one exact match, the character of modulus 8
  with χ(−1) = −1, and no factor exp(∓11t/60) is needed. The guess "conductor dividing 120" was too wide, not wrong.
  One equation was tested; c₃ is predicted in `FILTERS_RUN.md` and not yet computed from the q-series.
- **I03.** The two elementary factors at s_k = 3 + 2πik/ln 2 are 0 and 3/4 (Lean). A double-precision run finds
  a zero with Re s > 3 next to each s_k for k = 1, …, 20. That is exploration: no zero is certified, and the
  decomposition itself is still an agreement on 160 coefficients.
- **I04, I05.** Positive on a grid of 1999 values of p in double precision. No proof.
- **I09.** Part (a) and S² = 1 are proved in Lean. Parts (b) and (c) are untouched.

No candidate changes status: all ten are still `INTUITION_OPEN`.

- **Added after round 7 of the autoresearch loop (same day).** I03, I04, I05 were frozen as H83, H84, H85 and
  certified by interval arithmetic (see `REVIEW_2.md`, section 7, for the exact scope and what is taken as known).
  **I10 is killed in its stated form**: the only character that fits c₀, c₁, c₂ predicts −921/2 for the next
  coefficient, and H87 finds −873/2 consistent at twelve points and −921/2 not. The sentence on I10 above ("one
  exact match") stays true of three coefficients and should not be read as support.

- **Added after round 8 (2026-12-27).** I10, continued. H88 (kept, eight certified points) gives the tail of
  p021-02 a generating function, cosh(3y)/(2cosh(10y) − 1), which is not a series of L-values of one character.
  After the run it was recognised as the expansion of a Mordell integral, and an uncertified computation finds
  an exact formula whose main term is the classical transformation of the fifth-order mock theta functions
  (statement P1 of `../autoresearch/programme/PROGRAMME.md`). So the object behind I10 is classical; what I10
  said about it was wrong. The statements behind I03, I04, I05 and I09 that cannot be proved with Mathlib today
  are now written as `Prop` in `IntuitionOpen.lean`. No candidate changes status.
