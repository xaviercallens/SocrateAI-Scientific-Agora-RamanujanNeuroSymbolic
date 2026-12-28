#!/usr/bin/env python3
"""H148 (round 11). A theta-sum stage for RAMA: f(-x) times a series is ternary (coefficients in {-1, 0, 1}).
(a) true for the ten numerators of page 50 (m <= 400); (b) false for the six period-20 series of H146 (x^0..x^200);
(c) on the ledger, accepts the five page-50 near misses and at most 40 sequences. Exact. One JSON line."""
import json
import sys
import time
from pathlib import Path

from round5_lib import emit
from round11_lib import add, dilate, inverse, mul, poch, poch_plus, shift
from r11_page50 import FORMULAS, numerator, uv

REPO = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(REPO / "scripts"))
import rama_search as rs  # noqa: E402

T0 = time.time()


def ternary(s):
    return all(abs(c) <= 1 for c in s)


M = 401
u, v = uv(5 * M)
src = {"u": u, "v": v}
f1 = poch(1, 1, M)
a = {}
for (s, k), form in FORMULAS.items():
    sg, xp = form[0], form[1]
    comp = [src[s][5 * m + k] for m in range(M)]
    # the component with its sign and its power of x removed, times f(-x); must equal the numerator and be ternary
    body = [sg * c for c in comp[xp:]] + [0] * xp
    prod = mul(body, f1, M - xp)
    a[f"{s}_(5m+{k})"] = ternary(prod) and prod == numerator(form, M)[: M - xp]
ok_a = all(a.values())

N = 201


def sum_terms(expo, f, sign=lambda k: 1, n=N):
    out, k = [0] * n, 0
    while expo(k) < n:
        out = add(out, shift(f(k), expo(k), n), n=n, signs=(1, sign(k)))
        k += 1
    return out


def page54(expo, den):
    return sum_terms(expo, lambda k: inverse(poch(1, 1, N, den(k)), N))


c22 = add(sum_terms(lambda k: k * (k + 1) // 2, lambda k: poch_plus(1, 1, N, k)),
          sum_terms(lambda k: (2 * k + 1) ** 2, lambda k: inverse(poch(2, 4, N, k + 1), N)), n=N, signs=(1, -1))
d22 = add(sum_terms(lambda k: (k + 1) * (k + 2) // 2, lambda k: poch_plus(1, 1, N + 1, k), n=N + 1),
          sum_terms(lambda k: 4 * (k + 1) ** 2, lambda k: inverse(poch(2, 4, N + 1, k + 1), N + 1), n=N + 1),
          n=N + 1, signs=(1, -1))[1:]
SIX = {"p054-20": page54(lambda k: k * k, lambda k: 2 * k), "p054-21": page54(lambda k: k * (k + 1), lambda k: 2 * k + 1),
       "p054-22": page54(lambda k: k * (k + 1), lambda k: 2 * k), "p054-23": page54(lambda k: k * (k + 2), lambda k: 2 * k + 1),
       "p022-03": c22, "p022-06/q": d22}
fN = poch(1, 1, N)
b = {k: not ternary(mul(s, fN, N)) for k, s in SIX.items()}
ok_b = all(b.values())

seqs = json.loads((REPO / "docs/elenchus/lost_notebook/sequences.json").read_text())
NEAR = ["p050-07", "p050-08", "p050-09", "p050-12", "p050-14"]
accepted, tried = [], 0
for s in seqs.values():
    if s.get("param") or s.get("trivial"):
        continue
    c = s["coeffs"]
    nz = [i for i, x in enumerate(c) if x]
    if not nz:
        continue
    body = c[nz[0]:]
    if abs(body[0]) != 1:
        continue
    tried += 1
    if ternary(mul(body, poch(1, 1, len(body)), len(body))):
        accepted.append(s["ids"][0])
ok_c = all(n in accepted for n in NEAR) and len(accepted) <= 40
ok = ok_a and ok_b and ok_c
f2 = dilate(f1, 2, M)
k1 = all(ternary(mul([FORMULAS[key][0] * c for c in [src[key[0]][5 * m + key[1]] for m in range(M)][FORMULAS[key][1]:]],
                     f2, M - FORMULAS[key][1])) for key in FORMULAS)
k2 = not ternary(mul(inverse(fN, N), fN, N))
k3 = len(accepted) <= 4
controls = {"K1 (a) with f(-x^2)": k1, "K2 1/f(-x) times f(-x) is not ternary": k2, "K3 the stage accepts at most 4": k3}
cf = sum(1 for x in controls.values() if not x)
detail = {"(a) numerators ternary and equal to f(-x) times the component": a, "(b) not ternary (True = as stated)": b,
          "(c) ledger sequences tried": tried, "(c) accepted": accepted, "(c) count": len(accepted),
          "page-50 near misses accepted": [n for n in NEAR if n in accepted],
          "parts": {"a": ok_a, "b": ok_b, "c": ok_c},
          "controls (True = perturbed statement still holds)": controls}
emit("H148", ok, "ten numerators to m = 400; six series to x^200; ledger (40 coefficients)", 10 * M + 6 * N + tried, cf,
     len(controls), T0, detail)
if cf != len(controls):
    sys.exit(1)
if not ok:
    sys.exit(2)
