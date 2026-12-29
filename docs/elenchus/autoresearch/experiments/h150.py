#!/usr/bin/env python3
"""H150 (round 12). The 28 compiled specs to 400 coefficients; rama_search.search with max_period 24; which are
found, with which period. Exact. One JSON line."""
import time
from fractions import Fraction

from r12_common import N, compiled, rs, v
from round5_lib import emit

T0 = time.time()
PRED = {"p054-20": 20, "p054-21": 20, "p054-22": 20, "p054-23": 20, "p022-03": 10, "p022-06": 10,
        "p006-03v": 6, "p006-05": 12, "p014-06b": 12, "p033-04": 18, "p034-04": 6, "p034-05": 4, "p034-07": 12}
DIL2 = {"p022-03", "p022-06"}
SER = compiled()


def run(seq, p):
    c, _ = rs.search(seq, p)
    if c is None:
        return None
    return {"period": len(c.period), "dilation": c.dilation, "shift": c.shift, "twist": c.twist,
            "expression": c.expression, "rebuilt_equal": rs.rebuild(c, len(seq)) == [Fraction(x) for x in seq]}


def holds_a(res):
    found = {i for i, r in res.items() if r is not None}
    return found == set(PRED) and all(PRED[i] % res[i]["period"] == 0 for i in PRED) \
        and all(res[i]["dilation"] == 2 for i in DIL2)


res = {i: run(s, 24) for i, (_, s) in SER.items()}
ok_a = holds_a(res)
ok_b = all(res[i] is None for i in SER if i not in PRED)
ok_c = all(r["rebuilt_equal"] for r in res.values() if r is not None)
ok = ok_a and ok_b and ok_c
res12 = {i: run(s, 12) for i, (_, s) in SER.items()}
k1 = holds_a(res12)
can = list(SER["p054-20"][1])
can[N - 5] += 1
k2 = rs.search(can, 24)[0] is not None
led = v.ledger_coeffs()
k3 = all(rs.search(led[i][:40], 24)[0] is not None for i in PRED)
controls = {"K1 (a) holds with max_period 12": k1, "K2 canary accepted": k2,
            "K3 the 13 found from the 40 ledger coefficients": k3}
cf = sum(1 for x in controls.values() if not x)
detail = {"(a) holds": ok_a, "(b) holds": ok_b, "(c) holds": ok_c, "by entry, max_period 24": res,
          "found with max_period 12": sorted(i for i, r in res12.items() if r), "controls": controls}
emit("H150", ok, "28 compiled specs, 400 coefficients, max_period 24", len(SER), cf, 3, T0, detail)
raise SystemExit(1 if cf != 3 else (0 if ok else 2))
