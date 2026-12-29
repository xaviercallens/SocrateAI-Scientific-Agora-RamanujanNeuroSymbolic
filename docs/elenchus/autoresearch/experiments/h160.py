#!/usr/bin/env python3
"""H160 (round 13). Check of a remark of the reader of round 12 (Gemini, not opened by us): the ledger entries
p031-06 and p031-07 are f(x^3,x^5)/f(-x) and f(x,x^7)/f(-x) (one each), Slater's (38) and (39). The specs of
compiled_specs.json to x^1199 and the 40 ledger coefficients. Exact. One JSON line."""
import time

from r13_common import v
from round5_lib import emit

T0 = time.time()
N = 1200
specs = {s["id"]: s for s in v.load_specs()}
ledger = v.ledger_coeffs()
ser = {i: v.compile_spec(specs[i], N) for i in ("p031-06", "p031-07")}
E1 = v.inverse(v.theta(1, 2, -1, -1, N), N)          # 1 / f(-x) = 1 / (x;x)_inf


def quot(a: int, b: int, sa: int = 1, sb: int = 1, den: list[int] = E1) -> list[int]:
    return v.mul(v.theta(a, b, sa, sb, N), den, N)


def matches(cands: dict) -> dict:
    return {i: [k for k, c in cands.items() if c == s] for i, s in ser.items()}


slater = {"f(x^3,x^5)/f(-x)": quot(3, 5), "f(x,x^7)/f(-x)": quot(1, 7)}
mt = matches(slater)
ok_specs = sorted(x for l in mt.values() for x in l) == sorted(slater) and all(len(l) == 1 for l in mt.values())
ok_ledger = all(ledger[i][:40] == ser[i][:40] for i in ser)
ok = ok_specs and ok_ledger
m1 = matches({"f(-x^3,x^5)/f(-x)": quot(3, 5, -1, 1), "f(-x,x^7)/f(-x)": quot(1, 7, -1, 1)})
k1 = any(mt_ for mt_ in m1.values())
E2 = v.inverse(v.theta(2, 4, -1, -1, N), N)          # 1 / (x^2;x^2)_inf
m2 = matches({"f(x^3,x^5)/f(-x^2)": quot(3, 5, den=E2), "f(x,x^7)/f(-x^2)": quot(1, 7, den=E2)})
k2 = any(mt_ for mt_ in m2.values())
can = {k: c[:-1] + [c[-1] + 1] for k, c in slater.items()}
k3 = any(matches(can).values())
controls = {"K1 a sign changed (f(-x^a, x^b)) matches an entry": k1, "K2 denominator f(-x^2) matches an entry": k2,
            "K3 the two quotients with the coefficient of x^1199 changed match an entry": k3}
cf = sum(1 for x in controls.values() if not x)
detail = {"matches": mt, "specs equal to the ledger on 40 coefficients": ok_ledger, "controls": controls}
emit("H160", ok, f"p031-06, p031-07 to x^{N - 1}", 2, cf, 3, T0, detail)
raise SystemExit(1 if cf != 3 else (0 if ok else 2))
