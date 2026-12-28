# H45 for a human reader: the coefficients of Ramanujan's three seventh-order mock theta functions are ordered

A short dossier for a mathematician asked to read this result. Written 2026-12-28 by an AI agent (Claude), from
the files of this folder and two literature searches, then corrected after a reading by a model of another family
(Gemini, through agy; its report is `../verification/round10_v13/REPORT_dossier_book.md`). **No human
mathematician has read the statement, the proof or the Lean file.** The proof is elementary. In the language of
Dyson's rank, parts 4 and 5 below are in Bringmann and Kane (2010); parts 1 to 3 were not found, and part 1 is very
probably folklore. What is asked of a reader is listed in section 6.

## 1. Statement

With `(a; q)_n = (1 - a)(1 - aq) ... (1 - aq^(n-1))`, Ramanujan's seventh-order mock theta functions are

- `F0(q) = Σ_{n≥0} q^(n²) / (q^(n+1); q)_n` (OEIS A053275),
- `F1(q) = Σ_{n≥1} q^(n²) / (q^n; q)_n` (OEIS A053276),
- `F2(q) = Σ_{n≥0} q^(n²+n) / (q^(n+1); q)_(n+1)` (OEIS A053277).

Write `a0(m)`, `a1(m)`, `a2(m)` for their coefficients of `q^m`. **For every m ≥ 1:**

1. `a0(m) ≤ a1(m) ≤ a2(m)`;
2. `a0(m) = a1(m)` exactly for `m ∈ {1, 3, 5, 7, 11}`;
3. `a1(m) = a2(m)` exactly for `m ∈ {1, 3, 4, 7, 9, 13}`;
4. `a0(m) = 0` exactly for `m ∈ {2, 6}`;
5. `a1(m) ≥ 1` and `a2(m) ≥ 1`.

First values (m = 0..12): `a0 = 1, 1, 0, 1, 1, 1, 0, 2, 1, 2, 1, 2, 1`; `a1 = 0, 1, 1, 1, 2, 1, 2, 2, 2, 3, 3, 2, 4`;
`a2 = 1, 1, 2, 1, 2, 2, 3, 2, 3, 3, 4, 4, 5` (`outputs/rank_check_output.txt`).

At `m = 0` the order fails with this `F1` (`a1(0) = 0 < a0(0) = a2(0) = 1`). The Lean file starts the sum for
`F1` at `n = 0` (term 1), so that it states the result for every `m ≥ 0` with 0 in both lists of equalities; the
two conventions differ only at `m = 0` (`a1_zero`, `a1_eq_sum_succ`).

### The same statement in terms of Dyson's rank

By Hickerson's Theorem 5.0 (Invent. Math. 94 (1988) 661–677; read in a scan of the journal by an AI agent), with
`N(r, 7, n)` the number of partitions of `n` whose rank is `r` modulo 7:

- `a0(m) = N(0, 7, 7m) − N(2, 7, 7m)`,
- `a1(m) = N(2, 7, 7m − 1) − N(3, 7, 7m − 1)` for `m ≥ 1`,
- `a2(m) = N(1, 7, 7m + 2) − N(2, 7, 7m + 2)`.

These three identities were checked here by exact computation for `m ≤ 60` (`rank_check.py`, from the rank
generating function `Σ q^(n²)/((zq; q)_n (q/z; q)_n)` with coefficients in `Z[z]/(z⁷ − 1)`; a wrong residue is
refused as a control). They are Hickerson's, not ours. Through them, the statement says for instance
`N(0, 7, 14) = N(2, 7, 14)` and `N(0, 7, 42) = N(2, 7, 42)`, and part 1 compares rank counts at `7m`, `7m − 1` and
`7m + 2`.

## 2. Proof (as in the Lean file)

Each term of the three sums is `q^e` times a product of `1/(1 − q^k)` over an interval of `k`, so its coefficient
of `q^m` counts the partitions of `m − e` into parts from that interval; all coefficients are non-negative.

1. **Two identities, term by term.** For `n ≥ 1`, `(q^n; q)_n = (1 − q^n)(q^(n+1); q)_(n−1)` and
   `(q^(n+1); q)_n = (q^(n+1); q)_(n−1)(1 − q^(2n))`, so the `n`-th term of `F1` is `(1 + q^n)` times that of `F0`.
   The term `n + 1` of `F1` is `q^(n+1)` times the term `n` of `F2`. Hence
   `F1 − F0 = Σ_{n≥1} q^(n²+n) / (q^(n+1); q)_n` and `F2 − F1 = Σ_{n≥1} q^(n²+n) / (q^(n+2); q)_n`, both up to
   the constant term (with `F1` started at `n = 0`, as in the Lean file, both hold exactly). Both have
   non-negative coefficients: this is part 1.
2. **Supports.** In `F1 − F0` the term `n = 1` is `q²/(1 − q²)` (the even numbers from 2), the term `n = 2` is
   `q⁶/((1 − q³)(1 − q⁴))` (the numbers `6 + 3x + 4y`), and the terms `n ≥ 3` start at `q¹²`. In `F2 − F1`:
   `2 + 3x`; `6 + 4x + 5y`; `12 + 5x + 6y + 7z`; then `q²⁰`. In `F0`: 0; the odd numbers; `4 + 3x + 4y`; then `q⁹`.
3. **Numerical semigroups.** The numbers that are not `3x + 4y` are 1, 2, 5; those that are not `4x + 5y` are
   1, 2, 3, 6, 7, 11. So outside the lists of parts 2–4 one term has a coefficient at least 1 (the strict
   inequality, or `a0 ≥ 1`), and on the lists every term vanishes. Part 5: `a1 ≥ 1` from the term `q/(1 − q)`,
   and `a2 ≥ a1`.

## 3. The Lean proof

| File | What it is |
|---|---|
| `dualscale/lean/DualScale/Elenchus/Autoresearch/H45.lean` | definitions of `a0`, `a1`, `a2` as sums of coefficients of explicit power series over `ℚ` (`T0`, `T1`, `T2`, `Q`, `P`); the order and the positivity |
| `dualscale/lean/DualScale/Elenchus/Autoresearch/H45Complete.lean` | the two identities (`a1_sub_a0`, `a2_sub_a1`), the supports, the three lists, and `h45_complete` |
| `dualscale/lean/DualScale/Elenchus/Autoresearch/H45_COMPLETE_AXIOMS.txt` | ledger of `#print axioms` for the 43 theorems and lemmas: `propext`, `Classical.choice`, `Quot.sound` only |

```lean
theorem h45_complete (m : ℕ) :
    (a0 m ≤ a1 m ∧ a1 m ≤ a2 m) ∧
    (a0 m = a1 m ↔ m = 0 ∨ m = 1 ∨ m = 3 ∨ m = 5 ∨ m = 7 ∨ m = 11) ∧
    (a1 m = a2 m ↔ m = 0 ∨ m = 1 ∨ m = 3 ∨ m = 4 ∨ m = 7 ∨ m = 9 ∨ m = 13) ∧
    (a0 m = 0 ↔ m = 2 ∨ m = 6) ∧ 1 ≤ a1 m ∧ 1 ≤ a2 m
```

- **Definitions to check by eye** (the only part a kernel cannot check): `P k = Σ_j q^(kj)` is `1/(1 − q^k)`;
  `Q lo hi = Π_{lo ≤ k < hi} P k`; `T0 n = q^(n²) Q(n+1, 2n+1)`, `T1 n = q^(n²) Q(n, 2n)`,
  `T2 n = q^(n²+n) Q(n+1, 2n+2)`; `a_i m = Σ_{n ≤ m} coeff m (T_i n)`, and the truncation at `n ≤ m` is exact
  (`T*_coeff_eq_zero`). The first 20 coefficients agree with the OEIS (a computation outside Lean).
- **Checks run:** `lake build` of the module (Lean v4.34.0-rc2 and the Mathlib of the package), no `sorry`, no
  `native_decide`; the axioms compared with the ledger; `leanchecker` replay; 25 altered copies of statements or
  definitions, each refused at the declaration predicted beforehand, and the unaltered copy accepted
  (`RESULTS.md`, section "Mutants"); the CI workflow `lean-autoresearch` builds the module on GitHub's runners.
- **Independent checks:** `h45_exact.py` recomputes everything to `m = 2000` in Python integers (two methods to
  `m = 80`); `rank_check.py` checks the rank form to `m = 60`. A model of another family (Gemini, through `agy`)
  read the Lean work on 2026-12-27 with the brief to refute it: "accept with notes", no error in a statement or a
  proof (`../verification/thread_e8_h45/`).

To check again, from the repository root (the Mathlib of the package must be built):

```bash
python3 dualscale/ci/h45_complete_audit.py --check
python3 docs/elenchus/autoresearch/hypothesis_h45/run_checks.py --root . --out docs/elenchus/autoresearch/hypothesis_h45/outputs
python3 -I docs/elenchus/autoresearch/hypothesis_h45/rank_check.py 60 3000
```

## 4. Literature

Searched on 2026-11-30, 2026-12-27 and 2026-12-28 (the last by a separate agent, with zbMATH, arXiv, alphaXiv,
web search and GitHub code search), then by the reader of another family, who found Bringmann and Kane (2010).
**Parts 4 and 5 are published in the language of ranks; parts 1 to 3 were not found.**

| Source | Read | What it contains |
|---|---|---|
| Hickerson, *On the seventh order mock theta functions*, Invent. Math. 94 (1988) 661–677 | scan, pp. 661–663 and 675–677 | Theorem 5.0: the rank form above. No inequality between the three functions. |
| Garvan, *New fifth and seventh order mock theta function identities*, Ann. Comb. 23 (2019); arXiv:1907.04803 | full text | Hecke–Rogers identities for each function; relations such as `f0(25n+8) = f2(n)` between coefficients of `(q)∞F_j`. No inequality, no zeros. |
| Andersen, Anderson, arXiv:2509.02777 (2025) | relevant sections | Exact formulas for the coefficients; their leading terms suggest strict order for large `m` (an agent's reading, not a statement of the paper). Observed here: `a0/a2 = 0.4439` and `a1/a2 = 0.7990` at `m = 3000`. |
| Sharma, Proc. Indian Acad. Sci. Math. Sci. 135 (2025) art. 21 | full text | Partition models for the three functions; no inequality, zeros or equality lists. |
| Bringmann, Kane, *Inequalities for differences of Dyson's rank for all odd moduli*, Math. Res. Lett. 17 (2010) 927–942 | Theorem 1.1 and the appendix, in the authors' preprint (found and read by the second reader, re-read here) | Theorem 1.1(2) with Table 2: `N(0,7,n) − N(2,7,n) > 0` for `n ≡ 0 (mod 7)` except `n ∈ {14, 42}`; `N(2,7,n) − N(3,7,n) > 0` for `n ≡ 6` and `N(1,7,n) − N(2,7,n) > 0` for `n ≡ 2`, with no exception. With Hickerson's identities and `a0 ≥ 0`, this is parts 4 and 5. Proof: circle method, then a machine check below an explicit bound. Each difference compares ranks at one `n`; parts 1–3 compare different `n` and are not there. Hickerson's seventh-order paper is not cited there (his fifth-order paper of the same volume is). |
| OEIS A053275–A053277 | pages | First terms; each of the three entries states Hickerson's rank form, and the leading term `sin(kπ/7) exp(π√(2n/21))/√(7n/2)`, `k = 1, 2, 3` (whose ratios `0.4450` and `0.8019` explain the observed ratios above). Nothing on order or zeros. |
| zbMATH, all 17 records for "seventh order mock theta" | reviews | Nothing on inequalities, positivity or zeros. |
| Andrews, Dixit, Yee, arXiv:1502.06860; Ballantine et al., arXiv:2202.03329 | full text | Third and fifth order; the same one-factor step gives `χ0 ≤ χ1` for the fifth order, also not found written. |
| GitHub (Lean, Isabelle, Coq) | code search | One public Lean file defines the coefficients of `F0`, `F1`, `F2` (Skyelabz210/Theory-of-the-One, `formal/universal/MockThetaSeventh.lean`, Nov 2026) with a shift lemma close to step 1; no inequality, no zero set. Other Lean projects cover orders 3, 5, 6, 10. |

**Not read** (a human reader is asked to check the first three): Andrews, *Combinatorics and Ramanujan's "lost"
notebook*, LMS Lecture Notes 103 (1985), which gives partition interpretations of seventh-order functions;
Andrews, *Partitions with initial repetitions*, Acta Math. Sin. 25 (2009), Theorem 4; Andrews, Trans. AMS 293
(1986) (only its review); Garvan, Trans. AMS 305 (1988) (only its review; Bringmann and Kane say Garvan proved some
of the inequalities modulo 7 by combinatorial methods); Andrews 2014 (tubular partitions); Selberg 1938;
Andrews–Berndt, *Lost Notebook*, Part V.

**Conclusion.** Part 1 follows from two term-by-term identities that a specialist would see at once; it is very
probably folklore, though not found written. Parts 4 and 5 are, through Hickerson's identities, the cases
`(0, 2, 0)`, `(2, 3, 6)` and `(1, 2, 2)` of Bringmann and Kane, proved there by analysis and a computer check; here
they have a few-line elementary proof and a kernel-checked one. Parts 2 and 3, the two lists of equalities, were
not found. **No claim of novelty is made.**

## 5. What is not done

- No combinatorial (injective) proof of `a0 ≤ a1 ≤ a2` through a partition model (Sharma's, or Andrews').
- Nothing proved on asymptotics; the ratios above are observations.
- The rank identities of Hickerson are checked numerically here, not proved in Lean.
- The fifth-order analogue (`χ0 ≤ χ1`) is not stated or proved here.

## 6. Questions for a reader

1. Are parts 1 to 3 (the order across `7m`, `7m − 1`, `7m + 2` and the two lists of equalities) known, in Andrews
   1985 or 2009, in Garvan 1988, or elsewhere? Is the elementary proof of the case `(0, 2, 0)` of Bringmann–Kane
   (and of its exceptions 14 and 42) written somewhere?
2. Is there a partition-theoretic proof (an injection) of `a0(m) ≤ a1(m)` that explains the lists?
3. Do the analogous statements hold for the other orders (third, fifth, sixth, eighth, tenth), and would a short
   note treating them together, with Lean proofs, be worth writing?
4. Are the Lean definitions of section 3 a faithful reading of Ramanujan's functions?

Files of this folder: `README.md` (the full account), `RESULTS.md` (numbers read from the outputs),
`rank_check.py` and `outputs/rank_check_output.txt` (the rank form), `h45_exact.py`, `mutants.py`,
`run_checks.py`, `make_report.py`.
