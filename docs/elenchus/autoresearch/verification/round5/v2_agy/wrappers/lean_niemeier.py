#!/usr/bin/env python3
"""Compile ONE Lean file with Lean v4.36.0 against the compiled modules of dualscale/lean-niemeier.

The compiled modules (Niemeier.*, TauCeti, Mathlib, FrustratedOptimality) are mounted read-only; there
is no network inside the sandbox; the directory of the file is the only writable place. The call holds
the machine-wide Lean lock and uses two cores.

Usage: lean_niemeier.py /absolute/path/to/File.lean      (exit code = exit code of lean)
A file may `import Niemeier.RealZeroIntervals` or `import Niemeier.LevelTwoTrace` and state mutants.
"""
from __future__ import annotations

import glob
import os
import subprocess
import sys
import time

sys.path.insert(0, "$HOME/xdev/SocrateAI-Scientific-RajMathRecovery/dualscale/lean-niemeier")
import build_local as b  # noqa: E402

OUT: str = "/mnt/data/xdev-cache/lean-niemeier/out"
LOCK: str = "/mnt/data/xdev-cache/tmp/lean.lock"


def main(argv: list[str]) -> int:
    if len(argv) != 1 or not os.path.isfile(argv[0]):
        print(__doc__, file=sys.stderr)
        return 2
    src = os.path.abspath(argv[0])
    work = os.path.dirname(src)
    pkgs = sorted(glob.glob(os.path.join(b.TAUCETI, ".lake/packages/*/.lake/build/lib/lean")))
    lean_path = ":".join([OUT] + pkgs)
    args = b.sandbox(work, lean_path, [os.path.join(b.toolchain_bin(), "lean"), "-j2", src])
    i = args.index("--bind")
    args = args[:i] + ["--ro-bind", OUT, OUT] + args[i:]
    args = ["flock", LOCK, "taskset", "-c", "2,3"] + args
    start = time.time()
    res = subprocess.run(args, capture_output=True, text=True, check=False)
    sys.stdout.write(res.stdout)
    sys.stderr.write(res.stderr)
    print(f"[lean_niemeier] rc={res.returncode} {time.time() - start:.0f}s", file=sys.stderr)
    return res.returncode


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
