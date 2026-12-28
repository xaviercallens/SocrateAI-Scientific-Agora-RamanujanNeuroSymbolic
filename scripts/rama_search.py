#!/usr/bin/env python3
"""RAMA without dice: exact search for infinite-product forms of coefficient sequences.

`scripts/rama_engine.py` draws an expression and its three scores with `random`. This module replaces the draw
by a search in which nothing is random. It
borrows from two bio-inspired projects of the owner, whose sources were read on 27 December 2026 (the table of
docs/elenchus/rama/README.md says which function of the source each piece comes from):

* from Kernel-Gated Evolution (KGE): the "analytic repair" (`required_value`). When the output depends on one
  constant as out = A + B * v, the right constant is v + (want - out) / B. For a product
  prod_{n >= 1} (1 - q^n)^(-a_n) the coefficient of q^n is A + a_n with A a function of a_1 .. a_(n-1) only
  (B = 1), so every exponent is solved exactly, one after the other: this is the inverse Euler transform. As in
  `tune_constants`, a locus (a residue class of n modulo the period) is set only when every point asks for the
  same value. As in `checkpoint`, the test is one-sided: a disagreement refutes, an agreement grants nothing.
  The batch gate with a canary follows the gate of KGE, with exact arithmetic in the place of the Lean kernel.
* from the proofreading model (ART-Exo, `ProofreadingStageRemoval.lean`): stages in sequence, each with an
  escape factor in [0, 1], and the test by removal of stages (`proofread`, `proofreading_report`).

What a candidate is: a small "genome" (shift, sign twist q -> -q, dilation q -> q^m, normalisation, period)
and the exponents of one period. The genomes are enumerated, not sampled: after the repair there is nothing
left for a mutation to find.

What a result is NOT: a proof, or a discovery. A candidate that passes says that the first coefficients of a
sequence agree with those of a product; the status written is OPEN (tier C at most). "Fitness guides; the
kernel decides": nothing here goes to Lean.

    python3 scripts/rama_search.py --selftest          # calibrations, negative controls, random baseline
    python3 scripts/rama_search.py --ledger            # the sequences of docs/elenchus/lost_notebook
"""
from __future__ import annotations

import argparse
import json
import random
import sys
from dataclasses import asdict, dataclass, field
from fractions import Fraction
from math import gcd, log
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LEDGER = ROOT / "docs" / "elenchus" / "lost_notebook" / "sequences.json"
OUT = ROOT / "docs" / "elenchus" / "rama"

MAX_PERIOD = 12       # largest period of the exponents that is tried
MAX_EXPONENT = 48     # checkpoint: |a_n| above this kills the candidate
STAGE1 = 8            # number of exponents read by stage 1
MIN_HELD_OUT = 6      # stage 3 needs at least this many coefficients that no stage has read
ALPHA, BETA = 1.0, 5.0  # energy E = ALPHA * complexity + BETA * inconsistency (no distance term: none is computed)


# --------------------------------------------------------------------------------------------------------------
# exact series tools
# --------------------------------------------------------------------------------------------------------------
def euler_inverse(c: list[Fraction]) -> list[Fraction] | None:
    """The a_1 .. a_M with sum c_n q^n = prod (1 - q^n)^(-a_n) modulo q^(M+1); needs c_0 = 1. This is the
    analytic repair: a_n is the unique value that makes the coefficient of q^n right, the earlier ones fixed."""
    if not c or c[0] != 1:
        return None
    m = len(c) - 1
    b = [Fraction(0)] * (m + 1)   # b_k = sum_{d | k} d a_d, from n c_n = sum_{k=1..n} b_k c_(n-k)
    a = [Fraction(0)] * (m + 1)
    for n in range(1, m + 1):
        b[n] = n * c[n] - sum(b[k] * c[n - k] for k in range(1, n))
        a[n] = (b[n] - sum(d * a[d] for d in range(1, n) if n % d == 0)) / n
    return a[1:]


def product_series(period: list[int], terms: int) -> list[int]:
    """Coefficients 0 .. terms-1 of prod_{n >= 1} (1 - q^n)^(-a_n), a_n = period[(n-1) mod N]. Written without the
    recurrence of euler_inverse, so that stage 3 is an independent computation: factor by factor."""
    s = [0] * terms
    s[0] = 1
    n_period = len(period)
    for n in range(1, terms):
        e = period[(n - 1) % n_period]
        for _ in range(abs(e)):
            if e > 0:      # divide by (1 - q^n)
                for i in range(n, terms):
                    s[i] += s[i - n]
            else:          # multiply by (1 - q^n)
                for i in range(terms - 1, n - 1, -1):
                    s[i] -= s[i - n]
    return s


# --------------------------------------------------------------------------------------------------------------
# the candidate
# --------------------------------------------------------------------------------------------------------------
@dataclass
class Candidate:
    shift: int                 # the series is q^shift * (...)
    twist: bool                # True: the product is taken at -q
    dilation: int              # the product is taken at q^dilation
    scale: str                 # the constant in front, a rational
    period: list[int]          # a_1 .. a_N
    eta_type: bool             # a_n depends only on gcd(n, N): an eta quotient up to a power of q
    fitted: int                # coefficients read by stages 1 and 2 (of the reduced series)
    held_out: int              # coefficients compared by stage 3 and by no earlier stage
    held_out_wrong: int
    expression: str = ""
    complexity: float = 0.0
    inconsistency: float = 0.0
    energy: float = 0.0
    stages: dict = field(default_factory=dict)


def describe(c: Candidate) -> str:
    n = len(c.period)
    var = ("-q" if c.twist else "q") if c.dilation == 1 else (f"-q^{c.dilation}" if c.twist else f"q^{c.dilation}")
    if c.eta_type:
        # exponents e_d of (x^d; x^d)_inf with -a_n = sum_{d | gcd(n, N)} e_d
        e: dict[int, int] = {}
        for d in sorted(d for d in range(1, n + 1) if n % d == 0):
            e[d] = -c.period[d - 1] - sum(e[k] for k in e if d % k == 0)
        parts = [f"(x^{d};x^{d})_inf^{v}" if v != 1 else f"(x^{d};x^{d})_inf" for d, v in e.items() if v]
        body = " ".join(parts) if parts else "1"
    else:
        num = [f"(x^{r};x^{n})_inf^{-a}" if a != -1 else f"(x^{r};x^{n})_inf" for r, a in
               ((r if r < n else n, c.period[r - 1]) for r in range(1, n + 1)) if a < 0]
        den = [f"(x^{r};x^{n})_inf^{a}" if a != 1 else f"(x^{r};x^{n})_inf" for r, a in
               ((r if r < n else n, c.period[r - 1]) for r in range(1, n + 1)) if a > 0]
        body = (" ".join(num) or "1") + (" / (" + " ".join(den) + ")" if den else "")
    head = ("" if c.scale == "1" else f"{c.scale} * ") + (f"q^{c.shift} * " if c.shift else "")
    return f"{head}{body}  with x = {var}"


def smallest_period(a: list[Fraction], limit: int) -> int | None:
    """Stage 2: the least N <= limit with a_(n+N) = a_n on the fitted range, seen on at least two full periods
    and two more exponents."""
    for n in range(1, limit + 1):
        if len(a) >= 2 * n + 2 and all(a[i] == a[i - n] for i in range(n, len(a))):
            return n
    return None


ALL_STAGES = frozenset({1, 2, 3})
KILL1 = "stage 1: an early exponent is not an integer or is too large"
KILL2 = "stage 2: no period on the fitted range"
KILL3 = "stage 3: held-out mismatch"
KILL0 = "no period proposed"


def _bad(v: Fraction) -> bool:
    return v.denominator != 1 or abs(v) > MAX_EXPONENT


def proofread(c: list[Fraction], fit: int, stages: frozenset[int] = ALL_STAGES,
              max_period: int = MAX_PERIOD) -> tuple[list[int] | None, str | None, int]:
    """The pipeline on one reduced series (c_0 = 1), as in kinetic proofreading: the stages come in the order of
    their cost and a candidate that fails one is dropped at once. Returns (period, reason of the kill, cost),
    the cost being the number of coefficient multiplications and additions spent.

    stage 1  the first STAGE1 exponents are integers of absolute value at most MAX_EXPONENT. (For a series
             with integer coefficients and c_0 = 1 every exponent is an integer, so on such a series only the
             size can kill; integrality bites after a division by a leading coefficient other than +-1.)
    stage 2  the period is confirmed on the whole fitted range. Without this stage the period is the one seen
             on the first two periods and two more exponents, and is not confirmed.
    stage 3  the series is rebuilt from one period by product_series and compared with the held-out
             coefficients c_fit .. c_(len-1), which stages 1 and 2 never read.

    `stages` is there for the stage-removal test (proofreading_report): the search always uses all three."""
    cost = 0
    if c[0] != 1 or fit < 4:
        return None, "checkpoint: no leading term", cost
    if 1 in stages:
        first = euler_inverse(c[:min(STAGE1 + 1, fit)])
        cost += (STAGE1 * (STAGE1 + 1)) // 2
        if any(_bad(v) for v in first):
            return None, KILL1, cost
    a = euler_inverse(c[:fit])
    cost += (fit * (fit - 1)) // 2
    if 2 in stages:
        n = smallest_period(a, max_period)
        if n is None or any(_bad(v) for v in a):
            return None, KILL2, cost
    else:
        n = next((k for k in range(1, max_period + 1) if len(a) >= 2 * k + 2
                  and all(a[i] == a[i - k] for i in range(k, 2 * k + 2))), None)
        if n is None or any(_bad(v) for v in a[:n]):
            return None, KILL0, cost
    period = [int(v) for v in a[:n]]
    if 3 in stages:
        rebuilt = product_series(period, len(c))
        cost += sum(abs(period[(k - 1) % n]) * (len(c) - k) for k in range(1, len(c)))
        if 2 in stages and any(rebuilt[i] != c[i] for i in range(fit)):
            raise AssertionError("the two expansions disagree on the fitted range: a bug, not a result")
        if any(rebuilt[i] != c[i] for i in range(fit, len(c))):
            return None, KILL3, cost
    return period, None, cost


def locus_report(c: list[Fraction], fit: int, max_period: int = MAX_PERIOD) -> dict | None:
    """Dosage read per locus, for a series that has no period. A locus is a residue class r modulo N: its
    exponent is one constant, and the repair asks for the same value at every n = r (mod N) of the fitted range.
    A class whose required values agree is consistent; the report gives the N with the largest share of
    consistent classes (each class seen at least twice). It is a description of a failure, not a candidate."""
    a = euler_inverse(c[:fit])
    if a is None or any(_bad(v) for v in a):
        return None
    best: dict | None = None
    for n in range(4, max_period + 1):
        if len(a) < 2 * n:
            break
        bad = [r for r in range(1, n + 1) if len({a[i] for i in range(r - 1, len(a), n)}) > 1]
        share = Fraction(n - len(bad), n)
        if best is None or share > Fraction(best["consistent"], best["period"]):
            best = {"period": n, "consistent": n - len(bad), "inconsistent_classes": bad,
                    "exponents": [int(v) for v in a]}
    return best if best and Fraction(best["consistent"], best["period"]) >= Fraction(3, 4) else None


def rebuild(cand: "Candidate", terms: int) -> list[Fraction]:
    """The series that a stored candidate describes, from its fields only (shift, scale, twist, dilation,
    period): what the batch gate compares with the sequence."""
    inner = product_series(cand.period, (terms - cand.shift + cand.dilation - 1) // cand.dilation + 1)
    out = [Fraction(0)] * terms
    for i, v in enumerate(inner):
        k = cand.shift + i * cand.dilation
        if k < terms:
            out[k] = Fraction(cand.scale) * v * (-1 if cand.twist and i % 2 else 1)
    return out


def batch_gate(items: list[tuple[list[int], "Candidate"]]) -> dict:
    """One pass over all the candidates of a run, with a canary. Each stored candidate is rebuilt from its
    fields and compared with every coefficient of its sequence. The canary is the first candidate with one
    exponent changed by 1: it must be refused, otherwise the gate checks nothing and the batch is void.
    Agreement is still not a proof: the gate is exact arithmetic on a finite range, not a kernel."""
    wrong = [i for i, (seq, cand) in enumerate(items) if rebuild(cand, len(seq)) != [Fraction(v) for v in seq]]
    canary_refused = None
    if items:
        seq, cand = items[0]
        fake = Candidate(**{**asdict(cand), "period": [cand.period[0] + 1] + cand.period[1:]})
        canary_refused = rebuild(fake, len(seq)) != [Fraction(v) for v in seq]
    return {"candidates": len(items), "confirmed": len(items) - len(wrong), "wrong": wrong,
            "canary_refused": canary_refused, "valid": canary_refused is not False and not wrong}


def search(coeffs: list[int], max_period: int = MAX_PERIOD) -> tuple[Candidate | None, dict]:
    """The three stages on every genome, in a fixed order; the first candidate that passes all three is returned
    (genomes are ordered from the simplest). The second value says how many genomes each stage killed."""
    killed = {"genomes": 0, "checkpoint: no leading term": 0, KILL1: 0, KILL2: 0, KILL3: 0}
    nz = [i for i, v in enumerate(coeffs) if v != 0]
    if not nz:
        return None, killed
    shift = nz[0]
    body = coeffs[shift:]
    scale = Fraction(body[0])
    step = 0
    for i, v in enumerate(body):
        if v != 0:
            step = gcd(step, i)
    dilations = [1] if step in (0, 1) else [step, 1]   # a series in q^m is first read as a series in x = q^m
    for dilation in dilations:
        reduced = body[::dilation]
        for twist in (False, True):
            killed["genomes"] += 1
            c = [Fraction(v) / scale * (-1 if twist and i % 2 else 1) for i, v in enumerate(reduced)]
            if len(c) < 2 * MIN_HELD_OUT:
                killed["checkpoint: no leading term"] += 1
                continue
            fit = len(c) - max(MIN_HELD_OUT, len(c) // 3)       # coefficients 0 .. fit-1 are read by stages 1, 2
            period, why, _ = proofread(c, fit, ALL_STAGES, max_period)
            if period is None:
                killed[why] += 1
                continue
            n, held, wrong = len(period), len(c) - fit, 0
            eta = all(period[i - 1] == period[gcd(i, n) - 1] for i in range(1, n + 1))
            cand = Candidate(shift=shift, twist=twist, dilation=dilation, scale=str(scale), period=period,
                             eta_type=eta, fitted=fit, held_out=held, held_out_wrong=wrong)
            cand.complexity = sum(abs(v) for v in period) / n + log(n + 1)
            cand.inconsistency = wrong / held
            cand.energy = ALPHA * cand.complexity + BETA * cand.inconsistency
            cand.expression = describe(cand)
            return cand, killed
    return None, killed


def random_baseline(coeffs: list[int], samples: int, seed: int) -> int:
    """What the old way of searching finds: `samples` random products (period <= MAX_PERIOD, exponents in
    [-3, 3] on the classes of gcd, shift and sign as in the series), compared exactly. Returns the number of
    hits. Seeded: the baseline is the only place where a random number is used, and its seed is printed."""
    rng = random.Random(seed)
    nz = [i for i, v in enumerate(coeffs) if v != 0]
    body = coeffs[nz[0]:]
    if body[0] not in (1, -1):
        return 0
    target = [v * body[0] for v in body]
    hits = 0
    for _ in range(samples):
        n = rng.randint(1, MAX_PERIOD)
        by_gcd = {d: rng.randint(-3, 3) for d in range(1, n + 1) if n % d == 0}
        period = [by_gcd[gcd(i, n)] for i in range(1, n + 1)]
        if product_series(period, len(target)) == target:
            hits += 1
    return hits


# --------------------------------------------------------------------------------------------------------------
# calibrations with a known answer, and sequences that must be refused
# --------------------------------------------------------------------------------------------------------------
def _mul(a: list[int], b: list[int], terms: int) -> list[int]:
    out = [0] * terms
    for i, x in enumerate(a[:terms]):
        if x:
            for j, y in enumerate(b[:terms - i]):
                out[i + j] += x * y
    return out


def _qpoch(start: int, step: int, terms: int) -> list[int]:
    """(q^start; q^step)_inf modulo q^terms, by direct multiplication."""
    s = [1] + [0] * (terms - 1)
    k = start
    while k < terms:
        for i in range(terms - 1, k - 1, -1):
            s[i] -= s[i - k]
        k += step
    return s


def _inverse(a: list[int], terms: int) -> list[int]:
    out = [0] * terms
    out[0] = 1
    for n in range(1, terms):
        out[n] = -sum(a[k] * out[n - k] for k in range(1, n + 1))
    return out


def calibrations(terms: int = 40) -> dict[str, tuple[list[int], dict]]:
    """Series with a known product form, each built here by direct multiplication (not by product_series), and
    what the search must return for it."""
    e1, e2, e4 = _qpoch(1, 1, terms), _qpoch(2, 2, terms), _qpoch(4, 4, terms)
    theta3 = [0] * terms
    psi = [0] * terms
    k = 0
    while k * k < terms:
        theta3[k * k] += 1 if k == 0 else 2
        k += 1
    k = 0
    while k * (k + 1) // 2 < terms:
        psi[k * (k + 1) // 2] = 1
        k += 1
    e24 = [1] + [0] * (terms - 1)
    for _ in range(24):
        e24 = _mul(e24, e1, terms)
    rr_g = _inverse(_mul(_qpoch(1, 5, terms), _qpoch(4, 5, terms), terms), terms)
    rr_h = _inverse(_mul(_qpoch(2, 5, terms), _qpoch(3, 5, terms), terms), terms)
    return {
        "partitions 1/(q;q)": (_inverse(e1, terms), {"period": [1], "shift": 0}),
        "Rogers-Ramanujan G": (rr_g, {"period": [1, 0, 0, 1, 0], "shift": 0}),
        "Rogers-Ramanujan H": (rr_h, {"period": [0, 1, 1, 0, 0], "shift": 0}),
        "theta_3 = sum q^(n^2), from its definition": (theta3, {"period": [2, -3, 2, -1], "shift": 0}),
        "psi = sum q^(n(n+1)/2), from its definition": (psi, {"period": [1, -1], "shift": 0}),
        "q * (q;q)^24 (Ramanujan tau)": ([0] + e24[:-1], {"period": [-24], "shift": 1}),
        "3 * q^2 * (q^2;q^2)^5 / ((q;q)^2 (q^4;q^4)^2)": (
            [0, 0] + [3 * v for v in _mul(_mul(e2, _mul(e2, _mul(e2, _mul(e2, e2, terms), terms), terms), terms),
                                          _inverse(_mul(_mul(e1, e1, terms), _mul(e4, e4, terms), terms), terms),
                                          terms)][:-2], {"period": [2, -3, 2, -1], "shift": 2}),
    }


def negative_controls(terms: int = 40) -> dict[str, list[int]]:
    """Sequences that are not products with periodic exponents of period <= MAX_PERIOD on this range, and
    calibrations with one coefficient changed; the search must return nothing for each."""
    fib = [1, 1]
    while len(fib) < terms:
        fib.append(fib[-1] + fib[-2])
    cat = [1]
    for n in range(terms - 1):
        cat.append(cat[-1] * 2 * (2 * n + 1) // (n + 2))
    # third-order mock theta f(q) = sum q^(n^2) / (-q;q)_n^2, from its definition
    f = [0] * terms
    den = [1] + [0] * (terms - 1)
    n = 0
    while n * n < terms:
        if n:
            den = _mul(den, [1] + [0] * (n - 1) + [1], terms)
            den = _mul(den, [1] + [0] * (n - 1) + [1], terms)
        inv = _inverse(den, terms)
        for i in range(terms - n * n):
            f[n * n + i] += inv[i]
        n += 1
    rng = random.Random(20261227)
    cal = calibrations(terms)
    late = list(cal["Rogers-Ramanujan G"][0])
    late[terms - 2] += 1
    early = list(cal["partitions 1/(q;q)"][0])
    early[5] += 1
    return {"Fibonacci numbers": fib, "Catalan numbers": cat, "mock theta f(q) of order 3": f,
            "random integers in [-9, 9] with first term 1 (seed 20261227)": [1] + [rng.randint(-9, 9)
                                                                             for _ in range(terms - 1)],
            "Rogers-Ramanujan G with coefficient 38 changed by 1 (held-out range)": late,
            "partitions with coefficient 5 changed by 1 (fitted range)": early}


def decoys(count: int, seed: int, terms: int = 40, d_periods: tuple[int, int] = (13, 18),
           max_period: int = MAX_PERIOD) -> dict[str, list[list[int]]]:
    """Sequences that the search must refuse, by class. Seeded: they are test data, not part of the search.
    Class D are true products whose period is above the search limit: with a limit of max_period they must have
    periods d_periods[0] > max_period (round 11, H146: with the default (13, 18) and a limit of 20 they are
    products the search is right to accept). The defaults are those of the first version."""
    if d_periods[0] <= max_period:
        raise ValueError("class D needs periods above the search limit")
    rng = random.Random(seed)
    fit = terms - max(MIN_HELD_OUT, terms // 3)

    def true_product(lo: int, hi: int) -> tuple[list[int], int]:
        while True:
            n = rng.randint(lo, hi)
            period = [rng.randint(-3, 3) for _ in range(n)]
            if any(period) and smallest_period([Fraction(period[i % n]) for i in range(fit - 1)], max_period) \
                    == (n if n <= max_period else None):
                return product_series(period, terms), n

    d_name = f"D: a product whose period is {d_periods[0]} to {d_periods[1]}"
    out: dict[str, list[list[int]]] = {
        "A: random integers in [-2, 2], first term 1": [],
        "B: a product with one coefficient of the fitted range changed, after the first two periods": [],
        "C: a product with one held-out coefficient changed": [],
        d_name: [],
    }
    for _ in range(count):
        out["A: random integers in [-2, 2], first term 1"].append([1] + [rng.randint(-2, 2) for _ in range(terms - 1)])
        seq, n = true_product(1, 6)
        seq = list(seq)
        seq[rng.randint(2 * n + 3, fit - 1)] += 1
        out["B: a product with one coefficient of the fitted range changed, after the first two periods"].append(seq)
        seq, _ = true_product(1, max_period)
        seq = list(seq)
        seq[rng.randint(fit, terms - 1)] += 1
        out["C: a product with one held-out coefficient changed"].append(seq)
        out[d_name].append(true_product(*d_periods)[0])
    return out


def proofreading_report(count: int, seed: int) -> dict:
    """The stage-removal test of the proofreading model, on this pipeline. For every class of decoys and every
    set of stages: how many decoys are accepted (every acceptance is false), and the mean cost. Then the two
    facts that the model predicts and that are checked here on the counts: removing stages never lowers the
    number of false acceptances, and the escape factors of the stages in sequence multiply to the escape of the
    whole pipeline (each factor is a share of the survivors of the stages before it, so each is in [0, 1])."""
    sets = [frozenset(x) for x in ((1, 2, 3), (2, 3), (1, 3), (1, 2), (3,), (2,), (1,), ())]
    classes = decoys(count, seed)
    terms = len(next(iter(classes.values()))[0])
    fit = terms - max(MIN_HELD_OUT, terms // 3)
    table: dict = {}
    monotone = True
    for name, seqs in classes.items():
        row: dict = {}
        for st in sets:
            accepted = cost = 0
            for seq in seqs:
                period, _, c = proofread([Fraction(v) for v in seq], fit, st)
                accepted += period is not None
                cost += c
            row[",".join(str(i) for i in sorted(st)) or "none"] = {"false_accepts": accepted,
                                                                  "mean_cost": round(cost / len(seqs), 1)}
        for st in sets:
            for sub in sets:
                if sub < st:
                    monotone &= row[",".join(map(str, sorted(st)))]["false_accepts"] <= \
                        row[",".join(map(str, sorted(sub))) or "none"]["false_accepts"]
        # escape factors in sequence: survivors of stage 1, then of 1+2, then of 1+2+3, over the survivors before
        s0 = len(seqs)
        s1 = sum(1 for seq in seqs if proofread([Fraction(v) for v in seq], fit, ALL_STAGES)[1] != KILL1)
        s12 = sum(1 for seq in seqs if proofread([Fraction(v) for v in seq], fit, ALL_STAGES)[1] not in (KILL1, KILL2))
        s123 = row["1,2,3"]["false_accepts"]
        row["survivors after stage 1, 1+2, 1+2+3"] = [s1, s12, s123]
        row["escape factors q1, q2, q3"] = [f"{s1}/{s0}", f"{s12}/{s1}" if s1 else "none left",
                                             f"{s123}/{s12}" if s12 else "none left"]
        table[name] = row
    full = sum(r["1,2,3"]["false_accepts"] for r in table.values())
    return {"decoys_per_class": count, "seed": seed, "classes": table,
            "false_accepts_full_pipeline": full,
            "removing_stages_never_lowers_false_accepts": monotone,
            "ok": full == 0 and monotone}


def selftest(samples: int, seed: int) -> dict:
    report: dict = {"calibrations": {}, "negative_controls": {}, "random_baseline": {"samples": samples, "seed": seed}}
    ok = True
    for name, (seq, want) in calibrations().items():
        cand, _ = search(seq)
        good = cand is not None and cand.period == want["period"] and cand.shift == want["shift"] \
            and cand.held_out_wrong == 0
        hits = random_baseline(seq, samples, seed)
        report["calibrations"][name] = {"found": good, "expression": cand.expression if cand else None,
                                        "held_out": cand.held_out if cand else 0,
                                        "random_hits": hits}
        ok &= good
    for name, seq in negative_controls().items():
        cand, killed = search(seq)
        report["negative_controls"][name] = {"refused": cand is None,
                                             "killed_by": [k for k, v in killed.items() if v and k != "genomes"]}
        ok &= cand is None
    report["proofreading"] = proofreading_report(200, seed)
    ok &= report["proofreading"]["ok"]
    items = [(seq, search(seq)[0]) for seq, _ in calibrations().values()]
    report["batch_gate"] = batch_gate([(seq, c) for seq, c in items if c is not None])
    ok &= report["batch_gate"]["valid"] and report["batch_gate"]["canary_refused"] is True
    found = sum(1 for v in report["calibrations"].values() if v["found"])
    rnd = sum(1 for v in report["calibrations"].values() if v["random_hits"])
    report["summary"] = {"calibrations": len(report["calibrations"]), "found_by_search": found,
                         "found_by_random_baseline": rnd,
                         "negative_controls": len(report["negative_controls"]),
                         "refused": sum(1 for v in report["negative_controls"].values() if v["refused"]),
                         "decoys_falsely_accepted": report["proofreading"]["false_accepts_full_pipeline"],
                         "decoys": 4 * report["proofreading"]["decoys_per_class"],
                         "stage_removal_monotone": report["proofreading"]["removing_stages_never_lowers_false_accepts"],
                         "batch_gate_canary_refused": report["batch_gate"]["canary_refused"], "ok": ok}
    return report


def ledger_run() -> dict:
    data = json.loads(LEDGER.read_text(encoding="utf-8"))
    rows, counts = [], {"sequences": 0, "skipped: parameters or trivial": 0, "candidate": 0, "no candidate": 0}
    near, gate_items = [], []
    killed_total: dict[str, int] = {}
    for key in sorted(data):
        entry = data[key]
        counts["sequences"] += 1
        if entry["param"] or entry["trivial"]:
            counts["skipped: parameters or trivial"] += 1
            continue
        cand, killed = search([int(v) for v in entry["coeffs"]])
        for k, v in killed.items():
            killed_total[k] = killed_total.get(k, 0) + v
        if cand is None:
            counts["no candidate"] += 1
            body = [int(v) for v in entry["coeffs"]]
            nz = [i for i, v in enumerate(body) if v]
            if nz and body[nz[0]] in (1, -1):
                c = [Fraction(v * body[nz[0]]) for v in body[nz[0]:]]
                loci = locus_report(c, len(c) - max(MIN_HELD_OUT, len(c) // 3))
                if loci:
                    near.append({"id": key, "page": entry["page"], "kind": entry["kind"], "shift": nz[0], **loci})
            continue
        gate_items.append(([int(v) for v in entry["coeffs"]], cand))
        counts["candidate"] += 1
        rows.append({"id": key, "page": entry["page"], "kind": entry["kind"], "status": "OPEN",
                     "catalog": (entry["catalog"] or {}).get("name"), **asdict(cand)})
    rows.sort(key=lambda r: (r["energy"], r["id"]))
    counts["near miss (3/4 of the residue classes consistent)"] = len(near)
    return {"counts": counts, "killed": killed_total, "rows": rows, "near": near, "gate": batch_gate(gate_items)}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--ledger", action="store_true")
    ap.add_argument("--samples", type=int, default=500, help="draws of the random baseline (the old epoch used 500)")
    ap.add_argument("--seed", type=int, default=1729)
    ap.add_argument("--write", action="store_true", help="write the reports under docs/elenchus/rama/")
    args = ap.parse_args(argv)
    code = 0
    if args.selftest:
        rep = selftest(args.samples, args.seed)
        print(json.dumps(rep["summary"]))
        if args.write:
            OUT.mkdir(parents=True, exist_ok=True)
            (OUT / "selftest.json").write_text(json.dumps(rep, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        code = 0 if rep["summary"]["ok"] else 1
    if args.ledger:
        rep = ledger_run()
        print(json.dumps({"counts": rep["counts"], "killed": rep["killed"], "gate": rep["gate"]}))
        code = code or (0 if rep["gate"]["valid"] else 1)
        if args.write:
            OUT.mkdir(parents=True, exist_ok=True)
            (OUT / "ledger_candidates.jsonl").write_text(
                "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rep["rows"]), encoding="utf-8")
            (OUT / "ledger_near_misses.jsonl").write_text(
                "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rep["near"]), encoding="utf-8")
            (OUT / "ledger_summary.json").write_text(
                json.dumps({"counts": rep["counts"], "killed": rep["killed"], "batch_gate": rep["gate"]}, indent=1)
                + "\n", encoding="utf-8")
    if not (args.selftest or args.ledger):
        ap.print_help()
    return code


if __name__ == "__main__":
    sys.exit(main())
