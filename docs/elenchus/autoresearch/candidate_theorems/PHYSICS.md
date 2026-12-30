# Physical readings of the candidate theorems (30 December 2026)

Written by AI agents and no human has reviewed it: a sub-agent did the search, and the orchestrating agent checked the algebra marked "checked".

**Method.** We looked first in the owner's own repositories, then in the literature.
- **Read locally:** `rama`, plus greps of `SocrateAI-Scientific-Agora-K3-DarkMatter` and `optfrust-pb2b`.
- **Read on GitHub:** `SocrateAI-Scientific-FrustratedMatter`, `AutoEvolve-K3xT2`.
- **Not read:** DarkMatterK3-Home and the astrophysics repositories.

**Labels.**

| label | meaning |
|---|---|
| DIRECT | the mathematical object is literally a physical quantity in a known model |
| PLAUSIBLE | a known model where it should appear, not yet checked |
| SPECULATIVE | a possible link with no support yet |
| NONE | no link found |

Each entry ends with one computation that would test the link.

## T1 (H161): DIRECT

This is in `../hypothesis_h161/PHYSIQUE_2026-12-29.md`. The two non-trivial components of the 3-dissection are, up to a common product, Baxter's sublattice densities ρ1 and ρ2 of hard hexagons in the ordered phase. The densities and the Fricke relation were checked to 1e−40.

## T2, T3 (stackings): DIRECT for model energies

**Owner's work.** FrustratedMatter, `experiments/K_stacking_extremes`, proves E(ABC) ≤ E(s) ≤ E(AB) for every completely monotone pair potential.
- Its README names the soft-matter systems where such potentials are used: microgels, star polymers, coated colloids, Rydberg-dressed atoms.
- It excludes SiC, because the proof needs positive weights.
- H131 (honeycomb layers) and H135 (four registries) are not in it.

**Literature.**
- The expansion in ρ_k has the form of an axial Ising (ANNNI) polytype model with interlayer couplings J_k ∝ x^{k²}. ANNNI models are used for SiC polytypes (Price and Yeomans 1984; cond-mat/9709191; 1903.01936).
- Gaussian-core FCC ground state at low density: cond-mat/0506012.
- With attraction, other stackings can win: Lennard-Jones polytypes, arXiv:1705.01751.
- For graphite (Nery, Calandra, Mauri, arXiv:2011.09614), rhombohedral and Bernal stackings differ by about 0.1 meV per atom. The sign of that difference depends on the functional and the temperature.

**Reading.**
- **Valid for:** purely repulsive Gaussian or completely monotone interactions, such as the Gaussian-core model and ultrasoft colloids at T = 0.
- **Not valid for:** metals, SiC or real graphite, where the effective couplings change sign. "ABC < AB" for honeycomb layers (H131) is therefore not a prediction for graphite. Only "AA is highest" agrees with what is known.

**Test.** Fit J_k = (θ_0 − θ_τ)·x^{k²} to a published Gaussian-core FCC–HCP lattice-sum difference at one density. Then compare the predicted dhcp/HCP energy ratio with a direct lattice sum.

## T6 (H163, level 7): DIRECT that R_(7,t) is a character quotient; PLAUSIBLE as a ratio of densities

**Checked.** The characters of the minimal model M(2,7) (c = −68/7) are, up to powers of q, χ_i ∝ (q^i, q^{7−i}, q^7; q^7)_∞/(q;q)_∞ for i = 1, 2, 3 (Andrews–Gordon, k = 3). Hence:
- R_(7,1) = χ_2/χ_1;
- R_(7,2) = χ_3/χ_2;
- R_(7,3) = χ_1/χ_3.

This is the level-7 analogue of R(q) = χ_{1/5}/χ_0 for Lee–Yang M(2,5).

**Literature.**
- Andrews–Baxter–Forrester, J. Stat. Phys. 35 (1984): local height probabilities of RSOS models lead to Gordon's identities.
- Andrews–Baxter, "Lattice gas generalization of the hard hexagon model" II–III: local densities.

**Owner's work.** A weak link only: the K3-DarkMatter repository works at level 7 (Cooper's s7 kernel), but with a different object.

**Open.** The "3" of the 3-dissection comes, for hard hexagons, from the three sublattices of the triangular lattice. For the square-lattice RSOS models there are two.

**Test.** Compute the sublattice densities of the Andrews–Baxter generalized hard hexagons (Part II). Check whether their ratios are ratios of the H163 components divided by a common product, as for H161.

**Tested in a substitute model (H169, H170, 30 December 2026).** The unification conjecture was frozen as H169. H169 was inconclusive because its comparison lacked y³ → y. H170 is the corrected test.
- **Calibration.** A three-sublattice CTM-type weight, calibrated on Baxter's regime-II sums, reproduces both T1 relations. It also fixes the sign of K (minus).
- **Level 7.** With Gordon's rule, the same weight gives no ratio matching any T6 component ratio. Its sums are not even products.
- **Conclusion.** The level-7 link stays open. The simplest model is ruled out, and the real Andrews–Baxter model still has to be read.

## T5 (H162, Göllnitz–Gordon): PLAUSIBLE that GG is a character quotient; SPECULATIVE for the dissection

**Literature.** Melzer, hep-th/9412154, and Berkovich, hep-th/9507072 and 9508110, write the NS characters of the N = 1 superconformal model SM(2,8) as products mod 8 of Göllnitz–Gordon type. Then the ratio of two of them would be GG(q^{1/2})^{±1}. This is derived from a snippet, not computed.

**Test.** Expand Melzer's eq. (1.7) at k = 2 and compare χ_1/χ_2 with GG(q^{1/2})^{±1} coefficient by coefficient.

## T4 (H164, 6-dissection of R(q)): SPECULATIVE

The components are the even and odd parts, in y = q³, of the components of T1. So they inherit the hard-hexagon reading only through the map x ↦ −x of Baxter's variable, which has no known physical meaning.

**Test.** Check whether C(x)·[A0(y) ± A0(−y)]/2 equals [ρ1(x) ± ρ1(−x)]/2 times a single product.

## T7 (H12, ω(q) mod 7): PLAUSIBLE moonshine link; NONE for the congruence itself

**Literature.**
- Cheng–Duncan–Harvey, "Umbral moonshine and the Niemeier lattices", arXiv:1307.5793 (snippet), list 2q^{2/3}ω(q) among the McKay–Thompson series of umbral moonshine. Its coefficients would then be graded dimensions of a module for an umbral group.
- Hikami, arXiv:math-ph/0506073, Thm 7, read: ω*(q) gives the Witten–Reshetikhin–Turaev (Chern–Simons) invariant of the Seifert manifold M(2,2,3).

**Test.** Find the umbral group at that lambency.
- If it has elements of order 7, test c(n) ≡ c_g(n) (mod 7).
- If not, the law cannot come from that group.

## T8 (H14, K3 elliptic genus): DIRECT that c(D) counts BPS states; PLAUSIBLE symmetry explanation mod 3

**What c(D) is.** The Fourier coefficients of the K3 elliptic genus are an index of BPS states: D1–D5 systems, string theory on K3. Their N = 4 multiplicities are M24 representations (Eguchi–Ooguri–Tachikawa, arXiv:1004.0956).

**Owner's work.** AutoEvolve-K3xT2, `src/eft/m24_moonshine_potential.py`, holds these multiplicities A1 to A14, corrected on 29 Dec 2026.

**Checked.** For g of order 3 in a finite group and any (virtual) representation V, χ_V(g) − dim V is an integer divisible by 1 − ω in Z[ω]. So it is divisible by 3. Hence c(D) ≡ c_g(D) (mod 3) for the twined genus of g. This explains nothing yet, but it turns (b) and (c) into statements about the 3A and 3B twined genera. Mod 8 is not reached this way.

**Test.** Compute the 3A and 3B twined elliptic genera (Cheng 2010; Gaberdiel–Hohenegger–Volpato 2010) and test c_g(D) ≡ 0 (mod 3) on D ≡ 1 (mod 3).

## T9 (H42) and T10 (norm squares): NONE

No physical reading of the rank or the crank was found; every source is combinatorial. The Waring statements of T10 have no physical reading either.

## What is established, and what is only suggested

**Established:**
- The hard-hexagon densities of T1.
- The stacking energies of T2 and T3 in Gaussian-core-type models.
- The BPS index c(D) of T8.
- R_(7,t) as a quotient of M(2,7) characters.

**Suggested only:**
- Every physical role of the 3- and 6-dissections beyond T1.
- The symmetry explanations of the congruences.
