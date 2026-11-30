#!/usr/bin/env python3
"""Extract integer sequences from the verified exact checks of the lost-notebook ledger (Layer 0).

No network, no model. For every ledger entry with status VERIFIED_TO_N the check
checks/pNNN.py:CHECKS[id]() is evaluated exactly as validate_ledger.py does (truncation 60);
when the first 40 coefficients of the LEFT side are all integers they are recorded.

Skipped (counted in the printed summary):
  - parameter-value duplicates: entries whose text says "same identity/statement as ...",
    "second parameter point/value/check", "further exact check" (ids such as pNNN-KKb, c);
  - left sides with a non-integer coefficient among the first 40;
  - left sides with fewer than 3 non-zero coefficients.
Identical 40-term sequences are merged; the record is keyed by the first entry id and
"ids" lists every entry that shares the sequence.

Flags added to each record (advisory, heuristic):
  param    True when the entry carries a free parameter (it has a parameter-value duplicate,
           or its text shows a, b, c next to q or x): the recorded series is then the series
           at the arbitrary rational value used by the check (see checks/pNNN.py), not a
           canonical sequence.
  trivial  True when there are fewer than 8 non-zero terms or all |coefficients| <= 2
           (theta / partial-theta patterns).
  kind     the ledger "kind" of the first entry (numeric = a table packed as a series).

The "catalog" field is src/math_engine/exact_qseries.match_classical_catalog on the 40 terms
(that function compares the first 30 terms, exact prefix, up to overall sign).
The "oeis" field is NOT computed here: it is copied from docs/elenchus/lost_notebook/
oeis_lookups.json, the record of web lookups made by hand/agent (anum, name, terms_compared,
and how the comparison was made). "oeis_lookup" says match / no_match / not_looked_up, so
that "oeis": null is never read as "absent from the OEIS" when no lookup was made.

Speed: the checks use exact rationals and take about 15 CPU-minutes in total. Pages are
evaluated in parallel (one process per CPU) and each page's result is cached in
tools/lost_notebook/__pycache__/seqcache/ keyed by the SHA-256 of checks/pNNN.py,
ledger/pNNN.json, qcheck.py and this script; a second run takes seconds. --no-cache recomputes.

Usage:  python3 tools/lost_notebook/extract_sequences.py [--max-page N] [--no-cache] [--jobs J]
Writes docs/elenchus/lost_notebook/sequences.json and prints a JSON summary.
"""
import argparse
import glob
import hashlib
import importlib.util
import json
import multiprocessing
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
ROOT = os.path.join(REPO, "docs", "elenchus", "lost_notebook")
CACHE = os.path.join(HERE, "__pycache__", "seqcache")
NTERMS = 40
sys.path.insert(0, HERE)
import qcheck  # noqa: E402

DUP_RE = re.compile(
    r"same (identity|statement|relation|formula) as|second (parameter|value|check)|"
    r"third parameter|further exact check|second value|parameter point|^p\d+-\d+\w* at ", re.I)
PARAM_RE = re.compile(r"(?<![A-Za-z\\])[abc]\s*[qx](?![A-Za-z])|[qx](\^\{?\w+\}?)?\s*/\s*[ab](?![A-Za-z])|"
                      r"\(\s*-?[ab]\s*[qx]?\s*[;,)]|(?<![A-Za-z\\])[ab]\^")


def is_param_dup(e):
    return bool(DUP_RE.search(str(e.get("latex", ""))[:160]) or DUP_RE.search(str(e.get("note", ""))[:160]))


def sha(*paths):
    h = hashlib.sha256()
    for p in paths:
        with open(p, "rb") as f:
            h.update(f.read())
    return h.hexdigest()


def do_page(args):
    name, use_cache = args
    lp = os.path.join(ROOT, "ledger", name + ".json")
    cp = os.path.join(ROOT, "checks", name + ".py")
    if not os.path.exists(cp):
        return name, {"rows": [], "skipped": {}}
    key = sha(lp, cp, os.path.join(HERE, "qcheck.py"), os.path.abspath(__file__))
    cf = os.path.join(CACHE, name + ".json")
    if use_cache and os.path.exists(cf):
        try:
            d = json.load(open(cf, encoding="utf-8"))
            if d.get("key") == key:
                return name, d["res"]
        except Exception:
            pass
    led = json.load(open(lp, encoding="utf-8"))
    spec = importlib.util.spec_from_file_location("chk_" + name, cp)
    mod = importlib.util.module_from_spec(spec)
    qcheck.set_precision(60)
    spec.loader.exec_module(mod)
    checks = getattr(mod, "CHECKS", {})
    entries = led.get("entries", [])
    dups = {e["id"] for e in entries if is_param_dup(e)}
    rows, skipped = [], {"param_duplicate": 0, "non_integer": 0, "nearly_empty": 0, "error": 0, "no_check": 0}
    for e in entries:
        if e.get("status") != "VERIFIED_TO_N":
            continue
        eid = e["id"]
        if eid in dups:
            skipped["param_duplicate"] += 1
            continue
        if eid not in checks:
            skipped["no_check"] += 1
            continue
        try:
            qcheck.set_precision(60)
            lhs, _rhs = checks[eid]()
            c = qcheck.PS._lift(lhs).c[:NTERMS]
        except Exception:
            skipped["error"] += 1
            continue
        if any(x.denominator != 1 for x in c):
            skipped["non_integer"] += 1
            continue
        c = [int(x) for x in c]
        if sum(1 for x in c if x) < 3:
            skipped["nearly_empty"] += 1
            continue
        has_dup = any(d != eid and d.startswith(eid) for d in dups)
        rows.append({"id": eid, "page": led["page"], "kind": e.get("kind", "other"), "coeffs": c,
                     "param": bool(has_dup or PARAM_RE.search(str(e.get("latex", "")))),
                     "latex": " ".join(str(e.get("latex", "")).split())})
    res = {"rows": rows, "skipped": skipped}
    os.makedirs(CACHE, exist_ok=True)
    json.dump({"key": key, "res": res}, open(cf, "w", encoding="utf-8"))
    return name, res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--max-page", type=int, default=None, help="only pages <= N")
    ap.add_argument("--no-cache", action="store_true")
    ap.add_argument("--jobs", type=int, default=os.cpu_count() or 1)
    a = ap.parse_args()
    names = sorted(os.path.basename(p)[:-5] for p in glob.glob(os.path.join(ROOT, "ledger", "p*.json")))
    if a.max_page is not None:
        names = [n for n in names if int(n[1:]) <= a.max_page]
    with multiprocessing.Pool(a.jobs) as pool:
        results = dict(pool.imap_unordered(do_page, [(n, not a.no_cache) for n in names], chunksize=1))

    sys.path.insert(0, REPO)
    try:
        from src.math_engine.exact_qseries import match_classical_catalog
    except Exception as ex:  # the catalog is optional: say so rather than fail silently
        print("WARNING: classical catalog not importable: %s" % ex, file=sys.stderr)
        match_classical_catalog = lambda coeffs: None  # noqa: E731
    lk_path = os.path.join(ROOT, "oeis_lookups.json")
    lookups = json.load(open(lk_path, encoding="utf-8")) if os.path.exists(lk_path) else {}

    skipped, extracted, groups = {}, 0, {}
    for n in names:
        for k, v in results[n]["skipped"].items():
            skipped[k] = skipped.get(k, 0) + v
        for r in results[n]["rows"]:
            extracted += 1
            groups.setdefault(tuple(r["coeffs"]), []).append(r)
    out = {}
    for coeffs, rs in groups.items():
        first = rs[0]
        nz = sum(1 for x in coeffs if x)
        cat = match_classical_catalog(list(coeffs))
        lk = lookups.get(first["id"])
        out[first["id"]] = {
            "page": first["page"],
            "ids": [r["id"] for r in rs],
            "coeffs": list(coeffs),
            "kind": first["kind"],
            "param": all(r["param"] for r in rs),
            "trivial": nz < 8 or max(abs(x) for x in coeffs) <= 2,
            "catalog": None if cat is None else {
                "key": cat["catalog_key"], "name": cat["name"], "oeis": cat["oeis"],
                "matched_terms": cat["matched_terms"], "sign_flipped": cat["sign_flipped"]},
            "oeis": None if not lk or not lk.get("anum") else {
                "anum": lk["anum"], "name": lk["name"], "terms_compared": lk["terms_compared"],
                **({"how": lk["how"]} if lk.get("how") else {})},
            "oeis_lookup": "not_looked_up" if lk is None else ("match" if lk.get("anum") else "no_match"),
            "oeis_near": [] if not lk else [x for x in lk.get("near", []) if x["agree_terms"] >= 20],
            "latex": first["latex"][:300],
        }
    out = dict(sorted(out.items()))
    with open(os.path.join(ROOT, "sequences.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1, ensure_ascii=False)
        f.write("\n")
    nontriv = [k for k, v in out.items() if not v["trivial"]]
    print(json.dumps({
        "pages": len(names), "extracted": extracted, "distinct": len(out), "skipped": skipped,
        "distinct_nontrivial": len(nontriv),
        "distinct_nontrivial_no_param": sum(1 for k in nontriv if not out[k]["param"]),
        "catalog_matches": sum(1 for v in out.values() if v["catalog"]),
        "oeis_recorded": sum(1 for v in out.values() if v["oeis"]),
    }))
    return 0


if __name__ == "__main__":
    sys.exit(main())
