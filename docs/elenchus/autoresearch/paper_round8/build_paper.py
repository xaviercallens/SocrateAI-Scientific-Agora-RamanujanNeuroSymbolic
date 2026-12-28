#!/usr/bin/env python3
"""Build the round-8 article with XeLaTeX. Everything under generated/ is written here, from repository files.

  python3 build_paper.py            # generate, check, compile; exit code 0 only if every check passes
  python3 build_paper.py --no-tex   # generate and check only

Sources: the result files of the loop (through ../register/make_register.py), results/H88.json, the Lean files
(statements copied verbatim, counts, hashes), the outputs of the Rust programs (dualscale/rust/elenchus_checks),
the outputs of the scripts of ../programme/, the bibliography dualscale/refs/bib/dualscale.bib (entries copied by
key) and paper.json (date and version). The numbers of the tables are not typed in main.tex.
"""
from __future__ import annotations

import hashlib
import json
import re
import shutil
import subprocess
import sys
from collections import Counter
from fractions import Fraction
from math import comb, factorial
from pathlib import Path

HERE: Path = Path(__file__).resolve().parent
AR: Path = HERE.parent
sys.path.insert(0, str(AR / "paper_round5"))
sys.path.insert(0, str(AR / "register"))
import lean_statements as ls  # noqa: E402  (round 5: the function that copies a declaration)
import make_register as reg  # noqa: E402

REPO: Path = ls.REPO
GEN: Path = HERE / "generated"
BIB: Path = REPO / "dualscale" / "refs" / "bib" / "dualscale.bib"
RUST: Path = REPO / "dualscale" / "rust" / "elenchus_checks"
PROG: Path = AR / "programme"
M: str = ls.LEAN_MAIN
SELECTION: list[tuple[str, str, list[str]]] = [
    ("h61_law", M + "H61Full.lean", ["H61_rogersRamanujan"]),
    ("h61_inv", M + "H61Coefficients.lean", ["law_involution", "involution_law", "affine_branch"]),
    ("h61_tower", M + "H61Coefficients.lean", ["coeff_tower"]),
    ("h88_lean", M + "H88Checks.lean", ["cosh_fifteen", "gList", "g", "gLeft", "g_recurrence", "c", "c_values"]),
    ("norms_lower", M + "ThreeTierChecks2.lean", ["small_norms", "seventy_nine"]),
    ("norms_reduction", M + "ThreeTierChecks.lean", ["eight_suffice_of_seven_eventually"]),
]
LEAN_FILES: list[tuple[str, str]] = [
    (M + "H61Full.lean", "the law for the formal zero (round 5)"),
    (M + "H61Coefficients.lean", "law and involution; relations of degree 2 to 8"),
    (M + "H88Checks.lean", "kernel identity, recurrence, the nine coefficients"),
    (M + "ThreeTierChecks.lean", "classes modulo 16 for odd c; reduction to seven squares"),
    (M + "ThreeTierChecks2.lean", "norms below 9 for c at least 11; 79 needs 19"),
    (M + "IntuitionOpen.lean", "open statements written as Prop, small cases"),
]
TEX_SPECIAL: dict[str, str] = {"\\": r"\textbackslash{}", "&": r"\&", "%": r"\%", "$": r"\$", "#": r"\#",
                               "_": r"\_", "{": r"\{", "}": r"\}", "~": r"\textasciitilde{}",
                               "^": r"\textasciicircum{}"}


def tex(text: object) -> str:
    """Escape plain text for LaTeX."""
    return "".join(TEX_SPECIAL.get(ch, ch) for ch in str(text))


def tex_with_code(text: str) -> str:
    """Escape plain text for LaTeX; a `backquoted` span is set in the code font."""
    parts = text.split("`")
    if len(parts) % 2 == 0:
        raise ValueError(f"unbalanced backquote in: {text!r}")
    return "".join(tex(part) if i % 2 == 0 else f"\\lean{{{tex(part)}}}" for i, part in enumerate(parts))


def bib_entry(bib: str, key: str) -> str:
    m = re.search(r"^@\w+\{" + re.escape(key) + r",.*?^\}", bib, re.S | re.M)
    if m is None:
        raise KeyError(f"bibliography key not found: {key}")
    entry = re.sub(r"^(\s*title\s*=\s*)\{(.*)\}(,?)\s*$", r"\1{{\2}}\3", m.group(0), count=1, flags=re.M)
    # a bare underscore in a note (a DOI, for instance) stops LaTeX: escape it in the copy, not in the source file
    return re.sub(r"^(\s*note\s*=\s*\{)(.*)(\},?\s*)$",
                  lambda g: g.group(1) + re.sub(r"(?<!\\)_", r"\\_", g.group(2)) + g.group(3), entry, flags=re.M)


def macro(name: str, rows: list[str]) -> str:
    return f"\\newcommand{{\\{name}}}{{%\n" + "\n".join(rows) + "}\n"


def git(*args: str) -> str:
    return subprocess.run(["git", "-C", str(REPO), *args], check=True, capture_output=True, text=True).stdout.strip()


def jsonl(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def poly_tex(text: str) -> str:
    """'-d3^2 - 2 d1 d5 + d1^3 d3' as TeX."""
    out = re.sub(r"d(\d+)\^(\d+)", r"d_{\1}^{\2}", text)
    out = re.sub(r"d(\d+)(?![\d}])", r"d_{\1}", out)
    return out.replace(" d_", r"\,d_")


def num(x: float, digits: int = 6) -> str:
    return f"{x:.{digits}f}"


def coefficients() -> tuple[list[int], list[Fraction]]:
    """g_0..g_8 from the recurrence and c_0..c_8 from them; both compared with the Lean file."""
    g: list[int] = []
    for k in range(9):
        g.append(9 ** k - 2 * sum(comb(2 * k, 2 * j) * 100 ** j * g[k - j] for j in range(1, k + 1)))
    c = [sum(Fraction(11, 60) ** (k - j) / factorial(k - j) * Fraction(g[j], 60 ** j * factorial(j))
             for j in range(k + 1)) for k in range(9)]
    lean = (REPO / (M + "H88Checks.lean")).read_text(encoding="utf-8")
    g_lean = re.sub(r"\s+", " ", ls.declaration(lean, "gList"))
    if [int(x) for x in re.findall(r"-?\d+", g_lean.split(":=")[1])] != g:
        raise SystemExit("gList of H88Checks.lean differs from the recurrence")
    c_lean = re.sub(r"\s+", "", ls.declaration(lean, "c_values").split("=", 1)[1])
    wanted = "[" + ",".join(str(x.numerator) if x.denominator == 1 else f"{x.numerator}/{x.denominator}" for x in c) + "]"
    if c_lean != wanted:
        raise SystemExit(f"c_values of H88Checks.lean differs: {c_lean} against {wanted}")
    return g, c


def generate() -> dict[str, object]:
    GEN.mkdir(exist_ok=True)
    for tag, rel, names in SELECTION:
        text = (REPO / rel).read_text(encoding="utf-8")
        (GEN / f"{tag}.lean").write_text("\n\n".join(ls.declaration(text, n) for n in names) + "\n", encoding="utf-8")

    paper = json.loads((HERE / "paper.json").read_text(encoding="utf-8"))
    head = git("rev-parse", "HEAD")
    dirty = [line for line in git("status", "--porcelain").splitlines() if line.strip()]
    tree = (f"commit {head[:7]} of the repository" if not dirty else
            f"a working tree: commit {head[:7]} of the repository plus {len(dirty)} paths that are not committed")
    # The article is about rounds 1 to 8 (H01 to H88). The register has grown since; later rounds are left out,
    # and the statuses are those of the register today (after the literature review of 28 December 2026).
    every = reg.load()
    rows = [r for r in every if int(r["id"][1:]) <= 88]
    later = [r for r in every if int(r["id"][1:]) > 88]
    later_rounds = sorted({int(r["round"]) for r in later})
    corrections = {k: v for k, v in reg.CORRECTIONS.items() if int(k[1:]) <= 88}
    counts = Counter(r["status"] for r in rows)
    kept = [r for r in rows if r["status"] == "keep"]
    levels = Counter(reg.LEVEL_OF[r["id"]][0] for r in kept)
    n_new = sum(1 for v in corrections.values() if v[1].startswith("H"))
    n_none = sum(1 for v in corrections.values() if v[2] == "no correction")

    rust = jsonl(RUST / "OUTPUT.jsonl")
    checks = [r for r in rust if "check" in r]
    if not rust[-1].get("all_checks_hold_and_all_controls_fail"):
        raise SystemExit("the Rust output does not end with all_checks_hold_and_all_controls_fail: true")
    meta = json.loads((RUST / "OUTPUT.meta.json").read_text(encoding="utf-8"))
    loesch = next(r for r in checks if r["check"].startswith("H76"))
    six = next(r for r in checks if r["check"].startswith("H83 (b)"))
    tail = next(r for r in checks if r["check"].startswith("H87, H88"))
    probe = jsonl(RUST / "PROBE_OUTPUT.jsonl")[0]
    pkey = next(k for k in probe if k.startswith("points"))

    explore = []
    for line in (PROG / "explore_mordell5_output.txt").read_text(encoding="utf-8").splitlines():
        m = re.match(r"t = (\S+)\s+p\^2 = (\S+)\s+psi1 = (\S+)\s+right side = (\S+)\s+difference =\s*(\S+)", line)
        if m:
            explore.append(m.groups())
    if len(explore) < 6:
        raise SystemExit("explore_mordell5_output.txt: fewer than six points read")
    explore_max = max(abs(float(e[4])) for e in explore)

    tower_lines = (PROG / "involution_tower_output.txt").read_text(encoding="utf-8").splitlines()
    tower = json.loads(tower_lines[-1])
    if not tower["ok"]:
        raise SystemExit("involution_tower_output.txt: ok is false")
    polys = dict(line.split(" = ", 1) for line in tower_lines[:-1] if line.startswith("d"))
    genocchi = tower["Genocchi numbers G_2.."]

    h88 = json.loads((AR / "results" / "H88.json").read_text(encoding="utf-8"))
    rd = h88["run_detail"]
    g, c = coefficients()

    # sentences of main.tex that state a number in words are checked here
    typed = {"88 hypotheses (title)": len(rows) == 88,
             "twelve hypotheses in rounds 6 to 8": sum(1 for r in rows if int(r["id"][1:]) >= 77) == 12,
             "eight points in the exploration": len(explore) == 8,
             "more than 120 digits": explore_max < 1e-120,
             "sieve to 10^9": loesch["range"].endswith("<= 1000000000"),
             "eight cores": loesch["threads"] == 8,
             "eight points of H88, four controls": h88["run"]["cases"] == 8 and h88["run"]["controls_total"] == 4
                                                   and h88["run"]["controls_failed"] == 4,
             "tower to degree 18": tower["nmax"] == 18}
    wrong = [k for k, v in typed.items() if not v]
    if wrong:
        raise SystemExit(f"a sentence of main.tex no longer matches the data: {wrong}")
    toolchain = (REPO / "dualscale/lean/lean-toolchain").read_text().strip().split(":")[-1]
    facts = {
        "PaperDate": paper["paper_date"], "PaperVersion": paper["paper_version"], "ToolchainMain": "Lean " + toolchain,
        "BaseCommit": head[:7], "TreeState": tree,
        "NLater": len(later), "NAll": len(every), "LaterFirst": min(int(r["id"][1:]) for r in later),
        "LaterLast": max(int(r["id"][1:]) for r in later),
        "LaterRounds": " and ".join(str(x) for x in later_rounds),
        "NHyp": len(rows), "NKeep": counts["keep"], "NKnown": counts["known"], "NFalse": counts["false"],
        "NDiscard": counts["discard"], "NLevelL": levels["L"], "NLevelC": levels["C"], "NLevelF": levels["F"],
        "NCorr": len(corrections), "NCorrNew": n_new, "NCorrNone": n_none,
        "RustWall": f"{round(float(meta['wall_seconds']))}", "RustChecks": len(checks),
        "RustControls": sum(r["controls_total"] for r in checks), "RustCompiler": meta["rustc"],
        "LoeschRange": f"{int(loesch['range'].split('<= ')[-1]):,}".replace(",", r"\,"),
        "LoeschSquares": loesch["loeschian_squares"],
        "LoeschNeedEight": f"{loesch['need_at_least_8']:,}".replace(",", r"\,"),
        "LoeschMismatch": loesch["family_mismatches"],
        "LoeschSevenFail": len(loesch["seven_squares_fail_above_137_outside_0_8_mod_16"]),
        "SixRange": f"{int(six['range'].split('<= ')[-1]):,}".replace(",", r"\,"), "SixMismatch": six["mismatches"],
        "TailGap": tail["largest_relative_gap_to_the_certified_R_j"],
        "ProbePoints": len(probe[pkey]), "ProbeGap": probe["largest_relative_gap"],
        "ProbeControls": f"{probe['controls_failed']} of {probe['controls_total']}",
        "ExplorePoints": len(explore), "ExploreGap": f"{explore_max:.1e}",
        "TowerMax": tower["nmax"], "TowerMaxPlusOne": tower["nmax"] + 1, "TowerHalf": tower["nmax"] // 2, "TowerMonomials": tower["detail"][str(tower["nmax"])]["monomials"],
        "TowerLargest": tower["detail"][str(tower["nmax"])]["largest |coefficient|"],
        "HSeconds": h88["run"]["seconds"], "HScore": h88["score"], "HTried": h88["statements_tried"],
    }
    (GEN / "facts.tex").write_text(
        "".join(f"\\newcommand{{\\{k}}}{{{v if k in ('LoeschRange', 'LoeschNeedEight', 'SixRange') else tex(v)}}}\n"
                for k, v in facts.items()), encoding="utf-8")

    tables = ""
    # themes
    trows = []
    for theme, name in reg.THEMES.items():
        sel = [r for r in rows if reg.THEME_OF[r["id"]] == theme]
        cc = Counter(r["status"] for r in sel)
        trows.append(f"{tex(name)} & {len(sel)} & {cc['keep']} & {cc['known']} & {cc['false']} & {cc['discard']} \\\\")
    trows.append(f"\\midrule Total & {len(rows)} & {counts['keep']} & {counts['known']} & {counts['false']} & {counts['discard']} \\\\")
    tables += macro("ThemeRows", trows)
    # kept
    krows = []
    for lev in ("L", "C", "F"):
        for r in kept:
            if reg.LEVEL_OF[r["id"]][0] == lev:
                krows.append(f"{r['id']} & {lev} & {r['score']} & {tex(r['title'])} & {tex_with_code(reg.LEVEL_OF[r['id']][1])} \\\\ "
                             "\\addlinespace[1mm]")
    tables += macro("KeptRows", krows)
    # corrections
    crows = [f"{hid} & {tex_with_code(what)} & {tex_with_code(where)} & {tex_with_code(standing)} \\\\ \\addlinespace[1mm]"
             for hid, (what, where, standing) in sorted(corrections.items())]
    tables += macro("CorrectionRows", crows)
    # Lean files
    lrows = []
    for rel, what in LEAN_FILES:
        data = (REPO / rel).read_bytes()
        text = data.decode("utf-8")
        n = len(re.findall(r"^(?:private |protected )?(?:theorem|lemma) ", text, re.M))
        n_ax = len(re.findall(r"^#print axioms", text, re.M))
        lrows.append(f"\\lean{{{tex(Path(rel).name)}}} & {n} & {n_ax} & {tex(what)} & "
                     f"\\lean{{{hashlib.sha256(data).hexdigest()[:12]}}} \\\\")
    tables += macro("LeanRows", lrows)
    # Rust
    rrows = []
    labels = {"H83 (b)": ("H83 (b): theta series of Z^6 against the divisor formula", None),
              "H84, H85": ("H84, H85: the two lattice inequalities", "grid of p in (0, 1)"),
              "H83 (a)": ("H83 (a): the zero off the real line", "one disk"),
              "H87, H88": ("H87, H88: the tail of Section 4", "the eight points"),
              "H71, H81": ("H71, H81: real zeros, Niemeier lattices", None),
              "H76": ("H76 and the seven-squares hypothesis", None)}
    for r in checks:
        key = next(k for k in labels if r["check"].startswith(k))
        short, rng = labels[key]
        if rng is None:
            rng = r.get("range") or f"(9, 12), {r['grid_points']} points"
        hit = re.fullmatch(r"1 <= n <= (\d+)", rng)
        if hit:
            top = int(hit.group(1))
            digits = len(str(top)) - 1
            rng_tex = f"$n \\le 10^{{{digits}}}$" if top == 10 ** digits else f"$n \\le {top}$"
        else:
            rng_tex = tex(rng)
        rrows.append(f"{tex(short)} & {tex(r['kind'])} & {rng_tex} & {r['controls_failed']} of {r['controls_total']} & "
                     f"{r['seconds']} \\\\")
    tables += macro("RustRows", rrows)
    # H88 points
    hrows = []
    for j in range(6, 14):
        key = f"1/{10 * 2 ** j}"
        lo, hi = rd["R_j enclosures (rounded to 1e-6)"][key]
        if lo != hi:
            raise SystemExit(f"H88: the two ends of the enclosure differ after rounding at {key}")
        b = rd["R_j - c_6 - c_7 t_j (rounded)"][key]
        ref = rd["c_8 t_j^2, for comparison with the line above"][key]
        fresh = " (predicted)" if key in rd["fresh points (j = 12, 13): R_j and the value c_6 + c_7 t + c_8 t^2 written in H88.md"] else ""
        hrows.append(f"{j}{fresh} & $1/{10 * 2 ** j}$ & {rd['precision in bits'][key]} & {num(lo)} & {num(b)} & "
                     f"{num(ref)} & {b / ref:.5f} \\\\")
    tables += macro("HRows", hrows)
    # coefficients
    tables += macro("CoeffRows", [
        f"{k} & ${g[k]}$ & ${c[k].numerator}$" + ("" if c[k].denominator == 1 else f"$\\,/\\,{c[k].denominator}$") + " \\\\"
        for k in range(9)])
    # tower
    tables += macro("TowerPolys", ["\\begin{align*}"] + [
        f"d_{{{n}}} &= {poly_tex(polys[f'd{n}'])}" + (" , \\\\" if n < 8 else " .") for n in (2, 4, 6, 8)]
        + ["\\end{align*}"])
    terms = re.split(r" (?=[+-] )", poly_tex(polys["d10"]))
    half = (len(terms) + 1) // 2
    tables += macro("TowerPolyTen", ["\\begin{align*}", f"E_{{10}} = {{}} & {' '.join(terms[:half])} \\\\",
                                     f"& {' '.join(terms[half:])} .", "\\end{align*}"])
    tw = []
    for i, n in enumerate(range(4, tower["nmax"] + 1, 2)):
        d = tower["detail"][str(n)]
        if not (d["integer coefficients"] and d["coefficient of d1^(N-3) d3 is G(N-2)"]):
            raise SystemExit(f"tower: a check is false at degree {n}")
        tw.append(f"{n} & {d['monomials']} & {d['largest |coefficient|']} & {genocchi[i]} & {-(n // 2 - 1)} \\\\")
    tables += macro("TowerRows", tw)
    # exploration and probe
    tables += macro("ExploreRows", [f"{tex(t)} & {tex(p2)} & {tex(left[:24])} & {tex(diff)} \\\\"
                                    for t, p2, left, _right, diff in explore])
    tables += macro("ProbeRows", [f"{t} & {left} & {right} & {gap} \\\\" for t, left, right, gap in probe[pkey]])
    (GEN / "tables.tex").write_text(tables, encoding="utf-8")

    source = (HERE / "main.tex").read_text(encoding="utf-8")
    keys = sorted({k.strip() for grp in re.findall(r"\\cite\{([^}]+)\}", source) for k in grp.split(",")})
    bib = BIB.read_text(encoding="utf-8")
    (GEN / "refs.bib").write_text("\n\n".join(bib_entry(bib, k) for k in keys) + "\n", encoding="utf-8")
    return {"facts": {k: facts[k] for k in ("PaperDate", "PaperVersion", "TreeState", "NHyp", "NKeep")},
            "cite_keys": keys, "rust_checks": len(checks)}


def check_source() -> list[str]:
    """The proof-completeness rule: every theorem, proposition or lemma has a proof environment."""
    source = (HERE / "main.tex").read_text(encoding="utf-8")
    errors: list[str] = []
    n_stmt = len(re.findall(r"\\begin\{(?:theorem|proposition|lemma|corollary)\}", source))
    n_proof = len(re.findall(r"\\begin\{proof\}", source))
    if n_proof < n_stmt:
        errors.append(f"MISSING_PROOFS: {n_proof} proofs for {n_stmt} statements")
    for word in ("TODO", "FIXME", "XXX"):
        if word in source:
            errors.append(f"marker {word} left in main.tex")
    print(f"source check: {n_stmt} statements, {n_proof} proofs, {len(errors)} error(s)")
    return errors


def compile_pdf() -> list[str]:
    errors: list[str] = []
    xe = ["xelatex", "-interaction=nonstopmode", "-halt-on-error", "main.tex"]
    if (HERE / "main.aux").is_file():
        # a bibliography file left by an earlier build is read by the first pass: regenerate it first
        subprocess.run(["bibtex", "main"], cwd=HERE, capture_output=True, text=True, check=False, errors="replace")
    for cmd in [xe, ["bibtex", "main"], xe, xe]:
        res = subprocess.run(cmd, cwd=HERE, capture_output=True, text=True, check=False, errors="replace")
        if res.returncode != 0:
            errors.append(f"{cmd[0]} exit code {res.returncode}: " + " | ".join(res.stdout.strip().splitlines()[-8:]))
            return errors
    log = (HERE / "main.log").read_text(encoding="utf-8", errors="replace")
    missing = sorted(set(re.findall(r"Missing character: There is no (\S+)", log)))
    if missing:
        errors.append("Missing characters: " + " ".join(missing))
    for pat in ("LaTeX Warning: Reference", "LaTeX Warning: Citation", "undefined references"):
        if pat in log:
            errors.append(f"log contains '{pat}'")
    over = [float(v) for v in re.findall(r"^Overfull \\hbox \((\d+\.\d+)pt", log, re.M)]
    big = [v for v in over if v > 15]
    pages = re.search(r"Output written on main\.\w+ \((\d+) pages", log)
    print(f"compiled: {pages.group(1) if pages else '?'} pages, {len(over)} overfull boxes ({len(big)} over 15pt)")
    if big:
        errors.append(f"{len(big)} overfull boxes over 15pt: {sorted(big, reverse=True)[:5]}")
    return errors


def main(argv: list[str]) -> int:
    info = generate()
    print("generated:", json.dumps(info, ensure_ascii=False))
    errors = check_source()
    if "--no-tex" not in argv:
        if shutil.which("xelatex") is None:
            errors.append("xelatex not found")
        else:
            errors += compile_pdf()
    for e in errors:
        print("ERROR:", e)
    print("BUILD", "OK" if not errors else "FAILED")
    return 0 if not errors else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
