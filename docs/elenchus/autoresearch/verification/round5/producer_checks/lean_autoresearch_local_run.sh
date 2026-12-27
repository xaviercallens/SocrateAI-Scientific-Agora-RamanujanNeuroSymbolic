#!/usr/bin/env bash
# Local run of the steps of .github/workflows/lean_autoresearch.yml, one Lean job at a time, under the lock that
# the Lean jobs of this workstation share.
#
#   usage: lean_autoresearch_local_run.sh <output-folder>
#
# Steps: the audit file is the one round5_audit.py writes; `lake build` of H61, H65, H76 (one call each);
# `lake lean` of Round5Audit.lean, standard output to a file; check_axioms.py on that file against the ledger;
# two controls that check_axioms.py must refuse (exit code 1); `leanchecker -v` on each module.
# Exit code 1 if a step fails or a control is accepted. A module that is already built is not compiled again:
# `lake build` then only checks that it is up to date.
set -u
OUT="$1"; mkdir -p "$OUT"
ROOT="$(git -C "$(dirname "$0")" rev-parse --show-toplevel)" || exit 2
cd "$ROOT/dualscale/lean" || exit 2
M=DualScale.Elenchus.Autoresearch
LEDGER=DualScale/Elenchus/Autoresearch/ROUND5_AXIOMS.txt
CHECK=../lean-niemeier/check_axioms.py
exec 9>"${LEAN_LOCK:-/mnt/data/xdev-cache/tmp/lean.lock}"; flock 9
bad=0
step() {  # label, then the command
  local label="$1"; shift
  local t0; t0=$(date +%s)
  "$@"; local rc=$?
  echo "$label: exit code $rc, $(( $(date +%s) - t0 )) s"
  [ $rc -eq 0 ] || bad=1
}
echo "toolchain: $(cat lean-toolchain); $(lake --version)"
python3 "$ROOT/dualscale/ci/round5_audit.py" --check || bad=1
for f in H61 H65 H76; do
  step "lake build $M.$f" bash -c "nice -n 10 lake build $M.$f > '$OUT/build_$f.txt' 2>&1"
  echo "  last line: $(tail -n 1 "$OUT/build_$f.txt"); lines that mention sorry or warning: $(grep -c -i 'sorry\|warning' "$OUT/build_$f.txt")"
done
step "lake lean Round5Audit.lean" bash -c "nice -n 10 lake lean DualScale/Elenchus/Autoresearch/Round5Audit.lean > '$OUT/audit.out' 2> '$OUT/audit.err'"
echo "  standard output: $(wc -l < "$OUT/audit.out") lines; standard error: $(wc -l < "$OUT/audit.err") lines"
step "check_axioms.py, output against the ledger" python3 "$CHECK" "$OUT/audit.out" "$LEDGER"
grep -v 'H61\.G_symm' "$LEDGER" > "$OUT/ledger_without_one_entry.txt"
python3 "$CHECK" "$OUT/audit.out" "$OUT/ledger_without_one_entry.txt" > "$OUT/control_ledger.txt"; rc=$?
echo "control, ledger without the entry of H61.G_symm: exit code $rc (must be 1)"; [ $rc -eq 1 ] || bad=1
sed '0,/\[propext, Quot\.sound\]/s//[propext, Quot.sound, sorryAx]/' "$OUT/audit.out" > "$OUT/audit_with_sorryAx.out"
python3 "$CHECK" "$OUT/audit_with_sorryAx.out" "$LEDGER" > "$OUT/control_output.txt"; rc=$?
echo "control, output with sorryAx added to one entry: exit code $rc (must be 1)"; [ $rc -eq 1 ] || bad=1
for f in H61 H65 H76; do
  step "leanchecker -v $M.$f" bash -c "nice -n 10 lake env leanchecker -v $M.$f > '$OUT/replay_$f.txt' 2>&1"
done
if [ $bad -eq 0 ]; then echo "RESULT: every step passed and both controls were refused"; else echo "RESULT: FAILURE"; fi
exit $bad
