# Round 3 selection (H01-H55: 21 old + 34 new)

Status: written by an AI agent from `results/H01..H55.json` and the `hypotheses/*.md` headers. No human
review. All 55 result files are present (none missing). Scores and statuses are those recorded in the
result files; I did not rerun or rescore anything. "Known" means found in the sources the loop agents
searched, not an independent verification of the literature. A finite agreement is evidence, never a
proof. Nothing here is claimed new: for the new items, V=1 only means "not found in the snippets/titles
searched" (web search snippets, OEIS, arXiv titles; several results record no search at all). No JEPA/
DeepSeek prover was used; Lean plans are hand-proof plans.

Score = E+N+V+F as in `program.md` section 4 (breakdown shown where the result file records it; H08-H21 and
H40-H47 have no recorded breakdown except where the evidence text gives one).

## 1. All 55

### Old (round 1-2, H01-H21)

| id | subject | status | score |
|---|---|---|---|
| H01 | Watson congruences, prime powers (calibration) | known | 4 |
| H02 | RR / Goellnitz-Gordon / Andrews-Gordon sum = product | known | 3 |
| H03 | RR continued fraction zero sets | known | 5 |
| H04 | zero sets of prime-modulus theta quotients | false | 4 |
| H05 | Goellnitz-Gordon c.f. vanishing on 4n+3 | known | 5 |
| H06 | eta^-k congruences, k = -3 mod l | known | 5 |
| H07 | overpartitions N = 7 mod 8, value mod 128 | known | 4 |
| H08 | Watson third-order identities (calibration) | known | 4 |
| H09 | sign laws phi, chi, rho | known | 3 |
| H10 | K3 mock form H(tau) congruences | known | 5 |
| H11 | Rademacher term count for 1/eta^24 | keep | 5 |
| H12 | omega(q) congruences mod 5, 7, 11 | keep | 5 |
| H13 | Andrews-Dragonette formula, K=40 | known | 3 |
| H14 | K3 elliptic genus divisibility | keep | 5 |
| H15 | mock vs modular product exponents | false | 2 |
| H16 | Eisenstein congruence modulus | known | 4 |
| H17 | sign and growth of 1/E_k | known | 4 |
| H18 | Waring 4th powers / cubes extremal sets | false | 4 |
| H19 | Zagier-box Apery-like recurrences | known | 4 |
| H20 | quadratic continued fractions, rational limits | false | 4 |
| H21 | tau(n) = n^a sigma_b(n) mod l (control) | false | 5 |

(Note: round-2 `SELECTION_FINAL.md` records later status updates for H06/H07/H10/H11/H12/H14/H21 in its own
table; the table above is the `status` field of the result files.)

### New (round 3, H22-H55)

| id | subject | status | score | breakdown | one-line note |
|---|---|---|---|---|---|
| H22 | Schur/Andrews polynomials at q=1 = Fibonacci | known | 6 | E3 N0 V0 F3 | 2-step induction from L0_rec |
| H23 | Schur polynomials at q=-1 = Fibonacci, halved index | known | 6 | E3 N0 V0 F3 | OEIS A051792 recurrence |
| H24 | stability range of RR polynomials vs series | known | 4 | E2 N0 V0 F2 | corollary of H25 |
| H25 | Schur polynomials count gap partitions, bounded part | known | 5 | E3 N0 V0 F2 | Andrews/Schur, textbook |
| H26 | signed RR sums (z=-1) are not infinite products | discard | 4 | E2 N1 V1 F0 | negative, finite window (to q^419) |
| H27 | cyclotomic factors of finite RR polynomials | keep | 6 | E3 N1 V1 F1 | full list of d, 238 polys, 0 mismatches |
| H28 | monotonicity of RR2 partition counts | discard | 4 | E2 N0 V1 F1 | generic property (3/6 controls also monotone) |
| H29 | Gaussian binomial at q=-1 | known | 6 | E3 N0 V0 F3 | classical |
| H30 | unimodality of Schur polynomials | false | 3 | E3 N0 V0 F0 | counterexample L0(q,11) |
| H31 | Frobenius for eta powers, l-fold coloured partitions | known | 6 | E3 N0 V0 F3 | (a+b)^l = a^l+b^l mod l |
| H32 | two triangular numbers iff 4n+1 sum of two squares | known | 6 | E3 N0 V0 F3 | Legendre/Gauss |
| H33 | three triangular numbers iff 8n+3 sum of three squares | known | 5 | E2 N0 V0 F3 | Gauss/Legendre |
| H34 | zero progressions of p(An+B) mod l | known | 4 | E2 N1 V0 F1 | Ahlgren-Boylan/Radu |
| H35 | zero density of p(n) mod l, uniform heuristic | false | 3 | E2 N1 V0 F0 | excess zeros, e.g. l=7 (4 sigma) |
| H36 | classification of k mod l for p_{-k} class congruence | false | 5 | E3 N0 V0 F2 | periodicity in k false; exact tables S_l; Belmont et al. explain |
| H37 | Legendre t_4(n) = sigma(2n+1) | known | 4 | E3 N0 V0 F1 | textbook |
| H38 | no zero coefficients in (q;q)^k, odd k | false | 4 | E3 N1 V0 F0 | eta^5 zero at 1560 (known, 1808.00431) |
| H39 | even progressions for distinct-partition count Q(n) | known | 4 | E2 N0 V0 F2 | corollary of Euler pentagonal |
| H40 | Frobenius congruence, k-coloured partitions (1/eta^24) | known | 6 | (not recorded) | 110823 cases, 0 failures |
| H41 | log-concavity of k-coloured partitions, k>=3 | known | 4 | E3 N0 V0 F1 | DeSalvo-Pak family |
| H42 | rank-crank inequality M(m,n) <= N(m,n), n >= m^2, m>=7 | keep | 6 | E3 N1 V1 F1 | 362442 cases, 0 violations; ratio creeping to 0.944 |
| H43 | crank equidistribution on Ramanujan progressions | false | 4 | E3 N0 V0 F1 | counterexample at n=24, t=25 |
| H44 | crank moments M4, M6, M8 quasimodular | known | 4 | E3 N0 V0 F1 | Atkin-Garvan |
| H45 | order-7 mock theta ordering a0 <= a1 <= a2 | keep | 6 | E3 N1 V1 F1 | 0 violations n<=6000, exact equality sets |
| H46 | third-order mock theta mod 2: f = phi = P, nu = T P | known | 6 | E3 N1 V0 F2 | APSY/parity papers |
| H47 | monotonicity and increment bound, k-coloured partitions | known | 5 | E3 N0 V0 F2 | elementary |
| H48 | tau(n) odd iff n is an odd square | known | 5 | E3 N0 V0 F2 | Jacobi; conditional Lean plan |
| H49 | factorial-ratio integrality behind 1/pi series | known | 6 | E3 N0 V0 F3 | scratch Lean compiled |
| H50 | Apery continued fraction for 6/zeta(3) | known | 5 | E3 N1 V0 F1 | digits >= 3N to N=85 |
| H51 | digits per term, Ramanujan/Chudnovsky 1/pi | known | 5 | E3 N1 V0 F1 | Borwein; no Mathlib route |
| H52 | taxicab numbers of two k-th powers | known | 5 | E3 N1 V0 F2 | k=3 finite Lean only |
| H53 | tau(n) = sigma_11(n) mod 2^11 for odd n (control) | false | 4 | E3 N1 V0 F0 | fails at n=3 |
| H54 | 1/E4, 1/E6 coefficients = nearest integer to dominant pole (control) | false | 5 | E3 N1 V0 F1 | next pole kills it |
| H55 | Ramanujan cubic identity, Euler two-cubes | known | 6 | E3 N0 V0 F3 | symbolic proof; `ring` compiled in scratch |

Counts of the 34 new (checked from the result files): known 22, false 7 (H30, H35, H36, H38, H43, H53, H54), keep 3 (H27, H42, H45), discard 2 (H26, H28).

## 2. The 8 best new, by score first, subjects spanning

Rule: score first; a known or false result may be listed (it is a valid result, and a Lean-formalisable one
has formal value) but is marked; at most two per subject; tie-break by formalisability F then by N/V.

| rank | id | score | status | subject | why |
|---|---|---|---|---|---|
| 1 | H27 | 6 | keep | RR polynomials, cyclotomic factors | only new item with N1 and V1 and F1, hold-out passed (M up to 120, d up to 2M+2). The first family (M = +-2 mod 5) is arXiv 1604.07977; the M = 4 mod 5 family, the full d-list and L1 were not found in snippets. Evidence, not proof. |
| 2 | H42 | 6 | keep | rank-crank inequality | N1 V1; 362442 cases, 0 violations, sharp shape (last violation n = 36 for m = 6). Caveat in the result: T(m)/m^2 = 0.9444 at m=72 and still rising, so (B) may fail for huge m. Only snippets were searched. No Lean route beyond finite certificates. |
| 3 | H45 | 6 | keep | order-7 mock theta | N1 V1; exact equality sets, 0 violations to n = 6000, no ordering statement found in search results. Formalisation hard (F1). |
| 4 | H46 | 6 | known | mock theta mod 2 | N1; known through the parity papers but F2 (f and phi parts feasible over ZMod 2 power series). Second mock-theta item, kept for formal value. |
| 5 | H40 | 6 | known | coloured partitions / eta^24 | F3: `ZMod.expand_card` + `map_prod`, a few hours; general theorem, 110823 cases. Ties with H31 (same Frobenius mechanism; H31 not listed to keep subjects distinct). |
| 6 | H49 | 6 | known | hypergeometric 1/pi integrality | F3, already compiled in scratch (`(n!)^4 | (4n)!`). Different subject (arithmetic of factorial ratios). |
| 7 | H55 | 6 | known | Ramanujan / Euler cubes | F3, symbolic proof; `ring` compiles in scratch; a real proof of a polynomial identity, not a finite check. |
| 8 | H32 | 6 | known | triangular numbers and sums of squares | F3, elementary two-direction Lean theorem; the only number-theory-of-squares item. (H22/H23/H29 also score 6 and F3 but are the same subject as H27, the RR/Schur polynomial family; H22 and H23 are the natural first lemmas for H27.) |

Not listed although score 5: H36 (false: the periodicity in k is refuted, exact tables S_l are a real
finding of structure, Belmont et al. arXiv 1510.01202 explains them), H21/H54 (false controls).

Reading the table honestly: only three of the 34 new items (H27, H42, H45) are neither known nor false, and
all three are evidence-only conjectures with no Lean route beyond finite checks (H27 has a proof plan via
primitive roots of unity). The other five are known theorems whose value is formalisation.

## 3. Best 4 new that are not known and not false

Fewer than 4 qualify with a "keep" status: H27, H42, H45 (all score 6). The fourth is taken by score among
the remaining non-known, non-false items, the two "discard" ones: H26 (4, N1 V1, negative statement on a
finite window) over H28 (4, property is generic, 3 of 6 controls also monotone). H26 is weak: a negative
finite-window statement, evidence only, and discarded by the loop. So effectively 3 + 1 by score, as asked.

notes[0] = H27,H42,H45,H26
