#!/usr/bin/env python3
"""H143 (round 10). The exact search of RAMA (scripts/rama_search.py: inverse Euler transform, three proofreading stages, batch gate)
on 24 coefficient sequences of the lab's lattices, 160 coefficients each, maximal period 24.
Statement: a candidate product is returned exactly for twelve named series and for none of twelve others.
Every series is built here by enumeration of lattice points (never from a product). One JSON line."""
import os
import sys
import time
from itertools import product

sys.path.insert(0, os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..", "scripts")))
import rama_search as rs                                                                    # noqa: E402

from round5_lib import emit                                                                 # noqa: E402
from round10_lib import ball3, ball2, ballA, e8_shell_sums                                  # noqa: E402

T0 = time.time()
N = 159
Z = lambda: [0] * (N + 1)
S = {k: Z() for k in ("Z^3", "NaCl", "col", "lay", "FCC", "BCC", "CsCl", "ZnS", "diamond", "perovskite from A", "perovskite from B", "perovskite from O")}
c3 = [[0, 0, 0] for _ in range(N + 1)]
c5a = [[0, 0, 0] for _ in range(N + 1)]
c5b = [[0, 0, 0] for _ in range(N + 1)]


def pq(x: int, y: int, z: int) -> int:
    return (2, 0, -2, 4)[(x % 2) + (y % 2) + (z % 2)]


for x, y, z, n in ball3(N):
    S["Z^3"][n] += 1
    S["NaCl"][n] += -1 if (x + y + z) % 2 else 1
    S["col"][n] += -1 if (x + y) % 2 else 1
    S["lay"][n] += -1 if x % 2 else 1
    c3[n][(x + y + z) % 3] += 1
    j = (x + 2 * y) % 5
    c5a[n][min(j, 5 - j)] += 1
    j = (x + 2 * y + 3 * z) % 5
    c5b[n][min(j, 5 - j)] += 1
    if (x + y + z) % 2 == 0:
        S["FCC"][n] += 1
    ex, ey, ez = x % 2, y % 2, z % 2
    if ex == ey == ez:
        S["BCC"][n] += 1
        if ex == 0:
            S["CsCl"][n] += 1
            if ((x + y + z) // 2) % 2 == 0:
                S["ZnS"][n] += 1
                S["diamond"][n] += 1
        else:
            S["CsCl"][n] -= 1
            if (x + y + z - 3) % 4 == 0:
                S["ZnS"][n] -= 1
                S["diamond"][n] += 1
    S["perovskite from A"][n] += 2 * pq(x, y, z)
    S["perovskite from B"][n] += 4 * pq(1 + x, 1 + y, 1 + z)
    S["perovskite from O"][n] += -2 * pq(1 + x, 1 + y, z)
assert all(v[1] == v[2] for v in c3) and all(v[1] == v[2] and v[1] % 2 == 0 for v in c5a) and all((5 * v[0] - sum(v)) % 2 == 0 for v in c5b)
S["tri3"] = [v[0] - v[1] for v in c3]
S["rational five-state order of Z^3, L = (1, 2, 0)"] = [v[0] - v[1] // 2 for v in c5a]
S["rational trace of pent and pent2"] = [(5 * v[0] - sum(v)) // 2 for v in c5b]
cb, cu = Z(), Z()
c5 = [[0, 0, 0] for _ in range(N + 1)]
for x, y, n in ball2(N):
    cb[n] += -1 if (x + y) % 2 else 1
    j = (x + 2 * y) % 5
    c5[n][min(j, 5 - j)] += 1
    if not (x % 2 and y % 2):
        cu[n] += 4 if (x % 2 == 0 and y % 2 == 0) else -2
assert all(v[1] == v[2] and v[1] % 2 == 0 for v in c5)
S["checkerboard of Z^2"] = cb
S["CuO2 from Cu"] = cu
S["sqrt5 order of Z^2"] = [v[0] - v[1] // 2 for v in c5]
ct = [[0, 0, 0] for _ in range(N + 1)]
kg = Z()
for a, b, n in ballA(N):
    ct[n][(a - b) % 3] += 1
    key = ((1 + a) % 2, b % 2)
    if key != (0, 0):
        kg[n] += 2 if key == (1, 0) else -1                 # twice the charge ratio (1, -1/2, -1/2)
S["A2"] = [sum(v) for v in ct]
S["120-degree order of A2"] = [v[0] - v[1] for v in ct]
assert all(v % 2 == 0 for v in kg)
S["kagome q = 0"] = [v // 2 for v in kg]
st = Z()
for v in product(range(-12, 13), repeat=4):
    n = sum(c * c for c in v)
    if n <= N:
        st[n] += -1 if v[0] % 2 else 1
S["single stripe of Z^4"] = st
e8 = e8_shell_sums(N)
S["E8 with kernel D8 (variable m)"] = [1] + e8["d8"][1:]
S["E8 with the root character (variable m)"] = [1] + e8["root"][1:]

YES = ["Z^3", "NaCl", "col", "lay", "tri3", "120-degree order of A2", "E8 with kernel D8 (variable m)", "checkerboard of Z^2", "perovskite from O",
       "sqrt5 order of Z^2", "rational five-state order of Z^3, L = (1, 2, 0)", "single stripe of Z^4"]
NO = ["FCC", "BCC", "CsCl", "ZnS", "diamond", "A2", "kagome q = 0", "E8 with the root character (variable m)", "CuO2 from Cu", "perovskite from A",
      "perovskite from B", "rational trace of pent and pent2"]
assert sorted(YES + NO) == sorted(S) and len(S) == 24
found, rows, items = {}, {}, []
for name in YES + NO:
    cand, killed = rs.search(S[name], 24)
    found[name] = cand is not None
    rows[name] = {"predicted": name in YES, "found": cand is not None, "first coefficients": S[name][:8],
                  "expression": cand.expression if cand else None, "killed": {k: v for k, v in killed.items() if v}}
    if cand:
        items.append((S[name], cand))
gate = rs.batch_gate(items)
ok = all(found[n] for n in YES) and not any(found[n] for n in NO)
bad = list(S["NaCl"])
bad[50] += 1
k1 = rs.search(bad, 24)[0] is not None
k2 = rs.search(S["sqrt5 order of Z^2"], 12)[0] is not None
controls = {"K1 a candidate for NaCl with the coefficient 50 changed by one": k1,
            "K2 the sqrt5 order is still found with maximal period 12": k2}
cf = sum(1 for v in controls.values() if not v)
wrong = {n: rows[n]["found"] for n in rows if rows[n]["found"] != rows[n]["predicted"]}
detail = {"series": rows, "predicted and found": sum(1 for n in YES if found[n]), "predicted none and none found": sum(1 for n in NO if not found[n]),
          "predictions that were wrong (name: found)": wrong, "batch gate on the candidates": {k: v for k, v in gate.items() if k != "wrong"} | {"wrong": gate.get("wrong")},
          "controls (True = perturbed statement still holds)": controls}
emit("H143", ok, "24 series, 160 coefficients, maximal period 24", 24, cf, len(controls), T0, detail)
if not (cf == len(controls) and gate.get("valid", False)):
    sys.exit(1)
if not ok:
    sys.exit(2)
