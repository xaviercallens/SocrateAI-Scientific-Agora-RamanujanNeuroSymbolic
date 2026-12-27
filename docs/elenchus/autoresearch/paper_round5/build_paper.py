#!/usr/bin/env python3
"""Build the round-5 article with XeLaTeX. Everything under generated/ is written here, from repository files.

  python3 build_paper.py            # generate, check, compile; exit code 0 only if every check passes
  python3 build_paper.py --no-tex   # generate and check only

Sources: the five Lean files (statements, counts, hashes), the two lean-toolchain files, the bibliography
dualscale/refs/bib/dualscale.bib (entries copied by key), and ../verification/round5/verification.json
(the verification table). No number of the article is typed in main.tex except those of the mathematics.
"""
from __future__ import annotations

import hashlib
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

import lean_statements as ls

HERE: Path = Path(__file__).resolve().parent
REPO: Path = ls.REPO
GEN: Path = HERE / "generated"
VERIF: Path = HERE.parent / "verification" / "round5" / "verification.json"
BIB: Path = REPO / "dualscale" / "refs" / "bib" / "dualscale.bib"
FILES: list[tuple[str, str]] = [
    ("H61", ls.LEAN_MAIN + "H61.lean"),
    ("H62", ls.LEAN_NIEM + "LevelTwoTrace.lean"),
    ("H65", ls.LEAN_MAIN + "H65.lean"),
    ("H71", ls.LEAN_NIEM + "RealZeroIntervals.lean"),
    ("H76", ls.LEAN_MAIN + "H76.lean"),
]
TEX_SPECIAL: dict[str, str] = {"\\": r"\textbackslash{}", "&": r"\&", "%": r"\%", "$": r"\$", "#": r"\#",
                               "_": r"\_", "{": r"\{", "}": r"\}", "~": r"\textasciitilde{}",
                               "^": r"\textasciicircum{}"}


def tex(text: str) -> str:
    """Escape plain text for LaTeX."""
    return "".join(TEX_SPECIAL.get(ch, ch) for ch in text)


def tex_with_code(text: str) -> str:
    """Escape plain text for LaTeX; a `backquoted` span is set in the code font."""
    parts = text.split("`")
    if len(parts) % 2 == 0:
        raise ValueError(f"unbalanced backquote in: {text!r}")
    return "".join(tex(part) if i % 2 == 0 else f"\\lean{{{tex(part)}}}" for i, part in enumerate(parts))


def bib_entry(bib: str, key: str) -> str:
    """Copy one entry of the bibliography; only the capitals of its title are protected."""
    m = re.search(r"^@\w+\{" + re.escape(key) + r",.*?^\}", bib, re.S | re.M)
    if m is None:
        raise KeyError(f"bibliography key not found: {key}")
    return re.sub(r"^(\s*title\s*=\s*)\{(.*)\}(,?)\s*$", r"\1{{\2}}\3", m.group(0), count=1, flags=re.M)


def generate() -> dict[str, object]:
    GEN.mkdir(exist_ok=True)
    for tag, body in ls.extract_all().items():
        (GEN / f"{tag}.lean").write_text(body, encoding="utf-8")

    verif = json.loads(VERIF.read_text(encoding="utf-8"))
    toolchain_main = (REPO / "dualscale/lean/lean-toolchain").read_text().strip().split(":")[-1]
    toolchain_niem = (REPO / "dualscale/lean-niemeier/lean-toolchain").read_text().strip().split(":")[-1]
    facts = {"PaperDate": verif["paper_date"], "PaperVersion": verif["paper_version"],
             "ToolchainMain": "Lean " + toolchain_main, "ToolchainNiemeier": "Lean " + toolchain_niem,
             "ReviewedCommit": verif["reviewed_commit"]}
    (GEN / "facts.tex").write_text(
        "".join(f"\\newcommand{{\\{k}}}{{{tex(str(v))}}}\n" for k, v in facts.items()), encoding="utf-8")

    rows: list[str] = []
    for hid, rel in FILES:
        data = (REPO / rel).read_bytes()
        text = data.decode("utf-8")
        n_thm = len(re.findall(r"^(?:private |protected )?theorem ", text, re.M))
        n_lem = len(re.findall(r"^(?:private |protected )?lemma ", text, re.M))
        short = rel.replace("dualscale/lean/DualScale/Elenchus/Autoresearch/", "").replace(
            "dualscale/lean-niemeier/", "")
        rows.append(f"{hid} & \\lean{{{tex(short)}}} & {n_thm} & {n_lem} & "
                    f"\\lean{{{hashlib.sha256(data).hexdigest()[:16]}}} \\\\")
    tables = "\\newcommand{\\FilesRows}{%\n" + "\n".join(rows) + "}\n"

    vrows = [f"{tex(c['check'])} & {tex_with_code(c['by'])} & {tex_with_code(c['what'])} & {tex(c['result'])} "
             f"\\\\ \\addlinespace[2mm]" for c in verif["checks"]]
    tables += "\\newcommand{\\VerificationRows}{%\n" + "\n".join(vrows) + "}\n"
    (GEN / "tables.tex").write_text(tables, encoding="utf-8")
    notes = verif.get("notes", [])
    body = ("\\paragraph{Notes.}\n\\begin{itemize}\n" + "".join(f"\\item {tex_with_code(n)}\n" for n in notes)
            + "\\end{itemize}\n") if notes else ""
    (GEN / "verification_notes.tex").write_text(body, encoding="utf-8")

    source = (HERE / "main.tex").read_text(encoding="utf-8")
    keys = sorted({k.strip() for grp in re.findall(r"\\cite\{([^}]+)\}", source) for k in grp.split(",")})
    bib = BIB.read_text(encoding="utf-8")
    (GEN / "refs.bib").write_text("\n\n".join(bib_entry(bib, k) for k in keys) + "\n", encoding="utf-8")
    return {"facts": facts, "cite_keys": keys, "checks": len(verif["checks"])}


def check_source() -> list[str]:
    """The proof-completeness rule: every theorem, proposition or lemma has a proof environment."""
    source = (HERE / "main.tex").read_text(encoding="utf-8")
    errors: list[str] = []
    n_stmt = len(re.findall(r"\\begin\{(?:theorem|proposition|lemma|corollary)\}", source))
    n_proof = len(re.findall(r"\\begin\{proof\}", source))
    if n_proof < n_stmt:
        errors.append(f"MISSING_PROOFS: {n_proof} proofs for {n_stmt} statements")
    if re.search(r"\$-0\$|\\mathbf\{-0\}", source):
        errors.append("NEGATIVE_ZERO_ARTIFACT")
    for word in ("TODO", "FIXME", "XXX"):
        if word in source:
            errors.append(f"marker {word} left in main.tex")
    print(f"source check: {n_stmt} statements, {n_proof} proofs, {len(errors)} error(s)")
    return errors


def compile_pdf() -> list[str]:
    errors: list[str] = []
    xe = ["xelatex", "-interaction=nonstopmode", "-halt-on-error", "main.tex"]
    steps = [xe, ["bibtex", "main"], xe, xe]
    for cmd in steps:
        res = subprocess.run(cmd, cwd=HERE, capture_output=True, text=True, check=False, errors="replace")
        if res.returncode != 0:
            errors.append(f"{cmd[0]} exit code {res.returncode}: " + " | ".join(res.stdout.strip().splitlines()[-6:]))
            return errors
    log = (HERE / "main.log").read_text(encoding="utf-8", errors="replace")
    missing = sorted(set(re.findall(r"Missing character: There is no (\S+)", log)))
    if missing:
        errors.append("Missing characters: " + " ".join(missing))
    for pat in ("LaTeX Warning: Reference", "LaTeX Warning: Citation", "undefined references"):
        if pat in log:
            errors.append(f"log contains '{pat}'")
    overfull = len(re.findall(r"^Overfull \\hbox \((\d+\.\d+)pt", log, re.M))
    big = [float(v) for v in re.findall(r"^Overfull \\hbox \((\d+\.\d+)pt", log, re.M) if float(v) > 15]
    pages = re.search(r"Output written on main\.\w+ \((\d+) pages", log)
    print(f"compiled: {pages.group(1) if pages else '?'} pages, {overfull} overfull boxes ({len(big)} over 15pt)")
    if big:
        errors.append(f"{len(big)} overfull boxes over 15pt")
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
