"""Rounds 11 to 13 of the loop (H144 to H161): the macros and the table that round13.tex uses, read from the result
files, and the run of the checker of the written proof of H161.

Called by build_paper.py, like round10_facts.py. Every number printed through a macro \\Thir... comes from
../results/H*.json or from the output of ../hypothesis_h161/check_proof.py, and the function stops the build when a
result file no longer says what round13.tex says in words, or when the checker of the proof fails."""
from __future__ import annotations

import json
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path
from typing import Callable

AR = Path(__file__).resolve().parent.parent
IDS = [f"H{i}" for i in range(144, 162)]
ROUND = {**{f"H{i}": 11 for i in range(144, 150)}, **{f"H{i}": 12 for i in range(150, 153)},
         **{f"H{i}": 13 for i in range(153, 162)}}

# what round13.tex says in words about each statement; the build stops if a result file disagrees
STATUS = {"keep": ["H161"],
          "known": ["H144", "H145", "H147", "H149", "H151", "H153", "H159", "H160"],
          "false": ["H146", "H148", "H150", "H152", "H156", "H157", "H158"],
          "inconclusive": ["H154", "H155"]}
# groups of the text: RR, the Rogers-Ramanujan continued fraction; RA, the search engine RAMA; PG, other pages of
# the notebook; OF, other continued fractions
GROUP = {"RR": ["H147", "H149", "H152", "H154", "H155", "H158", "H159", "H161"],
         "RA": ["H146", "H148", "H150", "H151"],
         "PG": ["H144", "H145", "H160"],
         "OF": ["H153", "H156", "H157"]}
# the controls that did not fail; round13.tex says they were design errors (50 coefficients per component see a
# period of 15)
DESIGN_ERRORS = {"H154": "K3", "H155": "K3"}
# the runs above the budget of 300 s of the protocol; their result files record no deviation, and round13.tex
# says so
BUDGET_SECONDS = 300
OVER_BUDGET = ["H154", "H160"]
CHECKER = AR / "hypothesis_h161" / "check_proof.py"


def load(path: Path | None = None) -> dict[str, dict]:
    base = (path or AR) / "results"
    return {h: json.loads((base / f"{h}.json").read_text(encoding="utf-8")) for h in IDS}


def check(results: dict[str, dict]) -> list[str]:
    """The claims of round13.tex that are not numbers. Returns the list of what is wrong (empty when all hold)."""
    bad: list[str] = []
    for status, ids in STATUS.items():
        for h in ids:
            if results[h]["status"] != status:
                bad.append(f"{h}: status {results[h]['status']!r}, the text says {status!r}")
    if sorted(h for ids in STATUS.values() for h in ids) != sorted(IDS) \
            or sorted(h for ids in GROUP.values() for h in ids) != sorted(IDS):
        bad.append("STATUS or GROUP does not list each of H144..H161 once")
    for h, d in results.items():
        run = d["run"]
        if d.get("round") != ROUND[h]:
            bad.append(f"{h}: round {d.get('round')}, the text says {ROUND[h]}")
        if run["ok"] is not (d["status"] != "false"):
            bad.append(f"{h}: run ok = {run['ok']} with status {d['status']}")
        missing = run["controls_total"] - run["controls_failed"]
        if missing != (1 if h in DESIGN_ERRORS else 0):
            bad.append(f"{h}: {run['controls_failed']} of {run['controls_total']} controls failed")
        if h in DESIGN_ERRORS and "design error" not in d["status_note"]:
            bad.append(f"{h}: the result file does not call the control that did not fail a design error")
        if (run["seconds"] > BUDGET_SECONDS) != (h in OVER_BUDGET):
            bad.append(f"{h}: {run['seconds']} s; the text says it is {'' if h in OVER_BUDGET else 'not '}above "
                       f"the budget of {BUDGET_SECONDS} s")
    if "keep" in results["H161"]["status"] and "OPEN" not in results["H161"]["status_note"]:
        bad.append("H161: the result file no longer says OPEN")
    return bad


def proof_check() -> dict:
    """Runs the checker of the written proof of H161; stops the build unless it exits 0 with ok true."""
    run = subprocess.run([sys.executable, str(CHECKER)], capture_output=True, text=True, check=False)
    try:
        out = json.loads(run.stdout)
    except json.JSONDecodeError:
        raise SystemExit(f"check_proof.py printed no JSON: {run.stdout[-300:]} {run.stderr[-300:]}")
    if run.returncode != 0 or out.get("ok") is not True or out.get("failed"):
        raise SystemExit(f"check_proof.py failed: {out.get('failed')}")
    return out


def facts(results: dict[str, dict], proof: dict) -> dict[str, str]:
    cnt = Counter(d["status"] for d in results.values())
    det = results["H161"]["run"]
    return {
        "ThirAll": str(len(IDS)), "ThirKeep": str(cnt["keep"]), "ThirKnown": str(cnt["known"]),
        "ThirFalse": str(cnt["false"]), "ThirInconclusive": str(cnt["inconclusive"]),
        "ThirElevenCount": str(sum(1 for h in IDS if ROUND[h] == 11)),
        "ThirTwelveCount": str(sum(1 for h in IDS if ROUND[h] == 12)),
        "ThirThirteenCount": str(sum(1 for h in IDS if ROUND[h] == 13)),
        "ThirMaxSeconds": f"{max(results[h]['run']['seconds'] for h in IDS if h not in OVER_BUDGET):.1f}",
        "ThirOverOne": f"{results[OVER_BUDGET[0]]['run']['seconds']:.1f}",
        "ThirOverTwo": f"{results[OVER_BUDGET[1]]['run']['seconds']:.1f}",
        "ThirHseconds": f"{det['seconds']:.1f}",
        "ThirProofChecks": str(proof["exact"]), "ThirProofSeries": str(proof["series"]),
        "ThirProofControls": str(proof["controls"]),
        "ThirProofTerms": str(proof["series_terms"]),
    }


def table(results: dict[str, dict], titles: dict[str, str], tex: Callable[[object], str]) -> list[str]:
    """One row for each of the 18 statements: id, round, group, title of the hypothesis file, status, cases,
    controls, seconds."""
    group = {h: g for g, ids in GROUP.items() for h in ids}
    rows = []
    for h in IDS:
        run = results[h]["run"]
        title = re.sub(r"\s+", " ", titles[h])
        rows.append(f"{h} & {ROUND[h]} & {tex(group[h])} & {tex(title)} & {tex(results[h]['status'])} & "
                    f"{run['cases']} & {run['controls_failed']}/{run['controls_total']} & {run['seconds']:.1f} \\\\")
    return rows


def generate(tex: Callable[[object], str], titles: dict[str, str]) -> tuple[dict[str, str], list[str]]:
    results = load()
    bad = check(results)
    if bad:
        raise SystemExit("rounds 11 to 13, the result files do not say what round13.tex says: " + "; ".join(bad))
    return facts(results, proof_check()), table(results, titles, tex)
