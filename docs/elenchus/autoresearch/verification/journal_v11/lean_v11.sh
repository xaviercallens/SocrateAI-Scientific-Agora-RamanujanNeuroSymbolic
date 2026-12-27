#!/bin/bash
# Compile ONE Lean file with Lean v4.34.0-rc2, the Mathlib of dualscale/lean, and the modules of the branch under
# review already compiled (read-only folder /mnt/data/xdev-cache/tmp/claude-1000/s/074196546855/scratchpad/v43/olean). Waits for the machine-wide Lean lock; two cores, low priority.
# Usage: lean_v11.sh /absolute/path/to/File.lean      (exit code = exit code of lean)
if [ $# -ne 1 ] || [ ! -f "$1" ]; then echo "usage: lean_v11.sh FILE.lean" >&2; exit 2; fi
f="$(readlink -f "$1")"
LP=$(cd $HOME/xdev/SocrateAI-Scientific-RajMathRecovery/dualscale/lean && PATH="$HOME/.elan/bin:$PATH" lake env printenv LEAN_PATH)
export LEAN_PATH="/mnt/data/xdev-cache/tmp/claude-1000/s/074196546855/scratchpad/v43/olean:$LP"
cd /mnt/data/xdev-cache/agora-wt/agy/SocrateAI-Scientific-RajMathRecovery/journal-v11-o6b/dualscale/lean || exit 2
exec flock /mnt/data/xdev-cache/tmp/lean.lock taskset -c 2,3 nice -n 19 $HOME/.elan/toolchains/leanprover--lean4---v4.34.0-rc2/bin/lean "$f"
