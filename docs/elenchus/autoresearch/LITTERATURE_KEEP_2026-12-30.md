# Literature check of the most promising `keep` hypotheses (30 December 2026)

**Who wrote this.** AI agents: four research sub-agents, and the orchestrating agent, which checked the decisive sources. No human has reviewed it.

**What the verdicts mean.**
- "Not found" means not found in the sources consulted. It is not a novelty claim. The absence of a hit is not novelty.
- "Read" means the full text, or the stated pages, were read. "Snippet" means only an abstract or search snippet.

**How the sources were checked.**
- The orchestrating agent reopened four sources on 30 December: Waldherr, Thm 1.1; Bétermin–Petrache, Thm 1.1 and Ex. 2.6; Cigler, arXiv:1604.07977, Lemma 1.1, Thm 1.2, Thm 2.1; Hikami, eqs. (3.18)–(3.19).
- The other references are as reported by the sub-agents.
- The sources the sub-agents could not open are listed in their reports. They include paywalled journal articles, Cooper et al. 2024–2025, Andrews 1986 and Hickerson 1988.

## Group A: mock theta functions, partitions, Jacobi forms

| id | verdict | closest sources | what may remain new |
|---|---|---|---|
| H12 (ω(q) congruences mod 5, 7, 11) | PARTIAL | see below | the mod 7 law: n ≡ 7 (mod 8) with ((3n+2)/7) = +1 |
| H42 (M(m,n) ≤ N(m,n)) | PARTIAL | see below | the pointwise inequality for n ≥ m², m ≥ 7 |
| H14 (K3 elliptic genus divisibility) | NOT FOUND as stated; (a) implied | see below | (b), (c) mod 3, with the exceptional set 3m²; (d) mod 8 |
| H45 (a0 ≤ a1 ≤ a2, seventh order) | NOT FOUND | see below | the ordering and the equality sets |

**H12, sources.**
- **Mod 5 is known.** It is exactly Waldherr, arXiv:1003.4433, Thm 1.1: a_ω(40n+27) ≡ a_ω(40n+35) ≡ 0 (mod 5). Read, and checked again: the classes n ≡ 3 (mod 8) with ((3n+2)/5) = −1 are the classes 27 and 35 mod 40.
- **Mod 11 is known.** It follows from Wang's identity Σ p_ω(8n+4) qⁿ = 4E₂¹⁰/E₁⁹ (J. Number Theory 2017). That identity was read only as quoted in Baruah–Begum, arXiv:1908.07741, eq. (1.9).
- **Mod 7 is not covered.** Chen–Chen–Garvan, arXiv:2407.07107, Thm 1.5(ii), treats another type of congruence. The coefficients c(8n+7) also involve f(q) (APSY identity, as quoted in arXiv:2604.02239, Lemma 2.6). So this case is genuinely mock, not a modular-form congruence.

**H42, sources.**
- **m = 0 follows.** Chen–Ji–Zang, arXiv:1704.00882, Thm 3.1, with the symmetry N(≤0,n) = (p(n)+N(0,n))/2. Read.
- **No pointwise comparison for m ≥ 1.** Dousse–Mertens (arXiv:1406.6848) and Bringmann–Dousse (arXiv:1311.6089) give asymptotics only. Read.

**H14, sources.**
- **(a) mod 5.** Dewar–Richter, arXiv:0910.0787, gives a criterion for primes p ≥ 5: a Ramanujan-type congruence holds if and only if L^{p−1}φ ≡ φ (mod p). This reduces (a) to a finite check. Read.
- **Nothing on mod 3 or mod 8.** Moonshine papers were seen as snippets only. OEIS has no entry.

**H45, sources.**
- **Same data, no statement.** Garvan, arXiv:1907.04803, lists the coefficients of F0, F1 and F2. They agree with the register, but the paper states no ordering. Read.
- **A caveat.** The ordering needs the convention a1(0) = 1, which is the one the register uses. It is probably a short consequence of the definitions.

## Group C: stackings of layers, Gaussian energies

| id | verdict | closest sources | what may remain new |
|---|---|---|---|
| H103 (ABC minimises) | PARTIAL | Bétermin–Petrache, arXiv:1607.08716 (J. Math. Phys. 2017), Thm 1.1 (1)–(2): the \|H\|-periodic stackings minimise among all periodic stackings when α ≥ 1/(2πt²); part (3) holds for every α among periods ≤ \|H\|; Ex. 2.6: θ_FCC < θ_HCP for every α (read, and checked again) | every scale and every period; the register's spectral and Jensen argument avoids their convexity condition |
| H104 (AB maximises) | NOT FOUND as a theorem | Robles-Navarro, Cooper, Travesset, Schwerdtfeger, arXiv:2611.07197: numerical, Lennard-Jones only, no theorem (read) | the maximiser statement for every Gaussian |
| H132 (ABC still minimises without the constraint) | PARTIAL | Bétermin–Petrache Thm 1.1 allows equal adjacent layers, for α ≥ 1/(2πt²) only | every scale |
| H135 (four registries, cycle ABCD) | PARTIAL (inference, to be checked) | Bétermin–Petrache Thm 1.1 may apply if the four classes of (1/2)A2/A2 satisfy their Def. 2.3; they do not state this case | small scales and long periods |
| H131 (honeycomb layers, coupling b(q)) | NOT FOUND | Bétermin, arXiv:2008.00676, Remark 3.1, explicitly excludes honeycomb (read) | the reduction, and the order ABC < AB < AA at every scale |
| H138 (depleted Z²) | NOT FOUND | arXiv:2008.00676 answers a different question (which lattice minimises after removing kL) | the comparison at equal density |

## Group B: dissections, Schur's polynomials

| id | verdict | what may remain new |
|---|---|---|
| H162 (3-dissection of the Göllnitz–Gordon continued fraction) | NOT FOUND | the 3-dissection and its three closed forms |
| H163 (3-dissections of McLaughlin's R_(7,t)) | NOT FOUND | the seventeen closed forms |
| H164 (6-dissection of R(q)) | NOT FOUND | the four closed forms; this rests on H161 being unpublished too |
| H27 (cyclotomic factors of Schur's polynomials) | PARTIAL, more than the register said | that the list of cyclotomic factors is complete |
| H75 (irreducibility of the cofactor) | NOT FOUND | the whole statement; the 38 certificates prove only those polynomials |

**H162, sources.**
- Mc Laughlin, arXiv:1906.11978, Cor. 5.1, gives the 4-dissection of 1/GG (after Hirschhorn 2001 and Chen–Huang 2005). His identity (5.2) gives p-dissections only when p divides the period, here 8. Read.
- arXiv:1911.07148, Thm 10.5, is an 8-dissection (Hirschhorn). Snippet only.
- Not opened: Chen–Huang 2005; Hirschhorn 2001; the chapter of *The Power of q* on this continued fraction.

**H163, sources.**
- Mc Laughlin, "m-Dissections of some infinite products…", Ramanujan J. 59 (2022). Author version read.
  - Thm 3.1 needs gcd(m,6) = 1.
  - §6 says the method cannot handle m = 3^k.
- Daniels–Huber–Mc Laughlin–Ye, arXiv:2603.04666, treats p ≡ 1 (mod 4). Abstract only.

**H164, sources.**
- Berndt–Rebák survey, arXiv:2512.19952, has no dissection of R(q). Read.
- arXiv:1906.11978 §5 has 2-, 3-, 4- and 6-dissections of other continued fractions (Lin, order 12; Hirschhorn–Roselin, cubic). Read.

**H27, sources.**
- Cigler, arXiv:1604.07977, read; the orchestrating agent reread Lemma 1.1, eqs. (1.6)–(1.7), Thm 1.2 and Thm 2.1. In the register's notation, L0(q,M) = F_{M+1} and L1(q,M) = G_M.
  - Lemma 1.1 (Carlitz): Φ_M divides F_{M+1} exactly when M ≡ ±2 (mod 5).
  - Eqs. (1.6)–(1.7) (Pan) and Thm 2.1: Φ_d divides both families when 5 | d and d divides the index.
  - Thm 1.2 (Pan, Discrete Math. 306, 2006): [p]_q divides G_{p−1} for primes p ≡ ±1 (mod 5). This is the Φ_{M+1} case for L1, for primes.
- Whether Pan's table extends this to every M is to be checked. The register's statement that the L1 family was "not found" must be corrected.

**H75, sources.**
- Cigler, arXiv:0805.0415 and arXiv:2209.08878, read: nothing on the irreducibility of the cofactor.
- Levy (Fibonacci Quarterly), snippet only: covers ordinary Fibonacci polynomials, another family.

## Group D: sums of norm squares, asymptotic tails, a companion identity

| id | verdict | what may remain new |
|---|---|---|
| H76 (squares of Loeschian numbers) | NOT FOUND | the exact table, the exceptions 121 and 137, and the 16n propagation lemma |
| H107, H109, H166 (other norm squares) | NOT FOUND | the exact exception lists |
| H88 (tail for Σ q^(n(n+1)/2)(−q;q)_n) | PARTIAL | only the explicit normalisation for this function |
| H89 (tail for ψ₀) | PARTIAL | only the explicit normalisation for ψ₀ |
| H90 (companion of p025-05 with φ₁) | NOT FOUND, probably known | nothing until the paywalled sources are read |

**H76, H107, H109, H166, sources.**
- Kawada–Wooley, J. reine angew. Math. 512 (1999), read. They treat sums of squares of the values of x² + xy + y² through the identity x⁴ + y⁴ + (x+y)⁴ = 2(x² + xy + y²)². Their results are asymptotic only.
- No exception list was found in OEIS (five searches). This is a search result, not a proof of absence.

**H88, sources.**
- Hikami, arXiv:math-ph/0506073, §3, read; the orchestrating agent reread eqs. (3.18)–(3.19).
- The generating function cosh(3y)/(2cosh(10y) − 1) = cosh(3y)cosh(5y)/cosh(15y) is, up to cos ↔ cosh, Hikami's 2cos(5x)cos(3x)/cos(15x). That function generates L(−2k, χ₆₀^(1,1,2)), whose classes are 7, 13, 17, 23 mod 60.
- Hikami uses it for the false theta function χ₁* of the fifth order. These are also the Witten–Reshetikhin–Turaev invariants of the Poincaré sphere, by Lawrence and Zagier.
- The same classes appear in Garvan, arXiv:1907.04803, Thm 5.3.

**H89, sources.** The same as H88, with cos(9x) and the classes 1, 11, 19, 29.

**H90, sources.**
- Read, with nothing found: Choi's RIMS survey (2006), Garvan arXiv:1907.04803, Aronia–Mortenson arXiv:2605.05186.
- The natural sources were not opened: Andrews–Berndt, Lost Notebook Parts II and V; Andrews, Trans. AMS 1986.
