"""Build candidats.jsonl from the open `def <name> : Prop :=` statements of DualScale/Elenchus/Candidates (commit 7791dc5)."""
import json, os, re, sys
C = "<path>"
out = []
for fn in sorted(os.listdir(C)):
    if not fn.endswith(".lean"):
        continue
    src = open(os.path.join(C, fn)).read()
    mod = "DualScale.Elenchus.Candidates." + fn[:-5]
    ns = re.findall(r"^namespace\s+(\S+)", src, re.M)
    opens = [l for l in src.splitlines() if re.match(r"^open\s", l) and not l.rstrip().endswith(" in")]
    opens = list(dict.fromkeys(opens)) + ["open Classical"]  # `open Classical in` before a def applies to that def only
    lines = src.splitlines()
    # a short proved neighbour (the first theorem/lemma whose proof is at most 12 lines)
    example = ""
    for m in re.finditer(r"^(theorem|lemma)\s+\S+.*?(?=\n\n|\n/--|\n/-!|\Z)", src, re.M | re.S):
        if m.group(0).count("\n") <= 12 and ":= by" in m.group(0) and "sorry" not in m.group(0):
            example = m.group(0); break
    for m in re.finditer(r"^def\s+(\w+)\s*:\s*Prop\s*:=\s*\n?(.*?)(?=\n\n|\n/--|\n/-!|\Z)", src, re.M | re.S):
        name, body = m.group(1), m.group(2).strip()
        settled = []
        for k in re.finditer(r"^(theorem|lemma)\s+(\w+)\s*:\s*(¬\s*)?" + re.escape(name) + r"\s*:=", src, re.M):
            settled.append(("refuted" if k.group(3) else "proved") + " as " + k.group(2))
        rc = "rc_" + name
        header = (f"import {mod}\n\n" + "\n".join(opens) + "\n\n" + (f"namespace {ns[0]}.RamaCheck\nopen {ns[0]}\n" if ns else ""))
        out.append({"name": rc, "statement": f"theorem {rc} :\n    {body}", "imports": header,
                    "negative_statement": f"theorem {rc} :\n    ¬ ({body})", "example": example,
                    "discovery_id": f"{fn[:-5]}:{name}", "_settled_in_repo": settled,
                    "_negative_control": "negation of the statement (a proof that also proved it would make the statement inconsistent)"})
with open(sys.argv[1], "w") as f:
    for r in out:
        f.write(json.dumps({k: v for k, v in r.items() if not k.startswith("_")}, ensure_ascii=False) + "\n")
with open(sys.argv[1].replace(".jsonl", "_notes.json"), "w") as f:
    json.dump([{k: r[k] for k in ("name", "discovery_id", "_settled_in_repo", "_negative_control")} for r in out], f, indent=1, ensure_ascii=False)
print(len(out), "candidates;", sum(1 for r in out if r["_settled_in_repo"]), "already settled in the repo:", [(r["discovery_id"], r["_settled_in_repo"]) for r in out if r["_settled_in_repo"]])
print(sum(1 for r in out if not r["example"]), "without an example")
