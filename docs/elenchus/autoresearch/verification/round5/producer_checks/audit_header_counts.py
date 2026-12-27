#!/usr/bin/env python3
"""Compare the "(N names)" comment headers of Niemeier/Audit.lean with the `#print axioms` lines under them.

Usage, from the root of the repository:  python3 <this file> [git revision]
Without a revision the working file is read. Exit code 1 if a header differs from its count.
"""
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[6]
PATH = "dualscale/lean-niemeier/Niemeier/Audit.lean"


def main(argv: list[str]) -> int:
    if argv:
        text = subprocess.run(["git", "-C", str(ROOT), "show", f"{argv[0]}:{PATH}"], capture_output=True, text=True, check=True).stdout
        label = argv[0]
    else:
        text = (ROOT / PATH).read_text(encoding="utf-8")
        label = "working file"
    sections: list[list] = []
    for line in text.splitlines():
        header = re.search(r"## `([^`]+)` \((\d+) names?\)", line)
        if header:
            sections.append([header.group(1), int(header.group(2)), 0])
        elif line.startswith("#print axioms") and sections:
            sections[-1][2] += 1
    wrong = [s for s in sections if s[1] != s[2]]
    for name, said, has in sections:
        print(f"{name}: header {said}, lines {has}" + ("   <-- differs" if said != has else ""))
    print(f"{label}: sum of headers {sum(s[1] for s in sections)}, `#print axioms` lines {text.count(chr(10) + '#print axioms')}, "
          f"headers that differ {len(wrong)}")
    return 1 if wrong else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
