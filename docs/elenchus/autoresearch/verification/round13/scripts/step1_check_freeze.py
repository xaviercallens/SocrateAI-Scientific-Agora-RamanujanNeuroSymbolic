#!/usr/bin/env python3
"""Step 1: Verify round 13 freeze hashes, git commit sequence, and immutability above '## Result'."""

from __future__ import annotations

import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

REPO = Path("/mnt/data/xdev-cache/agora-wt/agy/SocrateAI-Scientific-RajMathRecovery/round13-review")
TSV = REPO / "docs/elenchus/autoresearch/round13_frozen_sha256.tsv"
AUTORES = REPO / "docs/elenchus/autoresearch"


def git(*args: str) -> bytes:
    return subprocess.check_output(["git", "-C", str(REPO), *args])


def sha256_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def extract_statement_raw(md_text: str) -> str:
    marker = "## Statement\n"
    i0 = md_text.index(marker) + len(marker)
    rest = md_text[i0:]
    i1 = rest.index("\n## ")
    return rest[:i1]


def main() -> int:
    failures: list[str] = []

    head = git("rev-parse", "HEAD").decode().strip()
    c_0e2 = git("rev-parse", "0e2f2b2").decode().strip()
    c_195 = git("rev-parse", "19541bc").decode().strip()
    c_34e = git("rev-parse", "34e2c27").decode().strip()

    print(f"HEAD    = {head}")
    print(f"0e2f2b2 = {c_0e2}")
    print(f"19541bc = {c_195}")
    print(f"34e2c27 = {c_34e}")

    if head != c_34e:
        failures.append(f"HEAD {head} != 34e2c27 ({c_34e})")

    for anc, desc in [(c_0e2, c_195), (c_195, c_34e)]:
        rc = subprocess.call(["git", "-C", str(REPO), "merge-base", "--is-ancestor", anc, desc])
        if rc != 0:
            failures.append(f"{anc} is not ancestor of {desc}")

    for label, rev in [("0e2f2b2", c_0e2), ("19541bc", c_195), ("34e2c27", c_34e)]:
        meta = git("show", "-s", "--format=%H %ci | %s", rev).decode().strip()
        print(f"commit {label}: {meta}")

    # Check that outputs_round13 and results/H153..H161.json did NOT exist in 0e2f2b2 or 19541bc
    for label, rev in [("0e2f2b2", c_0e2), ("19541bc", c_195)]:
        tree_files = git("ls-tree", "-r", "--name-only", rev, "docs/elenchus/autoresearch").decode().splitlines()
        out_files = [
            f for f in tree_files
            if "outputs_round13" in f or re.search(r"results/H1(5[3-9]|6[01])\.json$", f)
        ]
        print(f"outputs/results present at {label}: {len(out_files)}")
        if out_files:
            failures.append(f"Unexpected output/result files already committed at {label}: {out_files}")

    # Check TSV evolution across 0e2f2b2 -> 19541bc -> 34e2c27
    tsv_0e2 = git("show", f"{c_0e2}:docs/elenchus/autoresearch/round13_frozen_sha256.tsv").decode()
    tsv_195 = git("show", f"{c_195}:docs/elenchus/autoresearch/round13_frozen_sha256.tsv").decode()
    tsv_head = TSV.read_text(encoding="utf-8")

    if tsv_195 != tsv_head:
        failures.append("round13_frozen_sha256.tsv changed between 19541bc and HEAD (34e2c27)")
    else:
        print("TSV unchanged between 19541bc and HEAD (34e2c27): OK")

    lines_0e2 = tsv_0e2.splitlines()
    lines_195 = tsv_195.splitlines()
    added_in_195 = [ln for ln in lines_195 if ln not in lines_0e2]
    removed_in_195 = [ln for ln in lines_0e2 if ln not in lines_195]
    print(f"TSV diff 0e2f2b2 -> 19541bc: +{len(added_in_195)} / -{len(removed_in_195)}")
    if removed_in_195 or len(added_in_195) != 1 or not added_in_195[0].startswith("H161\t"):
        failures.append(f"Unexpected TSV diff 0e2f2b2 -> 19541bc: added={added_in_195}, removed={removed_in_195}")

    rows = [ln.split("\t") for ln in tsv_head.splitlines()[1:] if ln.strip()]
    print(f"\nChecking {len(rows)} rows from round13_frozen_sha256.tsv:")
    for row in rows:
        hid, sha_file, sha_stmt, script_rel, sha_script = row
        freeze_rev = c_195 if hid == "H161" else c_0e2
        freeze_name = "19541bc" if hid == "H161" else "0e2f2b2"

        script_path = (AUTORES / script_rel).resolve()
        rel_to_repo = script_path.relative_to(REPO).as_posix()
        script_freeze_bytes = git("show", f"{freeze_rev}:{rel_to_repo}")
        script_head_bytes = script_path.read_bytes()
        h_script_freeze = sha256_bytes(script_freeze_bytes)
        h_script_head = sha256_bytes(script_head_bytes)

        if h_script_freeze != sha_script:
            failures.append(f"{hid}: script {rel_to_repo} sha at {freeze_name} ({h_script_freeze}) != TSV ({sha_script})")
        if h_script_head != sha_script:
            failures.append(f"{hid}: script {rel_to_repo} modified after freeze ({h_script_head} != {sha_script})")

        if hid == "shared":
            print(f"  [shared] {rel_to_repo}: freeze==HEAD==TSV ({sha_script[:12]}...) OK")
            continue

        hyp_rel = f"docs/elenchus/autoresearch/hypotheses/{hid}.md"
        hyp_freeze_bytes = git("show", f"{freeze_rev}:{hyp_rel}")
        hyp_head_bytes = (REPO / hyp_rel).read_bytes()
        res_json = json.loads((AUTORES / "results" / f"{hid}.json").read_text(encoding="utf-8"))

        h_file_freeze = sha256_bytes(hyp_freeze_bytes)
        if h_file_freeze != sha_file:
            failures.append(f"{hid}: file sha at {freeze_name} ({h_file_freeze}) != TSV ({sha_file})")

        stmt_raw_freeze = extract_statement_raw(hyp_freeze_bytes.decode("utf-8"))
        stmt_raw_head = extract_statement_raw(hyp_head_bytes.decode("utf-8"))
        stmt_json = res_json["statement"]

        if stmt_raw_freeze != stmt_raw_head or stmt_raw_freeze.strip() != stmt_json:
            failures.append(f"{hid}: statement text mismatch among freeze/HEAD/results.json")

        h_stmt = sha256_bytes(stmt_raw_freeze.encode("utf-8"))
        if h_stmt != sha_stmt:
            failures.append(f"{hid}: statement sha ({h_stmt}) != TSV ({sha_stmt})")

        # Prefix check: hyp_head_bytes starts with hyp_freeze_bytes and appends "\n## Result\n..."
        if not hyp_head_bytes.startswith(hyp_freeze_bytes):
            failures.append(f"{hid}: HEAD file does not start byte-for-byte with frozen file at {freeze_name}")
        else:
            appended = hyp_head_bytes[len(hyp_freeze_bytes) :]
            if not appended.startswith(b"\n## Result\n"):
                failures.append(
                    f"{hid}: appended suffix after frozen bytes does not start with '\\n## Result\\n': {appended[:30]!r}"
                )

        # Check inline sha256 in ## Result and JSON frozen_*_sha256
        result_text = hyp_head_bytes[len(hyp_freeze_bytes) :].decode("utf-8")
        m_inline = re.search(r"sha256 of the text above:\s*([0-9a-f]{64})", result_text)
        if not m_inline or m_inline.group(1) != sha_file:
            failures.append(f"{hid}: inline sha256 mismatch")

        if (
            res_json.get("frozen_file_sha256") != sha_file
            or res_json.get("frozen_statement_sha256") != sha_stmt
            or res_json.get("frozen_script_sha256") != sha_script
        ):
            failures.append(f"{hid}: results/{hid}.json frozen_*_sha256 mismatch with TSV")

        print(
            f"  [{hid}] freeze@{freeze_name}: file==prefix OK, stmt_sha OK, inline_sha OK, script==HEAD OK"
        )

    files_195 = git("diff-tree", "--no-commit-id", "--name-only", "-r", c_195).decode().splitlines()
    expected_195 = {
        "docs/elenchus/autoresearch/experiments/h161.py",
        "docs/elenchus/autoresearch/hypotheses/H161.md",
        "docs/elenchus/autoresearch/round13_frozen_sha256.tsv",
    }
    print(f"\nFiles touched in 19541bc: {sorted(files_195)}")
    if set(files_195) != expected_195:
        failures.append(f"19541bc touched unexpected files: {files_195}")

    files_34e = git("diff-tree", "--no-commit-id", "--name-only", "-r", c_34e).decode().splitlines()
    code_touched_34e = [
        f for f in files_34e
        if f.startswith("scripts/") or (f.startswith("docs/elenchus/autoresearch/experiments/") and f.endswith(".py"))
    ]
    print(f"Experiment/tool scripts touched in 34e2c27: {code_touched_34e}")
    if code_touched_34e:
        failures.append(f"34e2c27 modified scripts after freeze: {code_touched_34e}")

    if failures:
        print("\nFAILURES:")
        for f in failures:
            print(" -", f)
        return 1

    print("\nALL STEP 1 FREEZE CHECKS PASSED.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
