#!/usr/bin/env python3
"""H157 (round 13). The 3-dissections of McLaughlin's quotients R_(7,t) = (q^2t,q^(7-2t);q^7)/(q^t,q^(7-t);q^7),
t = 1, 2, 3, and of their reciprocals: for each t, at least four of the six components are single products. Each
to q^2999. Exact. One JSON line."""
import time

from r13_count import run
from r13_common import w
from round5_lib import emit

T0 = time.time()
N = 3000
res = {t: run(w.family(t, N), 3, 90) for t in ("R71", "R72", "R73")}
ok = all(r["products"] >= 4 for r in res.values())
controls = {"K1 at least four from 90 coefficients, every t": all(r["K1 short"] >= 4 for r in res.values()),
            "K2 at least four after three coefficients of the last third are changed, every t":
                all(r["K2 perturbed"] >= 4 for r in res.values()),
            "K3 at least four after the coefficients from q^30 on are shuffled, every t":
                all(r["K3 shuffled tail"] >= 4 for r in res.values())}
cf = sum(1 for x in controls.values() if not x)
emit("H157", ok, f"R_(7,t), t = 1, 2, 3, to q^{N - 1}, m = 3", sum(r["components"] for r in res.values()), cf, 3,
     T0, {"by t": res, "controls": controls})
raise SystemExit(1 if cf != 3 else (0 if ok else 2))
