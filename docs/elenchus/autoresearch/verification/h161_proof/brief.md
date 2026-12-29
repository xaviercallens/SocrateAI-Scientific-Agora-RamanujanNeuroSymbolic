# Cross-family reading: the written proof of H161 (3-dissection of the Rogers-Ramanujan continued fraction)

You did not write any of this: the producer is Claude (Anthropic). You are a reviewer of another model family. Try to refute it.

Files (in ./in, copies; nothing else of the repository is needed):
- PROOF.md: the written proof, for all q, of the seven closed forms of H161.
- check_proof.py: the producer's exact checker of the bookkeeping (Python standard library). Run: `python -I in/check_proof.py -v`.
- H161.md, H161.json: the statement, frozen before its run, and its result.
- round13.tex: the journal section that states the theorem and summarises the proof.
- round13_reader_REPORT.md: the earlier reading of round 13 (Gemini, through agy), whose step 2 gave the sketch that PROOF.md completes.

## Steps (save out/REPORT.md after EVERY step, with a "Not checked" section kept up to date)
1. Read PROOF.md line by line. For each section (1 to 6) say whether the step is correct, and give a counterexample or a gap if not. In particular: the splitting of N and T modulo 3 (section 1); the index-5 change of variables and the five coset products (section 2: bijection, exponents, signs, the vanishing coset); the cube-norm argument and the exponent bookkeeping of P and R (section 3); the extraction of the components (section 4: are A0, A2, B0, B1 really K/P, j3/P, j6/R, M/R?); the six instances of Weierstrass's three-term relation (section 5: the normalisation s(r), the parameters, the division by j5, the sign conventions) and the three certificates (C1)-(C3); the translation into brackets (section 6).
2. With YOUR OWN code (not check_proof.py; e.g. sympy or plain Python integers), recompute: the components of u = (q,q^4;q^5)/(q^2,q^3;q^5) and 1/u to at least 1500 coefficients each, the seven closed forms, and independently verify (C1)-(C3) as polynomial identities and R1-R6 as power series to at least x^500.
3. Read check_proof.py: does each check test what PROOF.md says it tests? Is any check vacuous (true for a wrong statement)? Are the seven controls meaningful?
4. Literature: do you know a published 3-dissection of R(q) or 1/R(q)? Give exact references only if you are sure; say plainly when you are not. Do not invent references. Is the normalised three-term relation used in section 5 stated correctly (give the classical form you know)?
5. Read round13.tex: any claim not supported by PROOF.md or the files, any overclaim (novelty, standing)?

## Rules
- Do not change anything in ./in. Your scripts and outputs go in ./out. No network use except for reading references. No message to anyone.
- Budget: about 40 minutes; write the report early.

## out/REPORT.md format
1. Verdict on its own line: `ACCEPT`, `ACCEPT WITH NOTES` or `REJECT`.
2. Findings, numbered, each with file and line, the sentence quoted, what is wrong, evidence, severity (error / imprecision / style).
3. What you checked (with your own scripts named). 4. Not checked.
