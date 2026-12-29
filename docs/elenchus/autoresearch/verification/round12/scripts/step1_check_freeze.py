#!/usr/bin/env python3
"""Step 1: Verify round 12 freeze against commit 3eb3cbc and HEAD (433175b)."""
import csv
import hashlib
import subprocess
from pathlib import Path

REPO = Path("/mnt/data/xdev-cache/agora-wt/agy/SocrateAI-Scientific-RajMathRecovery/round12-reading")
AUTORES = REPO / "docs/elenchus/autoresearch"
TSV = AUTORES / "round12_frozen_sha256.tsv"


def git_bytes(rev_path: str) -> bytes:
    return subprocess.check_output(["git", "-C", str(REPO), "show", rev_path])


def sha256_hex(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def extract_statement_section(md_text: str) -> str:
    marker = "## Statement\n"
    idx = md_text.index(marker) + len(marker)
    rest = md_text[idx:]
    next_sec = rest.index("\n## ")
    return rest[:next_sec].strip()


def main() -> None:
    head = subprocess.check_output(["git", "-C", str(REPO), "rev-parse", "HEAD"]).decode().strip()
    freeze = subprocess.check_output(["git", "-C", str(REPO), "rev-parse", "3eb3cbc"]).decode().strip()
    print(f"HEAD   = {head}")
    print(f"FREEZE = {freeze}")

    diff_stat = subprocess.check_output(
        ["git", "-C", str(REPO), "diff", "--name-status", "3eb3cbc..HEAD"]
    ).decode()
    print("\n--- git diff --name-status 3eb3cbc..HEAD ---")
    print(diff_stat.strip())

    # Check if round12_frozen_sha256.tsv itself changed since 3eb3cbc
    tsv_freeze = git_bytes("3eb3cbc:docs/elenchus/autoresearch/round12_frozen_sha256.tsv")
    tsv_head = TSV.read_bytes()
    print(f"\nround12_frozen_sha256.tsv unchanged since 3eb3cbc: {tsv_freeze == tsv_head}")

    print("\n--- Checking rows of round12_frozen_sha256.tsv ---")
    all_ok = True
    with TSV.open("r", encoding="utf-8") as f:
        reader = csv.DictReader(f, delimiter="\t")
        for row in reader:
            hid = row["id"]
            f_hash = row["sha256_file_at_freeze"]
            s_hash = row["sha256_statement_text"]
            script_rel = row["script"]
            sc_hash = row["sha256_script"]

            # Resolve script path relative to docs/elenchus/autoresearch
            script_abs = (AUTORES / script_rel).resolve()
            script_repo_rel = script_abs.relative_to(REPO).as_posix()
            sc_bytes_freeze = git_bytes(f"3eb3cbc:{script_repo_rel}")
            sc_bytes_head = script_abs.read_bytes()
            h_sc_freeze = sha256_hex(sc_bytes_freeze)
            h_sc_head = sha256_hex(sc_bytes_head)
            sc_ok = (h_sc_freeze == sc_hash == h_sc_head)
            print(
                f"[{hid}] script {script_repo_rel}: "
                f"tsv==freeze={h_sc_freeze == sc_hash}, freeze==HEAD={h_sc_freeze == h_sc_head} "
                f"({h_sc_head})"
            )
            if not sc_ok:
                all_ok = False

            if hid in ("H150", "H151", "H152"):
                hyp_rel = f"docs/elenchus/autoresearch/hypotheses/{hid}.md"
                hyp_freeze = git_bytes(f"3eb3cbc:{hyp_rel}")
                hyp_head = (REPO / hyp_rel).read_bytes()
                h_hyp_freeze = sha256_hex(hyp_freeze)
                print(
                    f"[{hid}] hyp at 3eb3cbc == sha256_file_at_freeze: "
                    f"{h_hyp_freeze == f_hash} ({h_hyp_freeze})"
                )
                if h_hyp_freeze != f_hash:
                    all_ok = False

                # Check how HEAD compares to freeze around '## Result'
                marker = b"\n## Result\n"
                if marker not in hyp_head:
                    print(f"[{hid}] ERROR: '## Result' not found in HEAD {hyp_rel}")
                    all_ok = False
                else:
                    # Does hyp_head start with exact hyp_freeze?
                    starts_exact = hyp_head.startswith(hyp_freeze)
                    suffix = hyp_head[len(hyp_freeze):]
                    before_result = hyp_head.split(b"\n## Result\n")[0] + b"\n"
                    print(
                        f"[{hid}] HEAD.startswith(freeze_bytes)={starts_exact}, "
                        f"before_'## Result\\n' == freeze_bytes: {before_result == hyp_freeze}, "
                        f"suffix starts with: {suffix[:45]!r}"
                    )
                    if not (starts_exact and before_result == hyp_freeze):
                        all_ok = False

                    # Check quoted sha256 inside ## Result
                    head_text = hyp_head.decode("utf-8")
                    quoted_ok = f"(sha256 of the text above: {f_hash})" in head_text
                    print(f"[{hid}] Result quotes exact freeze sha256: {quoted_ok}")

                # Check statement text hash
                stmt_freeze = extract_statement_section(hyp_freeze.decode("utf-8"))
                stmt_head = extract_statement_section(hyp_head.decode("utf-8"))
                # Test candidate encodings (with or without trailing newline)
                candidates = {
                    "strip": sha256_hex(stmt_freeze.encode("utf-8")),
                    "strip+nl": sha256_hex((stmt_freeze + "\n").encode("utf-8")),
                }
                matched_mode = [k for k, v in candidates.items() if v == s_hash]
                print(
                    f"[{hid}] statement_text freeze==HEAD: {stmt_freeze == stmt_head}, "
                    f"sha256_statement_text match: {matched_mode} (tsv={s_hash})"
                )
                if not matched_mode or stmt_freeze != stmt_head:
                    # Let's inspect exact lines around ## Statement if strip didn't match
                    raw = hyp_freeze.decode("utf-8")
                    i0 = raw.index("## Statement")
                    i1 = raw.index("## Subject")
                    for label, seg in [
                        ("from_##_to_##", raw[i0:i1]),
                        ("from_##_to_##_strip", raw[i0:i1].strip()),
                        ("body_raw", raw[i0 + len("## Statement\n"):i1]),
                        ("body_lstrip", raw[i0 + len("## Statement\n"):i1].lstrip()),
                    ]:
                        if sha256_hex(seg.encode("utf-8")) == s_hash:
                            matched_mode.append(label)
                    print(f"    fallback modes checked: {matched_mode}")
                    if not matched_mode or stmt_freeze != stmt_head:
                        all_ok = False

    print(f"\nOVERALL STEP 1 FREEZE CHECK: {'PASS' if all_ok else 'FAIL'}")


if __name__ == "__main__":
    main()
