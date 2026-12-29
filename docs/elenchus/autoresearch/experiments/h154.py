#!/usr/bin/env python3
"""H154 (round 13). The two components of the 3-dissections of u and 1/u that round 12 left refused (r = 0 of u,
r = 1 of 1/u) are sums of two products found by the two-product stage of RAMA v3. u to q^5999. Exact. One JSON
line."""
import time

from r13_common import rs, slim, v, w
from round5_lib import emit

T0 = time.time()
U = w.FAMILIES["u"]
M = 6000


def targets(rows: list[dict]) -> tuple[dict, dict]:
    pick = {(r["of"], r["r"]): r for r in rows}
    return pick[("s", 0)], pick[("1/s", 1)]


def accepted(row: dict) -> bool:
    return row["stage"] == "two products" and row.get("rebuilt_equal") is True


def stage_on(comp: list[int], rows: list[dict], series: list[int]) -> bool:
    """The two-product stage on one component, with the pool built from the products of `rows`."""
    srcs = {"s": series, "1/s": v.inverse(series, len(series))}
    bases = [(f"{r['of']} r={r['r']}", srcs[r["of"]][r["r"]::3], len(r["exponents"])) for r in rows
             if r["stage"] == "product"]
    pool = w.pool_members(bases, len(comp))
    return w.two_product_stage(comp, pool) is not None


u = rs.product_series(U, M)
rows = w.dissection_v3(u, (3,))
a0, b1 = targets(rows)
ok = accepted(a0) and accepted(b1)
can = u[0::3]
can = can[:-1] + [can[-1] + 1]
k1 = stage_on(can, rows, u)
inv = v.inverse(u, M)
can_b = inv[1::3]
can_b = can_b[:-1] + [can_b[-1] + 1]
k2 = stage_on(can_b, rows, u)
short = w.dissection_v3(rs.product_series(U, 150), (3,))
k3 = all(accepted(x) for x in targets(short))
controls = {"K1 u_0 component with its last coefficient + 1 accepted": k1,
            "K2 1/u_1 component with its last coefficient + 1 accepted": k2,
            "K3 both accepted from 150 coefficients of u": k3}
cf = sum(1 for x in controls.values() if not x)
detail = {"(a) both accepted and rebuilt": ok, "components": slim(rows), "controls": controls}
emit("H154", ok, f"u and 1/u to q^{M - 1}, m = 3", len(rows), cf, 3, T0, detail)
raise SystemExit(1 if cf != 3 else (0 if ok else 2))
