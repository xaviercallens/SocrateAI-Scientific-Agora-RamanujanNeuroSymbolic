#!/usr/bin/env python3
"""H158 (round 13). The 6-dissection of u = (q,q^4;q^5)/(q^2,q^3;q^5) and of 1/u: at least four of the twelve
components are single products (period at most 30). u to q^5999. Exact. One JSON line."""
import time

from r13_count import run
from r13_common import rs, w
from round5_lib import emit

T0 = time.time()
M = 6000
res = run(rs.product_series(w.FAMILIES["u"], M), 6, 180)
ok = res["products"] >= 4
controls = {"K1 at least four from 180 coefficients": res["K1 short"] >= 4,
            "K2 at least four after six coefficients of the last third are changed": res["K2 perturbed"] >= 4,
            "K3 at least four after the coefficients from q^30 on are shuffled": res["K3 shuffled tail"] >= 4}
cf = sum(1 for x in controls.values() if not x)
emit("H158", ok, f"u and 1/u to q^{M - 1}, m = 6", res["components"], cf, 3, T0, {**res, "controls": controls})
raise SystemExit(1 if cf != 3 else (0 if ok else 2))
