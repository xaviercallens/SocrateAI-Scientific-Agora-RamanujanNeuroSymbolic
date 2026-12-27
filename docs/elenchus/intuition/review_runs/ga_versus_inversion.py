#!/usr/bin/env python3
"""Planted targets: does the genetic engine recover a known eta quotient, and does the exact inversion?

Settings of the old pipeline: population 50, 15 generations, 20 coefficients.
A recovery counts only if all 20 coefficients are reproduced exactly.
Usage: python3 docs/elenchus/intuition/review_runs/ga_versus_inversion.py
"""
from __future__ import annotations

import json
import logging
import sys
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(REPO))

from src.evolution.genetic_rama import GeneticRAMAEngine  # noqa: E402
from src.math_engine.exact_qseries import eta_quotient_coeffs, invert_eta_quotient_exact  # noqa: E402

N = 20
PLANTED = {
    "partitions 1/eta": {1: -1},
    "eta^24 without its q": {1: 24},
    "theta_4 = eta(q)^2/eta(q^2)": {1: 2, 2: -1},
    "theta_3 = eta(q^2)^5/(eta(q)^2 eta(q^4)^2)": {1: -2, 2: 5, 4: -2},
    "b(q) = eta(q)^3/eta(q^3)": {1: 3, 3: -1},
}
SEEDS = (0, 1, 2, 3)


def main() -> int:
    logging.disable(logging.CRITICAL)
    rows = []
    for name, exponents in PLANTED.items():
        coeffs = eta_quotient_coeffs(exponents, N)
        inversion = invert_eta_quotient_exact(coeffs)
        inverted = bool(inversion.get("is_exact_eta_quotient")) and inversion.get("exponents") == exponents
        prefixes = []
        for seed in SEEDS:
            engine = GeneticRAMAEngine(np.array(coeffs, dtype=np.float64), pop_size=50, max_generations=15, seed=seed)
            engine.run()
            prefixes.append(engine.last_exact_prefix)
        rows.append({"target": name, "inversion_recovers": inverted, "genetic_exact_prefix_by_seed": prefixes,
                     "genetic_recoveries": sum(1 for p in prefixes if p == N)})
    total = sum(r["genetic_recoveries"] for r in rows)
    out = {"coefficients": N, "seeds": list(SEEDS), "rows": rows,
           "genetic_recoveries_total": total, "genetic_runs_total": len(rows) * len(SEEDS),
           "inversion_recoveries_total": sum(1 for r in rows if r["inversion_recovers"])}
    Path(__file__).with_suffix(".json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    print(json.dumps(out, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
