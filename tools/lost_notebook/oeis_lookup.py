#!/usr/bin/env python3
"""Look selected sequences of sequences.json up in the OEIS and record the outcome.

NOT Layer 0: this script uses the network (oeis.org). It sends ONLY integers
(query "seq:t1,t2,...", absolute values of the first 16 terms from the first non-zero one)
and A-numbers (to fetch a b-file). One request at a time, with a pause.

The outcome is appended to docs/elenchus/lost_notebook/oeis_lookups.json, which
extract_sequences.py (Layer 0) copies into sequences.json. Ids already recorded are not
looked up again, so the script can be re-run to continue.

Comparison (exact, done locally): the sequence is stripped of its leading zeros; if every
other term is zero it is also tried decimated (q -> q^(1/2)). For every OEIS result, the
"data" terms (extended by the b-file when the data line is shorter than what we have) are
compared, at every offset, with our terms: as they are, with the overall sign changed, and
with the signs (-1)^n (q -> -q, with or without an overall sign). If our terms have a common
factor g > 1 the comparison is made on the terms divided by g (and said so).
  match     all our terms agree (terms_compared = how many were compared);
  near      best prefix agreement that then FAILS, or agreement of absolute values only:
            recorded for a human, not counted as a match.

Usage: python3 tools/lost_notebook/oeis_lookup.py ID [ID ...] [--max-requests N]
"""
import json
import math
import os
import re
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..", "..", "docs", "elenchus", "lost_notebook")
UA = {"User-Agent": "integer-sequence-lookup/0.1"}
PAUSE = 2.0
NQUERY = 16
requests_made = 0
SIGNS = {"exact": "same signs", "negated": "overall sign changed", "alt": "signs (-1)^n, i.e. q -> -q",
         "negalt": "signs -(-1)^n, i.e. q -> -q and overall sign changed"}


def fetch(url):
    global requests_made
    requests_made += 1
    time.sleep(PAUSE)
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
        return r.read().decode("utf-8", "replace")


def bfile(num):
    txt = fetch("https://oeis.org/A%06d/b%06d.txt" % (num, num))
    out = []
    for line in txt.splitlines():
        m = re.match(r"\s*(-?\d+)\s+(-?\d+)\s*$", line)
        if m:
            out.append(int(m.group(2)))
    return out


def best_alignment(s, data):
    """(kind, agree, shift): kind in exact|negated|abs; agree = length of agreeing prefix of s."""
    best = ("none", 0, 0)
    rank = {"exact": 5, "negated": 4, "alt": 3, "negalt": 2, "abs": 1, "none": 0}
    for t in range(len(data)):
        seg = data[t:t + len(s)]
        if len(seg) < 8:
            break
        for kind in ("exact", "negated", "alt", "negalt", "abs"):
            n = 0
            for i, (a, b) in enumerate(zip(s, seg)):
                want = {"exact": b, "negated": -b, "alt": (-1) ** i * b, "negalt": -(-1) ** i * b}.get(kind)
                if (abs(a) != abs(b)) if kind == "abs" else (a != want):
                    break
                n += 1
            if (n, rank[kind]) > (best[1], rank[best[0]]):
                best = (kind, n, t)
    return best


def lookup(coeffs):
    lead = next(i for i, x in enumerate(coeffs) if x)
    s0 = coeffs[lead:]
    variants = [("as is", s0)]
    if len(s0) > 16 and not any(s0[1::2]):
        variants.append(("decimated by 2 (series in q^2)", s0[0::2]))
    g = 0
    for x in s0:
        g = math.gcd(g, x)
    if g > 1:
        variants = [("divided by %d" % g, [x // g for x in s0])]
    rec = {"anum": None, "name": None, "terms_compared": 0, "queries": [], "near": []}
    for label, s in variants:
        if len(s) < 10:
            continue
        query = ",".join(str(abs(x)) for x in s[:NQUERY])
        js = json.loads(fetch("https://oeis.org/search?q=seq:%s&fmt=json" % query))
        results = js if isinstance(js, list) else ((js or {}).get("results") or [])
        rec["queries"].append({"variant": label, "seq": query, "results": len(results)})
        for r in results:
            data = [int(x) for x in r["data"].split(",")]
            kind, n, t = best_alignment(s, data)
            source = "data line"
            if kind != "abs" and kind != "none" and n < len(s) and t + n >= len(data):
                data = bfile(r["number"])  # the data line ran out: extend with the b-file
                kind, n, t = best_alignment(s, data)
                source = "b-file"
            anum = "A%06d" % r["number"]
            if kind not in ("abs", "none") and n == len(s):
                rec.update({"anum": anum, "name": r["name"], "terms_compared": n,
                            "how": "%s; %s; our terms from index %d against OEIS %s from position %d; %d terms"
                                   % (label, SIGNS[kind],
                                      lead, source, t, n)})
                return rec
            if n >= 10:
                rec["near"].append({"anum": anum, "name": r["name"], "kind": kind, "agree_terms": n,
                                    "of": len(s), "variant": label})
    return rec


def main():
    args = sys.argv[1:]
    cap = 85
    if "--max-requests" in args:
        i = args.index("--max-requests")
        cap = int(args[i + 1])
        del args[i:i + 2]
    seqs = json.load(open(os.path.join(ROOT, "sequences.json"), encoding="utf-8"))
    path = os.path.join(ROOT, "oeis_lookups.json")
    done = json.load(open(path, encoding="utf-8")) if os.path.exists(path) else {}
    for eid in args:
        if eid in done or eid not in seqs:
            continue
        if requests_made >= cap:
            print("request cap reached; not looked up:", eid)
            continue
        try:
            done[eid] = lookup(seqs[eid]["coeffs"])
        except Exception as ex:
            print("ERROR", eid, type(ex).__name__, ex)
            continue
        print(eid, done[eid]["anum"], done[eid]["terms_compared"], [x["anum"] for x in done[eid]["near"]])
        with open(path, "w", encoding="utf-8") as f:
            json.dump(dict(sorted(done.items())), f, indent=1, ensure_ascii=False)
            f.write("\n")
    print("requests made:", requests_made)


if __name__ == "__main__":
    main()
