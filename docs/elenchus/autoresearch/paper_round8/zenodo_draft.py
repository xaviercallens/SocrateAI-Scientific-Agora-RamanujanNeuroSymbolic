#!/usr/bin/env python3
"""Create the Zenodo DRAFT of the round-8 article, or refresh one that exists. This script cannot publish:
it holds no call to the publish action, on purpose. Publishing is done by the owner, or on the owner's word.

    python3 zenodo_draft.py                    create a draft, upload main.pdf, set the metadata, read it back
    python3 zenodo_draft.py --deposition ID    upload main.pdf again to that draft and set the metadata again
    python3 zenodo_draft.py --working-tree     the same from files that are not committed or not pushed (see below)

What it checks before it sends anything:
  * the working tree is clean and the branch is at its upstream commit (the PDF must come from pushed files);
  * main.pdf is newer than the files it is built from;
  * `paper_version` of paper.json starts with `version` of zenodo.json.
With --working-tree the first check is replaced by three others: the PDF itself must say that it was built from a
working tree (the builder writes that sentence on the first page), the printed version must contain the word
"draft", and the notes of the deposit say in capitals that the draft is not for publication in this state. A draft
made that way has to be refreshed with --deposition, without --working-tree, after a commit and a push.
What it checks after: the deposit is not submitted, holds the file with the same MD5 and size, and the title.

The token is read from a file (default: ~/.config/zenodo/token) and is never printed. The result, without the
token, is written to zenodo_draft.json next to this script. Exit code 1 if any check fails.
"""
from __future__ import annotations

import argparse
import datetime
import hashlib
import importlib.util
import json
import subprocess
import sys
import time
import urllib.parse
from pathlib import Path

HERE = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("zenodo_round5", HERE.parent / "paper_round5" / "zenodo_draft.py")
base = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(base)  # the HTTP helper, the reading of held files and fail() of the round-5 script
call, held_files, fail, API = base.call, base.held_files, base.fail, base.API

PDF = HERE / "main.pdf"
RECORD = HERE / "paper.json"
REPO = HERE.parents[3]
SOURCES = [HERE / "main.tex", HERE / "build_paper.py", RECORD, HERE.parent / "register" / "make_register.py",
           HERE.parent / "results" / "H88.json", REPO / "dualscale/rust/elenchus_checks/OUTPUT.jsonl",
           REPO / "dualscale/rust/elenchus_checks/PROBE_OUTPUT.jsonl",
           HERE.parent / "programme" / "involution_tower_output.txt", HERE.parent / "programme" / "explore_mordell5_output.txt"]


def git(*args: str) -> str:
    return subprocess.run(["git", "-C", str(HERE), *args], check=True, capture_output=True, text=True).stdout.strip()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--deposition", type=int, help="id of an existing draft to refresh")
    parser.add_argument("--working-tree", action="store_true",
                        help="allow files that are not committed or not pushed; the draft is marked as such")
    parser.add_argument("--token-file", type=Path, default=Path.home() / ".config" / "zenodo" / "token")
    parser.add_argument("--file-name", default="register_involution_mordell_round8_draft.pdf")
    args = parser.parse_args()

    # --- checks before anything is sent ---------------------------------------------------------------
    dirty = [line for line in git("status", "--porcelain").splitlines() if line.strip()]
    head, upstream = git("rev-parse", "HEAD"), git("rev-parse", "@{u}")
    record = json.loads(RECORD.read_text(encoding="utf-8"))
    metadata = json.loads((HERE / "zenodo.json").read_text(encoding="utf-8"))["metadata"]
    facts = (HERE / "generated" / "facts.tex").read_text(encoding="utf-8")
    if not args.working_tree:
        if dirty:
            fail(f"{len(dirty)} paths are modified or not committed: commit and push first, then rebuild the PDF "
                 "(or pass --working-tree for a draft that says so)")
        if head != upstream:
            fail(f"HEAD {head[:7]} is not the upstream commit {upstream[:7]}: push first")
        if "a working tree" in facts:
            fail("the PDF was built from a working tree: rebuild it from the committed files")
        metadata["notes"] += f" This PDF was built from the files of commit {head[:7]} of the repository."
    else:
        if dirty and "a working tree" not in facts:
            fail("the files are not committed and the PDF does not say so: run build_paper.py again")
        if "draft" not in record["paper_version"]:
            fail("--working-tree is for drafts only: paper_version does not contain the word draft")
        metadata["notes"] += (f" DRAFT BUILT FROM A WORKING TREE (commit {head[:7]}, {len(dirty)} paths not committed"
                              f"{'' if head == upstream else ', commit not pushed'}): NOT FOR PUBLICATION IN THIS STATE. "
                              "Commit, push, rebuild the PDF and refresh this draft first.")
    if not PDF.is_file():
        fail("main.pdf is missing: run build_paper.py")
    stale = [p.name for p in SOURCES if p.stat().st_mtime > PDF.stat().st_mtime]
    if stale:
        fail("main.pdf is older than " + ", ".join(stale) + ": rebuild it")
    if not record["paper_version"].startswith(metadata["version"]):
        fail(f"paper_version {record['paper_version']!r} does not start with version {metadata['version']!r}")
    date = datetime.datetime.strptime(record["paper_date"], "%d %B %Y").date().isoformat()
    metadata["publication_date"] = date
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
    held = held_files(deposit)
    if wanted in held:
        print(f"draft {ident} holds the file already (same name, MD5 and size): not sent again")
    else:
        status, sent = call("PUT", bucket + "/" + urllib.parse.quote(args.file_name), token, data,
                            "application/octet-stream")
        if status not in (200, 201):
            time.sleep(15)  # the server can answer 504 after it has stored the file: look before giving up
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
        "notes say what the PDF was built from": back.get("metadata", {}).get("notes") == metadata["notes"],
    }
    result = {
        "deposition": ident,
        "state": back.get("state"),
        "submitted": back.get("submitted"),
        "page": back.get("links", {}).get("html"),
        "reserved_doi": back.get("metadata", {}).get("prereserve_doi", {}).get("doi"),
        "file": {"name": args.file_name, "bytes": len(data), "md5": md5, "sha256": sha256},
        "built_from_commit": head[:7],
        "built_from_working_tree": bool(args.working_tree),
        "paths_not_committed": len(dirty),
        "commit_is_pushed": head == upstream,
        "version": metadata["version"],
        "paper_version_printed_in_the_pdf": record["paper_version"],
        "publication_date": date,
        "written": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC"),
        "checks": checks,
        "note": "A draft. The reserved DOI does not resolve until the deposit is published. The PDF says "
                "'draft, not published' on its first page" + (
                    " and that it was built from a working tree: commit, push, rebuild and run this script again "
                    "with --deposition and without --working-tree before any publication."
                    if args.working_tree else
                    ": set the final version, commit, push, rebuild and run this script again with --deposition "
                    "before any publication."),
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
