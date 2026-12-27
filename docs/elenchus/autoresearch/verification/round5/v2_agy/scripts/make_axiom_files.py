#!/usr/bin/env python3
"""Prepare verbatim copies and exhaustive `#print axioms` audit files in OUT/lean/."""
from __future__ import annotations

import os
import re
import shutil

W = "/mnt/data/xdev-cache/agora-wt/agy/SocrateAI-Scientific-RajMathRecovery/ram-h61-h76"
OUT = "/mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-out"
LEAN_OUT = os.path.join(OUT, "lean")

DECL_RE = re.compile(r"^(?:private\s+)?(theorem|lemma)\s+([A-Za-z0-9_'.]+)", re.MULTILINE)


def extract_decls(path: str) -> list[tuple[str, str, bool]]:
    with open(path, encoding="utf-8") as f:
        text = f.read()
    out = []
    for m in re.finditer(r"^((?:private\s+)?)(theorem|lemma)\s+([^\s:{(\[]+)", text, re.MULTILINE):
        is_priv = bool(m.group(1).strip())
        kind = m.group(2)
        name = m.group(3)
        out.append((kind, name, is_priv))
    return out


def make_toolchain_a_axioms(rel_path: str, ns: str, out_name: str) -> None:
    src = os.path.join(W, rel_path)
    with open(src, encoding="utf-8") as f:
        text = f.read()
    decls = extract_decls(src)
    thms = [n for k, n, p in decls if k == "theorem"]
    lems = [n for k, n, p in decls if k == "lemma"]
    print(f"{out_name}: {len(thms)} theorems, {len(lems)} lemmas")
    lines = [text.rstrip(), "", "-- Exhaustive V2 axiom check for all theorems and lemmas:"]
    for kind, name, is_priv in decls:
        if not is_priv:
            lines.append(f"#print axioms {ns}.{name}")
    dst = os.path.join(LEAN_OUT, out_name)
    with open(dst, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")


def main() -> None:
    make_toolchain_a_axioms(
        "dualscale/lean/DualScale/Elenchus/Autoresearch/H61.lean",
        "DualScale.Elenchus.Autoresearch.H61",
        "H61_axioms.lean",
    )
    make_toolchain_a_axioms(
        "dualscale/lean/DualScale/Elenchus/Autoresearch/H65.lean",
        "DualScale.Elenchus.Autoresearch.H65",
        "H65_axioms.lean",
    )
    make_toolchain_a_axioms(
        "dualscale/lean/DualScale/Elenchus/Autoresearch/H76.lean",
        "DualScale.Elenchus.Autoresearch.H76",
        "H76_axioms.lean",
    )

    # Verbatim copies for Toolchain B standalone compiles
    ltt_src = os.path.join(W, "dualscale/lean-niemeier/Niemeier/LevelTwoTrace.lean")
    rzi_src = os.path.join(W, "dualscale/lean-niemeier/Niemeier/RealZeroIntervals.lean")
    aud_src = os.path.join(W, "dualscale/lean-niemeier/Niemeier/Audit.lean")
    shutil.copyfile(ltt_src, os.path.join(LEAN_OUT, "LevelTwoTraceCopy.lean"))
    shutil.copyfile(rzi_src, os.path.join(LEAN_OUT, "RealZeroIntervalsCopy.lean"))
    shutil.copyfile(aud_src, os.path.join(LEAN_OUT, "AuditCopy.lean"))

    ltt_decls = extract_decls(ltt_src)
    rzi_decls = extract_decls(rzi_src)
    print(
        f"LevelTwoTrace.lean: {sum(1 for k,_,_ in ltt_decls if k=='theorem')} theorems, "
        f"{sum(1 for k,_,_ in ltt_decls if k=='lemma')} lemmas"
    )
    print(
        f"RealZeroIntervals.lean: {sum(1 for k,_,_ in rzi_decls if k=='theorem')} theorems, "
        f"{sum(1 for k,_,_ in rzi_decls if k=='lemma')} lemmas"
    )

    b_lines = [
        "import Niemeier.LevelTwoTrace",
        "import Niemeier.RealZeroIntervals",
        "",
        "-- Exhaustive V2 axiom check for all non-private theorems and lemmas in LevelTwoTrace:",
    ]
    for kind, name, is_priv in ltt_decls:
        if not is_priv:
            b_lines.append(f"#print axioms DualScale.Niemeier.LevelTwo.{name}")
    b_lines.append("")
    b_lines.append("-- Exhaustive V2 axiom check for all non-private theorems and lemmas in RealZeroIntervals:")
    for kind, name, is_priv in rzi_decls:
        if not is_priv:
            b_lines.append(f"#print axioms DualScale.Niemeier.{name}")

    with open(os.path.join(LEAN_OUT, "AuditToolchainBAll.lean"), "w", encoding="utf-8") as f:
        f.write("\n".join(b_lines) + "\n")


if __name__ == "__main__":
    main()
