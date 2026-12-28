#!/usr/bin/env python3
"""H146 (round 11). RAMA's own search function (scripts/rama_search.py, unchanged) on the six period-20 series of
H144 and H145: found with max_period = 20 and 200 coefficients, not with max_period = 12, not from the ledger's 40
coefficients; decoys made by the module's own decoy rule at 200 terms. Exact. One JSON line."""
import json
import sys
import time
from fractions import Fraction
from pathlib import Path

from round5_lib import emit
from round11_lib import add, inverse, mul, poch, poch_plus, shift

REPO = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(REPO / "scripts"))
import rama_search as rs  # noqa: E402

T0 = time.time()
N = 200


def sum_terms(expo, f, sign=lambda k: 1, n=N):
    out, k = [0] * n, 0
    while expo(k) < n:
        out = add(out, shift(f(k), expo(k), n), n=n, signs=(1, sign(k)))
        k += 1
    return out


def page54(expo, den):
    return sum_terms(expo, lambda k: inverse(poch(1, 1, N, den(k)), N))


psi2 = [0] * N
for m in range(40):
    if m * (m + 1) < N:
        psi2[m * (m + 1)] += 1
c22 = add(sum_terms(lambda k: k * (k + 1) // 2, lambda k: poch_plus(1, 1, N, k)),
          sum_terms(lambda k: (2 * k + 1) ** 2, lambda k: inverse(poch(2, 4, N, k + 1), N)), n=N, signs=(1, -1))
M = N + 1
d22 = add(sum_terms(lambda k: (k + 1) * (k + 2) // 2, lambda k: poch_plus(1, 1, M, k), n=M),
          sum_terms(lambda k: 4 * (k + 1) ** 2, lambda k: inverse(poch(2, 4, M, k + 1), M), n=M), n=M, signs=(1, -1))
SER = {"p054-20": page54(lambda k: k * k, lambda k: 2 * k), "p054-21": page54(lambda k: k * (k + 1), lambda k: 2 * k + 1),
       "p054-22": page54(lambda k: k * (k + 1), lambda k: 2 * k), "p054-23": page54(lambda k: k * (k + 2), lambda k: 2 * k + 1),
       "p022-03": c22, "p022-06/q": d22[1:]}

ledger = {}
for s in json.loads((REPO / "docs/elenchus/lost_notebook/sequences.json").read_text()).values():
    for i in s["ids"]:
        ledger[i] = s["coeffs"]


def found(seq, p):
    cand, _ = rs.search(seq, max_period=p)
    if cand is None:
        return None
    return rs.rebuild(cand, len(seq)) == [Fraction(v) for v in seq]


a = {k: found(v, 20) for k, v in SER.items()}
b = {k: found(v, 12) for k, v in SER.items()}
c = {k: found(ledger[k if k != "p022-06/q" else "p022-06"], 20) for k in SER}
dec = rs.decoys(50, 1729, terms=N)
d = {cls: sum(1 for s in seqs if rs.search(s, max_period=20)[0] is not None) for cls, seqs in dec.items()}
ok_a = all(v is True for v in a.values())
ok_b = all(v is None for v in b.values())
ok_c = all(v is None for v in c.values())
ok_d = sum(d.values()) == 0
ok = ok_a and ok_b and ok_c and ok_d
k1 = all(found(v, 19) is True for v in SER.values())
canary = list(SER["p054-20"])
canary[N - 3] += 1
k2 = rs.search(canary, max_period=20)[0] is not None
eighty = {k: v[:80] for k, v in SER.items()}
k3 = all(found(v, 20) is None for v in eighty.values())
controls = {"K1 all six found with max_period = 19": k1, "K2 canary accepted with max_period = 20": k2,
            "K3 none found from 80 computed coefficients": k3}
cf = sum(1 for v in controls.values() if not v)
detail = {"(a) found with period 20, rebuilt equal (True), or None": a, "(b) with period 12": b,
          "(c) from the ledger's 40 coefficients, period 20": c, "(d) decoys accepted by class (50 per class)": d,
          "parts": {"a": ok_a, "b": ok_b, "c": ok_c, "d": ok_d},
          "found from 80 computed coefficients": {k: found(v, 20) for k, v in eighty.items()},
          "controls (True = perturbed statement still holds)": controls}
emit("H146", ok, "6 series x 200 coefficients; 200 decoys of 200 coefficients", 6 * N + 200, cf, len(controls), T0, detail)
if cf != len(controls):
    sys.exit(1)
if not ok:
    sys.exit(2)
