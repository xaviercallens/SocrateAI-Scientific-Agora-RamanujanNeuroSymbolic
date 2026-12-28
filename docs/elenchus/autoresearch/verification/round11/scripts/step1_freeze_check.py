#!/usr/bin/env python3
"""Step 1: Verify frozen hypothesis statements against round11_frozen_sha256.tsv and commit f868afb."""
import hashlib
import json
import pathlib
import subprocess

REPO = pathlib.Path("/mnt/data/xdev-cache/agora-wt/agy/SocrateAI-Scientific-RajMathRecovery/round11-reading")
OUT = pathlib.Path("/mnt/data/xdev-cache/agora-wt/agy-round11-out")
TSV = REPO / "docs/elenchus/autoresearch/round11_frozen_sha256.tsv"
HYP_DIR = REPO / "docs/elenchus/autoresearch/hypotheses"
FREEZE_COMMIT = "f868afb"


def sha256_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def git_show(commit: str, relpath: str) -> bytes:
    return subprocess.check_output(["git", "-C", str(REPO), "show", f"{commit}:{relpath}"])


def main() -> None:
    rows = []
    lines = TSV.read_text(encoding="utf-8").splitlines()
    header = lines[0].split("\t")
    assert header == ["id", "sha256_file_at_freeze", "sha256_statement_text"], f"Unexpected header: {header}"

    tsv_at_freeze = git_show(FREEZE_COMMIT, "docs/elenchus/autoresearch/round11_frozen_sha256.tsv").decode("utf-8")
    tsv_unchanged = (tsv_at_freeze == TSV.read_text(encoding="utf-8"))

    for line in lines[1:]:
        if not line.strip():
            continue
        hid, sha_file_expected, sha_stmt_expected = line.split("\t")
        rel = f"docs/elenchus/autoresearch/hypotheses/{hid}.md"
        cur_text = (HYP_DIR / f"{hid}.md").read_text(encoding="utf-8")
        freeze_bytes = git_show(FREEZE_COMMIT, rel)
        freeze_text = freeze_bytes.decode("utf-8")

        assert "## Result" in cur_text, f"{hid}: missing '## Result'"
        above_result, below_result = cur_text.split("## Result", 1)
        above_rstripped_nl = (above_result.rstrip() + "\n").encode("utf-8")
        sha_above = sha256_bytes(above_rstripped_nl)
        sha_freeze_raw = sha256_bytes(freeze_bytes)

        # Also check what sha256_statement_text in TSV hashes (e.g. "## Statement" section)
        stmt_sec = ""
        if "## Statement" in above_result:
            after_stmt = above_result.split("## Statement", 1)[1]
            stmt_body = after_stmt.split("\n## ", 1)[0]
            stmt_sec = stmt_body.strip()
        sha_stmt_strip = sha256_bytes(stmt_sec.encode("utf-8"))
        sha_stmt_strip_nl = sha256_bytes((stmt_sec + "\n").encode("utf-8"))

        # Check what freeze_text looked like relative to above_result
        freeze_above = freeze_text.split("## Result", 1)[0] if "## Result" in freeze_text else freeze_text
        freeze_above_rstripped_nl = (freeze_above.rstrip() + "\n").encode("utf-8")
        sha_freeze_above = sha256_bytes(freeze_above_rstripped_nl)

        # Check hash cited inline in "## Result"
        inline_match = sha_file_expected in below_result

        row = {
            "id": hid,
            "sha_file_expected": sha_file_expected,
            "sha_freeze_raw": sha_freeze_raw,
            "sha_above_rstripped_nl": sha_above,
            "sha_freeze_above_rstripped_nl": sha_freeze_above,
            "matches_above_rstripped_nl": (sha_above == sha_file_expected),
            "matches_freeze_raw": (sha_freeze_raw == sha_file_expected),
            "unchanged_since_freeze": (above_rstripped_nl == freeze_above_rstripped_nl),
            "freeze_had_result_header": ("## Result" in freeze_text),
            "freeze_tail": repr(freeze_text[-120:]),
            "sha_stmt_expected": sha_stmt_expected,
            "sha_stmt_strip": sha_stmt_strip,
            "sha_stmt_strip_nl": sha_stmt_strip_nl,
            "inline_result_hash_matches": inline_match,
        }
        rows.append(row)

    out_data = {
        "head": subprocess.check_output(["git", "-C", str(REPO), "rev-parse", "--short", "HEAD"]).decode().strip(),
        "freeze_commit": FREEZE_COMMIT,
        "tsv_unchanged_since_freeze": tsv_unchanged,
        "rows": rows,
    }
    out_path = OUT / "step1_freeze_check.json"
    out_path.write_text(json.dumps(out_data, indent=2), encoding="utf-8")
    print(json.dumps(out_data, indent=2))


if __name__ == "__main__":
    main()
