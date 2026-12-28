#!/usr/bin/env python3
"""Step 2: Verify every Lean name cited in main.tex, round9.tex, PRINCIPLES.md,
REGISTER.md, and open_hypotheses_review/README.md exists in dualscale/lean or
dualscale/lean-niemeier, and extract its declaration signature for manual comparison."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

REPO = Path("/mnt/data/xdev-cache/agora-wt/agy/SocrateAI-Scientific-RajMathRecovery/ram-review-journal-v12")
AR = REPO / "docs/elenchus/autoresearch"
sys.path.insert(0, str(AR / "paper_principles"))
import build_paper as bp

# Collect all .lean files in dualscale/lean and dualscale/lean-niemeier (excluding .lake, lake-packages, verify_*)
lean_files = [
    p for root in (REPO / "dualscale/lean", REPO / "dualscale/lean-niemeier")
    for p in sorted(root.rglob("*.lean"))
    if not {".lake", "lake-packages"} & set(p.parts) and not p.name.startswith("verify_")
]
print(f"Indexed {len(lean_files)} Lean files across dualscale/lean and dualscale/lean-niemeier.")

# Build map of declaration short name -> list of (rel_path, line_no, kind, full_header)
DECL_ANY = re.compile(
    r"^(?:@\[[^\]]*\]\s*)*(?:private\s+|protected\s+|noncomputable\s+)*"
    r"(theorem|lemma|def|abbrev|structure|inductive|class)\s+([A-Za-z_][A-Za-z0-9_'.]*)",
    re.M,
)

decl_index: dict[str, list[tuple[str, int, str, str]]] = {}
file_index: dict[str, list[str]] = {}

for p in lean_files:
    rel = str(p.relative_to(REPO))
    file_index.setdefault(p.name, []).append(rel)
    file_index.setdefault(p.stem, []).append(rel)
    raw = p.read_text(encoding="utf-8")
    clean = bp.strip_lean_comments(raw)
    lines = raw.splitlines()
    for m in DECL_ANY.finditer(clean):
        kind, full_name = m.group(1), m.group(2)
        lno = clean.count("\n", 0, m.start()) + 1
        # Grab signature up to ':=' or 'where' (max 15 lines)
        snippet_lines = lines[lno - 1: min(len(lines), lno + 14)]
        snippet = "\n".join(snippet_lines)
        # Trim at ':=' if not a def whose body is short, keep full type
        short = full_name.split(".")[-1]
        for key in {full_name, short, f"{p.stem}.{short}", f"{p.stem}.{full_name}"}:
            decl_index.setdefault(key, []).append((rel, lno, kind, snippet))

# 1. Check all \lean{...} and \nolinkurl{...} in main.tex + round9.tex + generated/tables.tex
tex_sources = {
    "main.tex": (AR / "paper_principles/main.tex").read_text(encoding="utf-8"),
    "round9.tex": (AR / "paper_principles/round9.tex").read_text(encoding="utf-8"),
    "tables.tex": (AR / "paper_principles/generated/tables.tex").read_text(encoding="utf-8"),
}

IGNORE_CODE = bp.NOT_LEAN | {
    "pull_request", "success", "git ls-tree", "ci_run.json", "paper.json",
    "verification_v10.json", "verification_v01.json", "open_item_o6b/",
    "open_item_o6b/outputs/", "open_items/README.md", "lake_steps.jsonl",
    "replay_SphericalDesign_output.txt", "replay_A2SphericalDesign_output.txt",
    "catalan_involution.py", "involution_tower.py", "explore_mordell5.py",
}

print("\n=== CHECKING \\lean{} AND \\nolinkurl{} IN TEX FILES ===")
tex_lean_names = set()
for fn, txt in tex_sources.items():
    for m in re.finditer(r"\\(lean|nolinkurl)\{([^}]+)\}", txt):
        tag, raw_val = m.group(1), m.group(2).replace("\\_", "_").strip()
        if raw_val in IGNORE_CODE or raw_val.startswith(("PASS:", "10.5281", "\\")):
            continue
        if re.fullmatch(r"[0-9a-f]{7,40}", raw_val):
            continue
        if raw_val.endswith(".lean"):
            bname = Path(raw_val).name
            if bname not in file_index:
                print(f"  [MISSING LEAN FILE] {fn}: {raw_val}")
            continue
        if any(raw_val.endswith(ext) for ext in (".py", ".txt", ".md", ".json", ".tsv", ".yml")) or "/" in raw_val:
            # Check if path exists relative to repo or paper_principles or autoresearch
            candidates = [REPO / raw_val, AR / raw_val, AR / "paper_principles" / raw_val, AR / "programme" / raw_val]
            if not any(c.exists() for c in candidates):
                print(f"  [PATH CHECK] {fn}: {raw_val} (candidates checked: {[str(c.relative_to(REPO)) for c in candidates if REPO in c.parents]})")
            continue
        if re.fullmatch(r"[A-Za-z_][A-Za-z0-9_']*(?:\.[A-Za-z_][A-Za-z0-9_']*)*", raw_val):
            tex_lean_names.add((fn, raw_val))
            if raw_val not in decl_index and raw_val not in file_index:
                print(f"  [MISSING DECL] {fn}: {raw_val}")

print(f"Checked {len(tex_lean_names)} code-font Lean identifiers/modules across TeX files.")

# 2. Check backticked spans in PRINCIPLES.md, REGISTER.md, open_hypotheses_review/README.md
md_sources = {
    "PRINCIPLES.md": (AR / "programme/PRINCIPLES.md").read_text(encoding="utf-8"),
    "REGISTER.md": (AR / "REGISTER.md").read_text(encoding="utf-8"),
    "open_hypotheses_review/README.md": (AR / "open_hypotheses_review/README.md").read_text(encoding="utf-8"),
}

print("\n=== CHECKING BACKTICKED LEAN NAMES & FILES IN MARKDOWN FILES ===")
IDENT_RE = re.compile(r"^[A-Za-z_][A-Za-z0-9_']*(?:\.[A-Za-z_][A-Za-z0-9_']*)*$")
SKIP_MD = {
    "keep", "known", "false", "discard", "ok", "Prop", "True", "False", "sorry", "admit",
    "native_decide", "axiom", "propext", "Classical.choice", "Quot.sound", "sorryAx",
    "agy", "lake", "leanchecker", "omega", "main", "review_2026_12_28", "AtMost",
    "MODULES", "SymEq",
}
md_checked = 0
for fn, txt in md_sources.items():
    # Strip fenced code blocks
    no_fence = re.sub(r"```.*?```", "", txt, flags=re.S)
    for m in re.finditer(r"`([^`\n]+)`", no_fence):
        val = m.group(1).strip()
        if val in SKIP_MD:
            continue
        if val.endswith(".lean"):
            bname = Path(val).name
            md_checked += 1
            if bname not in file_index:
                print(f"  [MISSING LEAN FILE] {fn}: `{val}`")
        elif IDENT_RE.match(val) and ("_" in val or "." in val or val in decl_index):
            if val.endswith((".py", ".txt", ".md", ".json", ".tsv", ".yml", ".jsonl")):
                continue
            md_checked += 1
            if val not in decl_index and val not in file_index:
                print(f"  [UNRESOLVED IDENT] {fn}: `{val}`")
print(f"Checked {md_checked} Lean file/declaration spans across Markdown files.")

# 3. Also inspect hypothesis_h45 mutants_output.jsonl structure
muts = [json.loads(l) for l in (AR / "hypothesis_h45/outputs/mutants_output.jsonl").read_text().splitlines() if l.strip()]
print("\n=== HYPOTHESIS_H45 MUTANTS BREAKDOWN ===")
for r in muts[:3] + muts[-2:]:
    print(" ", {k: r[k] for k in list(r.keys())[:6]})
print("  control vs mutant keys:", Counter(r.get("kind", r.get("name", "?").split("_")[0]) for r in muts) if muts else {})
print("  all names:", [r.get("name") or r.get("id") for r in muts])
