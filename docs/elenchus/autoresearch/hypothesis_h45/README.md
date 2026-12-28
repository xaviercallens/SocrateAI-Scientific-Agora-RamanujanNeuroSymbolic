# Hypothesis H45, completed in Lean: where the coefficients of the three seventh order mock theta functions are equal, and where they vanish

Written 2026-12-27 by an AI agent (Claude). The Lean file was compiled and its theorems replayed through the
kernel; the numbers are in [RESULTS.md](RESULTS.md), which a script writes from the files of `outputs/`. No human
has read the statements. What a model of another family read is in the last section. The mathematics is
elementary: **no novelty claim**. The register of hypotheses is not changed by this folder: the level of H45 in
it is the owner's decision.

## The hypothesis, and what was open

With `(a; q)_n = (1 - a)(1 - a q) ... (1 - a q^(n-1))`, Ramanujan's three mock theta functions of order 7 are

- `F0 = ∑_{n ≥ 0} q^(n²) / (q^(n+1); q)_n`,
- `F1 = ∑_{n ≥ 1} q^(n²) / (q^n; q)_n`,
- `F2 = ∑_{n ≥ 0} q^(n² + n) / (q^(n+1); q)_(n+1)`.

Write `a0(m)`, `a1(m)`, `a2(m)` for the coefficients of `q^m`. Hypothesis H45 of the register (round 3,
2026-11-30) says: `a0(m) ≤ a1(m) ≤ a2(m)` for every `m`; `a0(m) = a1(m)` exactly for `m` in
`{0, 1, 3, 5, 7, 11}`; `a1(m) = a2(m)` exactly for `m` in `{0, 1, 3, 4, 7, 9, 13}`; `a1(m)` and `a2(m)` are
positive; `a0(m)` is positive except for `m = 2` and `m = 6`.

Before this work the repository had, in `dualscale/lean/DualScale/Elenchus/Autoresearch/H45.lean`, the order and
the positivity of `a1` and `a2`, for every `m`. The two lists of equalities and the zeros of `a0` were checked by
computation up to `m = 12000` and argued by hand (`docs/elenchus/autoresearch/deep/H45.md`): they were not in
Lean. This folder closes that part.

## What is proved now

`dualscale/lean/DualScale/Elenchus/Autoresearch/H45Complete.lean` imports `H45.lean`, changes nothing in it, and
proves, for every `m`:

```lean
theorem h45_complete (m : ℕ) :
    (a0 m ≤ a1 m ∧ a1 m ≤ a2 m) ∧
    (a0 m = a1 m ↔ m = 0 ∨ m = 1 ∨ m = 3 ∨ m = 5 ∨ m = 7 ∨ m = 11) ∧
    (a1 m = a2 m ↔ m = 0 ∨ m = 1 ∨ m = 3 ∨ m = 4 ∨ m = 7 ∨ m = 9 ∨ m = 13) ∧
    (a0 m = 0 ↔ m = 2 ∨ m = 6) ∧ 1 ≤ a1 m ∧ 1 ≤ a2 m :=
```

The parts are separate theorems: `a0_eq_zero_iff`, `a0_eq_a1_iff`, `a1_eq_a2_iff` (new), `ordering`, `a1_pos`,
`a2_pos` (of `H45.lean`). Two identities carry the proof and are stated on their own:

- `a1_sub_a0`: `a1(m) - a0(m)` is the coefficient of `q^m` in `∑_{n ≥ 1} q^(n² + n) / (q^(n+1); q)_n`;
- `a2_sub_a1`: for `m ≥ 1`, `a2(m) - a1(m)` is the coefficient of `q^m` in `∑_{n ≥ 1} q^(n² + n) / (q^(n+2); q)_n`.

The statements, copied from the sources by the script, are in the section "Statements" of
[RESULTS.md](RESULTS.md), with the definitions of `a0`, `a1`, `a2` of `H45.lean`.

## One convention to know

`H45.lean` starts the sum of `F1` at `n = 0`, with the term 1. The usual definition (the one of the OEIS entry
A053276 and of the papers read) starts at `n = 1`. The two differ by the constant term only: the Lean `a1 0` is 1
(`a1_zero`), the usual one is 0, and for `m ≥ 1` the term `n = 0` contributes nothing (`a1_eq_sum_succ`).

So every statement above at `m ≥ 1` is a statement on the usual `F1`. At `m = 0` the statements depend on the
convention: with the usual one, `a1(0) = 0 < a0(0) = a2(0) = 1`, the order fails at `m = 0`, and the two lists of
equalities lose their element 0. The hypothesis as written in the register includes 0 in both lists, so it uses
the convention of the Lean file.

## The proof, in words

Each term of the three sums is `q^e` times a product of series `1/(1 - q^k)` with `k` in an interval. Its
coefficient of `q^m` counts the partitions of `m - e` into parts of that interval; it is not zero exactly when
`m - e` is a sum of numbers of the interval.

1. **The differences.** For `n ≥ 1` the denominators of the `n`-th terms of `F1` and `F0` differ by the factors
   `1 - q^n` and `1 - q^(2n)`, so the term of `F1` is `(1 + q^n)` times the term of `F0` (`T1_eq` of `H45.lean`).
   The term `n + 1` of `F1` is `q^(n+1)` times the term `n` of `F2` (`T1_succ_eq`), and `(1 - q^(n+1))` times the
   term `n` of `F2` is `q^(n² + n) / (q^(n+2); q)_n` (`T2_sub_eq`). Summing gives `a1_sub_a0` and `a2_sub_a1`.
2. **Where a term contributes.** In `F1 - F0`: the term `n = 1` is `q² / (1 - q²)`, the even numbers from 2; the
   term `n = 2` is `q⁶ / ((1 - q³)(1 - q⁴))`, the numbers `6 + 3x + 4y`; the terms `n ≥ 3` start at `q¹²`. In
   `F2 - F1`: `n = 1` gives the numbers `2 + 3x`; `n = 2` gives `6 + 4x + 5y`; `n = 3` gives `12 + 5x + 6y + 7z`;
   the terms `n ≥ 4` start at `q²⁰`. In `F0`: `n = 0` gives 0; `n = 1` gives the odd numbers; `n = 2` gives
   `4 + 3x + 4y`; the terms `n ≥ 3` start at `q⁹` (`T0_coeff_ne_zero`, `D1_coeff_ne_zero`, `D2_coeff_ne_zero`).
3. **Outside the lists, one term is enough.** The coefficients are non-negative, so one term with a coefficient
   at least 1 gives the strict inequality. The numbers that are not `3x + 4y` are 1, 2, 5; those that are not
   `4x + 5y` are 1, 2, 3, 6, 7, 11. For each `m` outside a list the Lean proof names the term and the pair
   `(x, y)` (`one_le_a0`, `one_le_a1_sub_a0`, `one_le_a2_sub_a1`); the one exponent that needs the term `n = 3` is
   `m = 12` in `F2 - F1`.
4. **On the lists, every term vanishes.** For each exceptional `m`, step 2 leaves no term: the conditions are
   linear in `x`, `y`, `z`, and `omega` closes each case.

## Literature

Looked for on 2026-12-27, before writing the Lean file: a statement on the order of the three sequences, on the
exponents where two of them are equal, or on the zeros of the coefficients of `F0`.

- OEIS A053275 (`F0`), A053276 (`F1`), A053277 (`F2`), read through a page fetch: no comment on positivity, on
  zeros or on a comparison between the three sequences. The first 20 terms displayed there are those computed
  here (RESULTS.md, lines `oeis_first_terms`).
- S. Sharma, "A new class of partitions for seventh-order mock theta functions", Proc. Indian Acad. Sci. Math.
  Sci. 135 (2025), article 21, read in full: partition models for the three functions; no inequality between
  the three sequences, no list of zeros or of equalities.
- A search of preprints (alphaXiv: seventh order mock theta functions, coefficients, inequalities, positivity),
  ten hits read by title and abstract, and two web searches: no such statement. Among the hits, arXiv 1907.04803
  (Garvan: identities for the mock theta functions of orders 5 and 7) and arXiv 2509.02777 (formulas for
  coefficients) were not opened; arXiv 2402.17551 was read and treats the orders 2, 6 and 8 only.
- The earlier notes of the repository (`deep/H45.md`, three web searches read by snippets) found none either.

Not opened: Andrews (1986) and Hickerson (1988) on the seventh order functions, Selberg (1938), Andrews (2009,
partitions with initial repetitions), Brietzke, Santos and Silva (2013), and Garvan's paper itself.

A second search, on 2026-12-28, for a dossier meant for a human reader, is in [DOSSIER.md](DOSSIER.md): still
not found; Hickerson's Theorem 5.0 writes the three functions as differences of Dyson rank counts modulo 7,
checked here to `m = 60` (`rank_check.py`).

Conclusion: **not found in the sources read**, for the statement as a whole. (Added 2026-12-28: parts 4 and 5, in the language of ranks, are in
Bringmann and Kane, Math. Res. Lett. 17 (2010), Theorem 1.1(2) and Table 2; see [DOSSIER.md](DOSSIER.md).) The proof is a few lines from the definitions, so the statement
may well be known to people who work with these functions, or be considered too easy to state. No claim that it
is new.

## How it was checked

All numbers are in [RESULTS.md](RESULTS.md). In words:

- **Compilation.** `lake build` of the module in the package `dualscale/lean` (Lean v4.34.0-rc2, the Mathlib of
  the package). No `sorry`, no error, no warning for the file. `H45.lean`, which it imports, was in the
  repository before and prints linter warnings of its own; they are counted apart.
- **Axioms.** `H45CompleteAudit.lean` holds one `#print axioms` line for each theorem and lemma of the file;
  `dualscale/ci/h45_complete_audit.py --check` verifies that the list is that of the source. What Lean prints is
  compared with the ledger `H45_COMPLETE_AXIOMS.txt` by `dualscale/lean-niemeier/check_axioms.py`. Three altered
  copies (an entry removed, `sorryAx` added, two entries exchanged) must be refused.
- **Kernel replay.** `leanchecker` replays the declarations of the module.
- **Exact arithmetic, by other code.** `h45_exact.py` computes the three series in Python integers for the
  exponents up to 2000, twice for the first 80 (a product of power series, and a count of partitions by a
  recursion), and recomputes the order, the lists, the two differences, the three lists of numbers that are not
  sums, and the terms that the Lean proof uses. It shares nothing with the Lean file. It is a computation on a
  window, not a proof; the Lean theorem is for every exponent.
- **Mutants.** `mutants.py` changes one statement or one definition at a time and keeps the proofs; Lean must
  refuse each copy, with the first error in the declaration written beforehand. The last column of the table
  says why the changed statement is false, with the line of `h45_exact.py` that gives the numbers.

`python3 make_report.py --root <repository root>` writes RESULTS.md and exits with 0 only if every step, check
and mutant is as expected, the ledger matches the source, each block of Lean quoted in this file is a
contiguous run of lines of one source, and a second reading of the outputs agrees (each step decided again from
its fields and its raw log, the ledger checked again by `check_axioms.py`; `dualscale/ci/evidence_check.py`).

To run everything again, from the repository root (the Mathlib of the package must be built):

```bash
python3 dualscale/ci/h45_complete_audit.py --check
python3 docs/elenchus/autoresearch/hypothesis_h45/run_checks.py --root . --out docs/elenchus/autoresearch/hypothesis_h45/outputs
python3 docs/elenchus/autoresearch/hypothesis_h45/mutants.py --package dualscale/lean --out docs/elenchus/autoresearch/hypothesis_h45/outputs/mutants_output.jsonl
python3 docs/elenchus/autoresearch/hypothesis_h45/make_report.py --root .
```

## What is not done

- No combinatorial meaning is given to the two differences beyond the series above (they count partitions with
  parts in an interval, summed over the intervals); the partition models of Sharma's paper are not formalised.
- Nothing on the size of the coefficients, on asymptotics, or on the mock theta property.
- The Lean series are formal power series over `ℚ` built from `1/(1 - q^k) = ∑ q^(kj)`; that they are the
  `q`-series of the literature is by reading the definitions (`T0`, `T1`, `T2`, `Q`, `P` of `H45.lean`), and by
  the comparison of 20 coefficients with the OEIS, which is a computation outside Lean.
- (Version of 2026-12-28.) The workflow `lean-autoresearch` now builds `H45Complete.lean`, and the register and
  `deep/H45.md` say that the lists are in Lean; the two lines that said otherwise are removed.

## Files

| File | What it is |
|---|---|
| `dualscale/lean/DualScale/Elenchus/Autoresearch/H45Complete.lean` | the theorems |
| `dualscale/lean/DualScale/Elenchus/Autoresearch/H45CompleteAudit.lean` | one `#print axioms` line for each theorem of the file (generated) |
| `dualscale/lean/DualScale/Elenchus/Autoresearch/H45_COMPLETE_AXIOMS.txt` | the ledger: what Lean prints for the audit file |
| `dualscale/ci/h45_complete_audit.py` | writes the audit file, and checks it against the source |
| `h45_exact.py`, `run_checks.py`, `mutants.py`, `make_report.py` | the scripts of this folder |
| `DOSSIER.md` | a short account for a human reader: statement, rank form, proof, Lean, literature, questions |
| `rank_check.py` | checks Hickerson's rank form of the three functions for m <= 60, exactly |
| `outputs/` | what the scripts wrote; `RESULTS.md` is made from it |

## Reading by a model of another family

A model of another family (agy, "Gemini Carbon (High)", Gemini family) read the thread, the files on E₈ and H45 on
27 December 2026, in an isolated copy of `main` with these files added, with the brief to refute them. Verdict:
**accept with notes**: no error in a statement or a proof; its own recomputations and four mutants of its own
agree. Its notes were on the report scripts (they trusted the flags of the output files; corrected, with a second
reading of the outputs, `dualscale/ci/evidence_check.py`) and on wording (corrected). Report, its scripts and what
was done for each note: [../verification/thread_e8_h45/README.md](../verification/thread_e8_h45/README.md). The
runs of mutants of this folder and its RESULTS.md were not yet written when it read, and nothing changed after
its reading is covered by it.
