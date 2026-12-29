#!/usr/bin/env python3
"""H152 (round 12). The dissection stage of rama_v2 on u = (q,q^4;q^5)/(q^2,q^3;q^5) to q^1999 and on 1/u, moduli
2, 3, 5, 7. Exact. One JSON line."""
import time

from r12_common import page50_expected, rs, term_set, v
from round5_lib import emit

T0 = time.time()
U = [-1, 1, 1, -1, 0]
M = 2000


def part_a(rows, swap=False):
    good = []
    for c in rows:
        if c["m"] != 5:
            continue
        ser = ("v" if c["of"] == "1/s" else "u")
        if swap:
            ser = "u" if ser == "v" else "v"
        sg, xp, want = page50_expected(ser, c["r"])
        good.append(c["stage"] == "theta" and c["denominator"] == "f(-x)" and c["shift"] == xp and c["sign"] == sg
                    and term_set(c["numerator"]) == want)
    return len(good) == 10 and all(good)


u = rs.product_series(U, M)
rows = v.dissection_stage(u, (2, 3, 5, 7), 24)
ok_a = part_a(rows)
ok_b = all(c["stage"] is None for c in rows if c["m"] in (3, 7))
ok = ok_a and ok_b
k1 = part_a(v.dissection_stage(rs.product_series(U, 400), (5,), 24))
can = list(u)
can[M - 3] += 1
k2 = part_a(v.dissection_stage(can, (5,), 24))
k3 = part_a(rows, swap=True)
controls = {"K1 (a) from 400 coefficients": k1, "K2 canary u_1997 + 1 leaves (a)": k2,
            "K3 (a) with u and 1/u exchanged": k3}
cf = sum(1 for x in controls.values() if not x)
slim = [{k: c.get(k) for k in ("of", "m", "r", "length", "stage", "expression", "period", "denominator", "shift",
                               "sign", "why")} for c in rows]
detail = {"(a) holds": ok_a, "(b) holds": ok_b,
          "(c) m = 2, reported": [c for c in slim if c["m"] == 2], "components": slim, "controls": controls}
emit("H152", ok, "u and 1/u to q^1999, m = 2, 3, 5, 7", len(rows), cf, 3, T0, detail)
raise SystemExit(1 if cf != 3 else (0 if ok else 2))
