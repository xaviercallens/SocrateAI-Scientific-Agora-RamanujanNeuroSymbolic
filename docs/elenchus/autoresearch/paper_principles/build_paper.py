#!/usr/bin/env python3
"""Build the research journal on the five principles with XeLaTeX. Everything under generated/ is written here, from
repository files; nothing there is typed.

  python3 build_paper.py            generate, check, compile; exit code 0 only if every check passes
  python3 build_paper.py --no-tex   generate and check only

Sources: the Lean files of dualscale/lean/DualScale/Elenchus/Autoresearch and dualscale/lean-niemeier/Niemeier
(statements copied verbatim, counts, hashes); the eight axiom ledgers of the workflow lean-autoresearch and the two ledgers
of lean-niemeier; the workflow file (the modules it builds); the result files and logs of the loop (through
../register/make_register.py); the outputs of the programs of ../programme/ and of dualscale/rust/elenchus_checks;
ci_run.json (one run of the workflow on a hosted runner, written by record_ci_run.py); verification.json (the
reading by a second model family, written by the producer after reading its report); the bibliography
dualscale/refs/bib/dualscale.bib (entries copied by key); paper.json. Every Lean name that main.tex sets in code
font is looked up in the Lean sources, and every mutant it names must be a theorem whose statement is a negation.
"""
from __future__ import annotations

import csv
import datetime
import hashlib
import importlib.util
import json
import math
import re
import shutil
import subprocess
import sys
from collections import Counter
from fractions import Fraction
from pathlib import Path

import yaml

HERE: Path = Path(__file__).resolve().parent
AR: Path = HERE.parent
sys.path.insert(0, str(AR / "paper_round5"))
sys.path.insert(0, str(AR / "register"))
import lean_statements as ls  # noqa: E402  (round 5: the function that copies a declaration)
import make_register as reg  # noqa: E402
sys.path.insert(0, str(HERE))
import round9_facts as r9  # noqa: E402  (round 9: macros and table of round9.tex, read from the result files)
import round10_facts as r10  # noqa: E402  (round 10: the same for round10.tex)
import round13_facts as r13  # noqa: E402  (rounds 11 to 13 and the proof of H161: the same for round13.tex)

REPO: Path = ls.REPO
sys.path.insert(0, str(REPO / "dualscale" / "ci"))
import round5_audit  # noqa: E402
import round8_audit  # noqa: E402
import open_items_audit  # noqa: E402
import journal_v1_audit  # noqa: E402
import spherical_design_audit  # noqa: E402
import round9_kernels_audit  # noqa: E402
import e8_spherical_design_audit  # noqa: E402
import h45_complete_audit  # noqa: E402

_spec = importlib.util.spec_from_file_location("check_axioms", REPO / "dualscale" / "lean-niemeier" / "check_axioms.py")
check_axioms = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(check_axioms)  # the strict grammar of axiom ledgers: every line must be accounted for

GEN: Path = HERE / "generated"
BIB: Path = REPO / "dualscale" / "refs" / "bib" / "dualscale.bib"
RUST: Path = REPO / "dualscale" / "rust" / "elenchus_checks"
PROG: Path = AR / "programme"
M: str = ls.LEAN_MAIN
N: str = ls.LEAN_NIEM
WORKFLOW: Path = REPO / ".github" / "workflows" / "lean_autoresearch.yml"
STANDARD: set[str] = {"propext", "Classical.choice", "Quot.sound"}
INDEX: str = M + "Principles.lean"
OPEN_INDEX: str = M + "PrinciplesOpenItems.lean"
# the audit files of the workflow lean-autoresearch: key -> (script that writes it, audit file, ledger)
AUDITS: dict = {"ROUND5": (round5_audit, "Round5Audit.lean", "ROUND5_AXIOMS.txt"),
                "ROUND8": (round8_audit, "Round8Audit.lean", "ROUND8_AXIOMS.txt"),
                "OPEN": (open_items_audit, "OpenItemsAudit.lean", "OPEN_ITEMS_AXIOMS.txt"),
                "JOURNAL": (journal_v1_audit, "JournalV1Audit.lean", "JOURNAL_V1_AXIOMS.txt"),
                "SPHERE": (spherical_design_audit, "SphericalDesignAudit.lean", "SPHERICAL_DESIGN_AXIOMS.txt"),
                "KERNELS": (round9_kernels_audit, "Round9KernelsAudit.lean", "ROUND9_KERNELS_AXIOMS.txt"),
                "E8": (e8_spherical_design_audit, "E8SphericalDesignAudit.lean", "E8_SPHERICAL_DESIGN_AXIOMS.txt"),
                "H45": (h45_complete_audit, "H45CompleteAudit.lean", "H45_COMPLETE_AXIOMS.txt")}

# (output name, file, [declaration names]): statements copied verbatim into the text
SELECTION: list[tuple[str, str, list[str]]] = [
    ("p1", INDEX, ["e2_of_products", "newton_of_e2_zero"]),
    ("p1row", INDEX, ["mordell_main_term_row"]),
    ("p2", INDEX, ["threshold", "threshold_three_mutant", "saturation", "saturation_without_positivity_mutant"]),
    ("p3law", INDEX, ["law_iff_involution", "affine", "involution_linearised"]),
    ("p3ideal", INDEX, ["anomaly_ideal"]),
    ("p4", INDEX, ["inert_residues", "descent", "descent_eight_mutant", "IsSumOfNormSq", "seventy_nine_exactly"]),
    ("p5", INDEX, ["reduction"]),
    ("o2", OPEN_INDEX, ["principle3_O2", "principle3_O2_two_needed"]),
    ("o3", OPEN_INDEX, ["principle3_O3", "principle3_O3_generating_function"]),
    ("o5", OPEN_INDEX, ["principle4_O5"]),
    ("o6", OPEN_INDEX, ["principle4_O6_moment_four", "principle4_O6"]),
    ("o6b", OPEN_INDEX, ["principle4_O6b", "principle4_O6b_four_iff", "principle4_O6b_classification"]),
    ("o10", OPEN_INDEX, ["principle3_O10", "principle3_O10_d6_mutant"]),
    ("seven", M + "SphericalDesignSeven.lean", ["isSphericalDesign_seven_iff_of_symmetric"]),
    ("e8", M + "E8SphericalDesign.lean", ["unitRoots_seven_not_eight", "isSphericalDesign_unitRoots_iff"]),
    ("h45", M + "H45Complete.lean", ["h45_complete"]),
]
# Lean files of the other package that the principles cite (counted, not quoted)
NIEMEIER_FILES: list[tuple[str, str]] = [  # (file, use in LaTeX)
    ("LevelTwoTrace.lean", r"Principle 1: the trace identities of H62 on $q$-expansions, every $k$ and $n$"),
    ("RealZeros.lean", r"Principle 2: the sign at $s = 9$; a real zero in $(9, 12)$ for $h \ge 4$"),
    ("RealZeroIntervals.lean", r"Principles 2 and 5: the unit interval of the zero, from bounds proved in Lean"),
    ("Complete.lean", r"Principle 2: completeness of the list of 24 under the hypothesis \lean{AtMost} 24"),
    ("RootDesign.lean", r"Principle 4: an orthogonal sum of simply-laced root lattices has root sum $2h$ times the "
                        r"form exactly when its components have one Coxeter number $h$; each lattice of the list does"),
    ("RootDesignSpherical.lean", r"Principle 4: the unit roots of each of the 23 lattices are a $t$-design exactly "
                                 r"when $t \le 3$; the chain from $\tau$ modulo 691 in one statement"),
]
# kept statements of the loop whose certified computations the principles use
# (id, principle, description in LaTeX)
CERTIFIED: list[tuple[str, str, str]] = [
    ("H78", "2", r"no real zero in $(0, 12)$ for $h = 0, 2, 3$"),
    ("H81", "2", r"exactly one real zero in $(9, 12)$ for each $h \ge 4$"),
    ("H83", "2", r"a zero with $\operatorname{Re} s > 3$ for $\Z^6$ with alternating charges"),
    ("H87", "1", r"the coefficient $c_3 = -873/2$ of the tail for $\psi_1$"),
    ("H88", "1", r"the tail for $\psi_1$ through $c_8$"),
]
# killed mutants older than the index, named in Section 8 (each must exist and state a negation)
OLD_MUTANTS: list[str] = ["neg_ctrl_i", "even_c_control", "cubicMThird_not_preserves_one_two", "g_recurrence_control",
                          "ink_reading_ne", "neg_ctrl_card_coxeterNumber"]
TEX_SPECIAL: dict[str, str] = {"\\": r"\textbackslash{}", "&": r"\&", "%": r"\%", "$": r"\$", "#": r"\#",
                               "_": r"\_", "{": r"\{", "}": r"\}", "~": r"\textasciitilde{}",
                               "^": r"\textasciicircum{}"}
DECL = re.compile(r"^(?:@\[[^\]]*\]\s*)*(?:private\s+|protected\s+)?(?:noncomputable\s+)?(theorem|lemma)\s+(\S+)", re.M)
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October",
          "November", "December"]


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
    return re.sub(r"^(\s*note\s*=\s*\{)(.*)(\},?\s*)$",
                  lambda g: g.group(1) + re.sub(r"(?<!\\)_", r"\\_", g.group(2)) + g.group(3), entry, flags=re.M)


def paper_source() -> str:
    """main.tex with the sections of rounds 9 and 10 in the places where main.tex reads them, so that the checks
    made on the source (names set in code font, citations, a proof after every statement, markers) cover all three
    files."""
    main = (HERE / "main.tex").read_text(encoding="utf-8")
    for rnd in ("round9", "round10", "round13"):
        line = f"\\input{{generated/{rnd}.tex}}"
        if main.count(line) != 1:
            raise SystemExit(f"main.tex must read the section {rnd} once: {line}")
        main = main.replace(line, (HERE / f"{rnd}.tex").read_text(encoding="utf-8"))
    return main


def macro(name: str, rows: list[str]) -> str:
    return f"\\newcommand{{\\{name}}}{{%\n" + "\n".join(rows) + "}\n"


def git(*args: str) -> str:
    return subprocess.run(["git", "-C", str(REPO), *args], check=True, capture_output=True, text=True).stdout.strip()


def jsonl(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def day(iso: str, full: bool = False) -> str:
    d = datetime.date.fromisoformat(iso)
    return f"{d.day} {MONTHS[d.month - 1] if full else MONTHS[d.month - 1][:3]} {d.year}"


def ledger(path: Path) -> list[tuple[str, list[str]]]:
    """Entries of an axiom ledger: (name, axioms). Read with the grammar of dualscale/lean-niemeier/check_axioms.py,
    which the CI uses: every line must be an entry, a comment, an empty line or a known status line, and anything
    else (a primed name cut by a loose pattern, a malformed or cut entry) stops the build."""
    entries, stray = check_axioms.parse(check_axioms.strip_comments(path.read_text(encoding="utf-8")))
    if stray:
        raise SystemExit(f"{path.name}: lines {stray[:5]} are not entries of an axiom ledger")
    return [(e.name, list(e.axioms)) for e in entries]


def audit_blocks(path: Path) -> dict[str, list[str]]:
    """The blocks of an audit file: '-- X.lean: N names' followed by N lines '#print axioms <full name>'."""
    blocks: dict[str, list[str]] = {}
    current = None
    for line in path.read_text(encoding="utf-8").splitlines():
        m = re.match(r"-- (\w+)\.lean: (\d+) names$", line)
        if m:
            current = m.group(1)
            blocks[current] = []
        elif line.startswith("#print axioms ") and current is not None:
            blocks[current].append(line.split()[-1])
    return blocks


def index_stats(text: str) -> dict[str, list[str]]:
    """Declarations of the index: a restatement is a theorem whose proof is a theorem of another module."""
    found = list(DECL.finditer(text))
    restated, new = [], []
    for i, m in enumerate(found):
        region = text[m.end(): found[i + 1].start() if i + 1 < len(found) else len(text)]
        proof = region[region.find(":=") + 2:].lstrip()
        if re.match(r"(?:⟨\s*)?(?:ThreeTierChecks2?|IntuitionChecks|H61Coefficients|H61Full|H76)\.", proof):
            restated.append(m.group(2))
        else:
            new.append(m.group(2))
    return {"all": [m.group(2) for m in found], "restated": restated, "new": new,
            "new_mutants": [n for n in new if n.endswith("_mutant")]}


def strip_lean_comments(text: str, strings: bool = True) -> str:
    """Remove the line comments and the (nested) block comments of a Lean source, doc comments included; the line
    breaks stay, so line numbers do not move. With strings=False the string literals go as well."""
    out: list[str] = []
    i, n, depth = 0, len(text), 0
    while i < n:
        if depth == 0 and text[i] == '"':
            j = i + 1
            while j < n and text[j] != '"':
                j += 2 if text[j] == "\\" else 1
            out.append(text[i:j + 1] if strings else '""')
            i = j + 1
        elif text.startswith("/-", i):
            depth, i = depth + 1, i + 2
        elif depth and text.startswith("-/", i):
            depth, i = depth - 1, i + 2
        elif depth:
            out.append("\n" if text[i] == "\n" else "")
            i += 1
        elif text.startswith("--", i):
            j = text.find("\n", i)
            i = n if j < 0 else j
        else:
            out.append(text[i])
            i += 1
    if depth:
        raise SystemExit("a Lean source ends inside a block comment")
    return "".join(out)


def lean_sources() -> str:
    """The Lean sources in which the names of the text are looked up, comments removed."""
    files = sorted((REPO / M).glob("*.lean")) + sorted((REPO / M / "Known").glob("*.lean")) \
        + sorted((REPO / N).glob("*.lean"))
    return "\n".join(strip_lean_comments(p.read_text(encoding="utf-8")) for p in files
                     if not p.name.startswith("verify_"))


def lean_forbidden() -> tuple[int, dict[str, int]]:
    """The claim of rule E1: with comments and strings removed, no sorry, admit or native_decide, and no axiom
    declared, in any Lean file of the two packages (dependencies under .lake excluded)."""
    files = [p for root in (REPO / "dualscale" / "lean", REPO / "dualscale" / "lean-niemeier")
             for p in sorted(root.rglob("*.lean"))
             if not {".lake", "lake-packages"} & set(p.parts) and not p.name.startswith("verify_")]
    found: dict[str, int] = {}
    for p in files:
        body = strip_lean_comments(p.read_text(encoding="utf-8"), strings=False)
        for word, pattern in (("sorry", r"\bsorry\b"), ("admit", r"\badmit\b"), ("native_decide", r"\bnative_decide\b"),
                              ("axiom", r"^\s*(?:@\[[^\]]*\]\s*)*(?:private\s+|protected\s+)?axiom\s")):
            k = len(re.findall(pattern, body, re.M))
            if k:
                found[f"{p.relative_to(REPO)}: {word}"] = k
    return len(files), found


def declared(sources: str, name: str) -> bool:
    last = name.split(".")[-1]
    return re.search(r"^(?:@\[[^\]]*\]\s*)*(?:private\s+|protected\s+)?(?:noncomputable\s+)?"
                     r"(?:theorem|lemma|def|abbrev|structure|inductive)\s+(?:\S+\.)?" + re.escape(last)
                     + r"(?=[\s:({\[])", sources, re.M) is not None


def statement_is_negation(sources: str, name: str) -> bool:
    """The CONCLUSION of the theorem is a negation: with every bracketed group removed, the type is `¬ ∀ ...` or
    `¬ ∃ ...` (the quantifier reaches to the end), or, after the leading quantifiers and the hypotheses before the
    last arrow, what remains is `False`, a `¬ ...` or an `... ≠ ...` with no top-level `∧`, `∨`, `↔`. A `≠` in a
    hypothesis, as in `n ≠ 137 → True`, does not count."""
    m = re.search(r"^(?:theorem|lemma)\s+" + re.escape(name) + r"(?=[\s:({\[])(.*?):=", sources, re.M | re.S)
    if m is None:
        return False
    stmt, prev = m.group(1), None
    while prev != stmt:
        prev = stmt
        stmt = re.sub(r"\([^()]*\)|\{[^{}]*\}|\[[^\[\]]*\]|⦃[^⦃⦄]*⦄", "", stmt)
    typ = " ".join(stmt[stmt.find(":") + 1:].split())

    def unquantified(t: str) -> str:
        while t.startswith(("∀", "∃")) and "," in t:
            t = t[t.index(",") + 1:].strip()
        return t
    typ = unquantified(typ)
    if re.match(r"¬\s*[∀∃]", typ):
        return True
    concl = unquantified(typ.split("→")[-1].strip())
    if concl == "False":
        return True
    if any(op in concl for op in ("∧", "∨", "↔")):
        return False
    return concl.startswith("¬") or "≠" in concl


def catalan_check() -> list[int]:
    """D = 1/C(u^3) = 1 - u^3 C(u^3) to degree 15, from the Catalan numbers; compared with the program's output."""
    cat = [1]
    for n in range(1, 6):
        cat.append(sum(cat[i] * cat[n - 1 - i] for i in range(n)))
    d = [0] * 16
    d[0] = 1
    for j in range(5):  # -u^3 * C(u^3): coefficient -C_j at u^(3j+3)
        d[3 * j + 3] = -cat[j]
    # independent check that D * C(u^3) = 1 to degree 15, in fractions
    c_ser = [Fraction(0)] * 16
    for j in range(6):
        if 3 * j < 16:
            c_ser[3 * j] = Fraction(cat[j])
    prod = [sum(Fraction(d[i]) * c_ser[n - i] for i in range(n + 1)) for n in range(16)]
    if prod != [Fraction(1)] + [Fraction(0)] * 15:
        raise SystemExit("catalan: D * C(u^3) is not 1 to degree 15")
    return d


def span(ids: list[str]) -> str:
    """H06, H15, H16, ..., H21 -> 'H06, H15--H21': runs of consecutive identifiers joined by an en dash."""
    nums = sorted(int(i[1:]) for i in ids)
    runs: list[list[int]] = []
    for n in nums:
        if runs and n == runs[-1][-1] + 1:
            runs[-1].append(n)
        else:
            runs.append([n])
    return ", ".join(f"H{r[0]:02d}" if len(r) == 1 else f"H{r[0]:02d}--H{r[-1]:02d}" for r in runs)


def round_dates(rows: list[dict]) -> dict[str, list[str]]:
    first_log: dict[str, str] = {}
    for f in sorted(AR.glob("log_round*.tsv")):
        added = git("log", "--diff-filter=A", "--format=%ad", "--date=short", "--", str(f)).split()
        for row in csv.reader(f.open(encoding="utf-8"), delimiter="\t"):
            if row and re.fullmatch(r"H\d\d", row[0]) and added:
                first_log.setdefault(row[0], added[-1])
    dates: dict[str, list[str]] = {}
    for r in rows:
        res = json.loads((AR / "results" / f"{r['id']}.json").read_text(encoding="utf-8"))
        d = res.get("date") or first_log.get(r["id"])
        if not d:
            raise SystemExit(f"no date for {r['id']}")
        dates.setdefault(r["round"], []).append(str(d)[:10])
    return dates


def generate() -> dict[str, object]:
    GEN.mkdir(exist_ok=True)
    sources = lean_sources()
    n_files, forbidden = lean_forbidden()
    if forbidden:
        raise SystemExit(f"rule E1 of the text is false: {forbidden}")
    print(f"lean scan: {n_files} files of the two packages, no sorry, admit, native_decide or axiom declaration")
    for tag, rel, names in SELECTION:
        text = (REPO / rel).read_text(encoding="utf-8")
        (GEN / f"{tag}.lean").write_text("\n\n".join(ls.declaration(text, n) for n in names) + "\n", encoding="utf-8")

    paper = json.loads((HERE / "paper.json").read_text(encoding="utf-8"))
    head = git("rev-parse", "HEAD")
    dirty = [line for line in git("status", "--porcelain").splitlines() if line.strip()]
    paths = [line[3:] for line in dirty]
    tree = (f"commit \\lean{{{head[:7]}}} of the repository" if not dirty else
            f"a working tree: commit \\lean{{{head[:7]}}} of the repository with uncommitted changes in "
            + (", ".join(f"\\nolinkurl{{{x}}}" for x in paths) if len(paths) <= 3 else f"{len(paths)} paths"))

    # --- the loop -----------------------------------------------------------------------------------------
    rows = reg.load()
    nine_facts, nine_rows = r9.generate(tex, {r["id"]: r["title"] for r in rows})
    (GEN / "round9.tex").write_text((HERE / "round9.tex").read_text(encoding="utf-8"), encoding="utf-8")
    ten_facts, ten_rows = r10.generate(tex, {r["id"]: r["title"] for r in rows})
    (GEN / "round10.tex").write_text((HERE / "round10.tex").read_text(encoding="utf-8"), encoding="utf-8")
    thirteen_facts, thirteen_rows = r13.generate(tex, {r["id"]: r["title"] for r in rows})
    (GEN / "round13.tex").write_text((HERE / "round13.tex").read_text(encoding="utf-8"), encoding="utf-8")
    counts = Counter(r["status"] for r in rows)
    dates = round_dates(rows)
    rounds = sorted({r["round"] for r in rows}, key=lambda x: int(x))
    rrows = []
    for rnd in rounds:
        sel = [r for r in rows if r["round"] == rnd]
        cc = Counter(r["status"] for r in sel)
        ids = sorted(r["id"] for r in sel)
        ds = sorted(set(dates[rnd]))
        when = day(ds[0]) if len(ds) == 1 else f"{day(ds[0])} to {day(ds[-1])}"
        rrows.append(f"{rnd} & {when} & {span(ids)} & {len(sel)} & {cc['keep']} & {cc['known']} & {cc['false']} & "
                     f"{cc['discard']} \\\\")
    rrows.append(f"\\midrule all & & & {len(rows)} & {counts['keep']} & {counts['known']} & {counts['false']} & "
                 f"{counts['discard']} \\\\")

    # --- the Lean index and the workflow ------------------------------------------------------------------
    stats = index_stats(strip_lean_comments((REPO / INDEX).read_text(encoding="utf-8")))
    if len(stats["all"]) != len(round5_audit.names(REPO / INDEX)):
        raise SystemExit("index: the two ways of counting declarations disagree")
    workflow = yaml.safe_load(WORKFLOW.read_text(encoding="utf-8"))
    modules = workflow["jobs"]["build"]["env"]["MODULES"].split()
    if set(modules) != set().union(*(a.FILES for a, _, _ in AUDITS.values())):
        raise SystemExit("the workflow builds other modules than the audit files list")
    ledgers = {led: ledger(REPO / M / led) for _, _, led in AUDITS.values()}
    niemeier = ledger(REPO / "dualscale/lean-niemeier/AXIOMS.txt") + ledger(REPO / "dualscale/lean-niemeier/ROOT_DESIGN_AXIOMS.txt")
    for name, entries in list(ledgers.items()) + [("AXIOMS.txt and ROOT_DESIGN_AXIOMS.txt", niemeier)]:
        bad = [n for n, ax in entries if not set(ax) <= STANDARD]
        if bad:
            raise SystemExit(f"{name}: non-standard axioms in {bad[:3]}")
    blocks = {key: audit_blocks(REPO / M / audit_file) for key, (_, audit_file, _) in AUDITS.items()}
    for key, blk in blocks.items():
        # the ledger is the output of the audit file: the same names, in the same order
        led_name = AUDITS[key][2]
        if [n for names in blk.values() for n in names] != [n for n, _ in ledgers[led_name]]:
            raise SystemExit(f"{led_name} does not list the names of the audit file in its order")
    lrows = []
    for mod in modules:
        path = REPO / M / f"{mod}.lean"
        data = path.read_bytes()
        text = data.decode("utf-8")
        n = len(round5_audit.names(path))
        led = next(key for key, (a, _, _) in AUDITS.items() if mod in a.FILES)
        listed = len(blocks[led].get(mod, []))
        if listed != n:
            raise SystemExit(f"{mod}: {n} declarations in the source, {listed} in the audit file and the ledger")
        imports = [i for i in re.findall(r"^import DualScale\.Elenchus\.Autoresearch\.(\w+)", text, re.M)]
        lrows.append(f"\\lean{{{tex(mod)}}} & {n} & {led} & {tex(', '.join(imports) or 'none')} & "
                     f"\\lean{{{hashlib.sha256(data).hexdigest()[:12]}}} \\\\")
    nrows = []
    for fname, what in NIEMEIER_FILES:
        text = (REPO / N / fname).read_text(encoding="utf-8")
        nrows.append(f"\\lean{{{tex(fname)}}} & {len(DECL.findall(strip_lean_comments(text)))} & {what} \\\\")

    # --- programs ------------------------------------------------------------------------------------------
    catalan = json.loads((PROG / "catalan_involution_output.txt").read_text(encoding="utf-8"))
    if not (catalan["ok"] and all(catalan["checks"].values()) and all(catalan["tower"].values())
            and all(v == "fails" for v in catalan["controls_that_must_fail"].values())):
        raise SystemExit("catalan_involution_output.txt: a check is false or a control does not fail")
    if catalan["D_coefficients"] != catalan_check():
        raise SystemExit("catalan: the program's coefficients differ from 1 - u^3 C(u^3)")
    tower = json.loads((PROG / "involution_tower_output.txt").read_text(encoding="utf-8").splitlines()[-1])
    if not tower["ok"]:
        raise SystemExit("involution_tower_output.txt: ok is false")
    explore = [float(m.group(1)) for m in re.finditer(r"difference =\s*(\S+)",
                                                       (PROG / "explore_mordell5_output.txt").read_text(encoding="utf-8"))]
    o1_text = (PROG / "o1_mordell" / "o1_check_output.txt").read_text(encoding="utf-8")
    if o1_text.strip().splitlines()[-2:] != ["RESULT: all checks pass and all controls fail", "exit code 0"]:
        raise SystemExit("o1_check_output.txt: it does not end with the RESULT line of a run that passed and exit code 0")
    o1_points = re.findall(r"^t = (\S+)", o1_text, re.M)
    o1_bounds = [float(x) for x in re.findall(r"^\s+[FL]: .*\|diff\| <=\s+(\S+)\s+PASS$", o1_text, re.M)]
    if len(o1_bounds) != 2 * len(o1_points) or o1_text.count("control fails as required") != 4 * len(o1_points) + 4:
        raise SystemExit("o1_check_output.txt: not two bounds and four failed controls per point, plus four")
    o1_exp = math.floor(math.log10(max(o1_bounds)))
    o1_mant = math.ceil(max(o1_bounds) / 10 ** o1_exp * 10) / 10  # rounded up: the printed bound is a bound
    rust = jsonl(RUST / "OUTPUT.jsonl")
    if not rust[-1].get("all_checks_hold_and_all_controls_fail"):
        raise SystemExit("the Rust output does not end with all_checks_hold_and_all_controls_fail: true")
    rchecks = [r for r in rust if "check" in r]
    loesch = next(r for r in rchecks if r["check"].startswith("H76"))
    meta = json.loads((RUST / "OUTPUT.meta.json").read_text(encoding="utf-8"))
    status_of = {r["id"]: r["status"] for r in rows}
    crow = []
    for hid, principle, what in CERTIFIED:
        res = json.loads((AR / "results" / f"{hid}.json").read_text(encoding="utf-8"))
        run = res["run"]
        if not (run.get("ok") and run["controls_failed"] == run["controls_total"] and status_of[hid] == "keep"):
            raise SystemExit(f"{hid}: the run is not ok, a control did not fail, or the status is not keep")
        crow.append(f"{hid} & {principle} & {what} & {run['cases']} & {run['controls_failed']} of "
                    f"{run['controls_total']} & {run['seconds']} \\\\")
    prow = [
        f"\\lean{{catalan\\_involution.py}} & 3 & the Catalan involution solves the law; $d_3 = -1$ "
        f"& exact, modulo $u^{{30}}$ & {len(catalan['controls_that_must_fail'])} of "
        f"{len(catalan['controls_that_must_fail'])} \\\\",
        f"\\lean{{involution\\_tower.py}} & 3 & the tower of even coefficients & exact, to degree {tower['nmax']} "
        f"& -- \\\\",
        f"\\lean{{explore\\_mordell5.py}} & 1 & an exact formula for $\\psi_1$ (X) & floating, {len(explore)} points "
        f"& -- \\\\",
        f"Rust, \\lean{{elenchus\\_checks}} & 4, 5 & sums of squares of Loeschian numbers & exact sieve, "
        f"$n \\le 10^{{{len(loesch['range'].split('<= ')[-1]) - 1}}}$ & {loesch['controls_failed']} of "
        f"{loesch['controls_total']} \\\\",
    ]

    # --- CI run and cross-family reading -------------------------------------------------------------------
    ci_path, v_path = HERE / "ci_run.json", HERE / "verification.json"
    ci = json.loads(ci_path.read_text(encoding="utf-8")) if ci_path.is_file() else None
    ver = json.loads(v_path.read_text(encoding="utf-8")) if v_path.is_file() else None
    if ci is not None:
        if ci["conclusion"] != "success" or len(ci["pass_lines"]) != len(AUDITS):
            raise SystemExit(f"ci_run.json: the run did not succeed or the {len(AUDITS)} PASS lines are missing")
        paths = [M + f"{m}.lean" for m in modules] + [M + f for _, a, led in AUDITS.values() for f in (a, led)]
        paths.append(str(WORKFLOW.relative_to(REPO)))
        # the files the run checked must be those of the tree this text is built from (working tree included)
        if subprocess.run(["git", "-C", str(REPO), "diff", "--quiet", ci["commit"], "--", *paths]).returncode != 0:
            raise SystemExit(f"a Lean file, a ledger or the workflow differs from commit {ci['commit'][:7]} of the run")
        for line, (name, entries) in zip(ci["pass_lines"], ledgers.items()):
            if not line.startswith(f"PASS: {len(entries)} entries, identical to the ledger"):
                raise SystemExit(f"ci_run.json: {line!r} does not match {name}")
        counts_ci = [re.match(r"PASS: (\d+) entries", x).group(1) for x in ci["pass_lines"]]
        ci_sentence = (f"The workflow \\lean{{lean-autoresearch}} ran on a GitHub-hosted runner on commit "
                       f"\\lean{{{ci['commit'][:7]}}} (run {ci['run']}, event \\lean{{{tex(ci['event'])}}}, "
                       f"{tex(day(ci['started'][:10]))}): conclusion \\lean{{{tex(ci['conclusion'])}}} in "
                       f"{tex(ci['duration'])}, {ci['build_lines']} lines \\lean{{Build completed successfully}} in "
                       f"its log, and {len(ci['pass_lines'])} lines \\lean{{PASS}}, one per ledger, with "
                       + ", ".join(counts_ci[:-1]) + f" and {counts_ci[-1]} entries, each identical to its ledger "
                       "and using no axiom other than \\lean{propext}, \\lean{Classical.choice} and "
                       "\\lean{Quot.sound}.")
    else:
        ci_sentence = "It has not yet run on a hosted runner for the commit this text was built from."
    if ver is not None:
        # the commit the reading names, against the commit this text is built from (files outside this folder)
        outside = ["--", ".", f":(exclude){HERE.relative_to(REPO).as_posix()}"]
        if git("rev-parse", ver["commit"]) == head:
            rel = ""
        elif subprocess.run(["git", "-C", str(REPO), "diff", "--quiet", ver["commit"], head, *outside],
                            check=False).returncode == 0:
            rel = (f" (the files outside this folder are the same at commit \\lean{{{head[:7]}}}, from which this "
                   "text is built)")
        else:
            rel = (f" (this text is built from commit \\lean{{{head[:7]}}}, where files outside this folder differ: "
                   "the reading does not cover the difference)")
        v_sentence = (f"On {tex(day(ver['date'], full=True))} a model of another family ({tex(ver['model'])}, through "
                      "the \\lean{agy} command line, on the producer's workstation, in an isolated worktree) read "
                      f"{tex(ver['text_state'])}, with the files it quotes, at commit "
                      f"\\lean{{{tex(ver['commit'][:7])}}}{rel}: "
                      f"verdict \\textbf{{{tex(ver['verdict'])}}}, {len(ver['findings'])} findings. "
                      "Table~\\ref{tab:v2} lists them with what was done."
                      + (f" {tex(ver['earlier'])}" if ver.get("earlier") else "")
                      + (f" {tex(ver['second_look'])}" if ver.get("second_look") else
                         "" if ver.get("reread_after_corrections") else
                         " The corrections made after that reading have not been read again by that model.")
                      + (f" {tex(ver['final_look'])}" if ver.get("final_look") else ""))
        vrows = [f"{tex(f['level'])} & {tex_with_code(f['finding'])} & {tex_with_code(f['action'])} \\\\ "
                 "\\addlinespace[1mm]" for f in ver["findings"]] or ["-- & no finding & -- \\\\"]
        v_not = [tex_with_code(x) for x in ver["not_covered"]]
    else:
        v_sentence = ("\\textbf{No second model family has read this text yet.} A reading by a model of another "
                      "family is owed before any publication.")
        vrows, v_not = ["-- & not read yet & -- \\\\"], []

    r5 = json.loads((AR / "verification" / "round5" / "verification.json").read_text(encoding="utf-8"))
    r5_v2 = next(c for c in r5["checks"] if c["check"] == "Cross-family verification (V2)")
    facts = {
        "RFiveCommit": r5["reviewed_commit"], "RFiveVerdict": r5_v2["result"],
        "PaperDate": paper["paper_date"], "PaperVersion": paper["paper_version"], "PaperDOI": paper["doi"], "PaperDOINote": paper.get("doi_note", ""), "TreeState": tree,
        "BaseCommit": head[:7],
        "ToolchainMain": "Lean " + (REPO / "dualscale/lean/lean-toolchain").read_text().strip().split(":")[-1],
        "ToolchainNiemeier": "Lean " + (REPO / "dualscale/lean-niemeier/lean-toolchain").read_text().strip().split(":")[-1],
        "NHyp": len(rows), "NKeep": counts["keep"], "NKnown": counts["known"], "NFalse": counts["false"],
        "NDiscard": counts["discard"], "NRounds": len(rounds), "NCorr": len(reg.CORRECTIONS),
        "NCorrNew": sum(1 for v in reg.CORRECTIONS.values() if v[1].startswith("H")),
        "NCorrNone": sum(1 for v in reg.CORRECTIONS.values() if v[2] == "no correction"),
        "NIndex": len(stats["all"]), "NRestated": len(stats["restated"]), "NNew": len(stats["new"]),
        "NNewMutants": len(stats["new_mutants"]), "NOldMutants": len(OLD_MUTANTS),
        "NModulesCI": len(modules), "NLedgerFive": len(ledgers["ROUND5_AXIOMS.txt"]),
        "NLedgerEight": len(ledgers["ROUND8_AXIOMS.txt"]), "NLedgerOpen": len(ledgers["OPEN_ITEMS_AXIOMS.txt"]),
        "NLedgerJournal": len(ledgers["JOURNAL_V1_AXIOMS.txt"]),
        "NLedgerSphere": len(ledgers["SPHERICAL_DESIGN_AXIOMS.txt"]),
        "NLedgerKernels": len(ledgers["ROUND9_KERNELS_AXIOMS.txt"]),
        "NLedgerEEight": len(ledgers["E8_SPHERICAL_DESIGN_AXIOMS.txt"]),
        "NLedgerHFF": len(ledgers["H45_COMPLETE_AXIOMS.txt"]),
        "NLedgers": {2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven", 8: "eight"}[len(ledgers)], "NLedgerCI": sum(len(v) for v in ledgers.values()),
        "NNiemeier": len(niemeier),
        "CatalanCoeffs": ", ".join(str(x) for x in catalan["D_coefficients"]),
        "TowerMax": tower["nmax"], "ExplorePoints": len(explore),
        "OonePoints": ", ".join(o1_points), "OoneCount": len(o1_points),
        "OoneBound": f"{o1_mant:.1f}\\cdot 10^{{{o1_exp}}}", "ExploreGap": f"{max(abs(x) for x in explore):.1e}",
        "RustWall": f"{round(float(meta['wall_seconds']))}", "RustChecks": len(rchecks),
        "RustIds": " and ".join(", ".join(ids).rsplit(", ", 1)) if (ids := sorted({h for r in rchecks
                                                                              for h in re.findall(r"H\d\d", r["check"])}))
        else "",
        "CISentence": ci_sentence, "VSentence": v_sentence,
    }
    raw = ({"CatalanCoeffs", "CISentence", "VSentence", "TreeState", "OoneBound"} | set(nine_facts) | set(ten_facts)
           | set(thirteen_facts))
    groups = [set(nine_facts), set(ten_facts), set(thirteen_facts), set(facts)]
    if sum(len(g) for g in groups) != len(set().union(*groups)):
        raise SystemExit("a macro of round 9, 10 or 13 has the name of another macro")
    facts.update(nine_facts)
    facts.update(ten_facts)
    facts.update(thirteen_facts)
    (GEN / "facts.tex").write_text("".join(f"\\newcommand{{\\{k}}}{{{v if k in raw else tex(v)}}}\n"
                                           for k, v in facts.items()), encoding="utf-8")
    tables = (macro("RoundRows", rrows) + macro("LeanCIRows", lrows) + macro("NiemeierRows", nrows)
              + macro("CertifiedRows", crow) + macro("ProgramRows", prow) + macro("VRows", vrows)
              + macro("VNotCovered", [f"\\item {x}" for x in v_not] or ["\\item the whole text"])
              + macro("RoundNineRows", nine_rows) + macro("RoundTenRows", ten_rows)
              + macro("RoundThirteenRows", thirteen_rows))
    (GEN / "tables.tex").write_text(tables, encoding="utf-8")

    # --- names in main.tex ---------------------------------------------------------------------------------
    source = paper_source()
    missing = []
    for raw_name in sorted(set(re.findall(r"\\lean\{([^}]*)\}", source))):
        name = raw_name.replace("\\_", "_")
        if re.fullmatch(r"[A-Za-z_][A-Za-z0-9_']*(?:\.[A-Za-z_][A-Za-z0-9_']*)*", name) \
                and not re.fullmatch(r"[0-9a-f]{7,40}", name) \
                and not name.endswith((".lean", ".py", ".txt", ".md", ".json", ".yml")) and name not in NOT_LEAN:
            if not declared(sources, name):
                missing.append(name)
    if missing:
        raise SystemExit(f"names set in code font in main.tex that no Lean source declares: {missing}")
    for name in stats["new_mutants"] + OLD_MUTANTS + ["cubic_matrix_third_mutant", "even_c_mutant"]:
        if not statement_is_negation(sources, name):
            raise SystemExit(f"mutant {name}: not found, or its statement is not a negation")
    keys = sorted({k.strip() for grp in re.findall(r"\\cite[pt]?\{([^}]+)\}", source) for k in grp.split(",")})
    bib = BIB.read_text(encoding="utf-8")
    (GEN / "refs.bib").write_text("\n\n".join(bib_entry(bib, k) for k in keys) + "\n", encoding="utf-8")
    return {"facts": {k: facts[k] for k in ("PaperVersion", "TreeState", "NHyp", "NIndex", "NModulesCI", "NLedgerCI")},
            "cite_keys": keys, "ci_run": ci is not None, "cross_family_reading": ver is not None}


# words set in code font in main.tex that are not Lean declarations (programs, tools, workflows, folders)
NOT_LEAN: set[str] = {"agy", "lake", "leanchecker", "elenchus_checks", "lean_autoresearch", "lean_niemeier",
                      "check_axioms", "sorry", "admit", "native_decide", "axiom", "Prop", "AtMost", "Mathlib",
                      "lean-autoresearch", "lean-niemeier", "Build completed successfully", "fresh", "Veridials",
                      "propext", "Quot.sound", "Classical.choice", "Lake", "DualScale",
                      # variables and Mathlib names in the explanation of the boxes, and the namespace of the index
                      "K", "S", "X", "subst", "DualScale.Elenchus.Autoresearch.Principles",
                      # tactics named in the rama-check paragraphs (tactics, not declarations)
                      "omega", "decide", "ring"}


def check_source(text: str | None = None) -> list[str]:
    """The proof-completeness rule: every theorem, proposition, lemma or corollary is followed by its own proof
    environment, before the next statement; a proof that follows no statement is an error too. LaTeX comments are
    removed first, so a commented-out proof does not count."""
    source = paper_source() if text is None else text
    errors: list[str] = []
    body = re.sub(r"(?<!\\)%.*", "", source)
    n_stmt = n_proof = 0
    open_stmt: str | None = None
    for m in re.finditer(r"\\begin\{(theorem|proposition|lemma|corollary|proof)\}", body):
        line = body.count("\n", 0, m.start()) + 1
        if m.group(1) == "proof":
            n_proof += 1
            if open_stmt is None:
                errors.append(f"line {line}: a proof environment that follows no statement")
            open_stmt = None
        else:
            n_stmt += 1
            if open_stmt is not None:
                errors.append(f"MISSING_PROOF: the statement of {open_stmt} has no proof before line {line}")
            open_stmt = f"line {line}"
    if open_stmt is not None:
        errors.append(f"MISSING_PROOF: the statement of {open_stmt} has no proof")
    for word in ("TODO", "FIXME", "XXX"):
        if word in source:
            errors.append(f"marker {word} left in main.tex")
    print(f"source check: {n_stmt} statements, {n_proof} proofs, {len(errors)} error(s)")
    return errors


def compile_pdf() -> list[str]:
    errors: list[str] = []
    xe = ["xelatex", "-interaction=nonstopmode", "-halt-on-error", "main.tex"]
    if (HERE / "main.aux").is_file():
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
