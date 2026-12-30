# Candidate theorems: statements not found in the sources consulted (30 December 2026)

Written by an AI agent (Claude) at the owner's request: "structure the best hypotheses as possible theorems not known from our sources, like H161, the 3-dissection".

**What this file is not.**
- It is not a claim of novelty, and it promotes nothing. The register statuses are unchanged.
- "Not found" means not found in the sources listed in `../LITTERATURE_KEEP_2026-12-30.md`. Several paywalled sources were not opened.
- No human has reviewed any of it.
- The cross-family verification requested below has not been run yet.

**What each entry gives.**
- The statement, written as a theorem.
- Its standing: proof written, finite evidence, or conjecture.
- What is already known.
- What a proof needs.
- The physical reading, in `PHYSICS.md`.

**Standing.** The candidates are ordered by how close they are to a theorem.

| # | statement | register | standing | closest known result |
|---|---|---|---|---|
| T1 | 3-dissection of the Rogers–Ramanujan continued fraction (H161) | keep | proof for all q written by hand; read by Gemini through agy, ACCEPT WITH NOTES; polynomial certificates checked by the Lean kernel (rama-check, 30 Dec) | dissections mod 2, 4, 5 only |
| T2 | the stacking sandwich: FCC ≤ every Barlow stacking ≤ HCP, at every Gaussian scale (H103 + H104 + H132) | keep | proof written in the hypothesis files (spectral measure, convexity, Jensen; chord bound), not machine-checked, not reviewed; exact check at 19 scales | Bétermin–Petrache 2017, Thm 1.1: minimality for α ≥ 1/(2πt²) only; θ_FCC < θ_HCP for every α |
| T3 | graphite polytypes: ABC < AB < AA at every scale, with coupling b(q) (H131) | keep | pair-count formula exact on 1159 cases; generating function proved; the order at every scale follows from T2's argument (written) | nothing found; honeycomb excluded in Bétermin 2020 |
| T4 | 6-dissection of R(q) (H164) | keep | closed forms exact on 3000 coefficients per component | none for R(q); expected to follow from T1 plus 2-dissections |
| T5 | 3-dissection of the Göllnitz–Gordon continued fraction (H162) | keep | closed forms exact on 3000 coefficients per component | 2-, 4- and 8-dissections (Hirschhorn; Chen–Huang) |
| T6 | 3-dissections of the level-7 quotients R_(7,t) (H163) | keep | 17 closed forms exact on 3000 coefficients per component | McLaughlin 2022: method excludes m = 3 |
| T7 | ω(q) congruence mod 7 (H12, part 7) | keep | exact for n < 6000 | mod 5: Waldherr 2010; mod 11: Wang 2017 |
| T8 | K3 elliptic genus mod 3 and mod 8 (H14 b–d) | keep | exact for D < 10000 | mod 5 via the Dewar–Richter criterion |
| T9 | pointwise rank–crank inequality for m ≥ 7 (H42) | keep | exact for n ≤ 5000, m ≤ 72 | m = 0: Chen–Ji–Zang; cumulative inequalities |
| T10 | exception lists for sums of squares of norms (H76, H107, H109, H166) | keep | exact to 10⁷ or 4·10⁷; for H76 a proved propagation lemma, and bounded cases checked by the Lean kernel | Kawada–Wooley 1999, asymptotic only |

## Update after the fiches (30 December 2026, later the same day)

Ten agents went further on each candidate; see `fiches/README.md`. Their reported standings are below. These are the agents' reports, not reviewed by a human or another model family.
- **Written proof (no other conditions):** T3 (H131 and H135), T5 (H162), T6 (H163), T8 (H14 b–d).
- **Proved conditional on T1:** T4 (H164).
- **Proof rewritten and checked step by step by its agent:** T2.
- **Still open:** T7, reduced to a modular-form congruence. T9 for m ≥ 7. T10, the "no fourth family" part.

**A source check on T1.** arXiv:2609.13131 (Paudel–Sellers–Wang, read) has no 3-dissection of R(q). Its level-15 eta quotients, taken from Chern–Tang 2021, are close to the D of T1. A specialist should check Chern–Tang first.

## T1. The 3-dissection of R(q) (H161), the model for the others

**Statement.** Let u = H(q)/G(q) = q^{-1/5}R(q), x = q³, and j_r = (x^r, x^{15−r}, x^{15}; x^{15})_∞. Write u = A0(x) + qA1(x) + q²A2(x), and similarly for 1/u. Then:
- A0 = K/P and A2 = j3/P, where K = j7 − x·j2, P = j1·j4·j5²·j6/(j2·j3²·j7), and M = j4 + x·j1;
- the other five components are closed forms of the same kind;
- D = A1·B0 − x·A2·B2 = −(x³;x³)_∞(x¹⁵;x¹⁵)_∞/(x⁵;x⁵)_∞².

**Files.** `../hypothesis_h161/PROOF.md` and `../hypothesis_h161/a_la_main/` (hand proof, TeX and PDF, Lean certificates). Cross-family reading: `../verification/h161_proof/`.

**What is left.** A reading by a human mathematician. The paywalled sources: Andrews–Berndt Lost Notebook, and the 2011 and 2012 zbMATH titles.

## T2. Every Barlow stacking lies between FCC and HCP, at every Gaussian scale

**Statement.** Let s be a periodic stacking of triangular layers on the three registries A, B, C, with adjacent layers different. Write ρ_k(s) for the fraction of layers i with s_i = s_{i+k}. Then for every x in (0, 1):

  Σ_{k≥1} ([2 | k] − ρ_k(s)) x^{k²} ≥ 0 ≥ Σ_{k≥1} ([3 | k] − ρ_k(s)) x^{k²}.

- **Lower bound (H103).** Equality holds exactly for ABC repeated, which is FCC.
- **Upper bound (H104).** Equality holds exactly for a repeated two-letter word, which is HCP.
- **Without the adjacency constraint (H132).** The lower bound still holds; checked for L ≤ 10.

Because x^{k²} is the interlayer Gaussian factor at every scale, θ_FCC(α) ≤ θ_s(α) ≤ θ_HCP(α) for every α > 0 and every Barlow stacking s. The same then holds for every completely monotone interaction.

**Standing.**
- Proof written in `../hypotheses/H103.md` and `../hypotheses/H104.md`:
  - the spectral measure of the stacking;
  - convexity of the theta product in u = cos 2πf, then Jensen;
  - the chord bound for the convex function.
- Exact check (rational arithmetic, rigorous tails): all 1365 cyclic words of length ≤ 12, at 19 scales.

**In the owner's own work.** `SocrateAI-Scientific-FrustratedMatter`, `experiments/K_stacking_extremes`, has the same statement for exp(−αr²), for every α, layer spacing and in-plane scale.
- **Its proof.** A hand proof in `PROPOSITION.md`: finite Fourier analysis, Jacobi's triple product, Jensen, and a chord bound.
- **Its preregistered run.** `RESULT.md`, 27 Dec 2026: every frozen prediction held, and 5 planted faults were caught. That file says no other model family had verified it.
- **An agy reading.** A sub-agent reports a later agy reading of it, "accept with notes". The orchestrating agent has not seen it.

So T2 is not new to the project. It is the same result reached in two repositories. What is checked here is whether it is in the literature.

**Known.**
- Bétermin and Petrache, arXiv:1607.08716, Thm 1.1(1)–(2): the minimality only for α ≥ 1/(2πt²).
- Their Thm 1.1(3): every α, but only among periods ≤ 3.
- Their Ex. 2.6: θ_FCC < θ_HCP for every α.
- The HCP upper bound is not stated there. arXiv:2611.07197 sees it numerically, for Lennard-Jones potentials.

**Open.** H135 (four registries): the bound used for T2 is not reached, so no proof.

**What a proof review needs.** Check that the theta factor of the stacking is a convex function of u = cos 2πf at every scale; this is the step that replaces their condition on α.

## T3. Graphite-type stackings

**Statement (H131).** Take honeycomb layers on the three registries. The Gaussian interlayer energy of a stacking s equals a constant plus (b(q)/2)·Σ_k ρ_k(s) x^{k²}, where b(q) = Π(1 − q^j)³/(1 − q^{3j}) is the Borwein cubic theta function, positive on (0, 1). With T2 this gives rhombohedral ABC < Bernal AB < AA at every scale.

**Standing.**
- The pair-count formula is exact on 1159 cases.
- The order at every scale follows from the written argument of T2.

**Known.** Nothing found. Bétermin, arXiv:2008.00676, Remark 3.1, excludes honeycomb.

## T4 to T6. Dissections of other continued fractions

**The statements.** The closed forms are stored as data in `../experiments/r14_forms.py`, under the keys `u`, `GG`, `R71`, `R72` and `R73`. Each component is either a single eta-type product of period 24, 21 or 30, or a sum of two such products.

**T4 (H164).** The 6-dissection of u = H/G. Four components are closed forms:
- s r=3 and 1/s r=1 are single products of period 30 in x = q⁶;
- s r=5 and 1/s r=3 are sums of two products.

**T5 (H162).** The 3-dissection of GG = (q, q⁷; q⁸)_∞/(q³, q⁵; q⁸)_∞ and 1/GG. Three components:
- s r=2 and 1/s r=0 are products of period 24;
- 1/s r=1 is a sum of two products.

**T6 (H163).** The 3-dissections of R_(7,t) = (q^{2t}, q^{7−2t}; q⁷)_∞/(q^t, q^{7−t}; q⁷)_∞ for t = 1, 2, 3, and of their reciprocals. Seventeen components:
- nine are single products of period 21;
- eight are sums of two products.

**Standing.** Exact on 3000 coefficients per component, 2000 of them new, with three controls refuted.

**What a proof needs.** The method of T1: split the Jacobi triple product mod 3, take the norm over cube roots, then use Weierstrass's three-term relations.
- **T4:** the 6-dissection components are the 2-dissections of the 3-dissection components, so T4 should follow from T1 and 2-dissections of j_r products.
- **T6:** McLaughlin (2022, §6) says his quintuple-product method cannot do m = 3^k. The T1 method may.

## T7. A congruence mod 7 for the mock theta function ω(q)

**Statement.** Write ω(q) = Σ q^{2n(n+1)}/(q;q²)²_{n+1} = Σ c(n)qⁿ. If n ≡ 7 (mod 8) and (3n+2 | 7) = +1, then 7 | c(n).

**Standing.** Exact for n < 6000. Found on n < 1500 and tested afresh on [1500, 6000); 101 controls refuted.

**Known.**
- Mod 5 is Waldherr's theorem (arXiv:1003.4433, Thm 1.1).
- Mod 11 follows from Wang's eta-quotient identity for c(8n+3).

**Why mod 7 is different.** c(8n+7) involves the coefficients of f(q), so there is no eta-quotient shortcut.

**What a proof needs.** Waldherr's route:
- sieve the harmonic Maass form attached to ω, as in Zwegers and Garthwaite–Penniston;
- check that the non-holomorphic part vanishes on these classes;
- multiply by a cusp form and apply Sturm's bound.

A finite but large computation.

## T8. Congruences of the K3 elliptic genus

**Statement.** For Z_K3 = 2φ_{0,1} = Σ c(4n − l²) qⁿ yˡ and D > 0:
- (b) 3 | c(D) if D ≡ 1 (mod 3);
- (c) for 3 | D, 3 | c(D) if and only if D is not of the form 3m²;
- (d) 8 | c(D) if D ≡ 0, 3, 4 (mod 8).

**Standing.** Exact for D < 10000, with 11 controls refuted.

**What a proof needs.** φ_{0,1} is a polynomial in E4, E6 and φ_{−2,1}. Reducing mod 3 and mod 8 should give finite statements; the 3m² set suggests a theta series. Expected to be short: "probably known or derivable".

## T9. Rank against crank, pointwise

**Statement.** For all m ≥ 7 and n ≥ m², M(m,n) ≤ N(m,n). Here N is the rank count and M is the crank count.

**Standing.**
- Exact for n ≤ 5000 and m ≤ 72. The statement is not vacuous for m ≤ 70.
- The case m = 0 follows from Chen–Ji–Zang, Thm 3.1.

**What a proof needs.** Second-order terms of the Bringmann–Dousse and Dousse–Mertens asymptotics, with explicit error bounds.

## T10. Exceptions in Waring problems for squares of norms

**Statement.**
- **H76.** Conjecture: every n ≥ 1 is a sum of at most 9 squares of Loeschian numbers. Only 137 needs 9. The numbers needing at least 8 are exactly 16^j·m, with m ≡ 8 (mod 16), m = 121 or m = 137.
  - The whole statement is checked exactly for n ≤ 4·10⁷.
  - The propagation from n to 16n is proved.
  - That there is no fourth family is the open part.
- **H107, H109, H166.** The analogues for a²+b², a²+ab+2b² and a²+2b², each with its exception list. They are checked to 10⁷ or 4·10⁷.

**Lean.** Bounded cases are accepted by rama-check at tier C (n ≤ 300 or 400).

**Known.** Kawada–Wooley 1999, asymptotic only.

## Verification

The cross-family verification by agy (Gemini) follows the project's method. The brief is in `../verification/candidate_theorems/brief.md`.
