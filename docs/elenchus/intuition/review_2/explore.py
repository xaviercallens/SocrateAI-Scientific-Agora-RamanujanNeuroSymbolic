#!/usr/bin/env python3
"""Double-precision look at I03, I04, I05 (tier X: exploration, proves nothing).  See PREREG.md, written first."""
from __future__ import annotations

import cmath
import json
import math
import sys
from fractions import Fraction
from pathlib import Path

REPO = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(REPO))
from src.evolution.intuition_filters import bernoulli_number  # noqa: E402
from src.physics.lattice_theta import cubic_lattice_theta, triangular_theta  # noqa: E402

LN2 = math.log(2.0)


def hurwitz(s: complex, a: float, n_terms: int = 60, j_max: int = 10) -> complex:
    total = sum((n + a) ** (-s) for n in range(n_terms))
    x = n_terms + a
    total += x ** (1 - s) / (s - 1) + x ** (-s) / 2
    rising = s
    for j in range(1, j_max + 1):
        b = float(bernoulli_number(2 * j)) / math.factorial(2 * j)
        total += b * rising * x ** (-s - 2 * j + 1)
        rising *= (s + 2 * j - 1) * (s + 2 * j)
    return total


def zeta(s: complex) -> complex:
    return hurwitz(s, 1.0)


def lchi(s: complex) -> complex:
    return 4 ** (-s) * (hurwitz(s, 0.25) - hurwitz(s, 0.75))


def big_z(s: complex) -> complex:
    return -16 * (1 - 2 ** (3 - s)) * lchi(s) * zeta(s - 2) + 4 * (1 - 2 ** (1 - s)) * zeta(s) * lchi(s - 2)


def newton(s: complex, steps: int = 40) -> complex:
    for _ in range(steps):
        h = 1e-6
        d = (big_z(s + h) - big_z(s - h)) / (2 * h)
        step = big_z(s) / d
        s -= step
        if abs(step) < 1e-13:
            break
    return s


def main() -> int:
    out: dict = {"tier": "X (double precision, exploration)"}
    # --- validation of the evaluator -------------------------------------------------------
    coeffs = cubic_lattice_theta(6, 160, True)
    s0 = 9 + 4j
    direct = sum(c * n ** (-s0) for n, c in enumerate(coeffs) if n >= 1)
    out["validation"] = {
        "zeta(2) - pi^2/6": abs(zeta(2) - math.pi**2 / 6),
        # at s = 1 exactly the two Hurwitz poles cancel and the evaluator divides by zero: the value is taken next to 1
        "L(1 + 1e-7) - pi/4 (expected size 1e-8)": abs(lchi(1 + 1e-7) - math.pi / 4),
        "L(3) - pi^3/32": abs(lchi(3) - math.pi**3 / 32),
        "|Z(9+4i) - direct sum of 160 exact coefficients|": abs(big_z(s0) - direct),
        "|Z(9+4i)|": abs(big_z(s0)),
    }
    # --- I03 -------------------------------------------------------------------------------
    rows = []
    for k in range(1, 21):
        sk = 3 + 2j * math.pi * k / LN2
        delta = 3 * zeta(sk) * lchi(sk - 2) / (16 * LN2 * lchi(sk) * zeta(sk - 2))
        wrong = 2 * zeta(sk) * lchi(sk - 2) / (16 * LN2 * lchi(sk) * zeta(sk - 2))  # control: 1 - 2^(1-s_k) = 1/2
        root = newton(sk + delta)
        rows.append(
            {
                "k": k,
                "t_k": sk.imag,
                "delta_first_order": [delta.real, delta.imag],
                "refined_zero_minus_s_k": [(root - sk).real, (root - sk).imag],
                "|Z| at s_k + 0.3": abs(big_z(sk + 0.3)),
                "|Z| at refined zero": abs(big_z(root)),
                "refined_re_gt_3": root.real > 3,
                "|refined - first order|": abs(root - sk - delta),
                "|refined - control formula|": abs(root - sk - wrong),
            }
        )
    out["I03"] = {
        "rows": rows,
        "count_re_delta_positive_first_order": sum(r["delta_first_order"][0] > 0 for r in rows),
        "count_refined_re_gt_3": sum(r["refined_re_gt_3"] for r in rows),
        "k_with_refined_re_gt_3": [r["k"] for r in rows if r["refined_re_gt_3"]],
        "max_refined_re_minus_3": max(r["refined_zero_minus_s_k"][0] for r in rows),
        "drop_of_|Z|_at_least_1e8_everywhere": all(r["|Z| at refined zero"] * 1e8 < r["|Z| at s_k + 0.3"] for r in rows),
        "control_formula_is_worse_everywhere": all(r["|refined - control formula|"] > r["|refined - first order|"] for r in rows),
    }
    # --- I04, I05 --------------------------------------------------------------------------
    r = triangular_theta(400)

    def direct_form(p: float, terms: tuple, lead: int) -> float:
        return sum(r[n] * sum(w * p ** (c * n - lead) for w, c in terms) for n in range(1, 400))

    def dual_form(p: float, terms: tuple, unit: int) -> float:
        """Bracket of the Poisson side divided by y = exp(-4 pi^2 / (3 t unit)); terms are (weight / c, unit / c)."""
        t = -math.log(p)
        y = math.exp(-4 * math.pi**2 / (3 * t * unit))
        return sum(r[n] * sum(w * y ** (e * n - 1) for w, e in terms) for n in range(1, 400))  # y underflows to 0.0 near p = 1; 0.0 ** 0 is 1.0, the limit value

    i04_direct = ((1, 2), (1, 6), (-2, 3))          # a(p^2) + a(p^6) - 2 a(p^3), divided by p^2
    i04_dual = ((1 / 2, 3), (1 / 6, 1), (-2 / 3, 2))  # unit 6
    i05_direct = ((2, 3), (1, 12), (-3, 4))         # 2 a(p^3) + a(p^12) - 3 a(p^4), divided by p^3
    i05_dual = ((2 / 3, 4), (1 / 12, 1), (-3 / 4, 3))  # unit 12

    def scan(direct_terms: tuple, lead: int, dual_terms: tuple, unit: int) -> dict:
        lo = min((direct_form(j / 2000, direct_terms, lead), j / 2000) for j in range(1, 1201))
        hi = min((dual_form(j / 2000, dual_terms, unit), j / 2000) for j in range(1200, 2000))
        p = 0.6
        t = -math.log(p)
        y = math.exp(-4 * math.pi**2 / (3 * t * unit))
        a = direct_form(p, direct_terms, lead) * p**lead
        b = dual_form(p, dual_terms, unit) * y * 2 * math.pi / (math.sqrt(3) * t)
        return {
            "min of difference / p^lead on p = j/2000, j <= 1200": list(lo),
            "min of Poisson bracket / y on p = j/2000, j >= 1200": list(hi),
            "direct and Poisson values at p = 0.6": [a, b, abs(a - b)],
            "positive_on_grid": lo[0] > 0 and hi[0] > 0,
        }

    out["I04"] = scan(i04_direct, 2, i04_dual, 6)
    out["I05"] = scan(i05_direct, 3, i05_dual, 12)
    flipped = tuple((-w, c) for w, c in i04_direct)
    out["I04_control_roles_exchanged_is_negative"] = all(direct_form(j / 2000, flipped, 2) < 0 for j in range(1, 1201))
    Path(__file__).with_name("explore.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    brief = {
        "validation": out["validation"],
        "I03": {k: v for k, v in out["I03"].items() if k != "rows"},
        "I03_first_rows": [[r_["k"], round(r_["delta_first_order"][0], 5), round(r_["refined_zero_minus_s_k"][0], 5)] for r_ in rows],
        "I04": out["I04"], "I05": out["I05"], "control": out["I04_control_roles_exchanged_is_negative"],
    }
    print(json.dumps(brief, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
