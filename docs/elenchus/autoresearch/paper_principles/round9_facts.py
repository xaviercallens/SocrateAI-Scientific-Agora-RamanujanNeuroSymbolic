"""Round 9 of the loop (H89 to H109): the macros and the table that round9.tex uses, read from the result files.

Called by build_paper.py. Nothing here is typed from memory: every number comes from ../results/H*.json, and the
function stops the build when a result file no longer says what round9.tex says in words (a status, a run that is
not ok, a control that did not fail, a violation, a count that is not one zero)."""
from __future__ import annotations

import json
import re
from collections import Counter
from fractions import Fraction
from pathlib import Path
from typing import Callable

AR = Path(__file__).resolve().parent.parent
IDS = [f"H{i}" for i in range(89, 110)]

# what round9.tex says in words about each statement; the build stops if a result file disagrees
STATUS = {"keep": ["H89", "H90", "H94", "H97", "H101", "H102", "H103", "H104", "H105", "H107", "H109"],
          "known": ["H91", "H96", "H99", "H100", "H106"],
          "discard": ["H92", "H93", "H95"],
          "false": ["H98", "H108"]}
# the source named in the request, as the text groups them
GROUP = {"LN": ["H89", "H90", "H91", "H92", "H93", "H94"],
         "DS": ["H95", "H96", "H97", "H98", "H99", "H100"],
         "FO": ["H101", "H102", "H103", "H104", "H105"],
         "LA": ["H106", "H107", "H108", "H109"]}
BUDGET_SECONDS = 300


def load(path: Path | None = None) -> dict[str, dict]:
    base = (path or AR) / "results"
    return {h: json.loads((base / f"{h}.json").read_text(encoding="utf-8")) for h in IDS}


def decimals(lo: float, hi: float, places: int) -> str:
    """The common decimal truncation of an enclosure; stops when the two ends differ at that precision."""
    a, b = (f"{v:.{places + 4}f}"[:-4] for v in (lo, hi))
    if a != b:
        raise SystemExit(f"enclosure [{lo}, {hi}] does not fix {places} decimals")
    return a


def find(detail: dict, start: str) -> object:
    keys = [k for k in detail if k.startswith(start)]
    if len(keys) != 1:
        raise SystemExit(f"result file: {len(keys)} keys start with {start!r}")
    return detail[keys[0]]


def controls_all_false(detail: dict) -> int:
    c = find(detail, "controls (True")
    if not isinstance(c, dict) or any(v is not False for v in c.values()):
        raise SystemExit(f"a control did not fail: {c}")
    return len(c)


def check(results: dict[str, dict]) -> list[str]:
    """The claims of round9.tex that are not numbers. Returns the list of what is wrong (empty when all hold)."""
    bad: list[str] = []
    for status, ids in STATUS.items():
        for h in ids:
            if results[h]["status"] != status:
                bad.append(f"{h}: status {results[h]['status']!r}, the text says {status!r}")
    if sorted(h for ids in STATUS.values() for h in ids) != sorted(IDS) \
            or sorted(h for ids in GROUP.values() for h in ids) != sorted(IDS):
        bad.append("STATUS or GROUP does not list each of H89..H109 once")
    for h, d in results.items():
        run, det = d["run"], d["run_detail"]
        if run["ok"] is not (d["status"] != "false"):
            bad.append(f"{h}: run ok = {run['ok']} with status {d['status']}")
        if run["controls_failed"] != run["controls_total"] or controls_all_false(det) != run["controls_total"]:
            bad.append(f"{h}: {run['controls_failed']} of {run['controls_total']} controls failed")
        if not d.get("frozen_statement_sha256"):
            bad.append(f"{h}: no hash of the frozen statement")
    d101, d102 = results["H101"]["run_detail"], results["H102"]["run_detail"]
    m = find(d101, "M(3.44), M(3.46), M(3.48), M(3.50)")
    if not (m[2][1] < 4 < m[1][0]):
        bad.append("H101: the enclosures do not give M(3.48) < 4 < M(3.46)")
    for key in ("coefficients of f_2 non-negative", "coefficients of g_p non-negative", "assembly: -A(5)/B(5)"):
        if find(d101, key) is not True:
            bad.append(f"H101: {key} is not true")
    cert = d102["certificate"]
    if cert["count 1"] != 1 or cert["count 2 (other parameters)"] != 1 or cert["margin 1"] <= 0:
        bad.append("H102: the two counts are not 1 with a positive margin")
    re_lo = Fraction(cert["centre"][0]) - Fraction(cert["radius"])
    im = Fraction(cert["centre"][1])
    if not (re_lo > Fraction(336, 100) and 200 < im - Fraction(cert["radius"]) and im + Fraction(cert["radius"]) < 216):
        bad.append("H102: the disk is not inside the box of the statement")
    for h in ("H103", "H104"):
        det = results[h]["run_detail"]
        if det["violations"] or det["undecided cases"]:
            bad.append(f"{h}: violations or undecided cases")
    if any(v is not True for v in find(results["H103"]["run_detail"], "assembly: enumeration").values()):
        bad.append("H103: the enumeration of points does not equal the formula")
    if find(results["H105"]["run_detail"], "sign of D_9R - D_dhcp") != [1, -1]:
        bad.append("H105: the signs at 1/2 and 99/100 are not +, -")
    for h, top in (("H107", 6), ("H108", 5), ("H109", 8)):
        if results[h]["run_detail"]["maximum of g"] != top:
            bad.append(f"{h}: the maximum is not {top}")
    if results["H109"]["run_detail"]["n needing eight"] != [47]:
        bad.append("H109: 47 is not the only number that needs eight")
    if results["H97"]["run_detail"]["sign of a(n) by n mod 3 on the range"] != {"0": 1, "1": -1, "2": -1}:
        bad.append("H97: the signs by residue are not +, -, -")
    return bad


def facts(results: dict[str, dict]) -> dict[str, str]:
    """Macros of round9.tex (values already in LaTeX)."""
    det = {h: results[h]["run_detail"] for h in IDS}
    cnt = Counter(d["status"] for d in results.values())
    over = sorted((h for h in IDS if results[h]["run"]["seconds"] > BUDGET_SECONDS), key=lambda h: int(h[1:]))
    m = find(det["H101"], "M(3.44), M(3.46), M(3.48), M(3.50)")
    cert = det["H102"]["certificate"]
    stage1 = find(det["H102"], "stage 1 (floats, tier X): zeros found")
    d103 = find(det["H103"], "smallest certified D_s(x)/x^4")
    d104 = find(det["H104"], "smallest certified -U_s(x)/x^4")
    cross = find(det["H105"], "reported: a sign change lies between")
    six = find(det["H107"], "n needing 6")
    five7 = find(det["H107"], "n needing 5")
    seven = find(det["H109"], "n needing 7")
    five8 = find(det["H108"], "n needing 5")
    odd8 = find(det["H108"], "n needing five and not divisible by 4")
    mant, expo = det["H98"]["max as mantissa and decimal exponent"]["1000"]
    ratio, at = find(det["H94"], "smallest ratio")
    cs = det["H89"]["c'_0..c'_8"]
    words = det["H103"]["words (up to renaming), by length"]

    def frac(text: str) -> str:
        f = Fraction(text)
        return str(f.numerator) if f.denominator == 1 else f"{f.numerator}/{f.denominator}"

    def sci(v: Fraction) -> str:
        e = len(str(v.numerator // v.denominator)) - 1
        return f"{float(v / 10 ** e):.1f} \\cdot 10^{{{e}}}"

    def num(n: int) -> str:
        return f"{n:,}".replace(",", "\\,")

    out = {
        "NineAll": str(len(IDS)), "NineKeep": str(cnt["keep"]), "NineKnown": str(cnt["known"]),
        "NineFalse": str(cnt["false"]), "NineDiscard": str(cnt["discard"]),
        "NineOverBudget": " and ".join(f"{h} ({results[h]['run']['seconds']:.0f}~s)" for h in over),
        "NineCPrime": ", ".join(frac(c) for c in cs[:4]),
        "NinePsiPoints": str(results["H89"]["run"]["cases"]),
        "NineLogMin": f"{ratio:.7f}", "NineLogAt": str(at), "NineLogCases": num(results["H94"]["run"]["cases"]),
        "NineSignFrom": str(find(det["H97"], "least n0 such that the period-3 rule holds")),
        "NineSignNeg": num(det["H97"]["number of negative a(n), 0 <= n <= 3000"]),
        "NineSignFirst": det["H97"]["a(0..8)"][1],
        "NineSchurCases": str(results["H99"]["run"]["cases"]), "NineAperyCases": str(results["H100"]["run"]["cases"]),
        "NineZeroLower": f"{float(Fraction(cert['centre'][0]) - Fraction(cert['radius'])):.6f}",
        "NineSizeFactor": sci(Fraction(10 ** 81, int(mant) * 10 ** (int(expo) - len(mant) + 1))),
        "NineSizeSeen": f"{int(mant) / 10 ** (len(mant) - 1):.3f} \\cdot 10^{{{expo}}}",
        "NineMhi": decimals(*m[1], 4), "NineMlo": decimals(*m[2], 4),
        "NineZeroRe": f"{float(Fraction(cert['centre'][0])):.6f}", "NineZeroIm": f"{float(Fraction(cert['centre'][1])):.6f}",
        "NineZeroRadius": cert["radius"], "NineZeroMargin": f"{cert['margin 1']:.3f}",
        "NineZeroFloat": f"{stage1[0][0]:.4f}",
        "NineWords": num(sum(words.values())), "NineWordCases": num(results["H103"]["run"]["cases"]),
        "NineCubicMin": f"{d103[0]:.5f}", "NineCubicWord": d103[1], "NineCubicX": d103[2],
        "NineHexMin": frac(str(Fraction(d104[0]).limit_denominator(1000))), "NineHexWord": d104[1], "NineHexX": d104[2],
        "NineCrossLo": cross[0], "NineCrossHi": cross[1],
        "NineSixList": ", ".join(str(n) for n in six[1]), "NineSixCount": str(six[0]),
        "NineFiveGauss": str(five7[0]), "NineFiveGaussMax": num(five7[2]),
        "NineSevenList": ", ".join(str(n) for n in seven[1]),
        "NineFiveTwo": str(five8[0]), "NineFiveTwoOdd": str(odd8[0]), "NineFiveTwoOddMax": num(odd8[2]),
        "NineDescent": ", ".join(str(g) for g in det["H108"]["g(71 * 4^a), a = 0..8"]),
    }
    if abs(Fraction(d104[0]).limit_denominator(1000) - Fraction(d104[0])) > Fraction(1, 10 ** 12):
        raise SystemExit("H104: the smallest value is not the fraction printed")
    if six[0] != len(six[1]) or seven[0] != len(seven[1]):
        raise SystemExit("H107 or H109: a list is cut")
    return out


def table(results: dict[str, dict], titles: dict[str, str], tex: Callable[[object], str]) -> list[str]:
    """One row for each of the 21 statements: id, source, title of the hypothesis file, status, cases, controls,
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
        raise SystemExit("round 9, the result files do not say what round9.tex says: " + "; ".join(bad))
    return facts(results), table(results, titles, tex)
