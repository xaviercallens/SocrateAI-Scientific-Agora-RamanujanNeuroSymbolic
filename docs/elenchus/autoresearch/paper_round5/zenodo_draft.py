#!/usr/bin/env python3
"""Create the Zenodo DRAFT of the round-5 article, or refresh one that exists. This script cannot publish:
it holds no call to the publish action, on purpose. Publishing is done by the owner, or on the owner's word.

    python3 zenodo_draft.py                    create a draft, upload main.pdf, set the metadata, read it back
    python3 zenodo_draft.py --deposition ID    upload main.pdf again to that draft and set the metadata again

What it checks before it sends anything:
  * the working tree is clean and the branch is at its upstream commit (the PDF must come from pushed files);
  * main.pdf is newer than the files it is built from;
  * `paper_version` of verification.json starts with `version` of zenodo.json.
What it checks after: the deposit is not submitted, holds the file with the same MD5 and size, and the title.
A file that the draft holds already with the same name, MD5 and size is not sent again.

The token is read from a file (default: ~/.config/zenodo/token) and is never printed. The result, without the
token, is written to zenodo_draft.json next to this script. Exit code 1 if any check fails.
"""
from __future__ import annotations

import argparse
import datetime
import hashlib
import json
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
API = "https://zenodo.org/api/deposit/depositions"
PDF = HERE / "main.pdf"
RECORD = HERE.parent / "verification" / "round5" / "verification.json"
SOURCES = [HERE / "main.tex", HERE / "build_paper.py", HERE / "lean_statements.py", RECORD]
AGENT = "zenodo-draft-script/1.0"


def git(*args: str) -> str:
    return subprocess.run(["git", "-C", str(HERE), *args], check=True, capture_output=True, text=True).stdout.strip()


def call(method: str, url: str, token: str, body: bytes | None = None,
         content_type: str | None = None) -> tuple[int, object]:
    request = urllib.request.Request(url, data=body, method=method)
    request.add_header("Authorization", "Bearer " + token)
    request.add_header("User-Agent", AGENT)
    if content_type:
        request.add_header("Content-Type", content_type)
    try:
        with urllib.request.urlopen(request, timeout=120) as answer:
            raw, status = answer.read(), answer.status
    except urllib.error.HTTPError as error:
        raw, status = error.read(), error.code
    try:
        return status, json.loads(raw.decode("utf-8")) if raw else None
    except ValueError:
        return status, raw[:300].decode("utf-8", "replace")


def held_files(deposit: dict) -> list[tuple[str, str, int]]:
    """(name, MD5, size) of the files a deposit holds."""
    return [(f.get("filename"), str(f.get("checksum", "")).replace("md5:", ""), int(f.get("filesize") or 0))
            for f in deposit.get("files", [])]


def fail(message: str) -> None:
    print("FAIL: " + message)
    sys.exit(1)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--deposition", type=int, help="id of an existing draft to refresh")
    parser.add_argument("--token-file", type=Path, default=Path.home() / ".config" / "zenodo" / "token")
    parser.add_argument("--file-name", default="lean4_proofs_five_statements_round5_draft.pdf")
    args = parser.parse_args()

    # --- checks before anything is sent ---------------------------------------------------------------
    if git("status", "--porcelain", "--untracked-files=no"):
        fail("tracked files are modified: commit and push first, then rebuild the PDF")
    head, upstream = git("rev-parse", "HEAD"), git("rev-parse", "@{u}")
    if head != upstream:
        fail(f"HEAD {head[:7]} is not the upstream commit {upstream[:7]}: push first")
    if not PDF.is_file():
        fail("main.pdf is missing: run build_paper.py")
    stale = [p.name for p in SOURCES if p.stat().st_mtime > PDF.stat().st_mtime]
    if stale:
        fail("main.pdf is older than " + ", ".join(stale) + ": rebuild it")
    record = json.loads(RECORD.read_text(encoding="utf-8"))
    metadata = json.loads((HERE / "zenodo.json").read_text(encoding="utf-8"))["metadata"]
    if not record["paper_version"].startswith(metadata["version"]):
        fail(f"paper_version {record['paper_version']!r} does not start with version {metadata['version']!r}")
    date = datetime.datetime.strptime(record["paper_date"], "%d %B %Y").date().isoformat()
    metadata["publication_date"] = date
    metadata["notes"] += f" This PDF was built from the files of commit {head[:7]} of the repository."
    data = PDF.read_bytes()
    md5, sha256 = hashlib.md5(data).hexdigest(), hashlib.sha256(data).hexdigest()
    token = args.token_file.read_text(encoding="utf-8").strip()
    if not token:
        fail("the token file is empty")

    # --- the draft ------------------------------------------------------------------------------------
    if args.deposition is None:
        status, drafts = call("GET", API + "?" + urllib.parse.urlencode({"status": "draft", "size": 100}), token)
        if status != 200 or not isinstance(drafts, list):
            fail(f"listing the drafts: HTTP {status}")
        same = [d["id"] for d in drafts if d.get("title") == metadata["title"] and not d.get("submitted")]
        if same:
            fail(f"a draft with this title exists already (id {same}): pass --deposition")
        status, deposit = call("POST", API, token, b"{}", "application/json")
        if status != 201:
            fail(f"creating the draft: HTTP {status}: {deposit}")
    else:
        status, deposit = call("GET", f"{API}/{args.deposition}", token)
        if status != 200:
            fail(f"reading deposit {args.deposition}: HTTP {status}")
        if deposit.get("submitted"):
            fail(f"deposit {args.deposition} is published: a published version is not changed by this script")
    ident = deposit["id"]
    bucket = deposit["links"]["bucket"]

    wanted = (args.file_name, md5, len(data))
    if wanted in held_files(deposit):
        print(f"draft {ident} holds the file already (same name, MD5 and size): not sent again")
    else:
        status, sent = call("PUT", bucket + "/" + urllib.parse.quote(args.file_name), token, data,
                            "application/octet-stream")
        if status not in (200, 201):
            # the server can answer 504 after it has stored the file: look before giving up
            time.sleep(15)
            again, deposit = call("GET", f"{API}/{ident}", token)
            if again != 200 or wanted not in held_files(deposit):
                fail(f"uploading the file to draft {ident}: HTTP {status}: {str(sent)[:120]}")
            print(f"upload answered HTTP {status}, but draft {ident} holds the file with the same MD5 and size")
    status, answer = call("PUT", f"{API}/{ident}", token,
                          json.dumps({"metadata": metadata}).encode("utf-8"), "application/json")
    if status != 200:
        fail(f"setting the metadata of draft {ident}: HTTP {status}: {answer}")

    # --- read it back ---------------------------------------------------------------------------------
    status, back = call("GET", f"{API}/{ident}", token)
    if status != 200:
        fail(f"reading draft {ident} back: HTTP {status}")
    files = held_files(back)
    checks = {
        "not submitted": back.get("submitted") is False,
        "state is unsubmitted": back.get("state") == "unsubmitted",
        "one file, same name, MD5 and size": files == [wanted],
        "title": back.get("metadata", {}).get("title") == metadata["title"],
        "version": back.get("metadata", {}).get("version") == metadata["version"],
        "licence": str(back.get("metadata", {}).get("license", "")).lower() == metadata["license"],
        "creators": [(c.get("name"), c.get("affiliation")) for c in back.get("metadata", {}).get("creators", [])]
                    == [(c["name"], c["affiliation"]) for c in metadata["creators"]],
    }
    result = {
        "deposition": ident,
        "state": back.get("state"),
        "submitted": back.get("submitted"),
        "page": back.get("links", {}).get("html"),
        "reserved_doi": back.get("metadata", {}).get("prereserve_doi", {}).get("doi"),
        "file": {"name": args.file_name, "bytes": len(data), "md5": md5, "sha256": sha256},
        "built_from_commit": head[:7],
        "reviewed_commit": record["reviewed_commit"],
        "version": metadata["version"],
        "paper_version_printed_in_the_pdf": record["paper_version"],
        "publication_date": date,
        "written": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC"),
        "checks": checks,
        "note": "A draft. The reserved DOI does not resolve until the deposit is published. The PDF says "
                "'draft, not published' on its first page: set the final version, commit, push, rebuild and "
                "run this script again with --deposition before any publication.",
    }
    (HERE / "zenodo_draft.json").write_text(json.dumps(result, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    for name, ok in checks.items():
        print(("ok    " if ok else "WRONG ") + name)
    print(f"draft {ident}: state {result['state']}, submitted {result['submitted']}, file {len(data)} bytes, "
          f"MD5 {md5}, reserved DOI {result['reserved_doi']}")
    if not all(checks.values()):
        fail("the draft read back differs from what was sent")
    print("RESULT: draft written and read back; nothing is published")


if __name__ == "__main__":
    main()
