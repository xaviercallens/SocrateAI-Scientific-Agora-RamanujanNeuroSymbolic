# Moduli-map certificates: provenance note

Note added 27 Dec 2026 (AI-written, from round 9 of `docs/elenchus/autoresearch/`; no tier is changed, no
certificate file is edited).

`S12_vs_K3.json` and `S12_vs_elliptic.json` are FAIL, tier X, mock proxy: the sequence called `s12_recurrence` is
Apery's sequence for zeta(3) (OEIS A005259), as the files themselves say.

What is true about that sequence, and known (H100): for the 167 primes 3 <= p < 1000,
A((p-1)/2) = a(p) modulo p^2, where a(p) is the p-th coefficient of the weight-4 form
eta(2z)^4 eta(4z)^4 (Beukers' conjecture, proved by Ahlgren and Ono, 2000); the congruence never holds modulo p^3
on that range. This links Apery's numbers to a K3 family (Beukers-Peters), which is the literature behind the file
name. **It says nothing about the "transport operator" of the position paper, and does not turn either
certificate into a PASS.**

Sources: `docs/elenchus/autoresearch/hypotheses/H100.md`, `results/H100.json`.
