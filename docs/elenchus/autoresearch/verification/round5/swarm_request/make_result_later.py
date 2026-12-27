#!/usr/bin/env python3
"""Write `v2_result_later_looks.md`, the second note for the message bus of the swarm.

It relays what happened after the first note (`v2_result.md`): the same verifier read the corrections,
found the corrected audit script unsound, and the script was rewritten, more than once. Its paragraphs are copied from
`verification.json` (rows written by `producer_checks/update_record.py`); the hashes are computed here.
Like `make_result.py`, it refuses to overwrite an existing file: a published note is kept as published.
Usage: python3 swarm_request/make_result_later.py [output file]
"""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
R5 = HERE.parent
LOOKS = [
    ("Second look at the corrections (V2)", "Follow-up of the second look", "v2_agy_delta/DELTA_REPORT.md"),
    ("Third look at the audit script (V2)", "Follow-up of the third look", "v2_agy_delta3/DELTA3_REPORT.md"),
    ("Fourth look at the audit script (V2)", "Follow-up of the fourth look", "v2_agy_delta4/DELTA4_REPORT.md"),
]


def main() -> int:
    record = json.loads((R5 / "verification.json").read_text(encoding="utf-8"))
    rows = {c["check"]: c for c in record["checks"]}
    lines = [
        "# V2 result, second note relayed by the producer: Ramanujan repository, pull request 13",
        "",
        f"Commit reviewed: `{record['reviewed_commit']}`. Request: `v2_request.md`. First note: `v2_result.md`.",
        "",
        "## Two sentences of the first note to read differently",
        "",
        "- \"It found no false or vacuous Lean statement\" was the producer's summary, not a sentence of the report. What the",
        "  report says is in the row \"Cross-family verification (V2)\" of the record: a verdict per hypothesis, and no",
        "  finding about a Lean statement or a Lean proof.",
        "- \"`check_axioms.py` (with 14 controls, all passing)\": those controls did not show that the corrected script was",
        "  sound. See the second look below.",
        "",
    ]
    for look, follow, report in LOOKS:
        if look not in rows:
            continue
        lines += [
            f"## {look}",
            "",
            f"By: {rows[look]['by']}.",
            "",
            rows[look]["what"],
            "",
            f"Result in the record: {rows[look]['result']}. SHA-256 of the report as kept in the repository: "
            f"`{hashlib.sha256((R5 / report).read_bytes()).hexdigest()}`.",
            "",
        ]
        if follow in rows:
            lines += [f"### {follow}", "", rows[follow]["what"], ""]
    lines += [
        "## State",
        "",
        "- The changes made to the audit script and to its controls after the fourth look were read by no second family.",
        "- Everything is in the working tree of the producer workstation: not committed, not pushed.",
        "- Nothing was merged, released or deposited on Zenodo.",
        "- The verifier ran on the same workstation as the producer. No other machine has answered the request, which",
        "  stands. H61, H65 and H76 have been compiled on that one workstation only.",
        "- No human mathematician has read the statements or the proofs.",
        "",
    ]
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "v2_result_later_looks.md"
    if target.exists():
        print(f"{target} exists and is not overwritten; give another output file")
        return 1
    target.write_text("\n".join(lines), encoding="utf-8")
    print(f"{target.name} written, {len(lines)} lines")
    return 0


if __name__ == "__main__":
    sys.exit(main())
