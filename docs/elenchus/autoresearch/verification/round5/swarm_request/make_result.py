#!/usr/bin/env python3
"""Write `v2_result.md`, the note published on the message bus of the swarm after the cross-family run.

Its numbers are copied from `verification.json` (rows written by `producer_checks/update_record.py`).
The note was published once, on 26 December 2026 at 16:11 UTC (event amcp-2220e5b4bd5f4cab); `v2_result.md`
is that text, read back from the bus. The record was reworded afterwards (same numbers, two sentences
clearer), so this script no longer reproduces it byte for byte: it refuses to overwrite the file and
writes to the path given instead.
Usage: python3 swarm_request/make_result.py [output file]
"""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
R5 = HERE.parent


def main() -> int:
    record = json.loads((R5 / "verification.json").read_text(encoding="utf-8"))
    rows = {c["check"]: c for c in record["checks"]}
    report = R5 / "v2_agy" / "REPORT.md"
    lines = [
        "# V2 result, relayed by the producer: Ramanujan repository, pull request 13",
        "",
        f"Commit reviewed: `{record['reviewed_commit']}`. Request: `v2_request.md` of this folder.",
        "",
        "## Cross-family verification",
        "",
        f"By: {rows['Cross-family verification (V2)']['by']}.",
        "",
        rows["Cross-family verification (V2)"]["what"],
        "",
        f"SHA-256 of the verifier's report as kept in the repository: `{hashlib.sha256(report.read_bytes()).hexdigest()}`.",
        "",
        "## What the producer did next",
        "",
        rows["Follow-up of the V2 findings"]["what"],
        "",
        "## State",
        "",
        "- The corrections are in the working tree of the producer workstation. They are not committed and not pushed.",
        "- Nothing was merged, released or deposited on Zenodo.",
        "- The verifier ran on the same workstation as the producer. A run on another machine, by a family other than",
        "  Claude, is still asked for: the request stands.",
        "- No human mathematician has read the statements or the proofs.",
        "",
    ]
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "v2_result.md"
    if target.exists():
        print(f"{target} exists and is not overwritten; give another output file")
        return 1
    target.write_text("\n".join(lines), encoding="utf-8")
    print(f"{target.name} written, {len(lines)} lines")
    return 0


if __name__ == "__main__":
    sys.exit(main())
