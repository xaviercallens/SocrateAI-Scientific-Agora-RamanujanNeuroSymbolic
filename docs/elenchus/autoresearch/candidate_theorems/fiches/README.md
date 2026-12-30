# Fiches T1 to T10 (30 December 2026)

There is one fiche per candidate theorem. Each is in French, 4 to 6 pages, with TeX, PDF, scripts and their outputs.

**Who wrote them.** Each fiche was written by its own AI agent (Claude). The agents worked in parallel from one brief. The orchestrating agent recompiled every fiche, scanned all ten for novelty wording, and spot-checked one cited source (arXiv:2609.13131, about T1). It did not read the fiches line by line.

**Who checked them.** No human and no other model family has reviewed them. The cross-family reading by agy is requested (`../../verification/candidate_theorems/brief.md`) and has not run. No register status was changed.

| fiche | statement | standing after the fiche | physics |
|---|---|---|---|
| T1 | H161, 3-dissection of R(q) | proof written earlier; D = level-45 eta quotient, W45-related to Baxter's order parameter; β = 1/9 explained | DIRECT for A0, A2 (densities); NONE for A1 (test negative) |
| T2 | H103 + H104 + H132, stacking sandwich | proof rewritten and checked step by step; one-line convexity; non-periodic and completely monotone extensions | DIRECT for Gaussian-core energies |
| T3 | H131 (+ H132, H135), honeycomb stackings | H131 and H135 proved for all words and scales; the m-register case is reduced to a numerical positivity (conjecture) | DIRECT for model energies; NONE for real graphite |
| T4 | H164, 6-dissection of R(q) | proved, conditional on T1, by the modular-function method (Γ1(60), valence bound) | test negative; SPECULATIVE |
| T5 | H162, Göllnitz–Gordon 3-dissection | three forms proved by the H161 method (pentagonal-theorem lemma); a fourth component proved too | DIRECT: GG is a ratio of NS characters of SM(2,8) (Melzer), checked to t^1499 |
| T6 | H163, level-7 3-dissections | all 18 components proved, using Jacobi triple product and Weierstrass certificates (159 relations); an order-3 symmetry | DIRECT: quotients of M(2,7) characters; density test not run (source paywalled) |
| T7 | H12 mod 7, ω(q) | checked to n ≤ 2,100,000; reduced to a level-2 modular-form congruence (assumes Wang's lemma) | NONE (no order-7 element in the umbral groups) |
| T8 | H14 (b)–(d), K3 elliptic genus | (b), (c), (d) proved by hand; 27 and 2^7 divisibility conditional on Gannon 2016 | DIRECT: BPS index; the twined genus 3A vanishes on D ≡ 1 mod 3 |
| T9 | H42, rank and crank | m = 0 proved (known, Chen–Ji–Zang); threshold 0.948 m² explained heuristically, with correction −0.27 m | NONE |
| T10 | H76, H107, H109, H166, Waring for norm squares | local obstructions, 121, 137 and 4-descent proved; no-fourth-family still open | NONE for the Waring statements |

Rebuild: in each folder run `pdflatex fiche_Tn.tex` twice.
