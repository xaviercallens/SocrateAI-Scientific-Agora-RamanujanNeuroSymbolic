#!/usr/bin/env python3
import json
import re
import urllib.parse
import urllib.request
from pathlib import Path

lit = Path("/mnt/data/xdev-cache/agora-wt/agy-review-h45-book-out/lit")

for zbl in ["0747.11044", "0652.10010", "1189.11049", "1283.11148"]:
    u = f"https://api.zbmath.org/v1/document/{zbl}"
    req = urllib.request.Request(u, headers={"Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=15) as r:
        d = json.loads(r.read().decode())["result"]
    yr = d.get("year")
    ti = d.get("title", {}).get("title")
    print(f"=== Zbl {zbl} ({yr}): {ti} ===")
    for e in d.get("editorial_contributions", []):
        print("Review:", e.get("text"))
    print("Refs:")
    for ref in d.get("references", []):
        print(" ", ref.get("text"))

for q in [
    'au:lewis "rank" "7"',
    'au:santa-gadea "rank"',
    '"N(0,7"',
    '"N(0, 7"',
    '"ranks of partitions" "inequalities"',
    '"rank" "7n" "inequalities"',
]:
    u = "https://api.zbmath.org/v1/document/_search?page=0&results_per_page=15&" + urllib.parse.urlencode({"search_string": q})
    req = urllib.request.Request(u, headers={"Accept": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=15) as r:
            zd = json.loads(r.read().decode())
        tot = zd.get("status", {}).get("nr_total_results")
        print(f"=== Query {q} (total {tot}) ===")
        for doc in zd.get("result", [])[:10]:
            z = doc.get("identifier")
            y = doc.get("year")
            t = doc.get("title", {}).get("title")
            revs = " | ".join(e.get("text", "").replace("\n", " ") for e in doc.get("editorial_contributions", []))
            print(f" * Zbl {z} ({y}): {t} :: {revs[:600]}")
    except Exception as err:
        print(f"Query {q} err:", err)

try:
    req = urllib.request.Request("https://doi.org/10.4310/MRL.2010.v17.n5.a10", headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=15) as r:
        final_url = r.geturl()
        html = r.read().decode("utf-8", errors="replace")
    print("MRL resolved to:", final_url)
    pdfs = re.findall(r'[^"\']*\.pdf[^"\']*', html)
    print("PDF links on MRL page:", pdfs[:8])
except Exception as e:
    print("MRL resolve err:", e)
