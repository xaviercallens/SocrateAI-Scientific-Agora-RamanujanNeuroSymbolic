#!/usr/bin/env python3
"""Copy the files of the cross-family verifier from its workspace into `v2_agy/`.

The verifier (another model family, see `v2_agy/meta.json`) wrote its report, scripts, Lean files and
raw outputs in a folder outside the repository. This script is the only thing that touched them on the
way in, so that the edits made by the producer are exactly the ones listed here:

* the home directory of the workstation is replaced by `$HOME` (text files);
* the Lean files are stored with the suffix `.txt`, so that no tool takes a mutant for a source;
* the verbatim copies of repository files that the verifier made (`*Copy.lean`, `*_axioms.lean`) are
  not kept: its script `scripts/make_axiom_files.py` rebuilds them from the reviewed commit;
* client logs of the verifier's program, the folder of the gateway scan and the folder of the message
  bus are not copied;
* a file that contains a service address or the name of a credential file is refused, and the import
  stops.

Usage:  python3 import_agy.py <workspace of the verifier>
It writes `v2_agy/IMPORT_MANIFEST.json` (source size and SHA-256, whether `$HOME` was substituted).
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
DEST = HERE / "v2_agy"
HOME = os.path.expanduser("~")
FORBIDDEN = re.compile(r"run\.app|openrouter|share\.key|credentials\.json|\.zenodo|@gmail\.|BEGIN [A-Z ]*PRIVATE KEY", re.I)
SKIP_LEAN = re.compile(r"(Copy|_axioms)\.lean$")

PLAN: list[tuple[str, str]] = [
    ("REPORT.md", "REPORT.md"),
    ("REPORT_run1_skeleton.md", "run1/REPORT_run1_skeleton.md"),
    ("brief.md", "brief_run1.md"),
    ("brief2.md", "brief_run2.md"),
    ("lean_main.sh", "wrappers/lean_main.sh"),
    ("lean_niemeier.py", "wrappers/lean_niemeier.py"),
    ("stdout_run1.txt", "run1/stdout.txt"),
    ("stderr_run1.txt", "run1/stderr.txt"),
    ("run1_times.txt", "run1/times.txt"),
    ("stdout.txt", "run2/stdout.txt"),
    ("stderr.txt", "run2/stderr.txt"),
    ("run2_times.txt", "run2/times.txt"),
]


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def main(argv: list[str]) -> int:
    if len(argv) != 1:
        print(__doc__)
        return 2
    source = Path(argv[0]).resolve()
    plan = list(PLAN)
    for folder in ("scripts", "raw"):
        for path in sorted((source / folder).iterdir()):
            if path.is_file():
                plan.append((f"{folder}/{path.name}", f"{folder}/{path.name}"))
    skipped = []
    for path in sorted((source / "lean").iterdir()):
        if SKIP_LEAN.search(path.name):
            skipped.append(f"lean/{path.name}")
        elif path.is_file():
            plan.append((f"lean/{path.name}", f"lean/{path.name}.txt"))

    manifest = []
    for src_rel, dst_rel in plan:
        src = source / src_rel
        if not src.exists():
            print(f"missing in the workspace: {src_rel}")
            return 1
        data = src.read_bytes()
        try:
            text = data.decode("utf-8")
        except UnicodeDecodeError:
            print(f"not UTF-8 text, refused: {src_rel}")
            return 1
        hit = FORBIDDEN.search(text)
        if hit:
            print(f"refused, contains {hit.group(0)!r}: {src_rel}")
            return 1
        replaced = text.count(HOME)
        out = text.replace(HOME, "$HOME")
        dst = DEST / dst_rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_text(out, encoding="utf-8")
        manifest.append({"source": src_rel, "kept_as": dst_rel, "source_bytes": len(data),
                         "source_sha256": sha(data), "home_replacements": replaced})
    record = {"files": manifest, "not_kept": skipped,
              "not_copied": ["agy.log", "agy_run2.log", "gateway_audit/", "amcp/", ".scratchpad/"]}
    (DEST / "IMPORT_MANIFEST.json").write_text(json.dumps(record, indent=1) + "\n", encoding="utf-8")
    print(f"copied {len(manifest)} files; {sum(1 for m in manifest if m['home_replacements'])} with $HOME substituted; "
          f"{len(skipped)} verbatim Lean copies not kept")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
