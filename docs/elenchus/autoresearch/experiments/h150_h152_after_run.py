#!/usr/bin/env python3
"""After the first run of H150 and H152 (round 12): the two unpredicted products of H150 (p031-06, p031-07) and the
products found for m = 2 and m = 3 in H152, checked further, each against its candidate from the run. Not part of
the frozen experiments."""
import json
from fractions import Fraction

from r12_common import compiled, rs, v

out = {}
SER = {s["id"]: s for s, _ in compiled().values()}
for i in ("p031-06", "p031-07"):
    c400 = rs.search(v.compile_spec(SER[i], 400), 24)[0]
    c12 = rs.search(v.compile_spec(SER[i], 400), 12)[0]
    big = v.compile_spec(SER[i], 1200)
    out[i] = {"period": len(c400.period), "exponents": c400.period, "equal_to_x^1199": rs.rebuild(c400, 1200) == [Fraction(x) for x in big],
              "max_period_12 genome": None if c12 is None else {"period": len(c12.period), "twist": c12.twist,
                                                                  "dilation": c12.dilation}}
u = rs.product_series([-1, 1, 1, -1, 0], 6000)
inv = v.inverse(u, 6000)
for name, s in (("s", u), ("1/s", inv)):
    for m in (2, 3):
        for r in range(m):
            comp400 = s[r::m][:2000 // m if m == 2 else 667]
            cand = rs.search(comp400, 24)[0]
            if cand is None:
                out[f"{name} m={m} r={r}"] = None
                continue
            full = s[r::m]
            out[f"{name} m={m} r={r}"] = {"period": len(cand.period), "expression": cand.expression,
                                          "checked_coefficients": len(full),
                                          "equal": rs.rebuild(cand, len(full)) == [Fraction(x) for x in full]}
print(json.dumps(out))
