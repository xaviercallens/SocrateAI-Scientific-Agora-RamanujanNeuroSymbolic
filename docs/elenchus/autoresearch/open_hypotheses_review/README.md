# The open hypotheses H01–H88: literature first, then proof or counter-example

Written 2026-12-28 by an AI agent (Claude), at the owner's request: take the hypotheses of the register that are
still open, check in the literature that each is not already known, then push each to a proof or a
counter-example. No human has read this. Nothing here is a novelty claim. The register itself is not changed:
changing a status is the owner's decision.

**Update, later on 2026-12-28.** The owner then asked to finalise: the register now gives H68, H84 and H85 the
status `known` and H45 the level L (register section 4). The list below is the state before that change.

## Which hypotheses are open

Of the 88 hypotheses of rounds 1 to 8 (register on `main`, `docs/elenchus/autoresearch/REGISTER.md`), these are
`keep` without a general proof: H11, H12, H14, H42, H68, H75, H82 (level F, finite check), H78, H80, H81, H83,
H84, H85, H87, H88 (level C, certified computation), and the open parts of H27 (completeness of the list of
cyclotomic factors), H61, H62, H71 and H76 (the converse). H45 was settled the same night (folder
`../hypothesis_h45`).

## Literature first

A search was made for H12, H14, H42, H68, H84, H85 and H88 (web, arXiv, alphaXiv; a sub-agent read the papers;
each claim below that decides a status was checked again here in the PDF, with the line quoted). Sources whose
full text could not be read are named as such.

| Hypothesis | What the literature says | Status proposed (owner's decision) |
|---|---|---|
| H68 (crank tables of page 61 complete) | O.-Y. Chan, *Some asymptotics for cranks*, Acta Arith. 120 (2005) 107–143, Corollary 2.1.2: "Ramanujan's 10 tables are complete" (asymptotics by the circle method, then a computer check up to the point where the coefficients become monotone). Ramanujan's table 3 misses `n = 214`, which the repository had found; Chan's statement is for the corrected tables. | `known` |
| H84 (honeycomb against triangular) | Faulhuber, Shafkulovska, Zlotnikov, *A note on energy minimization in dimension 2*, arXiv:2306.16266 (Proc. AMS Ser. B 11 (2024)), Theorem 1.1: for every `α > 0`, at density 1, the hexagonal lattice has a smaller Gaussian energy than the honeycomb structure. With `p = e^{-α}`-type scaling this is the inequality of H84. | `known` |
| H85 (kagome against triangular) | Follows from the universal optimality of the hexagonal lattice among periodic configurations, a 2026 preprint, and its strict form, Faulhuber–Petersen, arXiv:2611.06278 (abstract read: "the hexagonal lattice is the only periodic configuration with this property"). Both are preprints; their proofs were not read. | `known`, from preprints |
| H12, modulus 5 | Waldherr, arXiv:1003.4433, Theorem 1.1: `a_ω(40n+27) ≡ a_ω(40n+35) ≡ 0 (mod 5)`, which is the claim (the classes `n ≡ 3 (mod 8)` with `((3n+2)/5) = -1` are `n ≡ 27, 35 (mod 40)`). | `known` (this part) |
| H12, modulus 11 | Wang, J. Number Theory 175 (2017), found "many new congruences ... modulo 11" for `p_ω(n) = a_ω(n-1)` (quoted in Baruah–Begum, arXiv:1908.07741, p. 2) and the identity `∑ p_ω(8n+4) qⁿ = 4 E₂¹⁰/E₁⁹` (their eq. (1.9)). From this identity the claim follows in two lines (below). Wang's paper itself was not opened. | very probably `known` |
| H12, modulus 7 | Not found. Chen–Chen–Garvan (arXiv:2407.07107) treat powers of 7 on other classes. | open |
| H14 | Not found for the coefficients `c(D)` of `2φ₀,₁`; congruences are known for the Mathieu-moonshine coefficients `A(n)`, a different sequence. | open |
| H42, `m = 0` | Chen, Ji, Zang, arXiv:1704.00882 (abstract): `N(≤m,n) ≤ M(≤m,n)` for `m < 0`, `n ≥ 1`. At `m = -1`, by the symmetries `N(-m,n) = N(m,n)`, `M(-m,n) = M(m,n)`, this is `M(0,n) ≤ N(0,n)` (the reduction is ours). | `known` (this part) |
| H42, `n ≥ m²`, `m ≥ 7` | Not found. Known asymptotics are for fixed `m` (Andrews–Dyson–Rhoades; Bringmann–Dousse; Dousse–Mertens) and give no explicit region. | open |
| H88 | Not found: the full asymptotic expansion of `∑ q^{n(n+1)/2} (-q;q)_n` with the generating function `cosh(3y)/(2cosh(10y)-1)` was in no source read. | open |

## H12 modulo 5 and 11 from Wang's identity

`c(n)` is the coefficient of `qⁿ` in `ω(q)`, `Eₖ = ∏ (1 - q^{kj})`. Wang's identity reads
`∑ c(8m+3) q^m = 4 E₂¹⁰ / E₁⁹` (checked here for `m ≤ 48`, `omega_dissection.py`).

- Modulo 11: `E₁¹¹ ≡ E₁₁` and `E₂¹¹ ≡ E₂₂`, so `E₂¹⁰/E₁⁹ ≡ (E₂₂/E₁₁) · E₁²/E₂`, and `E₁²/E₂ = ∑_k (-1)^k q^{k²}`
  (Gauss). The first factor is a series in `q¹¹`, so the coefficient of `q^m` is `0 (mod 11)` unless `m` is a
  square modulo 11. For `n = 8m+3`, `3n+2 = 24m+11 ≡ 2m (mod 11)` and `(2/11) = -1`, so `m` is a square mod 11
  exactly when `((3n+2)/11) = -1`: when `((3n+2)/11) = +1`, `11 | c(n)`. This is the claim of H12.
- Modulo 5: `E₁⁹ = E₁¹⁰/E₁ ≡ E₅²/E₁`, so `E₂¹⁰/E₁⁹ ≡ E₁₀² E₁ / E₅²`, and `E₁ = ∑ (-1)^k q^{k(3k-1)/2}` (Euler). A
  coefficient at `m` survives only if `24m + 1 ≡ (6k-1)²` modulo 5 for some `k`, that is if `4m+1` is a
  square mod 5; for `n = 8m+3`, `3n+2 ≡ 4m+1 (mod 5)`. This gives Waldherr's congruence again.
- Modulo 7 the claim is on `n ≡ 7 (mod 8)`. The piece `∑ c(8m+7) q^m` is not an eta quotient (its product
  exponents are not integers, `omega_dissection.py`): of the eight pieces only `8m+1`, `8m+3`, `8m+5` are, namely
  `2 E₂¹⁶/(E₁¹¹E₄⁴)`, `4 E₂¹⁰/E₁⁹`, `8 E₂⁴E₄⁴/E₁⁷`. The argument above does not apply; a proof would need the
  mock modular theory (as in Waldherr or Chen–Chen–Garvan).

These two derivations are written here, not in Lean.

## Computations (exact)

- `h12_hunt.py`: coefficients of `ω(q)` modulo `385 = 5·7·11` for `n < N`, checked against an exact
  computation for `n < 400`; then the three claims. For `n < 160000`: 8 000 values of `n` tested for 5, 8 572 for 7, 9 090 for 11; no exception (`outputs/h12_n_below_160000_output.txt`).
- `h14_hunt.py`: `φ₀,₁ = 4 ∑ᵢ (θᵢ(τ,z)/θᵢ(τ,0))²`, coefficients modulo 120 (exact for small `N`; the known
  values `c(-1) = 2, c(0) = 20, c(3) = -128, c(4) = 216, c(7) = -1026` of `2φ₀,₁` are recovered). For `0 < D < 99996`: (a) tested on 9 999 values of `D`, (b) on 16 666, (c) on 16 665, (d) on 37 498; no exception (`outputs/h14_D_below_100000_output.txt`). A first version of the script computed the signs `(-1)^r` with negative `r` as floating-point numbers; its run modulo 120 gave the same counts, and the run kept here is the one of the corrected script.
- `h42_hunt.py`: `M(m,n) - N(m,n)` from the generating functions of Andrews–Garvan (crank) and of the rank,
  exact integers, for `60 ≤ m ≤ 260` and `0.9 m² ≤ n ≤ 1.02 m²`. No `n ≥ m²` with `M(m,n) > N(m,n)`. The last
  `n` with `M > N` divided by `m²`: 0.9436 (m = 60), 0.9459 (110), 0.9467 (160), 0.9471 (210), 0.9474 (260): it
  grows slowly and stays well below 1 (`outputs/h42_m60_to_260_output.txt`). Not a proof.

## What was not attempted, and why

- H11, H88 (asymptotic expansions), H42 for all `m`, H76 converse, H27 converse: each needs an analytic or
  algebraic argument that was not found (uniform asymptotics with explicit errors; a local-global theorem for
  sums of squares of Loeschian numbers; the values of Schur's polynomials at roots of unity, whose monodromy
  matrix over one period has no simple closed form when `5 ∤ d`, as computed here).
- H75, H82: their statements are finite and already settled by exact computation (irreducibility certificates;
  exact rank); what remains is a Lean version or a statement for all `M` (H75) or for the infinite table (H82,
  which needs a decomposition into Hecke eigenforms; no computer algebra system is installed here).
- H78, H80, H81, H83: certified by interval arithmetic (computer-assisted proofs, not in Lean).

So, of the open hypotheses examined, none was refuted, three are in the literature (H68, H84, H85, the last
from preprints), two parts of others are in the literature (H12 mod 5, H42 for `m = 0`), one part follows in
two lines from a published identity (H12 mod 11), and three remain open with more evidence (H12 mod 7, H14,
H42).

## Sources

- O.-Y. Chan, Acta Arith. 120 (2005) 107–143 (PDF read, Corollary 2.1.2).
- M. Faulhuber, I. Shafkulovska, I. Zlotnikov, arXiv:2306.16266 (PDF read, Theorem 1.1).
- M. Faulhuber, P. Petersen, arXiv:2611.06278 (abstract read).
- M. Waldherr, arXiv:1003.4433 (PDF read, Theorem 1.1).
- N. D. Baruah, N. M. Begum, arXiv:1908.07741 (PDF read, p. 2–3, eq. (1.9)).
- W. Y. C. Chen, K. Q. Ji, W. J. T. Zang, arXiv:1704.00882 (abstract read).
- L. Wang, J. Number Theory 175 (2017) 51–65 (not opened).
