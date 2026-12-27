#!/usr/bin/env python3
"""Copy the files of a later look of the cross-family verifier into this folder.

After the first report the producer corrected some files; the verifier was then given the corrected
files and asked to review the corrections only (second look), and after new corrections again
(third look, fourth look). Same rules as `import_agy.py`: the home directory becomes `$HOME`; a file that holds
a service address or the name of a credential file is refused; a file that is not UTF-8 text is not
copied and is listed.

The folder `after/` of a workspace holds copies of repository files as they stood when the verifier
read them. Second look: `delta.patch` (the diff against the reviewed commit) records that state, so
only the two files that the findings are about are kept, as `reviewed/*.txt`. Later looks: there is no
patch, so every file of `after/` is kept under `reviewed/`, except a file that is byte for byte the
file of the repository at the time of the import (listed in the manifest). Scripts and workflow files
are stored with the suffix `.txt`.

Usage:  python3 import_agy_delta.py <workspace of the look> [<destination folder, default v2_agy_delta>]
It writes `<destination>/IMPORT_MANIFEST.json`.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

from import_agy import FORBIDDEN, HOME, sha

HERE = Path(__file__).resolve().parent
TOP = ["brief.md", "delta.patch", "times.txt", "stdout.txt", "stderr.txt"]
AS_TEXT = (".py", ".yml", ".lean")


def main(argv: list[str]) -> int:
    if len(argv) not in (1, 2):
        print(__doc__)
        return 2
    source = Path(argv[0]).resolve()
    DEST = HERE / (argv[1] if len(argv) == 2 else "v2_agy_delta")
    has_patch = (source / "delta.patch").exists()
    same_as_repository: list[str] = []  # files of `after/` identical to the file of the repository when this script ran
    plan = [(name, name) for name in TOP if has_patch or name != "delta.patch"]
    if has_patch:
        # the two files that the findings are about, as the verifier read them
        plan += [(f"after/dualscale/lean-niemeier/{name}", f"reviewed/{name}.txt") for name in ("check_axioms.py", "test_check_axioms.py")]
    else:
        repo = HERE.parents[4]
        for path in sorted((source / "after").rglob("*")):
            if not path.is_file():
                continue
            twin = repo / path.relative_to(source / "after")
            if twin.is_file() and twin.read_bytes() == path.read_bytes():
                same_as_repository.append(path.relative_to(source).as_posix())
                continue
            plan.append((path.relative_to(source).as_posix(), "reviewed/" + path.name + (".txt" if path.suffix in AS_TEXT else "")))
    for path in sorted((source / "out").rglob("*")):
        if path.is_file() and "__pycache__" not in path.parts:
            rel = path.relative_to(source / "out").as_posix()
            plan.append((f"out/{rel}", rel))
    manifest, not_text = [], []
    for src_rel, dst_rel in plan:
        src = source / src_rel
        if not src.exists():
            print(f"missing in the workspace: {src_rel}")
            return 1
        data = src.read_bytes()
        try:
            text = data.decode("utf-8")
        except UnicodeDecodeError:
            not_text.append(src_rel)
            continue
        hit = FORBIDDEN.search(text)
        if hit:
            print(f"refused, contains {hit.group(0)!r}: {src_rel}")
            return 1
        if dst_rel.endswith(".py") and dst_rel.startswith("raw/"):
            dst_rel += ".txt"  # scratch copies of scripts made by the verifier: kept as text
        dst = DEST / (dst_rel + ".txt" if dst_rel.endswith(".lean") else dst_rel)
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_text(text.replace(HOME, "$HOME"), encoding="utf-8")
        manifest.append({"source": src_rel, "kept_as": dst.relative_to(DEST).as_posix(), "source_bytes": len(data),
                         "source_sha256": sha(data), "home_replacements": text.count(HOME)})
    not_copied = ["agy.log", "after/", "started_at.txt"] if has_patch else ["agy.log", "real_outputs/", "evidence/", "producer_rerun/"]
    record = {"files": manifest, "not_text_not_copied": not_text, "not_copied": not_copied}
    if same_as_repository:
        record["identical_to_the_repository_file_not_copied"] = same_as_repository
    (DEST / "IMPORT_MANIFEST.json").write_text(json.dumps(record, indent=1) + "\n", encoding="utf-8")
    print(f"copied {len(manifest)} files; {sum(1 for m in manifest if m['home_replacements'])} with $HOME substituted; "
          f"{len(not_text)} not text, not copied")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
