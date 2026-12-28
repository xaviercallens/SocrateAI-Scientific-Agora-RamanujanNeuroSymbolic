#!/usr/bin/env python3
"""Step 4 & 5: Cross-document consistency and overclaim checks across
main.tex, round9.tex, PRINCIPLES.md, REGISTER.md, open_hypotheses_review/README.md, and zenodo.json."""
from __future__ import annotations

import json
import re
from pathlib import Path

REPO = Path("/mnt/data/xdev-cache/agora-wt/agy/SocrateAI-Scientific-RajMathRecovery/ram-review-journal-v12")
AR = REPO / "docs/elenchus/autoresearch"

# 1. Check every H-number mentioned in main.tex, round9.tex, PRINCIPLES.md, open_hypotheses_review/README.md
# against its actual status and level in REGISTER.md / make_register.py and results/H*.json!
import sys
sys.path.insert(0, str(AR / "register"))
import make_register as mr

rows = {r["id"]: r for r in mr.load()}
levels = mr.LEVEL_OF

print("=== 1. STATUS & LEVEL OF KEY HYPOTHESES ACROSS REGISTER & RESULTS ===")
check_ids = [
    "H11", "H12", "H14", "H27", "H42", "H45", "H61", "H62", "H63", "H64", "H65",
    "H68", "H69", "H70", "H71", "H74", "H75", "H76", "H77", "H78", "H80", "H81",
    "H82", "H83", "H84", "H85", "H86", "H87", "H88",
] + [f"H{i}" for i in range(89, 110)]

for hid in check_ids:
    r = rows[hid]
    lev = levels.get(hid, ("-", ""))[0]
    print(f"  {hid:4s}: status={r['status']:7s} before={str(r['before']):5s} level={lev} title={r['title'][:65]}")

# 2. Check open statements O1..O10 across main.tex (Table 8, Table 9) and PRINCIPLES.md
main_tex = (AR / "paper_principles/main.tex").read_text()
princ_md = (AR / "programme/PRINCIPLES.md").read_text()

print("\n=== 2. OPEN ITEMS O1..O10 MENTIONS IN PRINCIPLES.MD vs MAIN.TEX ===")
for oid in ["O1", "O2", "O3", "O4", "O5", "O6", "O6b", "O7", "O8", "O9", "O10"]:
    p_lines = [i + 1 for i, l in enumerate(princ_md.splitlines()) if re.search(r"\b" + oid + r"\b", l)]
    m_lines = [i + 1 for i, l in enumerate(main_tex.splitlines()) if re.search(r"\b" + oid + r"\b", l)]
    print(f"  {oid:3s}: PRINCIPLES.md lines {p_lines} | main.tex lines {m_lines}")

# 3. Scan for potential overclaim keywords ("novel", "new theorem", "first proof", "proved", "we prove", "discharged")
print("\n=== 3. OVERCLAIM KEYWORD SCAN IN MAIN.TEX, ROUND9.TEX, PRINCIPLES.MD ===")
round9_tex = (AR / "paper_principles/round9.tex").read_text()
for name, txt in [("main.tex", main_tex), ("round9.tex", round9_tex), ("PRINCIPLES.md", princ_md)]:
    for i, line in enumerate(txt.splitlines(), 1):
        if re.search(r"\b(novel|new result|breakthrough|first proof|we prove|proven|unconditional)\b", line, re.I):
            print(f"  {name}:{i}: {line.strip()}")
