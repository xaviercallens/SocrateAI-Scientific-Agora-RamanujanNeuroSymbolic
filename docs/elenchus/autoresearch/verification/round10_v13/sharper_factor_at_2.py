#!/usr/bin/env python3
"""After the cross-family reading of 28 December 2026 (finding 4 of REPORT_journal.md): the majorants M_1 of H125
and M_0 of H126 bound the Euler factor at 2 by (1+4x)/(1-x); its maximum on the circle |X| = x is (1+4x)/(1+x).

Checks, with exit code 1 if one fails:
 1. on |X| = x, |1 - 4X|/|1 - X| is largest at X = -x (dense sampling, x in (0, 1/2));
 2. M_1(2.2) (1-x)/(1+x) < 1 and M_0(3.3) (1-x)/(1+x) < 4, in interval arithmetic, from the upper ends of the
    enclosures printed in results/H125.json and H126.json (enlarged by 1e-9);
 3. control: the same products without the factor are > 1 and > 4 (they must, by the result files).
The enclosures are read from the display floats of the result files, whose relative width is below 1e-6; the
margin 1e-9 covers the rounding of those floats. Check 1 is a floating-point sanity check: the maximum is proved
in round10.tex (the squared ratio decreases in cos(theta) for x <= 1/2). This is a computation after the runs,
not a new pre-registered round.

    python3 -I sharper_factor_at_2.py
"""
from __future__ import annotations

import cmath
import json
import math
import sys
from pathlib import Path

from fractions import Fraction

AR = Path(__file__).resolve().parents[2]


def upper(hid: str, index: int) -> float:
    d = json.loads((AR / "results" / f"{hid}.json").read_text(encoding="utf-8"))["run_detail"]
    key = next(k for k in d if "display of the enclosures" in k)
    return d[key][index][1]


def circle_max_at_minus_x() -> bool:
    for i in range(1, 50):
        x = i / 100
        best = max(abs(1 - 4 * x * cmath.exp(1j * t)) / abs(1 - x * cmath.exp(1j * t))
                   for t in (2 * math.pi * j / 4000 for j in range(4000)))
        if abs(best - (1 + 4 * x) / (1 + x)) > 1e-6:
            return False
    return True


def lower_x(k: int, d: int) -> Fraction:
    """A rational xl <= 2^(-k/d): bisection, each step checked exactly."""
    lo, hi = Fraction(0), Fraction(1)
    for _ in range(80):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if mid ** d <= Fraction(1, 2 ** k) else (lo, mid)
    assert lo ** d <= Fraction(1, 2 ** k)
    return lo


def main() -> int:
    res: dict[str, bool] = {"max of |1-4X|/|1-X| on |X| = x is (1+4x)/(1+x), x = 0.01..0.49": circle_max_at_minus_x()}
    lines = []
    for hid, sigma, k, d, idx, bound in (("H125", "2.2", 11, 5, 1, 1), ("H126", "3.3", 33, 10, 0, 4)):
        xl = lower_x(k, d)
        m = Fraction(upper(hid, idx)) + Fraction(1, 10 ** 9)
        factor = (1 - xl) / (1 + xl)
        sharp = m * factor
        res[f"{hid}: sharpened bound at {sigma} < {bound}"] = sharp < bound
        res[f"{hid}: control, the bound of the result file at {sigma} > {bound}"] = Fraction(upper(hid, idx)) > bound
        lines.append(f"{hid} sigma={sigma} M_upper={upper(hid, idx):.10f} factor<={float(factor):.10f} "
                     f"sharpened<={float(sharp):.10f} < {bound}")
    for line in lines:
        print(line)
    for k, v in res.items():
        print(("ok    " if v else "WRONG ") + k)
    return 0 if all(res.values()) else 1


if __name__ == "__main__":
    sys.exit(main())
