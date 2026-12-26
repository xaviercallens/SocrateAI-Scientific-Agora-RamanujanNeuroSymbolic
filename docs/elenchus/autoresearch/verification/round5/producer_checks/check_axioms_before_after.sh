#!/bin/bash
# The two altered inputs of the verifier, given to check_axioms.py as it was at the reviewed commit
# and as it is now. Run from the root of the repository; needs a scratch directory as argument.
S="$1"; mkdir -p "$S"
L=dualscale/lean-niemeier/AXIOMS.txt
git show 3a4377e:dualscale/lean-niemeier/check_axioms.py > "$S/check_axioms_at_3a4377e.py"
grep -v '^#\|^===' "$L" > "$S/clean.out"
{ cat "$S/clean.out"; echo "'Some.Name.with_prime'' depends on axioms: [sorryAx]"; } > "$S/primed.out"
{ echo "info: Niemeier/LevelTwoTrace.lean:680:0: 'Some.bad_thm' depends on axioms: [sorryAx]"; sed "s|^'|info: Niemeier/Audit.lean:1:0: '|" "$S/clean.out"; } > "$S/otherfile.log"
for case in clean.out primed.out otherfile.log; do
  for version in "$S/check_axioms_at_3a4377e.py" dualscale/lean-niemeier/check_axioms.py; do
    python3 "$version" "$S/$case" "$L" > "$S/last.out" 2>&1; rc=$?
    echo "$case | $(basename "$version") | rc=$rc | $(head -n 1 "$S/last.out")"
  done
done
