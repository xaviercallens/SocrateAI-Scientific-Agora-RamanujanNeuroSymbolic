#!/usr/bin/env python3
"""Where does the gateway stop reading? A harmless comment of N characters, then one theorem."""
from __future__ import annotations

import json
import os
import subprocess
import sys

ANSE = os.environ.get("ANSE_DIR", os.path.expanduser("~/xdev/AutoevolveAI"))
SIG = "theorem probe_tail : (2 : Nat) + 2 = 4"


def remote_sig(n: int) -> object:
    code = "-- " + "x" * n + "\n" + SIG + " := by decide\n"
    res = subprocess.run([ANSE + "/.venv/bin/python", "-m", "anse.formal.jepa_leanlm_prover", "--audit", "--openrouter",
                          "--signature", SIG, "--code", code], cwd=ANSE, capture_output=True, text=True, check=False,
                         timeout=120)
    try:
        return json.loads(res.stdout)["remote_audit"]["signature_preserved"]
    except (json.JSONDecodeError, KeyError):
        return "error"


def main() -> int:
    lo, hi = 4000, 30000
    print(lo, remote_sig(lo), hi, remote_sig(hi))
    while hi - lo > 64:
        mid = (lo + hi) // 2
        ok = remote_sig(mid)
        print(mid, ok)
        if ok is True:
            lo = mid
        else:
            hi = mid
    print(f"signature seen with a prefix of {lo} characters, not seen with {hi}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
