#!/usr/bin/env python3
"""Create the Zenodo DRAFT of the research journal on the five principles, or refresh one that exists. This
script cannot publish:
it holds no call to the publish action, on purpose. Publishing is done by the owner, or on the owner's word.

    python3 zenodo_draft.py                    create a draft, upload the files, set the metadata, read it back
    python3 zenodo_draft.py --deposition ID    upload the files again to that draft and set the metadata again

The files: main.pdf; main.tex; and a zip of the LaTeX sources (main.tex and generated/, the files that the
builder writes), with which the .tex compiles under XeLaTeX without the repository.
    python3 zenodo_draft.py --working-tree     the same from files that are not committed or not pushed (see below)

What it checks before it sends anything:
  * the working tree is clean and the branch is at its upstream commit (the PDF must come from pushed files);
  * main.pdf is newer than the files it is built from;
  * `paper_version` of paper.json starts with `version` of zenodo.json.
With --working-tree the first check is replaced by three others: the PDF itself must say that it was built from a
working tree (the builder writes that sentence on the first page), the printed version must contain the word
"draft", and the notes of the deposit say in capitals that the draft is not for publication in this state. A draft
made that way has to be refreshed with --deposition, without --working-tree, after a commit and a push.
What it checks after: the deposit is not submitted, holds exactly these files with the same MD5 and size, and the
title.
The sentence of the description and of the notes on the reading by a second model family is written from
verification.json (or says that no such reading exists): zenodo.json holds only the places VERIFICATION_SENTENCE
and VERIFICATION_NOTE, and the script refuses to send metadata in which one is left.

The token is read from a file (default: ~/.config/zenodo/token) and is never printed. The result, without the
token, is written to zenodo_draft.json next to this script. Exit code 1 if any check fails.
"""
from __future__ import annotations

import argparse
import datetime
import hashlib
import importlib.util
import json
import re
import subprocess
import sys
import time
import urllib.parse
import zipfile
import io
from pathlib import Path

HERE = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("zenodo_round5", HERE.parent / "paper_round5" / "zenodo_draft.py")
base = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(base)  # the HTTP helper, the reading of held files and fail() of the round-5 script
call, held_files, fail, API = base.call, base.held_files, base.fail, base.API

PDF = HERE / "main.pdf"
RECORD = HERE / "paper.json"
REPO = HERE.parents[3]
SOURCES = [p for p in [HERE / "main.tex", HERE / "build_paper.py", RECORD, HERE / "ci_run.json",
                        HERE / "verification.json", HERE.parent / "register" / "make_register.py",
                        HERE / "round9.tex", HERE / "round10.tex", HERE / "round10_facts.py",
                        REPO / "dualscale/lean/DualScale/Elenchus/Autoresearch/PrinciplesOpenItems.lean",
                        REPO / "dualscale/lean/DualScale/Elenchus/Autoresearch/Principles.lean",
                        REPO / "dualscale/rust/elenchus_checks/OUTPUT.jsonl",
                        HERE.parent / "programme" / "catalan_involution_output.txt",
                        HERE.parent / "programme" / "involution_tower_output.txt",
                        HERE.parent / "programme" / "explore_mordell5_output.txt"] if p.is_file()]


def git(*args: str) -> str:
    return subprocess.run(["git", "-C", str(HERE), *args], check=True, capture_output=True, text=True).stdout.strip()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--deposition", type=int, help="id of an existing draft to refresh")
    parser.add_argument("--working-tree", action="store_true",
                        help="allow files that are not committed or not pushed; the draft is marked as such")
    parser.add_argument("--token-file", type=Path, default=Path.home() / ".config" / "zenodo" / "token")
    parser.add_argument("--file-name", default="five_principles_research_journal_draft.pdf")
    parser.add_argument("--tex-name", default="five_principles_research_journal_draft.tex")
    parser.add_argument("--zip-name", default="five_principles_research_journal_latex_sources.zip")
    parser.add_argument("--remove-others", action="store_true",
                        help="delete from the draft the files that are not among the three sent (e.g. older names)")
    parser.add_argument("--allow-final-version", action="store_true",
                        help="with --working-tree: accept a paper_version without the word draft (a dry check)")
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
        if "draft" not in record["paper_version"] and not args.allow_final_version:
            fail("--working-tree is for drafts only: paper_version does not contain the word draft")
        metadata["notes"] += (f" DRAFT BUILT FROM A WORKING TREE (commit {head[:7]}, {len(dirty)} path{'' if len(dirty) == 1 else 's'} not committed"
                              f"{'' if head == upstream else ', commit not pushed'}): NOT FOR PUBLICATION IN THIS STATE. "
                              "Commit, push, rebuild the PDF and refresh this draft first.")
    # the sentence on the cross-family reading is written from verification.json, never typed in zenodo.json
    v_path = HERE / "verification.json"
    if v_path.is_file():
        ver = json.loads(v_path.read_text(encoding="utf-8"))
        sentence = (f"A model of another family ({ver['model']}) read {ver['text_state']}, at commit "
                    f"{ver['commit'][:7]}, and returned the verdict {ver['verdict']} with {len(ver['findings'])} "
                    "findings; the PDF lists them with what was done with each.")
        if ver.get("earlier"):
            sentence += " " + ver["earlier"]
        if ver.get("second_look"):
            sentence += " " + ver["second_look"]
        elif not ver.get("reread_after_corrections", False):
            sentence += " The corrections made after that reading have not been read again by that model."
        if ver.get("final_look"):
            sentence += " " + ver["final_look"]
        note = (f"Cross-family reading: {ver['model']}, of the parts new in this version, verdict {ver['verdict']}, "
                f"{len(ver['findings'])} findings" + ("; then a second look and a final look at the corrections"
                                                      if ver.get("final_look") else "") + ".")
    else:
        sentence = "No model of another family has read this text yet."
        note = "Not read by a model of another family."
    esc = sentence.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    for key, place, value in (("description", "VERIFICATION_SENTENCE", esc), ("notes", "VERIFICATION_NOTE", note)):
        if metadata[key].count(place) != 1:
            fail(f"zenodo.json: the {key} must hold the place {place} exactly once")
        metadata[key] = metadata[key].replace(place, value)
    if "VERIFICATION_" in json.dumps(metadata):
        fail("zenodo.json: a place for the verification sentence is left unfilled")
    # the counts that the description states must be those of the PDF (generated/facts.tex, the open table)
    def fact(name: str) -> str:
        found = re.findall(r"\\newcommand\{\\" + name + r"\}\{([^{}]*)\}", facts)
        if len(found) != 1:
            fail(f"generated/facts.tex: no single value for {name}")
        return found[0]
    words = ("zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen "
             "seventeen eighteen nineteen twenty").split()
    words += ["twenty-" + w for w in words[1:10]]  # up to twenty-nine
    tex_text = (HERE / "main.tex").read_text(encoding="utf-8")
    open_table = tex_text[:tex_text.index("\\label{tab:open}")]
    open_table = open_table[open_table.rindex("\\begin{longtable}"):]
    n_open = len(re.findall(r"^O\d+b? &", open_table, re.M))
    stated = [f"{fact('NHyp')} statements in {words[int(fact('NRounds'))]} rounds ({fact('NKeep')} kept, "
              f"{fact('NKnown')} known (found in the literature, classical or elementary), {fact('NFalse')} refuted, {fact('NDiscard')} discarded)",
              f"one workflow builds {words[int(fact('NModulesCI'))]} modules",
              f"of their {fact('NLedgerCI')} theorems and lemmas",
              f"{words[n_open]} remain open"]
    missing = [s for s in stated if s not in metadata["description"]]
    if missing:
        fail("zenodo.json: the description does not state " + "; ".join(repr(s) for s in missing))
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
    payload = {args.file_name: data, args.tex_name: (HERE / "main.tex").read_bytes(), args.zip_name: latex_zip()}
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

    wanted_all = sorted((name, hashlib.md5(blob).hexdigest(), len(blob)) for name, blob in payload.items())
    for (name, blob), wanted in ((item, (item[0], hashlib.md5(item[1]).hexdigest(), len(item[1])))
                                 for item in payload.items()):
        if wanted in held_files(deposit):
            print(f"draft {ident} holds {name} already (same name, MD5 and size): not sent again")
            continue
        status, sent = call("PUT", bucket + "/" + urllib.parse.quote(name), token, blob, "application/octet-stream")
        if status not in (200, 201):
            time.sleep(15)  # the server can answer 504 after it has stored the file: look before giving up
            again, deposit = call("GET", f"{API}/{ident}", token)
            if again != 200 or wanted not in held_files(deposit):
                fail(f"uploading {name} to draft {ident}: HTTP {status}: {str(sent)[:120]}")
            print(f"upload answered HTTP {status}, but draft {ident} holds {name} with the same MD5 and size")
    if args.remove_others:
        status, listing = call("GET", f"{API}/{ident}/files", token)
        if status != 200 or not isinstance(listing, list):
            fail(f"listing the files of draft {ident}: HTTP {status}")
        for f in listing:
            if f.get("filename") not in payload:
                st, _ = call("DELETE", f"{API}/{ident}/files/{f['id']}", token)
                if st not in (200, 204):
                    fail(f"removing {f.get('filename')} from draft {ident}: HTTP {st}")
                print(f"removed {f.get('filename')} from draft {ident}")
        status, deposit = call("GET", f"{API}/{ident}", token)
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
        "the files, same names, MD5 and sizes, and no other": sorted(files) == wanted_all,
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
        "files": [{"name": n, "bytes": len(b), "md5": hashlib.md5(b).hexdigest(),
                   "sha256": hashlib.sha256(b).hexdigest()} for n, b in payload.items()],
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
                f"'version {record['paper_version']}' on its first page" + (
                    " and that it was built from a working tree: commit, push, rebuild and run this script again "
                    "with --deposition and without --working-tree before any publication."
                    if args.working_tree else
                    ": set the final version, commit, push, rebuild and run this script again with --deposition "
                    "before any publication."),
    }
    (HERE / "zenodo_draft.json").write_text(json.dumps(result, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    for name, ok in checks.items():
        print(("ok    " if ok else "WRONG ") + name)
    print(f"draft {ident}: state {result['state']}, submitted {result['submitted']}, files "
          + ", ".join(f"{f['name']} ({f['bytes']} bytes)" for f in result["files"])
          + f", reserved DOI {result['reserved_doi']}")
    if not all(checks.values()):
        fail("the draft read back differs from what was sent")
    # the README states what the draft holds: written here, from the result, never typed
    readme = HERE / "README.md"
    text = readme.read_text(encoding="utf-8")
    begin, end = "<!-- draft-state:begin -->", "<!-- draft-state:end -->"
    block = f"{begin}\n{readme_state(result)}{end}"
    if text.count(begin) == 1 and text.count(end) == 1:
        text = text[:text.index(begin)] + block + text[text.index(end) + len(end):]
    else:
        text = text.rstrip("\n") + "\n\n" + block + "\n"
    readme.write_text(text, encoding="utf-8")
    print("README.md: section 'State of the draft' written from zenodo_draft.json")
    print("RESULT: draft written and read back; nothing is published")


def latex_zip() -> bytes:
    """main.tex and generated/, the files XeLaTeX and BibTeX read; fixed dates, so the same files give the same zip."""
    names = ["main.tex"] + sorted(f"generated/{p.name}" for p in (HERE / "generated").iterdir() if p.is_file())
    if len(names) < 5:
        fail("generated/ is missing or incomplete: run build_paper.py")
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
        for name in names:
            info = zipfile.ZipInfo(name, date_time=(2026, 12, 27, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(info, (HERE / name).read_bytes())
    return buf.getvalue()


def readme_state(result: dict) -> str:
    """The paragraph of README.md on the draft, from the content of zenodo_draft.json."""
    if result["built_from_working_tree"]:
        built = (f"a working tree (commit `{result['built_from_commit']}` with {result['paths_not_committed']} "
                 f"path{'' if result['paths_not_committed'] == 1 else 's'} not committed{'' if result['commit_is_pushed'] else ', commit not pushed'}) and says so on its "
                 "first page; the notes of the deposit say that it is not for publication in that state")
    else:
        built = f"the files of commit `{result['built_from_commit']}`, which is pushed, and says so on its first page"
    return ("## State of the draft\n\n"
            f"Deposit {result['deposition']} on Zenodo, state `{result['state']}` (a draft: visible to the owner of "
            f"the account only; the reserved DOI {result['reserved_doi']} does not resolve until publication). "
            f"Written on {result['written']}: the PDF it holds ({result['file']['bytes']} bytes, MD5 "
            f"`{result['file']['md5']}`) was built from {built}. The version printed is "
            f"\"{result['paper_version_printed_in_the_pdf']}\". With it: "
            + ", ".join(f"`{f['name']}` ({f['bytes']} bytes)" for f in result.get("files", [])[1:])
            + " (the LaTeX source, and the zip with which it compiles). This paragraph is written by "
            "`zenodo_draft.py` from `zenodo_draft.json`.\n")


if __name__ == "__main__":
    main()
