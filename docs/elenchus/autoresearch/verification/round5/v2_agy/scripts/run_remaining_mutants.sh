#!/bin/bash
set -u
OUT="/mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-out"
SUMMARY="$OUT/raw/run2_mutants_timings.txt"
: > "$SUMMARY"

run_one() {
  local name="$1"
  local out="$2"
  shift 2
  local t0
  t0=$(date +%s)
  "$@" > "$out" 2>&1
  local rc=$?
  local t1
  t1=$(date +%s)
  echo "$name rc=$rc sec=$((t1 - t0)) out=$out" | tee -a "$SUMMARY"
}

run_one "mut_H71_2" "$OUT/raw/mut_H71_2_run2.txt" python3 "$OUT/lean_niemeier.py" "$OUT/lean/mut_H71_2.lean"
run_one "mut_H65_1" "$OUT/raw/mut_H65_1_run2.txt" "$OUT/lean_main.sh" "$OUT/lean/mut_H65_1.lean"
run_one "mut_H65_2" "$OUT/raw/mut_H65_2_run2.txt" "$OUT/lean_main.sh" "$OUT/lean/mut_H65_2.lean"
run_one "mut_H65_3" "$OUT/raw/mut_H65_3_run2.txt" "$OUT/lean_main.sh" "$OUT/lean/mut_H65_3.lean"
