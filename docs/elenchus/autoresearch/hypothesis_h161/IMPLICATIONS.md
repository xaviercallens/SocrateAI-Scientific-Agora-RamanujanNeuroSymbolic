# H161: what the theorem gives, and where it might help

Written 2026-12-29 by an AI agent, at the owner's request. Not read by a human or by a second model family.
Tags, as in `docs/elenchus/lost_notebook/IMPLICATIONS_MATH.md`: **[Proof]** follows from `PROOF.md` by algebra;
**[Layer-0]** exact check by `corollaries_check.py` (400 coefficients in x = q^3; 11 checks and 4 altered
statements that must be rejected); **[Literature]** quoted, with a key of `dualscale/refs/bib/dualscale.bib`, and
always from memory here: none of these sources was opened for this file; **[Interpretation]** a reading, not a
result; **[Conjecture]** a question, with nothing behind it yet.

Standing of the theorem itself: proved by a written proof for every q (`PROOF.md`), not found in the sources
searched; not in Lean, not read by a human. The wording "proved" is the owner's decision of 2026-12-29.

Notation of `PROOF.md`: x = q^3, u = H/G = A0 + q A1 + q^2 A2, 1/u = B0 + q B1 + q^2 B2, j_r = [r][15-r][15],
D = A1 B0 - x A2 B2.

## 1. Number theory: what follows at once

1. **Products of components are single products.** **[Proof] [Layer-0]**
   - A2 B0 = D^2 = (j_3 j_6)^2 / j_5^4. The product of the "last" component of u and the "first" of 1/u is the
     square of the determinant, an eta quotient: ((x^3;x^3)(x^15;x^15))^2 / (x^5;x^5)^4.
   - A1 B2 = -x j_1 j_2 j_4 j_7 / j_5^4.
   - A0/A2 = (j_7 - x j_2)/j_3 and B1/B0 = (j_4 + x j_1)/j_6: the two components that are not single products are a
     single product times the 0-component of f(-q^2,-q^3), respectively the 1-component of f(-q,-q^4).
2. **Convolutions between the coefficients of u and of 1/u.** Writing u = sum u_n q^n and 1/u = sum v_n q^n, the
   identity D = -(x^3;x^3)(x^15;x^15)/(x^5;x^5)^2 says that
   sum_k (u_(3k+1) v_(3(n-k)) - u_(3k+2) v_(3(n-k-1)+2)) is the n-th coefficient of an eta quotient of level 15.
   The three relations from u * (1/u) = 1 by residue class hold as well. **[Proof] [Layer-0]**
3. **Arithmetic of the coefficients in each class modulo 3.** Each of A1, A2, B0, B2 is an infinite product with
   exponents of period 15 in x, so u_(3n+1), u_(3n+2), v_(3n), v_(3n+2) are counts of partitions into parts in
   residue classes modulo 15, with signs given by the numerator: the tools that exist for products (vanishing
   coefficients, sign patterns, congruences by dissection again) apply to them directly. **[Interpretation]**
   Observed on 400 coefficients each: the only zero coefficients are u_3, u_13, u_8, u_23 (already known for u) and
   v_9, v_4, v_2. **[Layer-0]** The sign of u_n depends on n modulo 5 for n >= 40 (Andrews, Hirschhorn)
   **[Literature: Andrews1981LN3, Hirschhorn1998] [Layer-0 on 40 <= n < 1200]**; the theorem does not add to that.
4. **The modular equation of degree 3.** Ramanujan's relation (v - u^3)(1 + u v^3) = 3 u^2 v^2 between
   u = R(q) and v = R(q^3) **[Literature, from memory; no key: Berndt's Part III was not opened] [Layer-0 to
   q^1199]** is a relation between u and its dilation. The 3-dissection is the other half of the same picture:
   it writes the three "conjugates" u(w^k q) (w a cube root of 1) through theta products in q^3. Together they
   should give the trace and norm of u over the field of functions of q^3 in closed form; the norm of the
   denominator is step 3 of the proof. Not worked out here. **[Interpretation]**
5. **A method, not only a result.** The proof uses: a theta numerator and denominator split modulo m, a norm over
   the m-th roots of unity computed on the products, and Weierstrass relations found by linear algebra over a
   finite list. Nothing in it is special to the modulus 5 or to m = 3. The components that RAMA refused for the
   Goellnitz-Gordon fraction, for the septic quotients and for the 6-dissection of u (H156 to H158) are the
   natural next targets. **[Conjecture]** (that the method closes them; not tried).
6. **Formalisation.** Steps 4 and 5 of the proof are polynomial identities (`ring` in Lean). What is missing in
   Mathlib is Jacobi's triple product in the form used and the three-term relation. A Lean proof of the theorem
   given those two as hypotheses is within reach. **[Interpretation]**

## 2. Physics: where the same functions live

Nothing in this section is a result of this repository. It says where G, H and u occur, and what the theorem
would have to be compared with.

1. **The hard-hexagon model.** Baxter solved the lattice gas of hard hexagons on the triangular lattice exactly;
   its free energy and sublattice densities are written with the Rogers-Ramanujan functions G and H, and
   Andrews showed how identities of Rogers-Ramanujan type enter. **[Literature: Baxter1980,
   Andrews1981HardHexagon]** The model orders on one of three sublattices: the number 3 is built in. From memory,
   the order parameter of the ordered phase is a quotient of the shape Q(x)Q(x^5)/Q(x^3)^2 with
   Q(x) = (x;x)_inf, in Baxter's own variable. **[Literature, from memory, not opened; the exact formula must be
   checked before any use]** The determinant D of the theorem is -Q(x^3)Q(x^15)/Q(x^5)^2: the same three
   ingredients (Q at arguments in ratio 1, 3, 5 up to a dilation), in another arrangement.
   **Update, 2026-12-29: partly settled.** Details, scripts and caveats are in `PHYSIQUE_2026-12-29.md` § 1.
   The source is Baxter's formulas as quoted by [Campbell2024RRStatMech]; the original paper was not opened.
   - **[Layer-0] Densities.** In the ordered regime, u = H/G = (xz)^(-1/5), where z is the activity. The
     sublattice densities are rho1 = C A0(x^3) and rho2 = rho3 = C x^2 A2(x^3), with
     C = f(-x,-x^4) P(x^3) / Q(x^3)^2 and P the norm factor of the proof. This holds on 84-87 exact
     coefficients.
   - **[Layer-0] Checks on the quoted formulas.** rho1 - rho2 gives the order parameter quoted above. The mean
     density (rho1 + 2 rho2)/3 equals z dln(kappa)/dz on 40 coefficients, once the prefactor of kappa is
     corrected to x^(-1/3).
   - **[Proof] + [Layer-0] D and the order parameter.** D is the order parameter
     eta(t)eta(5t)/eta(3t)^2 under the Fricke involution t -> -1/(15t), times -(sqrt5/3) x^(-1/3). This is a
     one-line eta computation, checked numerically to 1e-40.
   - **[Interpretation] What H161 adds.** The ratio rho1/rho2 already follows from step 1 of the proof. What
     H161 adds is that the common factor C is a single product.
   - **[Conjecture] Still open.** Is A1 a Baxter quantity? Do the B_i match quantities of the fluid phase?
2. **The Lee-Yang conformal field theory.** Up to powers of q, G and H are the two characters of the minimal
   model M(2,5), which describes the Yang-Lee edge singularity. **[Literature: Cardy1985; the identification of the
   characters is standard and quoted from memory]** The 3-dissection sorts the states of each character by their
   level modulo 3. That sorting is what a Z_3 cyclic orbifold, or a torus partition function with modular
   parameter 3 tau (the Hecke image T_3), needs. The proof's step 1 gives it for the theta numerators themselves:
   f(-q,-q^4) = j_6 - q(j_4 + x j_1), f(-q^2,-q^3) = (j_7 - x j_2) - q^2 j_3. **[Proof]** for the two formulas;
   **[Interpretation]** for the use.
3. **Black-hole counting in this repository.** The repository's physics notes use mock theta functions and the
   elliptic genus of K3, not the Rogers-Ramanujan functions. The theorem does not bear on them.
   **[Interpretation]**

## 3. Astrophysics

No application to astrophysics was found, and none is claimed. The functions of the theorem occur in
two-dimensional statistical mechanics and conformal field theory (section 2); a route from there to an
astrophysical observable would be a new idea, not a consequence. Stating one here would be invention.

## 4. What to do next, cheapest first

1. Read Baxter's paper (or chapter 14 of his book) and compare its order parameter and densities with D, A_i, B_i
   (section 2.1). One afternoon; a yes or a no.
2. Work out the trace and norm of u over functions of q^3 from the theorem and the modular equation (section 1.4).
3. Run the method on H156 to H158 (section 1.5), each as a frozen hypothesis.
4. Lean: the algebraic core, with the two classical theorems as hypotheses (section 1.6).
5. A human reading of `PROOF.md`, and the books not opened (Andrews-Berndt, Hirschhorn).
