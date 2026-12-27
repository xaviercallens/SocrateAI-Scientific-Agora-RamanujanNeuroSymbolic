#!/usr/bin/env python3
"""RAMA without dice: exact search for infinite-product forms of coefficient sequences.

`scripts/rama_engine.py` draws an expression and its three scores with `random`. This module replaces the draw
by a search in which nothing is random. It borrows two ideas from the owner's bio-inspired work, as described in
a text pasted by the owner on 27 December 2026 (the Lean and Rust sources of those projects were not read):

* from Kernel-Gated Evolution (KGE): the "analytic repair". When the output depends on one constant as
  out = A + B * v, the right constant is v + (want - out) / B and no mutation is needed. For a product
  prod_{n >= 1} (1 - q^n)^(-a_n) the coefficient of q^n is A + a_n with A a function of a_1 .. a_(n-1) only
  (B = 1), so every exponent is repaired exactly, one after the other: this is the inverse Euler transform. The
  "apoptotic checkpoint" is the exact test that kills a candidate before anything expensive: an exponent that
  is not an integer, or too large.
* from ART-Exo (kinetic proofreading): three independent stages, each cheap, each of which must be passed.
  Stage 1 reads only the first coefficients. Stage 2 asks for a period in the exponents. Stage 3 rebuilds the
  series from one period and compares it with coefficients that no earlier stage has read.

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


def search(coeffs: list[int], max_period: int = MAX_PERIOD) -> tuple[Candidate | None, dict]:
    """The three stages on every genome, in a fixed order; the first candidate that passes all three is returned
    (genomes are ordered from the simplest). The second value says how many genomes each stage killed."""
    killed = {"genomes": 0, "checkpoint: no leading term": 0, "stage 1: exponent not an integer or too large": 0,
              "stage 2: no period": 0, "stage 3: too few held-out coefficients": 0, "stage 3: held-out mismatch": 0}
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
            a = euler_inverse(c[:fit])
            if a is None:
                killed["checkpoint: no leading term"] += 1
                continue
            # stage 1: the first exponents only
            if any(v.denominator != 1 or abs(v) > MAX_EXPONENT for v in a[:STAGE1]):
                killed["stage 1: exponent not an integer or too large"] += 1
                continue
            # stage 2: a period, and integrality on the whole fitted range
            n = smallest_period(a, max_period)
            if n is None or any(v.denominator != 1 or abs(v) > MAX_EXPONENT for v in a):
                killed["stage 2: no period"] += 1
                continue
            period = [int(v) for v in a[:n]]
            # stage 3: coefficients that stages 1 and 2 have not read, by an independent expansion
            held = len(c) - fit
            if held < MIN_HELD_OUT:
                killed["stage 3: too few held-out coefficients"] += 1
                continue
            rebuilt = product_series(period, len(c))
            wrong = sum(1 for i in range(fit, len(c)) if rebuilt[i] != c[i])
            if any(rebuilt[i] != c[i] for i in range(fit)):
                raise AssertionError("the two expansions disagree on the fitted range: a bug, not a result")
            if wrong:
                killed["stage 3: held-out mismatch"] += 1
                continue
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
    found = sum(1 for v in report["calibrations"].values() if v["found"])
    rnd = sum(1 for v in report["calibrations"].values() if v["random_hits"])
    report["summary"] = {"calibrations": len(report["calibrations"]), "found_by_search": found,
                         "found_by_random_baseline": rnd,
                         "negative_controls": len(report["negative_controls"]),
                         "refused": sum(1 for v in report["negative_controls"].values() if v["refused"]), "ok": ok}
    return report


def ledger_run() -> dict:
    data = json.loads(LEDGER.read_text(encoding="utf-8"))
    rows, counts = [], {"sequences": 0, "skipped: parameters or trivial": 0, "candidate": 0, "no candidate": 0}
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
            continue
        counts["candidate"] += 1
        rows.append({"id": key, "page": entry["page"], "kind": entry["kind"], "status": "OPEN",
                     "catalog": (entry["catalog"] or {}).get("name"), **asdict(cand)})
    rows.sort(key=lambda r: (r["energy"], r["id"]))
    return {"counts": counts, "killed": killed_total, "rows": rows}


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
        print(json.dumps({"counts": rep["counts"], "killed": rep["killed"]}))
        if args.write:
            OUT.mkdir(parents=True, exist_ok=True)
            (OUT / "ledger_candidates.jsonl").write_text(
                "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rep["rows"]), encoding="utf-8")
            (OUT / "ledger_summary.json").write_text(
                json.dumps({"counts": rep["counts"], "killed": rep["killed"]}, indent=1) + "\n", encoding="utf-8")
    if not (args.selftest or args.ledger):
        ap.print_help()
    return code


if __name__ == "__main__":
    sys.exit(main())
