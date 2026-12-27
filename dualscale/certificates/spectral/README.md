# Spectral certificates: what the three FAIL verdicts mean

Note added 27 Dec 2026 (AI-written, from round 9 of `docs/elenchus/autoresearch/`; no tier is changed, no
certificate file is edited).

`p2_certificate.json`, `p3_certificate.json` and `p5_certificate.json` are FAIL, tier X, with floating
eigenvalues. Their graph comes from `dualscale/numerics/spectral/build_triad_graph.py`, which is a mock: it joins
i to i+1, ..., i+k modulo n = 100 with k = p + 1. That is a circulant graph, of degree 2k.

- **These FAIL verdicts come from the construction, not from the arithmetic of the conjecture** (H95, exact
  rational enclosures): for k = 3, 4, 6 the circulant graph is Ramanujan exactly when 2k+1 <= n <= 18, 19, 24, among all
  n <= 3000. At n = 100 its second eigenvalue is 5.9449, 7.8820, 11.6437, the values in the three files. A
  bounded-degree Cayley graph of a cyclic group cannot stay Ramanujan as n grows.
- So the three files do **not** test Conjecture "triad-interaction graph is asymptotically Ramanujan" of the
  position paper, in either direction: the triad graph of the paper has not been built.
- One exact spectral certificate exists in the repository for a true Ramanujan graph (H96): the
  Lubotzky-Phillips-Sarnak graph for p = 5, q = 13 (2184 vertices, 6-regular, bipartite), bound
  4.2693 <= 2 sqrt 5 = 4.4721 on the non-trivial eigenvalues, by an exact trace of the 1000th power. It is a known theorem
  and has nothing to do with triads; it shows what a PASS under Rule R5 looks like.

Sources: `docs/elenchus/autoresearch/hypotheses/H95.md`, `H96.md` and `results/H95.json`, `H96.json`.
