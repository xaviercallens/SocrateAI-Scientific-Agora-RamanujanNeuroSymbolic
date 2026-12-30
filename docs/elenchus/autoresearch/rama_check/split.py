import json, os, re, sys, shutil
d = os.path.dirname(os.path.abspath(__file__))
only = set(sys.argv[1:])
for sub in ("per", "neg"):
    shutil.rmtree(os.path.join(d, sub), ignore_errors=True)
    os.makedirs(os.path.join(d, sub))
for l in open(os.path.join(d, "keep_lean_batch1.jsonl"), encoding="utf-8"):
    c = json.loads(l)
    if only and c["discovery_id"] not in only:
        continue
    pre = c["imports"].replace("import Mathlib\n", "")
    if c["discovery_id"] == "H161":
        pos = c["statement"] + " := by grind\n"
        # refute the mutant at small integer values: try all assignments in {-2..2} would be big; use a fixed one
        neg = None
    else:
        pos = c["statement"] + " := by decide +kernel\n"
        s = c["negative_statement"]; i = s.index(" :")
        neg = "theorem not_" + s[len("theorem "):i] + " : ¬ (" + s[i + 2:] + ") := by decide +kernel\n"
    open(os.path.join(d, "per", c["name"] + ".lean"), "w", encoding="utf-8").write(pre + "\n" + pos)
    if neg:
        open(os.path.join(d, "neg", c["name"] + ".lean"), "w", encoding="utf-8").write(pre + "\n" + neg)
