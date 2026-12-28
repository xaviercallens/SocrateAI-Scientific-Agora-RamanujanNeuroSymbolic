"""Round 10 of the loop (H110 to H143): the macros and the table that round10.tex uses, read from the result files.

Called by build_paper.py, like round9_facts.py. Every number printed through a macro \\Ten... comes from
../results/H*.json, and the function stops the build when a result file no longer says what round10.tex says in
words (a status, a run that is not ok, a control that did not fail and is not one of the design errors named in
the text, an inequality that is no longer certified, a count)."""
from __future__ import annotations

import json
import re
from collections import Counter
from pathlib import Path
from typing import Callable

from round9_facts import decimals, find

AR = Path(__file__).resolve().parent.parent
IDS = [f"H{i}" for i in range(110, 144)]

# what round10.tex says in words about each statement; the build stops if a result file disagrees
STATUS = {"keep": ["H115", "H119", "H123", "H125", "H126", "H131", "H132", "H133", "H135", "H137", "H138", "H141"],
          "known": ["H110", "H111", "H113", "H114", "H116", "H117", "H118", "H120", "H121", "H122", "H127", "H128",
                    "H129", "H130", "H140"],
          "discard": ["H112", "H124", "H136", "H139", "H142"],
          "false": ["H134", "H143"]}
# the groups of the text: CS, charged sums and Euler products; ST, stackings of layers; DE, depleted lattices
# and equal density; RA, the exact search for infinite products
GROUP = {"CS": [f"H{i}" for i in range(110, 131)],
         "ST": [f"H{i}" for i in range(131, 138)],
         "DE": [f"H{i}" for i in range(138, 143)],
         "RA": ["H143"]}
# the six controls that did not fail; round10.tex says why for each (four design errors, H136 and H143 otherwise)
DESIGN_ERRORS = {"H114": "K3", "H121": "K3", "H125": "K3", "H136": "K3", "H140": "K3", "H143": "K2"}
# of those, the four whose result file calls the control a design error (round10.tex says "four of them")
DESIGN_WEAK = ["H114", "H121", "H125", "H140"]
BUDGET_SECONDS = 300
CONTROLS = "controls (True = perturbed statement still holds)"


def load(path: Path | None = None) -> dict[str, dict]:
    base = (path or AR) / "results"
    return {h: json.loads((base / f"{h}.json").read_text(encoding="utf-8")) for h in IDS}


def thresholds(ineq: dict[str, bool]) -> dict[str, tuple[str, str]]:
    """From keys such as '1 < S_nacl(2.289)' and 'S_nacl(2.290) < 1': name -> (abscissa where S > 1, where S < 1)."""
    above = {m.group(1): m.group(2) for k in ineq if (m := re.fullmatch(r"1 < S_(\w+)\(([\d.]+)\)", k))}
    below = {m.group(1): m.group(2) for k in ineq if (m := re.fullmatch(r"S_(\w+)\(([\d.]+)\) < 1", k))}
    if set(above) != set(below) or len(above) * 2 != len(ineq):
        raise SystemExit(f"cannot read the thresholds of {sorted(ineq)}")
    return {n: (above[n], below[n]) for n in above}


def check(results: dict[str, dict]) -> list[str]:
    """The claims of round10.tex that are not numbers. Returns the list of what is wrong (empty when all hold)."""
    bad: list[str] = []
    for status, ids in STATUS.items():
        for h in ids:
            if results[h]["status"] != status:
                bad.append(f"{h}: status {results[h]['status']!r}, the text says {status!r}")
    if sorted(h for ids in STATUS.values() for h in ids) != sorted(IDS) \
            or sorted(h for ids in GROUP.values() for h in ids) != sorted(IDS):
        bad.append("STATUS or GROUP does not list each of H110..H143 once")
    for h, d in results.items():
        run, det = d["run"], d["run_detail"]
        if run["ok"] is not (d["status"] != "false"):
            bad.append(f"{h}: run ok = {run['ok']} with status {d['status']}")
        c = det.get(CONTROLS)
        if not isinstance(c, dict) or len(c) != run["controls_total"]:
            bad.append(f"{h}: the controls of the run detail do not match the count")
            continue
        held = sorted(k.split()[0] for k, v in c.items() if v is not False)
        if held != ([DESIGN_ERRORS[h]] if h in DESIGN_ERRORS else []):
            bad.append(f"{h}: controls that did not fail: {held}")
        if run["controls_failed"] != run["controls_total"] - len(held):
            bad.append(f"{h}: {run['controls_failed']} of {run['controls_total']} controls failed")
        if h in DESIGN_ERRORS and (("design error" in d["status_note"]) != (h in DESIGN_WEAK)):
            bad.append(f"{h}: the result file and round10.tex disagree on whether control {DESIGN_ERRORS[h]} is a design error")
        if h in DESIGN_ERRORS and not re.search(rf"\b{DESIGN_ERRORS[h]}\b[^.]*(did not fail|design error)",
                                                  d["status_note"]):
            bad.append(f"{h}: the result file does not say that control {DESIGN_ERRORS[h]} did not fail")
        if not d.get("frozen_statement_sha256"):
            bad.append(f"{h}: no hash of the frozen statement")
        if run["seconds"] > BUDGET_SECONDS:
            bad.append(f"{h}: {run['seconds']} s, over the budget the text says was kept")
    det = {h: results[h]["run_detail"] for h in IDS}
    if not all(det["H116"]["the six inequalities"].values()) or not all(det["H117"]["the four inequalities"].values()):
        bad.append("H116 or H117: an inequality is not certified")
    if det["H116"]["lab values (F32)"] != "2.29, 2.531, 1.9635" \
            or not all(x in det["H117"]["lab values (F32, F41)"] for x in ("certified 2.363", "2.2065")):
        bad.append("H116 or H117: the laboratory's values are not those the text quotes")
    m1 = find(det["H125"], "M_1(2.15), M_1(2.2), M_1(2.3), M_1(2.4)")
    if not (m1[2][1] < 1 < m1[1][0] < m1[0][0]):
        bad.append("H125: the enclosures do not give M_1(2.3) < 1 < M_1(2.15)")
    m0 = find(det["H126"], "M_0(3.3), M_0(3.35), M_0(3.4), M_0(3.45)")
    if not (m0[1][1] < 4 < m0[0][0]):
        bad.append("H126: the enclosures do not give M_0(3.35) < 4 < M_0(3.3)")
    dd = find(det["H130"], "D(13.40), D(13.411), D(13.412), D(13.42)")
    if not (dd[2][1] < 1 < dd[1][0]):
        bad.append("H130: the enclosures do not give D(13.412) < 1 < D(13.411)")
    if not (det["H131"]["pair formula"] is True and det["H131"]["product"] is True):
        bad.append("H131: the pair formula or the product does not hold")
    for h in ("H132", "H135"):
        if det[h]["certified negative"] or det[h]["not certified positive"]:
            bad.append(f"{h}: a word is below the cycle, or not decided")
    if not (det["H137"]["(a) every other class is above the word 0 3 at (1/2, 1/2)"] is True
            and det["H137"]["(b) zigzag below 0 3 at (1/100, 1/2)"] is True):
        bad.append("H137: (a) or (b) does not hold")
    if det["H138"]["not certified strict (other than D2)"]:
        bad.append("H138: a sublattice other than D2 is not certified strict")
    signs = det["H141"]["signs on the grid j = 1..39"]
    if not re.fullmatch(r"-+\++", signs) or signs.count("-") != det["H141"]["j_0 (last negative j)"]:
        bad.append("H141: the signs on the grid do not change once, at j_0")
    gate = det["H143"]["batch gate on the candidates"]
    if not (gate["valid"] and gate["canary_refused"] and gate["candidates"] == gate["confirmed"] == 14
            and det["H143"]["predicted and found"] == 12 and det["H143"]["predicted none and none found"] == 10
            and sorted(det["H143"]["predictions that were wrong (name: found)"]) == ["CuO2 from Cu", "kagome q = 0"]):
        bad.append("H143: not 14 confirmed candidates, 12 predicted, 10 confirmed absences, 2 wrong predictions")
    agree = {k: v["agree"] for k, v in det["H123"]["cases"].items()}
    if sorted(k for k, v in agree.items() if not v) != ["kagome q = 0", "order cos(2 pi (x+2y)/5) of Z^2",
                                                         "uncharged D4 (variable m, norm 2m)"] or len(agree) != 11:
        bad.append("H123: the three sums where the rule fails are not kagome, the sqrt5 order and D4")
    return bad


def facts(results: dict[str, dict]) -> dict[str, str]:
    """Macros of round10.tex (values already in LaTeX)."""
    det = {h: results[h]["run_detail"] for h in IDS}
    cnt = Counter(d["status"] for d in results.values())
    t6 = thresholds(det["H116"]["the six inequalities"])
    t4 = thresholds(det["H117"]["the four inequalities"])
    m1 = find(det["H125"], "M_1(2.15), M_1(2.2), M_1(2.3), M_1(2.4)")
    m0 = find(det["H126"], "M_0(3.3), M_0(3.35), M_0(3.4), M_0(3.45)")
    jensen, least = find(det["H135"], "Jensen bound at 1/2")
    margin = find(det["H138"], "smallest certified margin")
    near132 = find(det["H132"], "least lower bound of D among the other classes")
    near135 = find(det["H135"], "least lower bound of D among the other classes")
    j0 = det["H141"]["j_0 (last negative j)"]
    by_index = det["H138"]["sublattices by index"]

    def num(n: int) -> str:
        return f"{n:,}".replace(",", "\\,")

    def sci(x: float) -> str:
        mant, exp = f"{x:.1e}".split("e")
        return f"{mant} \\cdot 10^{{{int(exp)}}}"

    out = {
        "TenAll": str(len(IDS)), "TenKeep": str(cnt["keep"]), "TenKnown": str(cnt["known"]),
        "TenFalse": str(cnt["false"]), "TenDiscard": str(cnt["discard"]),
        "TenDesign": ", ".join(sorted(DESIGN_ERRORS, key=lambda h: int(h[1:]))[:-1]) + " and "
                     + sorted(DESIGN_ERRORS, key=lambda h: int(h[1:]))[-1],
        "TenDesignCount": str(len(DESIGN_ERRORS)),
        "TenDesignWeak": ", ".join(DESIGN_WEAK[:-1]) + " and " + DESIGN_WEAK[-1],
        "TenMaxSeconds": f"{max(results[h]['run']['seconds'] for h in IDS):.1f}",
        "TenNaclAbove": t6["nacl"][0], "TenNaclBelow": t6["nacl"][1],
        "TenColAbove": t6["col"][0], "TenColBelow": t6["col"][1],
        "TenTriAbove": t6["tri3"][0], "TenTriBelow": t6["tri3"][1],
        "TenCsclAbove": t4["cscl"][0], "TenCsclBelow": t4["cscl"][1],
        "TenZnsAbove": t4["zns"][0], "TenZnsBelow": t4["zns"][1],
        "TenMoneLow": decimals(*m1[2], 4), "TenMoneHigh": decimals(*m1[0], 4), "TenMoneMid": decimals(*m1[1], 4),
        "TenMzeroLow": decimals(*m0[1], 4), "TenMzeroHigh": decimals(*m0[0], 4),
        "TenPairCases": num(results["H131"]["run"]["cases"]),
        "TenClassesThree": num(det["H132"]["autocorrelation classes"]),
        "TenNearThree": near132[0][2],
        "TenClassesFour": num(det["H135"]["autocorrelation classes"]),
        "TenNearFour": near135[0][2],
        "TenJensen": f"{jensen:.4f}", "TenJensenLeast": sci(least),
        "TenClassesSquare": num(det["H137"]["signature classes"]),
        "TenSublattices": str(sum(by_index.values())), "TenMargin": sci(margin[0]),
        "TenKagomeLast": str(j0), "TenKagomeGrid": str(len(det["H141"]["signs on the grid j = 1..39"])),
        "TenRamaSeries": str(results["H143"]["run"]["cases"]),
        "TenRamaFound": str(det["H143"]["batch gate on the candidates"]["candidates"]),
        "TenRamaPredicted": str(det["H143"]["predicted and found"]),
        "TenRuleAgree": str(det["H123"]["agreeing"]), "TenRuleDiffer": str(det["H123"]["differing"]),
        "TenRuleCases": num(results["H123"]["run"]["cases"]),
        "TenEightCases": str(results["H119"]["run"]["cases"]),
    }
    return out


def table(results: dict[str, dict], titles: dict[str, str], tex: Callable[[object], str]) -> list[str]:
    """One row for each of the 34 statements: id, group, title of the hypothesis file, status, cases, controls,
    seconds."""
    group = {h: g for g, ids in GROUP.items() for h in ids}
    rows = []
    for h in IDS:
        run = results[h]["run"]
        title = re.sub(r"\s+", " ", titles[h])
        rows.append(f"{h} & {tex(group[h])} & {tex(title)} & {tex(results[h]['status'])} & "
                    f"{run['cases']} & {run['controls_failed']}/{run['controls_total']} & {run['seconds']:.1f} \\\\")
    return rows


def generate(tex: Callable[[object], str], titles: dict[str, str]) -> tuple[dict[str, str], list[str]]:
    results = load()
    bad = check(results)
    if bad:
        raise SystemExit("round 10, the result files do not say what round10.tex says: " + "; ".join(bad))
    return facts(results), table(results, titles, tex)
