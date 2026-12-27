#!/bin/bash
# Compile ONE Lean file with Lean v4.34.0-rc2 and the Mathlib environment of dualscale/lean.
# Read-only use of that package. Holds the machine-wide Lean lock, two cores, low priority.
# Usage: lean_main.sh /absolute/path/to/File.lean      (exit code = exit code of lean)
if [ $# -ne 1 ] || [ ! -f "$1" ]; then echo "usage: lean_main.sh FILE.lean" >&2; exit 2; fi
f="$(readlink -f "$1")"
cd $HOME/xdev/SocrateAI-Scientific-RajMathRecovery/dualscale/lean || exit 2
PATH="$HOME/.elan/bin:$PATH" exec flock /mnt/data/xdev-cache/tmp/lean.lock taskset -c 2,3 nice -n 19 lake env lean "$f"
