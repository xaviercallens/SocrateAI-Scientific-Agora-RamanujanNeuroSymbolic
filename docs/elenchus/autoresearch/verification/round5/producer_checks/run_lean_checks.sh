#!/bin/bash
# Lean checks made by the producer after reading the report of the cross-family verifier.
# One Lean process at a time, under the machine-wide lock. Run from the root of the repository:
#   bash docs/elenchus/autoresearch/verification/round5/producer_checks/run_lean_checks.sh \
#        <verifier workspace> <scratch dir> <direct-compile wrapper for lean-niemeier>
# The wrapper is `v2_agy/wrappers/lean_niemeier.py` as it stood on the workstation: it runs `lean` on one
# file against the compiled modules of the package. (A first attempt went through `lake_local.py lean`,
# which runs at the lowest CPU and disk priority; another job of the owner was using the machine and the
# step did not finish in 24 minutes. It was stopped. `lake build` was therefore not run again here.)
# Outputs go to producer_checks/raw/. Nothing else in the repository is written.
set -u
ROOT="$(pwd)"
V="$1"; S="$2"; WRAP="$3"
P="$ROOT/docs/elenchus/autoresearch/verification/round5/producer_checks"
R="$P/raw"
LOCK=/mnt/data/xdev-cache/tmp/lean.lock
A="$ROOT/dualscale/lean/DualScale/Elenchus/Autoresearch"
mkdir -p "$S" "$R"
: > "$R/timings.txt"

run_one() {  # name, output file, command...
  local name="$1" out="$2"; shift 2
  local t0; t0=$(date +%s)
  "$@" > "$out" 2>&1
  local rc=$?
  echo "$name rc=$rc sec=$(( $(date +%s) - t0 ))" | tee -a "$R/timings.txt"
}
main_lean() { (cd "$ROOT/dualscale/lean" && PATH="$HOME/.elan/bin:$PATH" flock "$LOCK" lake env lean "$1"); }

# 1. Audit.lean after the correction of two comment headers: its axioms against the ledger.
cp "$ROOT/dualscale/lean-niemeier/Niemeier/Audit.lean" "$S/AuditAfterFix.lean"
run_one audit_after_fix "$S/audit_all.out" python3 "$WRAP" "$S/AuditAfterFix.lean"
grep -v '^\[lean_niemeier\]' "$S/audit_all.out" > "$S/audit.out"
python3 "$ROOT/dualscale/lean-niemeier/check_axioms.py" "$S/audit.out" "$ROOT/dualscale/lean-niemeier/AXIOMS.txt" > "$R/check_axioms_after_fix.txt" 2>&1
echo "check_axioms rc=$?" | tee -a "$R/timings.txt"

# 2. Axioms of the three lemmas that the documents did not count.
{ cat "$A/H61.lean"; echo; echo "#print axioms DualScale.Elenchus.Autoresearch.H61.two_mul_choose_two"; } > "$S/H61_lemmas.lean"
{ cat "$A/H65.lean"; echo; echo "#print axioms DualScale.Elenchus.Autoresearch.H65.s_ne_zero"; echo "#print axioms DualScale.Elenchus.Autoresearch.H65.mul_one_sub_lt"; } > "$S/H65_lemmas.lean"
run_one H61_lemma "$R/axioms_H61_lemma.txt" main_lean "$S/H61_lemmas.lean"
run_one H65_lemmas "$R/axioms_H65_lemmas.txt" main_lean "$S/H65_lemmas.lean"

# 3. The three H65 mutants of the verifier, with the import lines of H65.lean put back
#    (its narrowed imports lacked an instance, so its first error was not on the changed claim).
for i in 1 2 3; do
  { sed -n '1,2p' "$A/H65.lean"; sed '1,5d' "$V/lean/mut_H65_$i.lean"; } > "$S/mut_H65_${i}_fullimport.lean"
  run_one "mut_H65_${i}_fullimport" "$R/mut_H65_${i}_fullimport.txt" main_lean "$S/mut_H65_${i}_fullimport.lean"
done
sed -i "s|$S|<scratch>|g; s|$HOME|\$HOME|g" "$R"/*.txt
echo "done" >> "$R/timings.txt"
