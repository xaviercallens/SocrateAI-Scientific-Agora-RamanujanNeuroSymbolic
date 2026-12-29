#!/usr/bin/env python3
"""H156 (round 13). The 3-dissection of the Goellnitz-Gordon continued fraction GG(q) = (q,q^7;q^8)/(q^3,q^5;q^8)
and of 1/GG: at least four of the six components are single products. GG to q^2999. Exact. One JSON line."""
import time

from r13_count import run
from r13_common import w
from round5_lib import emit

T0 = time.time()
N = 3000
res = run(w.family("GG", N), 3, 90)
ok = res["products"] >= 4
controls = {"K1 at least four from 90 coefficients": res["K1 short"] >= 4,
            "K2 at least four after three coefficients of the last third are changed": res["K2 perturbed"] >= 4,
            "K3 at least four after the coefficients from q^30 on are shuffled": res["K3 shuffled tail"] >= 4}
cf = sum(1 for x in controls.values() if not x)
emit("H156", ok, f"GG to q^{N - 1}, m = 3", res["components"], cf, 3, T0, {**res, "controls": controls})
raise SystemExit(1 if cf != 3 else (0 if ok else 2))
