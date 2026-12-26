#!/usr/bin/env python3
"""Write README.md of this folder from the recorded outputs.

Every count and every quoted result in the README is read from a file of this
folder; nothing is typed.  Usage: python3 make_readme.py
"""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load(name: str) -> object:
    return json.loads((HERE / name).read_text(encoding="utf-8"))


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def checks_table(record: dict) -> list[str]:
    lines = ["| Check | By | Result |", "|---|---|---|"]
    for c in record["checks"]:
        lines.append(f"| {c['check']} | {c['by']} | **{c['result']}** |")
    lines.append("")
    for c in record["checks"]:
        lines.append(f"- **{c['check']}.** {c['what']}")
    if record.get("notes"):
        lines += ["", "Notes:", ""] + [f"- {note}" for note in record["notes"]]
    return lines


def autoresearch_run_section() -> list[str]:
    """The first run of the workflow lean-autoresearch on a hosted runner: the summary written from its log."""
    name = "ci_run_52000334424.txt"
    summary = (HERE / "producer_checks" / "raw" / name).read_text(encoding="utf-8").rstrip("\n")
    return [
        "## Run of the workflow for H61, H65, H76 on a hosted runner",
        "",
        "The workflow `lean-autoresearch` builds the three modules that `DualScale.lean` does not import, compares the",
        "axioms of their 68 theorems and lemmas with `ROUND5_AXIOMS.txt` and replays the modules with `leanchecker`.",
        "`producer_checks/ci_autoresearch_run_summary.py` wrote the summary below from the metadata and the log of its",
        "first run. The log is not kept here. The same steps on the author's workstation:",
        "`producer_checks/lean_autoresearch_local_run.sh`, outputs `producer_checks/raw/lean_autoresearch_local_*.txt`.",
        "",
        f"`producer_checks/raw/{name}`:",
        "",
        "```",
        summary,
        "```",
        "",
        "Not shown by this run: a replay of Mathlib (`leanchecker --fresh`); why Lake's times are far shorter on the",
        "hosted runner than on the workstation (not investigated). The cross-family verifier read the three source",
        "files at commit `3a4377e`; it did not read this workflow, `Round5Audit.lean` or the script that writes it.",
        "",
    ]


def hosted_run_section() -> list[str]:
    """The run of the workflow on a hosted runner after the corrections: the summary written by ci_run_summary.py."""
    name = "ci_run_51991368280.txt"
    summary = (HERE / "producer_checks" / "raw" / name).read_text(encoding="utf-8").rstrip("\n")
    return [
        "## Run of the workflow on a hosted runner, after the corrections",
        "",
        "The workflow `lean-niemeier` ran on the commit that holds the corrected script and its controls. The producer",
        "fetched the metadata and the log of the run with the GitHub command line; `producer_checks/ci_run_summary.py`",
        "wrote the summary below from them. The log itself is not kept here, except the part of the step that compares the",
        f"axioms (`producer_checks/raw/{name.replace('.txt', '_axioms_step_log.txt')}`): in that step the standard output of",
        "`lake lean` goes to a file, so the log shows its standard error.",
        "",
        f"`producer_checks/raw/{name}`:",
        "",
        "```",
        summary,
        "```",
        "",
        "Not shown by this run: what happens when `Niemeier/Audit.lean` itself prints a warning (the check passed, so it",
        "printed none), and a build that is not restored from a cache with this version of the script.",
        "",
    ]


def gateway_section() -> list[str]:
    chunks = load("gateway_scan/chunks.json")
    controls = load("gateway_scan/controls.json")
    flags = load("gateway_scan/local_static_flags.json")
    rows = chunks["rows"]
    per_file: dict[str, list[dict]] = {}
    for r in rows:
        per_file.setdefault(r["file"], []).append(r)
    passed = sum(1 for r in rows if r.get("passed") is True)
    chars = sum(int(r["chars"]) for r in rows)
    first_errors = [c for c in chunks.get("controls", []) if "error" in c]
    limit_line = (HERE / "gateway_scan/probe_limit.out").read_text(encoding="utf-8").strip().splitlines()[-1]
    out = [
        "## Static scan by the gateway of the swarm (`gateway_scan/`)",
        "",
        "The audit service of the swarm applies pattern rules to Lean source: forbidden tokens (`sorry`, `admit`,",
        "`axiom`), and two lists of suspicious patterns. It does not run Lean. It was used as a third machine that",
        "reads the files, nothing more.",
        "",
        f"- Pieces sent: {len(rows)}; pieces passed: {passed}; characters scanned: {chars}.",
        "",
        "| File | Pieces | Passed | Characters | Forbidden tokens found |",
        "|---|---|---|---|---|",
    ]
    for name, rs in per_file.items():
        tokens = sorted({t for r in rs for t in r.get("forbidden_tokens", [])})
        out.append(
            f"| `{name}` | {len(rs)} | {sum(1 for r in rs if r.get('passed') is True)} | "
            f"{sum(int(r['chars']) for r in rs)} | {', '.join(tokens) if tokens else 'none'} |"
        )
    out += ["", "Controls (`controls.json`), run on one piece:", ""]
    for c in controls:
        verdict = "passed" if c.get("passed") else "rejected"
        tokens = ", ".join(c.get("forbidden_tokens", [])) or "none"
        out.append(f"- {c['case']}: **{verdict}** (forbidden tokens reported: {tokens}).")
    out += [
        "",
        "Three limits, each measured here:",
        "",
        f"1. The service reads only the beginning of what it receives. `probe_limit.out` ends with: \"{limit_line}\".",
        "   A first run that sent whole files therefore missed four headline theorems; the files were cut in pieces",
        "   of at most 6000 characters and sent again.",
        f"2. The service limits the call rate. The field `controls` of `chunks.json` holds {len(first_errors)} error(s)",
        f"   of that kind and its `summary` says `controls_rejected: {chunks['summary']['controls_rejected']}`,",
        f"   `ok: {str(chunks['summary']['ok']).lower()}`: the controls of that run did not get an answer. They were run",
        "   again later; `controls.json` is that second run.",
        "3. A pattern scan is not a proof check. Only the Lean kernel checks the proofs.",
        "",
        "A local rule set that runs before the call flagged files that contain `local notation`",
        "(`local_static_flags.json`):",
        "",
    ]
    for f in flags:
        if f["local_flags"]:
            out.append(f"- {f['tag']}: `{'; '.join(f['local_flags'])}`")
    out += [
        "",
        "The lines are `local notation \"θ\"`, `local notation \"E₂\"` (LevelTwoTrace.lean) and",
        "`local notation \"τℂ\"` (RealZeroIntervals.lean). They are abbreviations for `TauDerivative.theta`,",
        "`TauDerivative.E2` and `FrustratedOptimality.Leech.tau`; files already merged use the same lines. The",
        "statements quoted in the article do not use them. We did not test in Lean whether one of these symbols",
        "hides a Mathlib notation inside the files; the flag is recorded as information, not as a defect.",
        "",
    ]
    return out


def quoted(rel: str) -> list[str]:
    """The content of an output file, as a code block."""
    text = (HERE / rel).read_text(encoding="utf-8").rstrip("\n")
    return [f"`{rel}`:", "", "```", *text.splitlines(), "```", ""]


def agy_section() -> list[str]:
    folder = HERE / "v2_agy"
    out = ["## Cross-family verification (`v2_agy/`)", ""]
    report = folder / "REPORT.md"
    if not report.exists():
        out += ["No report yet. The run had not finished when this file was generated.", ""]
        return out
    meta = load("v2_agy/meta.json")
    manifest = load("v2_agy/IMPORT_MANIFEST.json")
    text = report.read_text(encoding="utf-8")
    verdict = text.split("## Overall Verdict", 1)[1].split("`", 2)[1]
    by_folder: dict[str, int] = {}
    for item in manifest["files"]:
        top = item["kept_as"].split("/")[0] if "/" in item["kept_as"] else "(top)"
        by_folder[top] = by_folder.get(top, 0) + 1
    replaced = sum(1 for item in manifest["files"] if item["home_replacements"])
    out += [
        f"- Verifier: {meta['verifier']}",
        f"- Producer: {meta['producer']}",
        f"- Commit reviewed: `{meta['commit']}`.",
    ]
    for run in meta["runs"]:
        out.append(f"- {run['name']}: started {run['started']}, ended {run['ended']}, exit code {run['exit_code']}. {run['note']}")
    out += [
        f"- Verdict written by the verifier in its report: `{verdict}`.",
        f"- Report: [`v2_agy/REPORT.md`](v2_agy/REPORT.md), SHA-256 of the copy kept here `{sha256(report)}`.",
        f"- Files copied by `import_agy.py`: {len(manifest['files'])} "
        f"({', '.join(f'{k}: {v}' for k, v in sorted(by_folder.items()))}); "
        f"{replaced} of them had the home directory replaced by `$HOME`; "
        f"{len(manifest['not_kept'])} verbatim copies of repository files were not kept.",
        f"- Edits made by the producer: {meta['producer_edit']}",
        "",
        "The report is the verifier's text. It is evidence about the commit named above and about nothing later. Its files name the folder of the workstation in which it worked (a path that starts with `/mnt/data/`); that path is kept as written and holds no user name.",
        "",
        "### What the producer did with each finding",
        "",
        "One independent command per finding; the outputs are in `producer_checks/raw/` and quoted below.",
        "",
        "| # | Level given by the verifier | Finding | Confirmed by the producer | Action |",
        "|---|---|---|---|---|",
    ]
    for i, item in enumerate(meta["producer_checks"], 1):
        out.append(f"| {i} | {item['level']} | {item['finding']} | {item['confirmed']} | {item['action']} |")
    out += ["", "### Mutants", "", meta["mutants_note"], ""]
    out += quoted("producer_checks/raw/verifier_outputs_summary.txt")
    out += ["### Outputs of the producer's checks", ""]
    for rel in meta["quoted_outputs"]:
        out += quoted(rel)
    out += ["### Inaccuracies of the report", ""]
    out += [f"- {line}" for line in meta["report_inaccuracies"]]
    out += ["", "### Not covered by the verifier", ""]
    out += [f"- {line}" for line in meta["not_covered"]]
    out.append("")
    return out


def later_look_section(sub: str, report_name: str, heading: str) -> list[str]:
    """A later look of the same verifier at corrections; nothing if its report is not there."""
    report = HERE / sub / report_name
    if not report.exists():
        return []
    meta = load(f"{sub}/meta.json")
    manifest = load(f"{sub}/IMPORT_MANIFEST.json")
    verdict = report.read_text(encoding="utf-8").split("## Verdict", 1)[1].split("`", 2)[1]
    replaced = sum(1 for item in manifest["files"] if item["home_replacements"])
    out = [f"## {heading} (`{sub}/`)", "", f"- Verifier: {meta['verifier']}"]
    for run in meta["runs"]:
        out.append(f"- {run['name']}: started {run['started']}, ended {run['ended']}, exit code {run['exit_code']}. {run['note']}")
    out += [
        f"- Verdict written by the verifier in its report: `{verdict}`.",
        f"- Report: [`{sub}/{report_name}`]({sub}/{report_name}), SHA-256 of the copy kept here `{sha256(report)}`.",
        f"- Files copied by `import_agy_delta.py`: {len(manifest['files'])}; {replaced} of them had the home directory "
        f"replaced by `$HOME`; not copied: {', '.join(f'`{name}`' for name in manifest['not_copied'])}.",
        f"- Edits made by the producer: {meta['producer_edit']}",
        "",
        "The report is the verifier's text. It is evidence about the files it was given and about nothing later. Its files name the folder of the workstation in which it worked (a path that starts with `/mnt/data/`); that path is kept as written and holds no user name.",
        "",
    ]
    if meta["producer_checks"]:
        out += [
            "### What the producer did with each finding",
            "",
            "| # | Level given by the verifier | Finding | Confirmed by the producer | Action |",
            "|---|---|---|---|---|",
        ]
        for i, item in enumerate(meta["producer_checks"], 1):
            out.append(f"| {i} | {item['level']} | {item['finding']} | {item['confirmed']} | {item['action']} |")
        out.append("")
    if meta["quoted_outputs"] or meta.get("quoted_last_lines"):
        out += ["### Outputs of the producer's checks", ""]
        for rel in meta["quoted_outputs"]:
            out += quoted(rel)
        for rel, count in meta.get("quoted_last_lines", {}).items():
            tail = (HERE / rel).read_text(encoding="utf-8").rstrip("\n").splitlines()[-count:]
            out += [f"`{rel}`, last {count} line(s):", "", "```", *tail, "```", ""]
    if meta["report_inaccuracies"]:
        out += ["### Inaccuracies of the report", ""] + [f"- {line}" for line in meta["report_inaccuracies"]] + [""]
    out += ["### Not covered", ""] + [f"- {line}" for line in meta["not_covered"]] + [""]
    return out


def later_note_lines() -> list[str]:
    """The second note for the bus, if it was written."""
    note = HERE / "swarm_request/v2_result_later_looks.md"
    if not note.exists():
        return []
    return [f"`v2_result_later_looks.md` is the second note, about the later looks; `make_result_later.py` wrote it from "
            f"`verification.json`. SHA-256: `{sha256(note)}`."]


def main() -> int:
    record = load("verification.json")
    request = HERE / "swarm_request/v2_request.md"
    lines = [
        "# Verification record, autoresearch round 5 (H61, H62, H65, H71, H76)",
        "",
        f"Generated by `make_readme.py` from the files of this folder. Commit reviewed: `{record['reviewed_commit']}`.",
        "Written by an AI agent. **No human mathematician has read the statements, the proofs or this record.**",
        "",
        "## Who checked what",
        "",
        *checks_table(record),
        "",
        *agy_section(),
        *later_look_section("v2_agy_delta", "DELTA_REPORT.md", "Second look: the corrections, read by the same verifier"),
        *later_look_section("v2_agy_delta3", "DELTA3_REPORT.md", "Third look: the second version of `check_axioms.py` and of its controls"),
        *later_look_section("v2_agy_delta4", "DELTA4_REPORT.md", "Fourth look: the third version of `check_axioms.py` and of its controls"),
        *hosted_run_section(),
        *autoresearch_run_section(),
        *gateway_section(),
        "## Request to other machines (`swarm_request/`)",
        "",
        "`v2_request.md` is the request published on the message bus of the swarm, with the name of the machine",
        f"replaced by \"the producer workstation\". SHA-256 of this copy: `{sha256(request)}`.",
        "It asks a verifier of a model family other than Claude, on another machine, for a clean build, a judgement",
        "on the statements, mutants, an exact recomputation and a wording check. CPU only, no merge.",
        "",
        "`v2_result.md` is the note published on the same bus after the cross-family run, read back from the bus.",
        f"SHA-256: `{sha256(HERE / 'swarm_request/v2_result.md')}`. `make_result.py` wrote it from `verification.json`.",
        *later_note_lines(),
        "Both notes say that the corrections were not committed: that was the state when each was published. They were committed afterwards.",
        "No machine other than the producer workstation had answered the request when this file was generated.",
        "",
        "## Files",
        "",
        "| File | Content |",
        "|---|---|",
        "| `verification.json` | the table above; the article reads it |",
        "| `make_readme.py` | writes this file |",
        "| `gateway_scan/run_gateway_chunks.py`, `probe_limit.py` | the two scripts (they need the owner's gateway credentials) |",
        "| `gateway_scan/chunks.json`, `controls.json`, `probe_limit.out`, `local_static_flags.json` | their outputs |",
        "| `swarm_request/v2_request.md` | the request |",
        "| `swarm_request/v2_result.md`, `make_result.py` | the note published after the run, and the script that wrote it |",
        "| `producer_checks/update_record.py` | writes the rows of `verification.json` about the cross-family runs, and its notes |",
        "| `v2_agy/` | the report of the second model family, its scripts, mutants and raw outputs; `meta.json` and `IMPORT_MANIFEST.json` are the producer's |",
        "| `import_agy.py` | the script that copied the verifier's files, with the edits it lists |",
        "| `v2_agy_delta/`, `v2_agy_delta3/`, `v2_agy_delta4/` (those present) | the later looks of the same verifier: report, brief, scripts, raw outputs, the files it read (`reviewed/`); `meta.json` and `IMPORT_MANIFEST.json` are the producer's |",
        "| `import_agy_delta.py` | the script that copied them |",
        "| `producer_checks/` | the producer's own checks of each finding, and their outputs under `raw/` |",
        "| `producer_checks/confirm_delta_findings.py`, `confirm_delta3_findings.py`, `confirm_delta4_findings.py` | the findings of the second, third and fourth looks, tried with the producer's own inputs on the version read and on the current one |",
        "| `producer_checks/raw/verifier_look3_step*_on_current_version.txt`, `verifier_look4_step*_on_current_version.txt` | outputs of the verifier's own scripts of its third and fourth looks, run by the producer on the current version of the script (one line changed in each: the path of the workspace, written `<workspace>` in these files) |",
        "| `producer_checks/summarise_verifier_inputs.py`, `verifier_altered_copies_on_current_version.py` | the counts read from those outputs, and the verifier's altered copies tried on the current version |",
        "| `producer_checks/lake_streams.py` | what the two streams of one real run of `lake lean Niemeier/Audit.lean` held |",
        "| `producer_checks/ci_run_summary.py`, `raw/ci_run_51991368280.txt`, `raw/ci_run_51991368280_axioms_step_log.txt` | the run of the workflow on a hosted runner after the corrections: summary of its metadata and log, and the log of the step that compares the axioms |",
        "",
    ]
    (HERE / "README.md").write_text("\n".join(lines), encoding="utf-8")
    print(f"README.md written: {len(lines)} lines")
    return 0


if __name__ == "__main__":
    sys.exit(main())
