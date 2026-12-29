#!/usr/bin/env python3
"""H153 (round 13). Control: the 2- and 3-dissections of Ramanujan's cubic continued fraction RC(q) and of 1/RC(q)
(Hirschhorn and Roselin 2010, Theorems 1.1 and 1.2) found by RAMA v3 from the series alone. Part (c), reported:
the 4-dissection (their Theorem 1.3). Exact. One JSON line."""
import time

from r13_common import E, T, comps, poch, scaled, slim, w
from round5_lib import emit

T0 = time.time()
N = 3000


def transcriptions(n2: int, n3: int, n4: int) -> dict:
    """The components of Hirschhorn and Roselin's theorems, in x = q^m, as written in their paper."""
    t = {}
    t[(2, "s", 0)] = poch([E(2, 2), E(6, 2), E(3, -4)], n2)
    t[(2, "s", 1)] = scaled(-1, 0, poch([E(1, 2), E(6, 6), E(2, -2), E(3, -6)], n2), n2)
    t[(2, "1/s", 0)] = poch([E(2, 3), E(1, -1), E(3, -1), E(6, -1)], n2)
    t[(2, "1/s", 1)] = poch([E(1, 1), E(6, 3), E(2, -1), E(3, -3)], n2)
    t[(3, "s", 0)] = poch([E(2), T(7, 18), T(11, 18), T(18, 18), E(1, -2)], n3)
    t[(3, "s", 1)] = scaled(-1, 0, poch([E(2), T(5, 18), T(13, 18), T(18, 18), E(1, -2)], n3), n3)
    t[(3, "s", 2)] = scaled(-1, 1, poch([E(2), T(1, 18), T(17, 18), T(18, 18), E(1, -2)], n3), n3)
    t[(3, "1/s", 0)] = poch([E(1), T(4, 9, 1, -1), T(5, 9, 1, -1), T(9, 9), E(2, -2)], n3)
    t[(3, "1/s", 1)] = poch([E(1), T(2, 9, 1, -1), T(7, 9, 1, -1), T(9, 9), E(2, -2)], n3)
    t[(3, "1/s", 2)] = poch([E(1), T(1, 9, 1, -1), T(8, 9, 1, -1), T(9, 9), E(2, -2)], n3)
    a = poch([E(2, 4), E(6, 4), E(3, -8)], n4)
    b = scaled(1, 1, poch([E(1, 4), E(6, 12), E(2, -4), E(3, -12)], n4), n4)
    t[(4, "s", 0)] = poch([E(1, 2), E(6, 14), E(3, -12), E(12, -4)], n4)
    t[(4, "s", 1)] = [-(p + q) for p, q in zip(a, b)]
    t[(4, "s", 2)] = scaled(4, 1, poch([E(1, 2), E(6, 2), E(12, 4), E(3, -8)], n4), n4)
    t[(4, "s", 3)] = scaled(2, 0, poch([E(1, 2), E(6, 8), E(3, -10)], n4), n4)
    t[(4, "1/s", 0)] = poch([E(1), E(4, 2), E(6, 5), E(2, -1), E(3, -5), E(12, -2)], n4)
    t[(4, "1/s", 1)] = poch([E(2, 2), E(6, 2), E(3, -4)], n4)
    t[(4, "1/s", 2)] = poch([E(2, 5), E(12, 2), E(1, -1), E(3, -3), E(4, -2), E(6, -1)], n4)
    t[(4, "1/s", 3)] = scaled(-1, 0, poch([E(1, 2), E(6, 6), E(2, -2), E(3, -6)], n4), n4)
    return t


def part_ab(rc: list[int], tr: dict) -> tuple[bool, bool, list[dict]]:
    rows = w.dissection_v3(rc, (2, 3), with_two=False)
    acc = all(r["stage"] == "product" for r in rows) and len(rows) == 10
    eq = all(c == tr[(m, name, r)][:len(c)] for m in (2, 3) for (name, r), c in comps(rc, m).items())
    return acc, eq, rows


rc = w.family("RC", N)
tr = transcriptions(N // 2, N // 3, N // 4)
ok_a, ok_b, rows = part_ab(rc, tr)
ok = ok_a and ok_b
rows4 = w.dissection_v3(rc, (4,))
eq4 = {f"{name} r={r}": c == tr[(4, name, r)][:len(c)] for (name, r), c in comps(rc, 4).items()}
# controls
bad = dict(tr)
bad[(3, "s", 0)] = poch([E(2), T(8, 18), T(11, 18), T(18, 18), E(1, -2)], N // 3)
k1 = all(c == bad[(3, name, r)][:len(c)] for (name, r), c in comps(rc, 3).items())
short = w.family("RC", 60)
k2 = part_ab(short, transcriptions(30, 20, 15))[0]
k3 = all(c == tr[(m, "1/s" if name == "s" else "s", r)][:len(c)]
         for m in (2, 3) for (name, r), c in comps(rc, m).items())
controls = {"K1 transcription with (x^7;x^18) changed to (x^8;x^18) agrees": k1,
            "K2 (a) from 60 coefficients of RC": k2, "K3 transcriptions of RC and 1/RC exchanged agree": k3}
cf = sum(1 for x in controls.values() if not x)
detail = {"(a) all ten accepted as products": ok_a, "(b) all ten equal to the transcriptions": ok_b,
          "components m = 2, 3": slim(rows), "(c) m = 4, reported": slim(rows4),
          "(c) m = 4 components equal to the transcriptions": eq4, "controls": controls}
emit("H153", ok, f"RC(q) to q^{N - 1}, m = 2, 3 (and 4 reported)", len(rows), cf, 3, T0, detail)
raise SystemExit(1 if cf != 3 else (0 if ok else 2))
