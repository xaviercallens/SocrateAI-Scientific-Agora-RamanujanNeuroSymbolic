#!/usr/bin/env python3
"""H151 (round 12). The theta-sum stage of rama_v2 on compiled series with one named denominator; the identified
theta terms compared with the written ones. Exact. One JSON line."""
import time

from r12_common import N, compiled, page50_expected, term_set, v
from round5_lib import emit

T0 = time.time()
SER = compiled()
D = v.denominators(N)
P = lambda *t: (0, 1) + t  # noqa: E731


def check(series, dname, shift, sign, want):
    norm = v._normalise(series)
    if norm is None:
        return {"accepted": False, "why": "no leading +-1"}
    sh, sg, body = norm
    r = v.theta_stage(body, {dname: D[dname]})
    got = term_set(r["numerator"]) if r else None
    return {"accepted": r is not None, "shift": sh, "sign": sg, "expression": r["expression"] if r else None,
            "matches": r is not None and sh == shift and sg == sign and got == want}


out = {}
for s, _ in SER.values():
    if s["kind"] == "component":
        sg, xp, want = page50_expected("v" if s.get("reciprocal") else "u", s["r"])
        out[s["id"]] = ("a", check(SER[s["id"]][1], "f(-x)", xp, sg, want))
B = {"p031-06": term_set([(0, 1, 11, 13, 1, 1), (1, -1, 5, 19, 1, 1)]),
     "p031-07": term_set([(0, 1, 7, 17, 1, 1), (2, -1, 1, 23, 1, 1)])}
for i, w in B.items():
    out[i] = ("b", check(SER[i][1], "phi(-x)", 0, 1, w))
C = {"p054-20": [(0, 1, 14, 16, 1, 1), (2, -1, 4, 26, 1, 1)], "p054-21": [(0, 1, 11, 19, 1, 1), (3, -1, 1, 29, 1, 1)],
     "p054-22": [(0, 1, 13, 17, 1, 1), (1, -1, 7, 23, 1, 1)], "p054-23": [(0, 1, 8, 22, 1, 1), (2, -1, 2, 28, 1, 1)]}
for i, w in C.items():
    out[i] = ("c", check(SER[i][1], "f(-x)", 0, 1, term_set(w)))
DD = {"p006-03v": ("phi(-x)", 0, (0, 1, 1, 5, -1, -1)), "p006-05": ("phi(-x^2)", 0, (0, 1, 1, 5, 1, 1)),
      "p014-06b": ("psi(-x)", 1, (0, 1, 6, 18, 1, 1)), "p034-04": ("phi(-x)", 0, (0, 1, 3, 3, -1, -1)),
      "p034-05": ("phi(-x)", 0, (0, 1, 2, 2, -1, -1)), "p034-07": ("phi(-x^2)", 0, (0, 1, 3, 3, 1, 1))}
for i, (dn, sh, t) in DD.items():
    out[i] = ("d", check(SER[i][1], dn, sh, 1, term_set([t])))
parts = {p: all(r["matches"] for q, r in out.values() if q == p) for p in "abcd"}
ok = all(parts.values())
k1 = all(check(SER[s["id"]][1], "phi(-x)", *page50_expected("v" if s.get("reciprocal") else "u", s["r"])[1::-1],
               page50_expected("v" if s.get("reciprocal") else "u", s["r"])[2])["matches"]
         for s, _ in SER.values() if s["kind"] == "component")
can = list(SER["p050-07"][1])
can[N - 20] += 1
k2 = v.theta_stage(v._normalise(can)[2], {"f(-x)": D["f(-x)"]}) is not None
k3 = check(SER["p031-06"][1], "phi(-x)", 0, 1, term_set([(0, 1, 11, 13, -1, -1), (1, -1, 5, 19, -1, -1)]))["matches"]
controls = {"K1 (a) with phi(-x)": k1, "K2 canary p050-07 accepted": k2, "K3 p031-06 with negative arguments": k3}
cf = sum(1 for x in controls.values() if not x)
detail = {"parts": parts, "by entry": {i: {"part": p, **r} for i, (p, r) in out.items()}, "controls": controls}
emit("H151", ok, "22 compiled series, 400 coefficients, one denominator each", len(out), cf, 3, T0, detail)
raise SystemExit(1 if cf != 3 else (0 if ok else 2))
