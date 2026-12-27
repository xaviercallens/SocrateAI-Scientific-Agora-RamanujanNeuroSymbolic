#!/usr/bin/env python3
"""H81 (round 6): H77 with the count corrected (16 distinct Coxeter numbers h >= 4).
The computation is the one of h77.py (function run); see its docstring. One process, one JSON line."""
from __future__ import annotations

import sys

import h77

EXPECTED = [4, 5, 6, 7, 8, 9, 10, 12, 13, 14, 16, 18, 22, 25, 30, 46]

if __name__ == "__main__":
    if sorted(set(h for h in h77.COXETER_24 if h >= 4)) != EXPECTED or len(h77.COXETER_24) != 24:
        print('{"id": "H81", "ok": false, "detail": "list of Coxeter numbers differs from the statement"}')
        sys.exit(1)
    sys.exit(h77.run("H81", 16))
