#!/usr/bin/env python3
"""Inspect downloaded arXiv PDFs, Sharma 2025 PDF, zbMATH 17 records, and search zbMATH + arXiv API
for any prior art on seventh-order mock theta coefficient inequalities, zeros {2, 6}, equality sets,
or Dyson rank inequalities mod 7 (including Bringmann-Kane 2010 and Andrews 2009)."""
import json
import re
import subprocess
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

lit = Path("/mnt/data/xdev-cache/agora-wt/agy-review-h45-book-out/lit")

# 1. Extract text from the 4 arXiv PDFs
for arx in ["1907.04803", "2509.02777", "1502.06860", "2202.03329"]:
    pdf = lit / f"arxiv_{arx}.pdf"
    txt = lit / f"arxiv_{arx}.txt"
    subprocess.run(["pdftotext", str(pdf), str(txt)], check=True)
    content = txt.read_text(errors="replace")
    print(f"=== arXiv:{arx} ({len(content)} chars) ===")
    print("First 600 chars:", content[:600].replace("\n", " "))
    # Search for key formulas/claims mentioned in DOSSIER.md
    if arx == "1907.04803":
        for pat in [r"25n\s*\+\s*8", r"inequalit", r"zero", r"F_0", r"\\mathcal\{F\}"]:
            hits = re.findall(f".{{0,80}}{pat}.{{0,80}}", content, re.I)
            print(f"  1907.04803 [{pat}]: {len(hits)} hits; sample:", hits[:2])
    elif arx == "2509.02777":
        for pat in [r"seventh", r"F_0", r"asymptot", r"inequalit", r"sin", r"zero"]:
            hits = re.findall(f".{{0,80}}{pat}.{{0,80}}", content, re.I)
            print(f"  2509.02777 [{pat}]: {len(hits)} hits; sample:", hits[:3])
    elif arx in ("1502.06860", "2202.03329"):
        for pat in [r"seventh", r"chi_0", r"χ", r"inequalit"]:
            hits = re.findall(f".{{0,80}}{pat}.{{0,80}}", content, re.I)
            print(f"  {arx} [{pat}]: {len(hits)} hits; sample:", hits[:2])

# 2. Fetch Sharma 2025 open-access PDF from IAS
try:
    u = "https://www.ias.ac.in/article/fulltext/pmsc/135/0021"
    req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=20) as r:
        data = r.read()
    (lit / "sharma_2025.pdf").write_bytes(data)
    subprocess.run(["pdftotext", str(lit / "sharma_2025.pdf"), str(lit / "sharma_2025.txt")], check=True)
    sc = (lit / "sharma_2025.txt").read_text(errors="replace")
    print(f"=== Sharma 2025 ({len(sc)} chars) ===")
    print("First 600 chars:", sc[:600].replace("\n", " "))
    for pat in [r"inequalit", r"zero", r"≤", r"\\le", r"F_0", r"1,\s*3,\s*5"]:
        hits = re.findall(f".{{0,80}}{pat}.{{0,80}}", sc, re.I)
        print(f"  Sharma [{pat}]: {len(hits)} hits; sample:", hits[:2])
except Exception as e:
    print("Sharma fetch err:", e)

# 3. Print all 17 zbMATH records for "seventh order mock theta"
print("=== zbMATH 17 records for \"seventh order mock theta\" ===")
d = json.loads((lit / "zbmath_seventh_order.json").read_text())
for i, r in enumerate(d["result"], 1):
    zbl = r.get("identifier")
    yr = r.get("year")
    ti = r.get("title", {}).get("title")
    revs = " | ".join(e.get("text", "").replace("\n", " ") for e in r.get("editorial_contributions", []))
    print(f"[{i}] Zbl {zbl} ({yr}): {ti}\n    Review: {revs[:450]}")

# 4. Query zbMATH for Bringmann-Kane 2010, Andrews 2009 ("Partitions with initial repetitions"),
#    Andrews 1985 ("Combinatorics and Ramanujan"), and rank inequalities mod 7!
queries = [
    "\"Inequalities for differences of Dyson\"",
    "\"Partitions with initial repetitions\"",
    "\"Combinatorics and Ramanujan\" Andrews 1985",
    "\"differences of Dyson's rank\"",
    "\"ranks of partitions modulo\" 7",
    "\"rank differences\" \"modulo 7\"",
    "\"seventh-order mock theta\"",
]
print("=== Targeted zbMATH prior-art queries ===")
for q in queries:
    u = "https://api.zbmath.org/v1/document/_search?page=0&results_per_page=15&" + urllib.parse.urlencode({"search_string": q})
    req = urllib.request.Request(u, headers={"Accept": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            zd = json.loads(resp.read().decode())
        res = zd.get("result", [])
        print(f"Query {q} -> total {zd.get('status', {}).get('nr_total_results')} (showing {len(res)})")
        for r in res[:6]:
            revs = " | ".join(e.get("text", "").replace("\n", " ") for e in r.get("editorial_contributions", []))
            links = [lk.get("url") for lk in r.get("links", []) if lk.get("url")]
            print(f"  * Zbl {r.get('identifier')} ({r.get('year')}) {r.get('title', {}).get('title')}")
            print(f"    Links: {links[:4]}")
            print(f"    Review: {revs}")
    except Exception as e:
        print(f"Query {q} err:", e)

# 5. Query arXiv API for seventh-order mock theta or rank inequalities mod 7
arxiv_queries = [
    'all:"seventh order mock theta"',
    'all:"seventh-order mock theta"',
    'all:"Dyson\'s rank" AND all:"inequalities"',
]
print("=== arXiv API queries ===")
for aq in arxiv_queries:
    u = "http://export.arxiv.org/api/query?max_results=25&" + urllib.parse.urlencode({"search_query": aq})
    try:
        with urllib.request.urlopen(u, timeout=15) as resp:
            xml_data = resp.read()
        root = ET.fromstring(xml_data)
        ns = {"a": "http://www.w3.org/2005/Atom"}
        entries = root.findall("a:entry", ns)
        print(f"arXiv {aq} -> {len(entries)} entries")
        for ent in entries:
            aid = ent.find("a:id", ns).text.strip()
            ati = " ".join(ent.find("a:title", ns).text.split())
            asum = " ".join(ent.find("a:summary", ns).text.split())
            if any(k in (ati + " " + asum).lower() for k in ["inequal", "positiv", "nonneg", "rank", "seventh", "parity", "sign"]):
                print(f"  - {aid}: {ati} :: {asum[:260]}")
    except Exception as e:
        print(f"arXiv {aq} err:", e)
