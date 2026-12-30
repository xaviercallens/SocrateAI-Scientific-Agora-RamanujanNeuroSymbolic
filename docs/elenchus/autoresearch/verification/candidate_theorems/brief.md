# Cross-family reading: candidate theorems T1 to T10 (statements not found in the sources consulted)

You did not write any of this. The producer is Claude (Anthropic). You are a reviewer from another model family: try to refute it.

The project's method applies:
- the producer is never the verifier;
- statements are frozen before they are tested;
- every check has controls that must fail;
- evidence is reported as it is, with negative results;
- nothing is called new without a source search, and "not found" is never "new".

## Files

The operator copies these into `./in`, keeping repository paths under `docs/elenchus/autoresearch/`:
- `candidate_theorems/CANDIDATES.md`: the ten candidate statements, their standing, what is known, what a proof needs.
- `candidate_theorems/PHYSICS.md`: the physical readings proposed. Check every claim of a link.
- `LITTERATURE_KEEP_2026-12-30.md`: the literature survey of 30 December 2026.
- `hypotheses/H103.md`, `H104.md`, `H131.md`, `H132.md`, `H135.md`: stacking statements, with the written arguments of H103, H104 and H131. Read them in full.
- `hypotheses/H12.md`, `H14.md`, `H42.md`, `H162.md`, `H163.md`, `H164.md`, `H76.md`, and the matching `results/*.json`.
- `experiments/r14_forms.py`: the closed forms of T4 to T6, as data.
- The producer's experiments, which you may read but must not trust:
  - `experiments/h103.py`, `h104.py`, `h131.py`;
  - `h12.py`, `h14.py`, `h42.py`, `h76.py`;
  - `h162.py`, `h163.py`, `h164.py`, `r14_common.py`.

## Steps

Save `out/REPORT.md` after every step, with a "Not checked" section kept up to date.

1. **T2 and T3: read the written proofs.**
   - Read the proofs of H103 (spectral measure, convexity in u = cos 2πf, Jensen), H104 (chord bound) and H131 (pair counts, b(q)) line by line.
   - Is each step correct for every scale x in (0, 1) and every period L?
   - Compare with Bétermin–Petrache, arXiv:1607.08716, Thm 1.1. Does the written argument really remove their condition α ≥ 1/(2πt²)? Does it reduce to their theorem at large α?
   - Give a counterexample word and scale if a step fails.

2. **T4 to T6: recompute with your own code.**
   - Use your own code, not the producer's: plain Python integers or sympy.
   - Recompute the 3-dissections of GG and R_(7,t) for t = 1, 2, 3 and the 6-dissection of u = H/G, to at least 1500 coefficients per component.
   - Build the closed forms of `r14_forms.py` factor by factor, and compare.
   - Run at least one control per family that must fail, for example a changed exponent.

3. **T7 to T10: recompute with your own code.**
   - c(n) of ω(q) to n = 3000, and the mod 7 law with its controls.
   - c(D) of 2φ_{0,1} to D = 3000, and the laws (b) to (d).
   - M(m,n) and N(m,n) for m ≤ 20, n ≤ 1000, and the inequality for n ≥ m², m ≥ 7.
   - The H76 minimal counts to n = 10⁵.

4. **Proof routes.**
   - **T4 to T6:** say whether the route proposed in CANDIDATES.md (the method of the H161 proof) is plausible.
   - **T7:** the Waldherr and Sturm route.
   - **T8:** reduction of E4, E6 and φ_{−2,1} mod 3 and mod 8. If a short proof exists, write it.

5. **Literature.** Do you know a published source for any of T2 to T10? Give exact references only if you are sure, and say plainly when you are not. Do not invent references.

6. **PHYSICS.md.** Look for any claim of a physical link that is stronger than its evidence. Each link should be marked DIRECT, PLAUSIBLE, SPECULATIVE or NONE. Is each mark justified?

## Rules

- Do not change anything in `./in`. Your scripts and outputs go in `./out`.
- No network use except for reading references. No message to anyone.
- Budget: about 60 minutes. Write the report early.

## out/REPORT.md format

1. Verdict per candidate T1 to T10, one line each: `ACCEPT`, `ACCEPT WITH NOTES`, `REJECT` or `NOT CHECKED`.
2. Findings, numbered, each with:
   - file and line;
   - the sentence quoted;
   - what is wrong;
   - evidence;
   - severity (error / imprecision / style).
3. What you checked, naming your own scripts.
4. Not checked.
