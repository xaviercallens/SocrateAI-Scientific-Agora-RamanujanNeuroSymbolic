#!/usr/bin/env python3
"""Create two single-change mutants of GenocchiCoefficient.lean in OUT/lean/ that must fail to compile."""
from pathlib import Path

SRC = Path("/mnt/data/xdev-cache/agora-wt/agy-journal-v1/dualscale/lean/DualScale/Elenchus/Autoresearch/GenocchiCoefficient.lean")
OUT_LEAN = Path("/mnt/data/xdev-cache/agora-wt/agy-journal-v1-out/lean")
OUT_LEAN.mkdir(parents=True, exist_ok=True)

orig = SRC.read_text(encoding="utf-8")

target = """theorem genocchi_coeff (n : ℕ) (hn : 2 ≤ n) :
    ((MvPolynomial.coeff (Finsupp.single 0 (2 * n - 3) + Finsupp.single 1 1) (E n) : ℤ) : ℚ)
      = genocchi (2 * n - 2) := by"""

assert orig.count(target) == 1, "expected unique target block in GenocchiCoefficient.lean"

# Mutant 1: change exponent 2 * n - 3 of x_0 (d_1) to 2 * n - 2
m1 = orig.replace(
    target,
    """theorem genocchi_coeff (n : ℕ) (hn : 2 ≤ n) :
    ((MvPolynomial.coeff (Finsupp.single 0 (2 * n - 2) + Finsupp.single 1 1) (E n) : ℤ) : ℚ)
      = genocchi (2 * n - 2) := by""",
    1,
)

# Mutant 2: change Finsupp.single 1 1 (x_1 = d_3) to Finsupp.single 2 1 (x_2 = d_5)
m2 = orig.replace(
    target,
    """theorem genocchi_coeff (n : ℕ) (hn : 2 ≤ n) :
    ((MvPolynomial.coeff (Finsupp.single 0 (2 * n - 3) + Finsupp.single 2 1) (E n) : ℤ) : ℚ)
      = genocchi (2 * n - 2) := by""",
    1,
)

(OUT_LEAN / "GenocchiMutant1.lean").write_text(m1, encoding="utf-8")
(OUT_LEAN / "GenocchiMutant2.lean").write_text(m2, encoding="utf-8")
print("wrote GenocchiMutant1.lean and GenocchiMutant2.lean")
