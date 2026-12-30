#!/usr/bin/env python3
"""Build the book of the journey, « De τ aux designs » (docs/book/parcours, in French, XeLaTeX).

Everything under generated/ is written by this script from files of the repository:

* the Lean statements are cut out of the Lean sources by the name of the declaration (no statement is typed
  in a chapter);
* the counts (modules, entries of the ledgers, exact rows, mutants) are read from the output files of the three
  evidence folders, and the tables (the first values of tau, the 23 root systems, the first coefficients of
  the three mock theta functions) from the same files;
* the bibliography is the file given by --bib (default: dualscale/refs/bib/dualscale.bib) plus parcours.bib;
* the facts of the chapter on H161 are read from results/H161.json and from a run of
  hypothesis_h161/check_proof.py (which must exit 0);
* the appendix of the established hypotheses is cut out of the register (REGISTER.md): the kept ones by level
  of evidence, the known ones; a register whose layout is not the expected one stops the build.

usage:  python3 -I docs/book/parcours/build_book.py --root . [--bib FILE] [--register FILE] [--draft] [--no-pdf]

--draft accepts output files that are missing or not complete (the fact is then printed as "??") and the
placeholder REPLACE_ in a chapter; a draft says "BROUILLON" on its title page.

Exit code 0 only if: every statement was found exactly once; every name given to \\lean{...} in a chapter is a
declaration of one of the Lean files listed in SOURCES; every theorem, proposition and lemma of the text is
followed by its Lean statement and a proof; every \\cite key is in a bibliography file; no evidence folder
reports a step, an exact row or a mutant that is not as expected; no chapter holds REPLACE_; XeLaTeX ends
without error, without a missing character and without an undefined reference.
"""
from __future__ import annotations

import argparse
import datetime
import hashlib
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
GEN = HERE / "generated"

LEAN = "dualscale/lean/DualScale/Elenchus/Autoresearch"
NIEM = "dualscale/lean-niemeier/Niemeier"
EVID = "docs/elenchus/autoresearch"

# Lean files whose declarations may be named in the text.
SOURCES: list[str] = [
    f"{LEAN}/TauCongruences.lean",
    f"{LEAN}/Tau691.lean",
    f"{LEAN}/Tau691Unconditional.lean",
    f"{NIEM}/Bridge.lean",
    f"{NIEM}/Rootful.lean",
    f"{NIEM}/RootSystems.lean",
    f"{NIEM}/RootDesign.lean",
    f"{NIEM}/RootDesignSpherical.lean",
    f"{LEAN}/SphericalDesign.lean",
    f"{LEAN}/A2SphericalDesign.lean",
    f"{LEAN}/SphericalDesignSeven.lean",
    f"{LEAN}/E8SphericalDesign.lean",
    f"{LEAN}/H45.lean",
    f"{LEAN}/H45Complete.lean",
]

# key (letters only), file, declaration.  \enlean{key} prints the statement and where it is.
STATEMENTS: list[tuple[str, str, str]] = [
    ("tauSeries", f"{LEAN}/TauCongruences.lean", "tauSeries"),
    ("tau", f"{LEAN}/TauCongruences.lean", "tau"),
    ("tauProduit", f"{LEAN}/TauCongruences.lean", "tauSeries_eq_tprod"),
    ("ramanujan", f"{LEAN}/Tau691Unconditional.lean", "ramanujan_tau_691"),
    ("pont", f"{NIEM}/Bridge.lean", "int_representationNumber"),
    ("pontDivise", f"{NIEM}/Bridge.lean", "int_sub_dvd"),
    ("leechDivise", f"{NIEM}/Bridge.lean", "leech_dvd"),
    ("leechQuatre", f"{NIEM}/Bridge.lean", "leech_four"),
    ("niemeierTheta", f"{NIEM}/Rootful.lean", "niemeier_eq_leech_add"),
    ("niemeierCouches", f"{NIEM}/Rootful.lean", "niemeier_representationNumber"),
    ("enumeration", f"{NIEM}/RootSystems.lean", "components_iff"),
    ("formeRacines", f"{NIEM}/RootDesign.lean", "card_mul_rootForm"),
    ("reseauRacines", f"{NIEM}/RootDesign.lean", "rank_mul_rootSum_rootLattice"),
    ("sommeIff", f"{NIEM}/RootDesign.lean", "rootSum_sumRootLattice_iff"),
    ("sommeRangee", f"{NIEM}/RootDesign.lean", "rootSum_sumRootLattice_iff_row"),
    ("sommeNiemeier", f"{NIEM}/RootDesign.lean", "rootSum_lattice"),
    ("tauSomme", f"{NIEM}/RootDesign.lean", "tau_mul_rootSum_lattice"),
    ("polyFun", f"{LEAN}/SphericalDesign.lean", "polyFun"),
    ("design", f"{LEAN}/SphericalDesign.lean", "IsSphericalDesign"),
    ("critereTrois", f"{LEAN}/SphericalDesign.lean", "isSphericalDesign_three_of_moments"),
    ("racinesUnite", f"{NIEM}/RootDesignSpherical.lean", "unitRoots"),
    ("forceTrois", f"{NIEM}/RootDesignSpherical.lean", "isSphericalDesign_three_unitRoots"),
    ("pasQuatre", f"{NIEM}/RootDesignSpherical.lean", "not_isSphericalDesign_four_unitRoots"),
    ("niemeierIff", f"{NIEM}/RootDesignSpherical.lean", "niemeier_isSphericalDesign_iff"),
    ("existe", f"{NIEM}/RootDesignSpherical.lean", "niemeier_exists_design"),
    ("fil", f"{NIEM}/RootDesignSpherical.lean", "tau_to_root_design"),
    ("hexagone", f"{LEAN}/A2SphericalDesign.lean", "isSphericalDesign_hexagon_iff"),
    ("adeuxk", f"{LEAN}/A2SphericalDesign.lean", "isSphericalDesign_unitRoots_iff"),
    ("critereSept", f"{LEAN}/SphericalDesignSeven.lean", "isSphericalDesign_seven_iff_of_symmetric"),
    ("ehuitCard", f"{LEAN}/E8SphericalDesign.lean", "card_unitRoots"),
    ("ehuitDeux", f"{LEAN}/E8SphericalDesign.lean", "sum_unitRoots_sq"),
    ("ehuitQuatre", f"{LEAN}/E8SphericalDesign.lean", "sum_unitRoots_pow_four"),
    ("ehuitSix", f"{LEAN}/E8SphericalDesign.lean", "sum_unitRoots_pow_six"),
    ("ehuitIff", f"{LEAN}/E8SphericalDesign.lean", "isSphericalDesign_unitRoots_iff"),
    ("ehuitRacines", f"{LEAN}/E8SphericalDesign.lean", "mem_rootsDoubled_iff"),
    ("ehuitGram", f"{LEAN}/E8SphericalDesign.lean", "gram_simpleRoots"),
    ("mockTermes", f"{LEAN}/H45.lean", "T0"),
    ("mockCoefficients", f"{LEAN}/H45.lean", "a0"),
    ("mockUn", f"{LEAN}/H45Complete.lean", "a1_sub_a0"),
    ("mockDeux", f"{LEAN}/H45Complete.lean", "a2_sub_a1"),
    ("mock", f"{LEAN}/H45Complete.lean", "h45_complete"),
]

KINDS = r"(?:theorem|lemma|def|noncomputable def|abbrev|structure|instance)"
DEF_KINDS = r"(?:def|noncomputable def|abbrev|structure)"
MONTHS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre",
          "novembre", "décembre"]
UNKNOWN = "??"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_jsonl(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def statement(path: Path, name: str) -> tuple[str, int]:
    """The declaration `name` of a Lean file, without its docstring and without its proof, and its line.

    A theorem or lemma is copied up to the `:=` that opens its proof (written here as `:= …`); a definition is
    copied whole, up to the first empty line.  The declaration must occur exactly once.
    """
    lines = path.read_text(encoding="utf-8").split("\n")
    pat = re.compile(r"^(?:private |protected )?" + KINDS + r" " + re.escape(name) + r"(?![\w.'])")
    hits = [i for i, line in enumerate(lines) if pat.match(line)]
    if len(hits) != 1:
        raise ValueError(f"{path.name}: {len(hits)} declarations named {name}")
    first = hits[0]
    is_def = bool(re.match(r"^(?:private |protected )?" + DEF_KINDS + r" ", lines[first]))
    out: list[str] = []
    for k in range(first, len(lines)):
        line = lines[k]
        if k > first and line.strip() == "":
            break
        if not is_def:
            stripped = line.rstrip()
            if stripped.endswith(":= by") or stripped.endswith(":="):
                out.append(stripped[: stripped.rindex(":=")].rstrip() + " := …")
                break
            m = re.search(r"\s:=\s", line)
            if m and k > first and not line.startswith("    "):
                out.append(line[: m.start()].rstrip() + " := …")
                break
            if m and k == first:
                out.append(line[: m.start()].rstrip() + " := …")
                break
        out.append(line.rstrip())
    else:
        raise ValueError(f"{path.name}: the declaration {name} has no end")
    if not is_def and not out[-1].endswith(":= …"):
        raise ValueError(f"{path.name}: no `:=` found for {name}")
    return "\n".join(out), first + 1


def declarations(path: Path) -> set[str]:
    """The names declared in a Lean file, as written after the keyword (no namespace added)."""
    pat = re.compile(r"^(?:private |protected )?" + KINDS + r" ([^\s:({\[]+)")
    names: set[str] = set()
    for line in path.read_text(encoding="utf-8").split("\n"):
        m = pat.match(line)
        if m:
            names.add(m.group(1))
    return names


def tex(text: object) -> str:
    """Escape a value for running text."""
    s = str(text)
    for a, b in (("\\", r"\textbackslash{}"), ("&", r"\&"), ("%", r"\%"), ("#", r"\#"), ("_", r"\_"),
                 ("{", r"\{"), ("}", r"\}"), ("^", r"\^{}"), ("~", r"\~{}"), ("$", r"\$")):
        s = s.replace(a, b)
    return s


def number(n: object) -> str:
    """An integer with thin spaces between groups of three digits (French use), or the text unchanged."""
    if isinstance(n, bool) or not isinstance(n, int):
        return tex(n)
    s = f"{abs(n):,}".replace(",", r"\,")
    return ("−" if n < 0 else "") + s


def root_system_tex(row: str) -> str:
    """`A5 A5 A5 A5 D4` -> `A_{5}^{4}D_{4}` (math mode)."""
    parts: list[tuple[str, int]] = []
    for token in row.split():
        if parts and parts[-1][0] == token:
            parts[-1] = (token, parts[-1][1] + 1)
        else:
            parts.append((token, 1))
    out = ""
    for token, mult in parts:
        m = re.fullmatch(r"([ADE])(\d+)", token)
        if not m:
            raise ValueError(f"not a component: {token}")
        out += f"{m.group(1)}_{{{m.group(2)}}}" + (f"^{{{mult}}}" if mult > 1 else "")
    return "$" + out + "$"


class Facts:
    """The macros of generated/facts.tex, with the list of what could not be read."""

    def __init__(self, draft: bool) -> None:
        self.draft = draft
        self.values: dict[str, str] = {}
        self.problems: list[str] = []

    def put(self, name: str, value: object) -> None:
        if not re.fullmatch(r"[A-Za-z]+", name):
            raise ValueError(f"not a macro name: {name}")
        if name in self.values:
            raise ValueError(f"macro defined twice: {name}")
        self.values[name] = value if isinstance(value, str) and value.startswith("\\") else number(value)

    def raw(self, name: str, value: str) -> None:
        if name in self.values:
            raise ValueError(f"macro defined twice: {name}")
        self.values[name] = value

    def missing(self, names: list[str], why: str) -> None:
        self.problems.append(why)
        for name in names:
            if name not in self.values:
                self.values[name] = UNKNOWN

    def write(self, path: Path) -> None:
        rows = ["% Written by build_book.py. Do not edit."]
        rows += [f"\\newcommand{{\\{k}}}{{{v}}}" for k, v in sorted(self.values.items())]
        path.write_text("\n".join(rows) + "\n", encoding="utf-8")


def step(rows: list[dict], name: str) -> dict:
    found = [r for r in rows if r.get("step") == name]
    if len(found) != 1:
        raise KeyError(f"{len(found)} steps named {name}")
    return found[0]


def mutant_counts(rows: list[dict]) -> tuple[int, int, int, int, int]:
    """(changed copies, of which refused as expected, unchanged copies, of which accepted, refusals by time limit)."""
    changed = [m for m in rows if m["expected"] == "fail"]
    same = [m for m in rows if m["expected"] == "ok"]
    limit = [m for m in changed if "timeout" in (m.get("first_error") or "")]
    return (len(changed), sum(1 for m in changed if m.get("as_expected")), len(same),
            sum(1 for m in same if m.get("as_expected")), len(limit))


def folder_facts(facts: Facts, root: Path, folder: str, prefix: str, steps_file: str, exact_file: str,
                 listed_mutants: int | None) -> None:
    """Counts of one evidence folder: steps, ledger, exact rows, mutants."""
    out = root / EVID / folder / "outputs"
    names_steps = [prefix + s for s in ("Etapes", "Modules", "Entrees", "SansAxiome", "Rejeux")]
    try:
        rows = read_jsonl(out / steps_file)
        bad = [r["step"] for r in rows if not r.get("as_expected")]
        if bad:
            facts.problems.append(f"{folder}: steps not as expected: {', '.join(bad)}")
        if "sources_unchanged" not in [r["step"] for r in rows]:
            raise KeyError("the run did not reach its last step")
        audit = step(rows, "audit_lean")
        if audit["entries_with_another_axiom"] != 0:
            facts.problems.append(f"{folder}: an entry with a non-standard axiom")
        facts.put(prefix + "Etapes", len(rows))
        facts.put(prefix + "Modules", sum(1 for r in rows if r["step"].startswith("build_")))
        facts.put(prefix + "Entrees", audit["entries"])
        facts.put(prefix + "SansAxiome", audit["entries_with_no_axiom"])
        facts.put(prefix + "Rejeux", sum(1 for r in rows if r["step"].startswith("replay_")))
    except (OSError, KeyError, ValueError) as err:
        facts.missing(names_steps, f"{folder}: {steps_file}: {err}")
    names_exact = [prefix + s for s in ("Exact", "ExactControles")]
    try:
        rows = read_jsonl(out / exact_file)
        summary = [r for r in rows if r.get("summary")]
        if len(summary) != 1 or summary[0]["not_as_expected"] != 0:
            facts.problems.append(f"{folder}: exact rows not as expected")
        if any(not r.get("as_expected") for r in rows if not r.get("summary")):
            facts.problems.append(f"{folder}: an exact row is not as expected")
        facts.put(prefix + "Exact", summary[0]["rows"])
        facts.put(prefix + "ExactControles", summary[0]["controls"])
    except (OSError, KeyError, ValueError, IndexError) as err:
        facts.missing(names_exact, f"{folder}: {exact_file}: {err}")
    names_mutants = [prefix + s for s in ("Mutants", "MutantsRefuses", "Temoins", "TemoinsAcceptes", "Limite")]
    try:
        rows = read_jsonl(out / "mutants_output.jsonl")
        if listed_mutants is not None and len(rows) != listed_mutants:
            raise ValueError(f"{len(rows)} rows, {listed_mutants} mutants listed in mutants.py")
        changed, refused, same, accepted, limit = mutant_counts(rows)
        if refused != changed or accepted != same:
            facts.problems.append(f"{folder}: a mutant is not as expected")
        for name, value in zip(names_mutants, (changed, refused, same, accepted, limit)):
            facts.put(name, value)
    except (OSError, KeyError, ValueError) as err:
        facts.missing(names_mutants, f"{folder}: mutants_output.jsonl: {err}")


def listed_mutants(root: Path, folder: str) -> int | None:
    """The number of rows of the list MUTANTS of the folder's mutants.py, read without running it."""
    text = (root / EVID / folder / "mutants.py").read_text(encoding="utf-8")
    m = re.search(r"^MUTANTS[^\n=]*=\s*\[\n(.*?)^\]", text, re.S | re.M)
    if not m:
        return None
    return len(re.findall(r"^    \(\s*\"", m.group(1), re.M))


def dissection_facts(facts: Facts, root: Path) -> list[str]:
    """Facts of chapter c09c, from results/H161.json and from a run of hypothesis_h161/check_proof.py."""
    problems: list[str] = []
    names = ["DissectionStatut", "DissectionSerieU", "DissectionCoefficients", "DissectionTemoins"]
    try:
        d = json.loads((root / EVID / "results" / "H161.json").read_text(encoding="utf-8"))
        run = d["run"]
        if run.get("ok") is not True or run["controls_failed"] != run["controls_total"]:
            raise ValueError("the run is not ok or a control did not fail")
        if not all(d["run_detail"]["equal to x^2999"].values()):
            raise ValueError("a closed form does not hold")
        m = re.fullmatch(r"u = H/G to q\^(\d+); components to x\^(\d+)", run["range"])
        if not m:
            raise ValueError(f"range not understood: {run['range']}")
        facts.raw("DissectionStatut", "\\code{" + tex(d["status"]) + "}")
        facts.put("DissectionSerieU", int(m.group(1)) + 1)
        facts.put("DissectionCoefficients", int(m.group(2)) + 1)
        facts.put("DissectionTemoins", run["controls_total"])
    except (OSError, KeyError, ValueError, TypeError, AttributeError) as err:
        problems.append(f"H161: results/H161.json: {err}")
        facts.missing(names, "see above")
    names = ["DissectionVerifs", "DissectionControlesPreuve", "DissectionTermesMoinsUn"]
    checker = root / EVID / "hypothesis_h161" / "check_proof.py"
    try:
        run = subprocess.run([sys.executable, "-I", str(checker)], capture_output=True, text=True, check=False,
                             timeout=300)
        out = json.loads(run.stdout[run.stdout.index("{"): run.stdout.rindex("}") + 1])
        if run.returncode != 0 or out.get("ok") is not True or out.get("failed"):
            raise ValueError(f"exit code {run.returncode}, failed: {out.get('failed')}")
        facts.put("DissectionVerifs", out["checks"])
        facts.put("DissectionControlesPreuve", out["controls"])
        facts.put("DissectionTermesMoinsUn", out["series_terms"] - 1)
    except (OSError, ValueError, KeyError, subprocess.TimeoutExpired) as err:
        problems.append(f"H161: check_proof.py: {err}")
        facts.missing(names, "see above")
    return problems


def register_tables(text: str) -> tuple[list[tuple[str, str, list[str]]], dict[str, list[str]], dict[str, int]]:
    """The rows of REGISTER.md.

    Returns the kept rows of section 1 as (level letter, level description, cells), the rows of status `known`
    of section 2 by id, and the counts of the line ``**N hypotheses**: ...``.  Raises ValueError when the layout
    is not the one expected (a level whose count disagrees with its rows, a row with another number of cells).
    """
    m = re.search(r"\*\*(\d+) hypotheses\*\*: ((?:\d+ `\w+`(?:, )?)+)", text)
    if not m:
        raise ValueError("no line of counts")
    counts = {s: int(n) for n, s in re.findall(r"(\d+) `(\w+)`", m.group(2))}
    kept: list[tuple[str, str, list[str]]] = []
    known: dict[str, list[str]] = {}
    section, level, declared = "", None, {}
    for line in text.splitlines():
        if line.startswith("## "):
            section = line[3:].split(".")[0].strip()
        elif line.startswith("### Level "):
            lm = re.fullmatch(r"### Level (\w+): (.*) \((\d+)\)", line.strip())
            if not lm:
                raise ValueError(f"level heading not understood: {line[:60]}")
            level = (lm.group(1), lm.group(2))
            declared[lm.group(1)] = int(lm.group(3))
        elif line.startswith("| H") and section in ("1", "2"):
            cells = [c.strip() for c in line.strip()[1:-1].split("|")]
            if len(cells) != 6:
                raise ValueError(f"{len(cells)} cells in the row {cells[0]}")
            if section == "1":
                if level is None:
                    raise ValueError(f"row {cells[0]} before any level")
                kept.append((level[0], level[1], cells))
            elif section == "2" and cells[1] == "`known`":
                known[cells[0]] = cells
    for lev, n in declared.items():
        if sum(1 for k in kept if k[0] == lev) != n:
            raise ValueError(f"level {lev}: {n} declared")
    if len(kept) != counts.get("keep") or len(known) != counts.get("known"):
        raise ValueError(f"{len(kept)} kept and {len(known)} known rows, the counts say {counts}")
    return kept, known, counts


def register_text(cell: str) -> str:
    """A cell of the register, for the book: backticks removed, escaped for LaTeX; long file names may break
    after '/', after '_' and inside CamelCase names (otherwise they run past narrow table columns)."""
    out = tex(cell.replace("`", "").replace("∣", "|"))
    out = out.replace("/", "/\\allowbreak{}").replace("\\_", "\\_\\allowbreak{}")
    return re.sub(r"(?<=[a-z0-9])(?=[A-Z][a-z])", r"\\allowbreak{}", out)


def register_annex(facts: Facts, root: Path, register: Path) -> list[str]:
    """Write generated/table_registre.tex: the kept hypotheses (proved in Lean, proved on paper, computed) and
    the known ones, as the register states them.  A kept hypothesis is "proved on paper" when its folder
    hypothesis_hNNN/ holds a PROOF.md or when the note of the register says the argument is written."""
    names = ["AnnexeLean", "AnnexePapier", "AnnexeCalcul", "AnnexeConnues"]
    try:
        kept, known, _ = register_tables(register.read_text(encoding="utf-8"))
    except (OSError, ValueError) as err:
        facts.missing(names, "see above")
        (GEN / "table_registre.tex").write_text("??\n", encoding="utf-8")
        return [f"register: annex: {err}"]
    key = lambda h: int(h[1:])  # noqa: E731
    lean, paper, computed = [], [], []
    for lev, desc, cells in kept:
        hid, note = cells[0], cells[4]
        has_proof = (root / EVID / f"hypothesis_{hid.lower()}" / "PROOF.md").exists()
        if lev == "L":
            lean.append(cells)
        elif has_proof or re.search(r"\bwritten\b", note) or (lev not in ("C", "F") and re.search(r"written|paper", desc)):
            paper.append(cells + [("preuve écrite (PROOF.md)" if has_proof else "argument écrit")])
        else:
            computed.append(cells + [{"C": "calcul certifié", "F": "vérification finie"}.get(lev, tex(desc))])
    col = ">{\\raggedright\\arraybackslash\\hspace{0pt}}p"

    def table(rows: list[str], spec: str, head: str) -> list[str]:
        return (["{\\footnotesize\\setlength{\\tabcolsep}{3pt}\\begin{longtable}{@{}" + spec + "@{}}",
                 "\\toprule " + head + " \\\\ \\midrule \\endhead", "\\bottomrule \\endfoot"]
                + rows + ["\\end{longtable}}"])

    out = ["% Written by build_book.py from the register. Do not edit."]
    out.append("\\section{Démontrées en Lean (niveau L), non trouvées dans les sources}")
    out += table([f"{c[0]} & {c[2]} & {register_text(c[3])} & {register_text(c[4])} & {register_text(c[5])} \\\\"
                  for c in sorted(lean, key=lambda c: key(c[0]))],
                 f"l r {col}{{0.25\\textwidth}} {col}{{0.36\\textwidth}} {col}{{0.17\\textwidth}}",
                 "id & tour & énoncé en bref & ce qui est établi & fichiers Lean")
    out.append("\\section{Démontrées sur le papier, en tout ou en partie, non trouvées dans les sources}")
    out += table([f"{c[0]} & {c[2]} & {register_text(c[3])} & {register_text(c[4])} & {tex(c[6])} \\\\"
                  for c in sorted(paper, key=lambda c: key(c[0]))],
                 f"l r {col}{{0.28\\textwidth}} {col}{{0.37\\textwidth}} {col}{{0.13\\textwidth}}",
                 "id & tour & énoncé en bref & ce qui est établi & preuve")
    out.append("\\section{Établies par le calcul seulement, non trouvées dans les sources}")
    out += table([f"{c[0]} & {c[2]} & {register_text(c[3])} & {register_text(c[4])} & {c[6]} \\\\"
                  for c in sorted(computed, key=lambda c: key(c[0]))],
                 f"l r {col}{{0.28\\textwidth}} {col}{{0.37\\textwidth}} {col}{{0.13\\textwidth}}",
                 "id & tour & énoncé en bref & ce qui est établi & nature")
    out.append("\\section{Connues : retrouvées dans la littérature}")
    out += table([f"{c[0]} & {c[3]} & {register_text(c[4])} & {register_text(c[5])} \\\\"
                  for c in sorted(known.values(), key=lambda c: key(c[0]))],
                 f"l r {col}{{0.62\\textwidth}} {col}{{0.18\\textwidth}}",
                 "id & tour & énoncé en bref & fichiers Lean")
    (GEN / "table_registre.tex").write_text("\n".join(out) + "\n", encoding="utf-8")
    for name, value in zip(names, (len(lean), len(paper), len(computed), len(known))):
        facts.put(name, value)
    return []


def generate(root: Path, bib: Path, register: Path, draft: bool) -> list[str]:
    """Write generated/ and return the list of problems."""
    problems: list[str] = []
    if GEN.exists():
        shutil.rmtree(GEN)
    GEN.mkdir()
    facts = Facts(draft)

    # --- the Lean statements ------------------------------------------------------------------------------
    locs = ["% Written by build_book.py. Do not edit."]
    seen: set[str] = set()
    for key, rel, name in STATEMENTS:
        if key in seen or not re.fullmatch(r"[A-Za-z]+", key):
            raise ValueError(f"bad or repeated key: {key}")
        seen.add(key)
        try:
            text, line = statement(root / rel, name)
        except (OSError, ValueError) as err:
            problems.append(f"statement {key}: {err}")
            text, line = f"-- {name}: not found", 0
        (GEN / f"{key}.lean").write_text(text + "\n", encoding="utf-8")
        locs.append(f"\\expandafter\\def\\csname parcours@loc@{key}\\endcsname"
                    f"{{\\nolinkurl{{{name}}}, \\nolinkurl{{{rel}}}, ligne {line}}}")
    (GEN / "statements.tex").write_text("\n".join(locs) + "\n", encoding="utf-8")

    # --- the sources: table of the appendix ---------------------------------------------------------------
    rows = ["% Written by build_book.py. Do not edit.",
            "{\\small\\begin{longtable}{@{}p{0.52\\textwidth}rrl@{}}",
            "\\toprule fichier & lignes & énoncés cités & sha256 (début) \\\\ \\midrule \\endhead"]
    for rel in SOURCES:
        path = root / rel
        if not path.exists():
            problems.append(f"source missing: {rel}")
            continue
        quoted = sum(1 for _, r, _ in STATEMENTS if r == rel)
        rows.append(f"\\nolinkurl{{{rel}}} & {len(path.read_text(encoding='utf-8').splitlines())} & {quoted} & "
                    f"\\texttt{{{sha256(path)[:12]}}} \\\\")
    rows += ["\\bottomrule", "\\end{longtable}}"]
    (GEN / "table_sources.tex").write_text("\n".join(rows) + "\n", encoding="utf-8")

    # --- dates, toolchains, state of the tree -------------------------------------------------------------
    today = datetime.date.today()
    facts.raw("DateDuLivre", f"{today.day} {MONTHS[today.month - 1]} {today.year}")
    facts.raw("MentionBrouillon", "BROUILLON, contrôles en cours" if draft else "")
    for name, rel in (("ToolchainPrincipal", "dualscale/lean/lean-toolchain"),
                      ("ToolchainNiemeier", "dualscale/lean-niemeier/lean-toolchain")):
        facts.raw(name, tex((root / rel).read_text(encoding="utf-8").strip().split(":")[-1]))
    try:
        head = subprocess.run(["git", "-C", str(root), "rev-parse", "--short", "HEAD"], capture_output=True,
                              text=True, check=True).stdout.strip()
        status = subprocess.run(["git", "-C", str(root), "status", "--porcelain"], capture_output=True, text=True,
                                check=True).stdout
        # the folder generated/ is written by this script and ignored by git; any other change counts
        dirty = any(line.strip() and "docs/book/parcours/generated/" not in line for line in status.splitlines())
        facts.raw("EtatDepot", f"du commit \\texttt{{{head}}}"
                  + (" et de fichiers qui ne sont pas encore enregistrés dans git" if dirty else ""))
    except (OSError, subprocess.CalledProcessError) as err:
        facts.missing(["EtatDepot"], f"git: {err}")

    # --- the three evidence folders -----------------------------------------------------------------------
    folder_facts(facts, root, "thread_tau_designs", "Fil", "steps.jsonl", "thread_exact_output.jsonl",
                 listed_mutants(root, "thread_tau_designs"))
    folder_facts(facts, root, "open_item_o6b_e8", "Ehuit", "lake_steps.jsonl", "e8_exact_output.jsonl",
                 listed_mutants(root, "open_item_o6b_e8"))
    folder_facts(facts, root, "hypothesis_h45", "Mock", "lake_steps.jsonl", "h45_exact_output.jsonl",
                 listed_mutants(root, "hypothesis_h45"))

    # the second route of the thread
    names_lake = ["FilLakeEtapes", "FilLakeJobs", "FilLakeModules"]
    try:
        rows_lake = read_jsonl(root / EVID / "thread_tau_designs" / "outputs" / "lake_route.jsonl")
        bad = [r["step"] for r in rows_lake if not r.get("as_expected")]
        if bad:
            problems.append("thread: second route: steps not as expected: " + ", ".join(bad))
        build = step(rows_lake, "lake_build")
        facts.put("FilLakeEtapes", len(rows_lake))
        jobs = re.search(r"Build completed successfully \((\d+) jobs\)", build["last_line"])
        if not jobs:
            raise ValueError("no line of success in the row lake_build")
        facts.put("FilLakeJobs", int(jobs.group(1)))
        facts.put("FilLakeModules", len(build["modules_built"]))
    except (OSError, KeyError, ValueError, TypeError) as err:
        facts.missing(names_lake, f"thread: lake_route.jsonl: {err}")

    # --- tables read from the exact rows ------------------------------------------------------------------
    tables = ["% Written by build_book.py. Do not edit."]
    try:
        exact = read_jsonl(root / EVID / "thread_tau_designs" / "outputs" / "thread_exact_output.jsonl")
        by = {}
        for r in exact:
            by.setdefault(r.get("check"), []).append(r)
        tau = by["tau_values"][0]["first_ten"]
        tables.append("\\newcommand{\\TableTau}{\\begin{tabular}{@{}r" + "r" * len(tau) + "@{}}\\toprule $n$ & "
                      + " & ".join(str(i + 1) for i in range(len(tau))) + " \\\\ \\midrule $\\tau(n)$ & "
                      + " & ".join("$" + number(v) + "$" for v in tau) + " \\\\ \\bottomrule\\end{tabular}}")
        lo, hi = by["tau_mod_691"][0]["range"]
        facts.put("TauCongruenceJusqua", hi)
        facts.put("FilTypes", len(by["type"]))
        nie = by["row"]
        count = by["rows_count"][0]
        facts.put("NiemeierRangees", count["rows"])
        facts.put("NiemeierCoxeterDistincts", count["distinct_coxeter_numbers"])
        body = " \\\\\n".join(f"{root_system_tex(r['row'])} & {r['h']} & {number(r['roots'])} & "
                              f"{number(196560 - 576 * r['h'])}" for r in nie)
        tables.append("\\newcommand{\\TableNiemeier}{\\begin{tabular}{@{}lrrr@{}}\\toprule système de racines & $h$ & "
                      "racines $24h$ & $196\\,560-576h$ \\\\ \\midrule\n" + body
                      + " \\\\ \\bottomrule\\end{tabular}}")
        dims = by["dimensions_nine_ten_and_more"][0]
        facts.put("RacinesForceesDimNeuf", int(dims["roots_forced_in_dimension_9"]))
        facts.put("RacinesMaxRangNeuf", dims["most_roots_of_a_root_system_of_rank_9"])
        facts.raw("TypesAvecDegreQuatre", ", ".join(root_system_tex(t)
                                                   for t in by["degree_four_types"][0]["types_of_the_table_with_the_identity"]))
    except (OSError, KeyError, ValueError, IndexError) as err:
        problems.append(f"thread: exact rows: {err}")
        facts.missing(["FilTypes", "TauCongruenceJusqua", "NiemeierRangees", "NiemeierCoxeterDistincts",
                       "RacinesForceesDimNeuf", "RacinesMaxRangNeuf", "TypesAvecDegreQuatre"], "see above")
        tables += ["\\newcommand{\\TableTau}{??}", "\\newcommand{\\TableNiemeier}{??}"]
    try:
        exact = read_jsonl(root / EVID / "hypothesis_h45" / "outputs" / "h45_exact_output.jsonl")
        by = {}
        for r in exact:
            by.setdefault(r.get("check"), []).append(r)
        first = by["first_values"][0]
        shown = 21
        head = " & ".join(str(m) for m in first["m"][:shown])
        lines = [("$a_0(m)$", first["a0"]), ("$a_1(m)$", first["a1_lean"]), ("$a_2(m)$", first["a2"])]
        body = " \\\\ ".join(lab + " & " + " & ".join(str(v) for v in vals[:shown]) for lab, vals in lines)
        tables.append("\\newcommand{\\TableMock}{{\\small\\setlength{\\tabcolsep}{3.4pt}\\begin{tabular}{@{}l"
                      + "r" * shown + "@{}}\\toprule $m$ & " + head + " \\\\ \\midrule " + body
                      + " \\\\ \\bottomrule\\end{tabular}}}")
        facts.put("MockFenetre", [r for r in exact if r.get("summary")][0]["window"][1])
        facts.raw("MockZeros", ",".join(str(v) for v in by["zeros_of_a0"][0]["found"]))
        facts.raw("MockEgauxUn", ",".join(str(v) for v in by["a0_equals_a1"][0]["found"]))
        facts.raw("MockEgauxDeux", ",".join(str(v) for v in by["a1_equals_a2"][0]["found"]))
        gaps = by["numbers_that_are_not_sums"][0]
        facts.raw("LacunesTroisQuatre", ", ".join(str(v) for v in gaps["of_3_and_4"]))
        facts.raw("LacunesQuatreCinq", ", ".join(str(v) for v in gaps["of_4_and_5"]))
        facts.raw("LacunesCinqSixSept", ", ".join(str(v) for v in gaps["of_5_6_7"]))
    except (OSError, KeyError, ValueError, IndexError) as err:
        problems.append(f"H45: exact rows: {err}")
        facts.missing(["MockFenetre", "MockZeros", "MockEgauxUn", "MockEgauxDeux", "LacunesTroisQuatre",
                       "LacunesQuatreCinq", "LacunesCinqSixSept"], "see above")
        tables.append("\\newcommand{\\TableMock}{??}")
    try:
        exact = read_jsonl(root / EVID / "open_item_o6b_e8" / "outputs" / "e8_exact_output.jsonl")
        by = {r.get("check"): r for r in exact}
        dist = by["scalar_products_with_one_root"]["doubled_scalar_product_to_count"]
        facts.raw("EhuitProduits", ", ".join(f"${int(k) // 4:+d}$ ({v} fois)".replace("+0", "0").replace("-", "−")
                                            for k, v in sorted(dist.items(), key=lambda kv: int(kv[0]))))
        eight = by["eighth_moment_at_the_two_witnesses"]
        facts.put("EhuitHuitA", int(eight["unit_roots"][0]))
        facts.put("EhuitHuitB", int(eight["unit_roots"][1]))
        facts.put("EhuitHuitDesign", int(eight["value_for_an_8_design_of_240_points"]))
    except (OSError, KeyError, ValueError, IndexError) as err:
        problems.append(f"E8: exact rows: {err}")
        facts.missing(["EhuitProduits", "EhuitHuitA", "EhuitHuitB", "EhuitHuitDesign"], "see above")
    (GEN / "tables.tex").write_text("\n".join(tables) + "\n", encoding="utf-8")

    # --- the register -------------------------------------------------------------------------------------
    try:
        m = re.search(r"\*\*(\d+) hypotheses\*\*: (\d+) `keep`, (\d+) `known`, (\d+) `false`, (\d+) `discard`",
                      register.read_text(encoding="utf-8"))
        if not m:
            raise ValueError("no line of counts")
        for name, value in zip(["RegistreTotal", "RegistreGardees", "RegistreConnues", "RegistreFausses",
                                "RegistreEcartees"], m.groups()):
            facts.put(name, int(value))
    except (OSError, ValueError) as err:
        problems.append(f"register: {err}")
        facts.missing(["RegistreTotal", "RegistreGardees", "RegistreConnues", "RegistreFausses",
                       "RegistreEcartees"], "see above")

    # --- round 10 (chapter c09b): counts and a few numbers, read from the result files ----------------------
    ten_names = ["TourDixTotal", "TourDixGardees", "TourDixConnues", "TourDixFausses", "TourDixEcartees",
                 "TourDixClassesTrois", "TourDixPaires", "TourDixClassesQuatre", "TourDixCasEhuit"]
    try:
        res = {}
        for path in sorted((root / EVID / "results").glob("H*.json")):
            d = json.loads(path.read_text(encoding="utf-8"))
            if d.get("round") == 10:
                res[d["id"]] = d
        if sorted(res, key=lambda h: int(h[1:])) != [f"H{i}" for i in range(110, 144)]:
            raise ValueError(f"round 10 is not H110..H143: {sorted(res)}")
        by = {s: sum(1 for d in res.values() if d["status"] == s) for s in ("keep", "known", "false", "discard")}
        # what the chapter says in words: H132 and H135 hold on their ranges, H131 holds, H119 holds
        for h in ("H119", "H131", "H132", "H135"):
            if res[h]["status"] != "keep" or res[h]["run"]["ok"] is not True:
                raise ValueError(f"{h} is no longer kept with a run that is ok")
        if res["H132"]["run_detail"]["certified negative"] or res["H135"]["run_detail"]["certified negative"]:
            raise ValueError("H132 or H135: a word below the cycle")
        for name, value in zip(ten_names, [len(res), by["keep"], by["known"], by["false"], by["discard"],
                                           res["H132"]["run_detail"]["autocorrelation classes"],
                                           res["H131"]["run"]["cases"],
                                           res["H135"]["run_detail"]["autocorrelation classes"],
                                           res["H119"]["run"]["cases"]]):
            facts.put(name, int(value))
    except (OSError, ValueError, KeyError) as err:
        problems.append(f"round 10: {err}")
        facts.missing(ten_names, "see above")

    # --- H161 (chapter c09c): the run of round 13 and the checker of the written proof -----------------------
    problems += dissection_facts(facts, root)

    # --- the register (appendix an:registre): the hypotheses that are established ------------------------
    problems += register_annex(facts, root, register)

    # --- the bibliography ---------------------------------------------------------------------------------
    shutil.copyfile(bib, GEN / "depot.bib")
    facts.raw("BibDuDepotSha", sha256(bib)[:16])

    facts.write(GEN / "facts.tex")
    if not draft:
        problems += facts.problems
    else:
        for p in facts.problems:
            print(f"draft: {p}", file=sys.stderr)
    return problems


def chapters() -> list[Path]:
    return [HERE / "main.tex"] + sorted((HERE / "chapitres").glob("*.tex"))


def check_source(root: Path, draft: bool) -> list[str]:
    """Checks on the text of the chapters; returns the list of problems."""
    problems: list[str] = []
    declared: set[str] = set()
    for rel in SOURCES:
        if (root / rel).exists():
            declared |= declarations(root / rel)
    keys = {key for key, _, _ in STATEMENTS}
    bib_keys: set[str] = set()
    for path in (GEN / "depot.bib", HERE / "parcours.bib"):
        bib_keys |= set(re.findall(r"^@\w+\{([^,\s]+),", path.read_text(encoding="utf-8"), re.M))
    used_keys: set[str] = set()
    for path in chapters():
        text = re.sub(r"(?<!\\)%.*", "", path.read_text(encoding="utf-8"))
        if ("REPLACE_" in text or "REPLACE\\_" in text) and not draft:
            problems.append(f"{path.name}: a placeholder REPLACE_ is left")
        for name in re.findall(r"\\lean\{([^{}]*)\}", text):
            plain = name.replace(r"\_", "_")
            if plain not in declared:
                problems.append(f"{path.name}: \\lean{{{plain}}} is not a declaration of the listed sources")
        for key in re.findall(r"\\enlean\{([^{}]*)\}", text):
            used_keys.add(key)
            if key not in keys:
                problems.append(f"{path.name}: \\enlean{{{key}}} has no statement")
        for group in re.findall(r"\\cite[tp]?(?:\[[^\]]*\])?\{([^{}]*)\}", text):
            for key in group.split(","):
                if key.strip() not in bib_keys:
                    problems.append(f"{path.name}: citation {key.strip()} is in no bibliography file")
        # every theorem, proposition, lemma: a Lean statement and a proof before the next one
        parts = re.split(r"\\begin\{(?:theoreme|proposition|lemme)\}", text)
        for part in parts[1:]:
            title = part[:80].replace("\n", " ")
            if "\\enlean{" not in part:
                problems.append(f"{path.name}: no Lean statement after: {title}")
            if "\\begin{proof}" not in part:
                problems.append(f"{path.name}: no proof after: {title}")
        if re.search(r"\\begin\{(?:theorem|lemma|corollary)\}", text):
            problems.append(f"{path.name}: an environment with an English name")
    unused = sorted(keys - used_keys)
    if unused:
        problems.append("statements never shown: " + ", ".join(unused))
    return problems


def compile_pdf() -> list[str]:
    problems: list[str] = []
    xe = ["xelatex", "-interaction=nonstopmode", "-halt-on-error", "main.tex"]
    for cmd in (xe, ["bibtex", "main"], xe, xe):
        run = subprocess.run(cmd, cwd=HERE, capture_output=True, text=True, errors="replace", check=False)
        if run.returncode != 0:
            tail = "\n".join(run.stdout.splitlines()[-25:])
            problems.append(f"{' '.join(cmd)}: exit code {run.returncode}\n{tail}")
            return problems
    log = (HERE / "main.log").read_text(encoding="utf-8", errors="replace")
    missing = sorted(set(re.findall(r"Missing character: There is no (\S+)", log)))
    if missing:
        problems.append("missing characters: " + " ".join(missing))
    for pat in ("LaTeX Warning: Reference", "LaTeX Warning: Citation", "undefined references",
                "multiply defined"):
        if pat in log:
            problems.append(f"main.log: {pat}")
    blg = (HERE / "main.blg").read_text(encoding="utf-8", errors="replace")
    if re.search(r"^Warning--I didn't find a database entry", blg, re.M):
        problems.append("main.blg: a citation without entry")
    overfull = [float(x) for x in re.findall(r"Overfull \\hbox \(([\d.]+)pt too wide\)", log)]
    wide = [x for x in overfull if x > 12.0]
    if wide:
        problems.append(f"main.log: {len(wide)} line(s) wider than the text by more than 12 pt (largest "
                        f"{max(wide):.1f} pt)")
    return problems


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--root", required=True, help="repository root")
    parser.add_argument("--bib", help="bibliography of the repository (default: dualscale/refs/bib/dualscale.bib)")
    parser.add_argument("--register", help="register of the hypotheses (default: the one of the repository)")
    parser.add_argument("--draft", action="store_true")
    parser.add_argument("--no-pdf", action="store_true")
    args = parser.parse_args()
    root = Path(args.root).resolve()
    bib = Path(args.bib) if args.bib else root / "dualscale/refs/bib/dualscale.bib"
    register = Path(args.register) if args.register else root / EVID / "REGISTER.md"
    problems = generate(root, bib, register, args.draft)
    problems += check_source(root, args.draft)
    if not args.no_pdf:
        if shutil.which("xelatex") is None or shutil.which("bibtex") is None:
            problems.append("xelatex or bibtex not found")
        else:
            problems += compile_pdf()
    for p in problems:
        print(f"PROBLEM: {p}", file=sys.stderr)
    print(f"build_book: {len(problems)} problem(s)" + (" (draft)" if args.draft else ""), file=sys.stderr)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
