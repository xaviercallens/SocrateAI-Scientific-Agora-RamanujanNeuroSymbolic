# Round 1 selection (21 hypotheses, 8 kept for round 2)

Status: written by an AI agent from `results/H01..H21.json` and `program.md` (section 3-5 rubric). No human review.
All 21 result files were present (none missing). Scores are those recorded in the result files; I did not
rescore. "Known" means found in the searched sources, not an independent verification of the literature.
Finite agreement is evidence, never proof. Nothing below is claimed new: V=1 only means "not found in the
sources searched in round 1" (web search snippets, OEIS, arXiv titles).

## 1. All 21

| id | subject | status | score | formalisability / note |
|---|---|---|---|---|
| H01 | partition congruences 5,7,11 powers | known | 4 | Watson/Atkin; needs modular forms; existing conditional Lean |
| H02 | RR / Goellnitz-Gordon / Andrews-Gordon | known | 3 | theorems; RR already formalised elsewhere |
| H03 | RR continued fraction zero sets, sign mod 5 | known | 5 | Andrews/Hirschhorn; F=1 |
| H04 | zero sets of prime-modulus theta quotients | false | 4 | original claim false (e.g. m=11, zeros 160..204); only finiteness observation to 2500 survives |
| H05 | Goellnitz-Gordon c.f. vanishing on 4n+3 | known | 5 | progression known, F=1 |
| H06 | eta^-k congruences, k = -3 mod l | known | 5 (was 6; V corrected 1 -> 0 on review) | elementary corollary of Jacobi eta^3; F=2 |
| H07 | pbar(n) = 8 sigma(n) mod 128, n = 7 mod 8 | keep | 6 | not found in sources searched; mechanism (Mahlburg, Cui-Gu) known; conditional Lean feasible |
| H08 | Watson third-order identities | known | 4 | calibration; F=1 |
| H09 | sign laws phi, chi, rho | known | 3 | published conjecture/theorem (arXiv 2606.31606); F=0 |
| H10 | K3 mock form H(tau) congruences, p dividing M24 | inconclusive | 5 | probable overlap with Miezaki-Waldherr (not readable); F=1 |
| H11 | Rademacher term count, 1/eta^24 | inconclusive | 4 | asymptotic; no Lean plan |
| H12 | omega(q) congruences mod 5,7,11 | keep | 5 | mod 5 = Waldherr (known); mod 7, 11 Legendre form not found; F=1 |
| H13 | Andrews-Dragonette formula K=40 | known | 3 | theorem (Bringmann-Ono); K=40 margin shrinking |
| H14 | K3 elliptic genus c(D) divisibility | keep | 5 | not found in sources searched; 2-adic valuation laws post hoc; F=1-2 |
| H15 | mock vs modular product exponents | false | 2 | original false (11/53 rows periodic, explained) |
| H16 | Eisenstein congruence modulus = num(B_k/2k) | known | 4 | Swinnerton-Dyer; finite Lean upper bound only |
| H17 | signs and growth of 1/E_k | known | 4 | classical; E_12 "generalisation" was a coincidence |
| H18 | Waring fourth powers / cubes extremal sets | false | 4 | part (v) false (1008, 1248); corrected form = OEIS A046049 known |
| H19 | Zagier-box Apery-like recurrences | known | 4 | Zagier's six; completeness open, not a Lean target |
| H20 | quadratic continued fractions, rational limits | false | 4 | clause false; all 95 hits explained by hypergeometric ratio |
| H21 | tau(n) = n^a sigma_b(n) mod l, l = 11..31 (control) | false | 5 | expected false; kernel-checkable witness at n <= 4; F=2 |

## 2. The 8 chosen

Ordering rule applied: score first; do not take known results except as calibration; tie-break by
formalisability, then novelty status; at least two subjects.

| rank | id | score | status | why |
|---|---|---|---|---|
| 1 | H07 | 6 | keep | highest score among non-known; 187500 cases to 1.5e6 plus exact mechanism a5 = 0 mod 4, a6 even; conditional Lean feasible |
| 2 | H06 | 5 (recorded 6 at selection; V corrected to 0 on review) | known (calibration) | needed as Lean calibration: only F=2 item among the top candidates (Frobenius in PowerSeries over ZMod l, Jacobi identity as an explicit hypothesis, R1) |
| 3 | H12 | 5 | keep | unbiased re-scan reproduced exactly the Legendre classes for 5, 7, 11 and nothing else; mod 7, 11 form not found (mod 5 known) |
| 4 | H14 | 5 | keep | unbiased class scan, no extra primes, sharper 2-adic laws; F up to 2 via mod 3 / mod 8 identities |
| 5 | H10 | 5 | inconclusive | Mathieu moonshine; prime set {3,5,7,11,23} exact below 200; novelty must be settled against Miezaki-Waldherr; second subject |
| 6 | H21 | 5 | false (control) | negative control of the method, F=2: refutation is a 3-value witness the Lean kernel can check; keeps the loop honest |
| 7 | H04 | 4 | false | the only surviving new-looking observation is finite zero sets with max zero growing with m (23, 60, 226, 371, 825, 1150, 2036), a candidate for a deeper scan; F=0, so analysis only |
| 8 | H11 | 4 | inconclusive | analytic number theory; the claim is asymptotic and open-looking; widens subjects; F=0 (no Lean) |

Subjects covered: overpartitions/partition congruences (H07, H06), mock theta (H12), Jacobi forms and
moonshine (H14, H10), tau-function congruences (H21), theta-quotient vanishing (H04), analytic
formulas (H11): well above the two-subject minimum.

Lean outlook for the final 5 (decided after round 2, not now): feasible candidates are H06, H21 (F=2),
H07 and H14 (conditional or finite parts), H12 or H10 (finite parts only). Honest warning: the
unconditional statements for H07, H10, H12, H14 need modular or mock-modular machinery absent from
Mathlib, so a Lean result there will be conditional (explicit hypotheses) or finite; it must be labelled so.
A reserve if one candidate collapses: H16 (finite gcd upper bound, known).

## 3. The 13 discarded and why

- H01 (known, 4): classical Ramanujan/Watson/Atkin, nothing new, general proof needs modular forms.
- H02 (known, 3): theorems, score below cut; RR formalised elsewhere.
- H03 (known, 5): zero sets and mod-5 sign pattern match Andrews/Hirschhorn exactly; F=1.
- H05 (known, 5): progression vanishing known (Andrews-Bressoud / Alladi-Gordon setting); F=1.
- H08 (known, 4): calibration identity of Watson/Zwegers, F=1.
- H09 (known, 3): published conjectures (arXiv 2606.31606), F=0.
- H13 (known, 3): theorem, normalisation check only; K=40 will fail for larger n.
- H15 (false, 2): original statement false; the revised 13-series claim is trivial (non-modularity of mock theta is standard).
- H16 (known, 4): Swinnerton-Dyer, gcd reaches the numerator at n=3; kept only as Lean reserve.
- H17 (known, 4): classical (Ramanujan, Hardy); E_12 pattern was a finite coincidence (breaks at n=164), a useful cautionary result, nothing to deepen.
- H18 (false, 4): part (v) false; corrected statement is OEIS A046049/Deshouillers-Hennecart-Landreau, known.
- H19 (known, 4): reproduces Zagier's six and the Almkvist-Zudilin cubic list; completeness is open in the literature, not a Lean target.
- H20 (false, 4): second clause false, yet all 95 hits are explained by a hypergeometric-type ratio, so no unexplained limit.

## 4. Caveats

- Scores for H10 (V=0 pending), H12 and H14 rest on a web-search snippet level literature check; a human
  expert with the papers should settle novelty before any claim.
- H07 and H12 mod 7/11, H14 laws were partly found by scanning; the fresh-range tests (n >= 1500 or 6000)
  were done, but statement counts are recorded in each `results/HNN.json`.
- No JEPA LeanLM or DeepSeek-Prover was used (not installed, see program.md section 7).
