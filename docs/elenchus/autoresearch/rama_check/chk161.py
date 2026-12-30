import json, sympy as sp
for l in open("keep_lean_batch1.jsonl", encoding="utf-8"):
    c = json.loads(l)
    if c["discovery_id"] != "H161": continue
    for key in ("statement", "negative_statement"):
        s = c[key]; body = s.split(":\n", 1)[1]
        lhs, rhs = body.split("\n      = ")
        e = sp.expand(sp.sympify(lhs.replace("^", "**")) - sp.sympify(rhs.replace("^", "**")))
        print(c["name"], key, "identity" if e == 0 else "NOT identity")
