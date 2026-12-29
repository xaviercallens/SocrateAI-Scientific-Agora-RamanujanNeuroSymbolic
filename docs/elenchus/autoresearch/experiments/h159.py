#!/usr/bin/env python3
"""H159 (round 13). Check of a sentence of round 12: the four products found for the 2-dissections of u and 1/u
are Ramanujan's 2-dissections of page 50 of the lost notebook, as quoted by Hirschhorn and Roselin (2010, p. 1).
u to q^5999. Exact. One JSON line."""
import json
import time
from pathlib import Path

from r13_common import T, comps, poch, rs, scaled, w
from round5_lib import emit

T0 = time.time()
M = 6000
H = M // 2


def quoted(n: int, sign_q: int = -1) -> dict:
    """R(q) = (q^4,q^4,q^16,q^16;q^20)/(q^2,q^10,q^10,q^18;q^20) - q (q^4,q^6,q^14,q^16;q^20)/(q^8,q^10,q^10,q^12;q^20),
    1/R(q) = (q^8,q^8,q^12,q^12;q^20)/(q^6,q^10,q^10,q^14;q^20) + q (q^2,q^8,q^12,q^18;q^20)/(q^4,q^10,q^10,q^16;q^20),
    read in x = q^2."""
    def f(num, den):
        return poch([T(r, 10) for r in num] + [T(r, 10, -1) for r in den], n)
    return {("s", 0): f([2, 2, 8, 8], [1, 5, 5, 9]),
            ("s", 1): scaled(sign_q, 0, f([2, 3, 7, 8], [4, 5, 5, 6]), n),
            ("1/s", 0): f([4, 4, 6, 6], [3, 5, 5, 7]),
            ("1/s", 1): f([1, 4, 6, 9], [2, 5, 5, 8])}


u = rs.product_series(w.FAMILIES["u"], M)
c2 = comps(u, 2)
q = quoted(H)
ok_a = all(c2[k] == q[k] for k in q)
# (b) the expressions of round 12 (results of H152, after the fixes) describe the same series: each rebuilt from the
# candidate that the product search returns now, as in round 12 (max period 24), and compared
r12 = json.loads(Path(__file__).resolve().parent.joinpath("outputs_round12", "after_fix", "H152.json").read_text())
texts = {(c["of"], c["r"]): c["expression"] for c in r12["detail"]["(c) m = 2, reported"]}
ok_b = True
for k, comp in c2.items():
    cand, _ = rs.search(comp[:1000], 24)
    ok_b &= cand is not None and cand.expression == texts[k] and [int(x) for x in rs.rebuild(cand, H)] == q[k]
ok = ok_a and ok_b
k1 = all(c2[k] == quoted(H, +1)[k] for k in q)
k2 = all(c2[(("1/s" if a == "s" else "s"), b)] == q[(a, b)] for a, b in q)
bad = dict(q)
bad[("s", 0)] = poch([T(r, 10) for r in [2, 2, 8, 8]] + [T(r, 10, -1) for r in [1, 5, 5, 8]], H)
k3 = all(c2[k] == bad[k] for k in q)
controls = {"K1 the quoted formula with + q in R(q) agrees": k1, "K2 the formulas of R and 1/R exchanged agree": k2,
            "K3 a canary (q^18 changed to q^16 in the first denominator) agrees": k3}
cf = sum(1 for x in controls.values() if not x)
detail = {"(a) equal to the quoted formulas to x^2999": ok_a, "(b) round-12 expressions give the same series": ok_b,
          "controls": controls}
emit("H159", ok, f"u and 1/u to q^{M - 1}, m = 2", 4, cf, 3, T0, detail)
raise SystemExit(1 if cf != 3 else (0 if ok else 2))
