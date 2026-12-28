#!/usr/bin/env python3
"""After the run of H146 (not part of the frozen statement): why max_period = 12 found p022-03 and p022-06/q.
Prints, for each of the six series, the genome of the candidate RAMA returns with max_period 12 and 20
(dilation, period length). Exact. Exit 1 if a candidate does not rebuild its series."""
import sys
from fractions import Fraction
from pathlib import Path

sys.argv = [sys.argv[0]]
NS = {"__name__": "h146", "__file__": str(Path(__file__).with_name("h146.py"))}
try:
    exec(compile(Path(NS["__file__"]).read_text(), NS["__file__"], "exec"), NS)   # prints its JSON line, then exits 2
except SystemExit:
    pass


class _M:
    rs = NS["rs"]
    SER = NS["SER"]


h146 = _M
rs = h146.rs
bad = 0
for name, seq in h146.SER.items():
    for p in (12, 20):
        cand, _ = rs.search(seq, max_period=p)
        if cand is None:
            print(f"{name}: max_period {p}: none")
            continue
        okr = rs.rebuild(cand, len(seq)) == [Fraction(v) for v in seq]
        bad += not okr
        print(f"{name}: max_period {p}: dilation {cand.dilation}, period length {len(cand.period)}, twist {cand.twist}, rebuilt {okr}")
sys.exit(1 if bad else 0)
