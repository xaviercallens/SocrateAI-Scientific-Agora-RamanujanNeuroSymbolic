#!/usr/bin/env bash
set -u
OUT_DIR="/mnt/data/xdev-cache/agora-wt/agy-round11-out/rerun_outputs"
EXP_DIR="/mnt/data/xdev-cache/agora-wt/agy/SocrateAI-Scientific-RajMathRecovery/round11-reading/docs/elenchus/autoresearch/experiments"
mkdir -p "$OUT_DIR"
cd "$EXP_DIR" || exit 1

: > "$OUT_DIR/exit_codes.tsv"
printf "script\texit_code\twall_sec\n" >> "$OUT_DIR/exit_codes.tsv"

for s in h147 h148 h145 h146 h146_after_run h149 h144; do
    t0=$(date +%s.%N)
    taskset -c 2,3 nice -n 19 python3 "${s}.py" > "$OUT_DIR/${s}.out" 2> "$OUT_DIR/${s}.err"
    ec=$?
    t1=$(date +%s.%N)
    dt=$(python3 -c "print(round($t1 - $t0, 2))")
    printf "%s\t%d\t%s\n" "${s}.py" "$ec" "$dt" >> "$OUT_DIR/exit_codes.tsv"
done
cat "$OUT_DIR/exit_codes.tsv"
