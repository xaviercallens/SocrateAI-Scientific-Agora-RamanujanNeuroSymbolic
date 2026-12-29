#!/usr/bin/env python3
"""Prior-art lookups for RAMA (v3): the OEIS (by the first terms of a sequence) and zbMATH Open (by keywords).

Only the identifiers and titles of the hits are kept (A-numbers and names for the OEIS; zbMATH identifiers, years,
authors and titles), with the query, the date and the URL, in one JSON file per query under
docs/elenchus/rama/prior_art/. A hit is a pointer to read, not a verdict; no hit is not a proof of novelty: the
OEIS search is by a prefix of the signed terms, and zbMATH Open indexes titles, reviews and keywords, not the
formulas inside papers.

Responses are parsed as JSON only and never executed. No personal data is sent: the queries are integers and
mathematical keywords, with a generic user agent.

    python3 scripts/prior_art.py oeis NAME 1,0,-1,-1,2,4,-1,-7
    python3 scripts/prior_art.py zbmath NAME "dissection Rogers-Ramanujan continued fraction"
"""
from __future__ import annotations

import argparse
import datetime
import json
import subprocess
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "docs" / "elenchus" / "rama" / "prior_art"
AGENT = "rama-prior-art-lookup"


def _get(url: str) -> object:
    raw = subprocess.run(["curl", "-s", "-m", "40", "-A", AGENT, url], capture_output=True, check=True).stdout
    return json.loads(raw.decode() or "null")


def oeis(terms: list[int]) -> dict:
    """Search the OEIS for the signed terms as given (the OEIS matches a contiguous run of terms)."""
    q = ",".join(str(t) for t in terms)
    url = "https://oeis.org/search?fmt=json&q=" + urllib.parse.quote(q)
    res = _get(url)
    hits = res if isinstance(res, list) else ((res or {}).get("results") or [])
    return {"source": "OEIS", "query": q, "url": url,
            "hits": [{"id": "A%06d" % h["number"], "name": h.get("name", "")} for h in hits]}


def zbmath(text: str, per_page: int = 50) -> dict:
    url = "https://api.zbmath.org/v1/document/_search?" + urllib.parse.urlencode(
        {"search_string": text, "results_per_page": per_page})
    res = _get(url) or {}
    hits = []
    for d in res.get("result", []):
        hits.append({"id": d.get("identifier"), "year": d.get("year"),
                     "authors": [a.get("name") for a in (d.get("contributors") or {}).get("authors", [])],
                     "title": (d.get("title") or {}).get("title")})
    return {"source": "zbMATH Open", "query": text, "url": url,
            "total": (res.get("status") or {}).get("nr_total_results"), "hits": hits}


def save(name: str, rec: dict) -> Path:
    OUT.mkdir(parents=True, exist_ok=True)
    rec = {"name": name, "date": datetime.date.today().isoformat(), **rec}
    path = OUT / f"{name}.json"
    path.write_text(json.dumps(rec, indent=1, ensure_ascii=False) + "\n")
    return path


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("kind", choices=("oeis", "zbmath"))
    ap.add_argument("name")
    ap.add_argument("query")
    a = ap.parse_args(argv)
    rec = oeis([int(t) for t in a.query.split(",")]) if a.kind == "oeis" else zbmath(a.query)
    print(save(a.name, rec))
    print(len(rec["hits"]), "hits")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
