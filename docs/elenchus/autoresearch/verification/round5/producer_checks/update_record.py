#!/usr/bin/env python3
"""Write the rows of `verification.json` that describe the cross-family verification and its follow-up.

Every number in those rows is computed here from the stored files (the verifier's report and raw outputs,
the producer's outputs); the script stops if two sources disagree.
It also writes `raw/summary_sentence.txt`, the sentences that the README of the repository and
`DISCOVERIES.md` quote; with `--check-docs` it fails unless both documents hold each of them.
Usage: python3 producer_checks/update_record.py [--check-docs]   (from this folder's parent)
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
R5 = HERE.parent
V = R5 / "v2_agy"
RAW = HERE / "raw"


def fail(message: str) -> None:
    print("INCONSISTENT: " + message)
    sys.exit(1)


FIVE = [
    "dualscale/lean/DualScale/Elenchus/Autoresearch/H61.lean",
    "dualscale/lean/DualScale/Elenchus/Autoresearch/H65.lean",
    "dualscale/lean/DualScale/Elenchus/Autoresearch/H76.lean",
    "dualscale/lean-niemeier/Niemeier/LevelTwoTrace.lean",
    "dualscale/lean-niemeier/Niemeier/RealZeroIntervals.lean",
]


HOSTED_RUN = "ci_run_51991368280.txt"   # written by ci_run_summary.py


AUTORESEARCH_RUN = "ci_run_52000334424.txt"   # written by ci_autoresearch_run_summary.py


def autoresearch_run() -> tuple[dict[str, str], str]:
    """Row and note about the first run of the workflow lean-autoresearch (H61, H65, H76) on a hosted runner."""
    text = (RAW / AUTORESEARCH_RUN).read_text(encoding="utf-8")
    if "RESULT: the run succeeded" not in text:
        fail(f"{AUTORESEARCH_RUN} does not end as expected")
    head = re.search(r"^workflow: lean-autoresearch \| run (\d+) \| event (\S+) \| commit (\w+) \| completed, success$", text, flags=re.M)
    job = re.search(r"^job: .* \| success \| started (\S+) \| ended (\S+) \| (\d+ min \d+ s)$", text, flags=re.M)
    steps = re.search(r"^steps: (\d+), of which not successful: 0$", text, flags=re.M)
    build = re.search(r"with the time Lake prints: (.*) \| `(Build completed successfully \(\d+ jobs\)\.)` printed 3 times$", text, flags=re.M)
    verdict = re.search(r"^axioms step \| (PASS: .*)$", text, flags=re.M).group(1)
    replay = re.search(r"^replay step \| leanchecker printed `replaying` for: (H61, H65, H76) \|", text, flags=re.M)
    if not (head and job and steps and build and replay):
        fail(f"{AUTORESEARCH_RUN}: a line of the summary is missing")
    row = {
        "check": "Build of H61, H65, H76 on another machine",
        "by": "GitHub Actions, workflow lean-autoresearch, hosted runner",
        "what": (
            f"Run {head.group(1)} on commit `{head.group(3)}` (pull request 13), the first run of this workflow: the {steps.group(1)} "
            f"steps succeeded, job time {job.group(3)}. Lake compiled the three modules, one call each ({build.group(1)}: the time "
            f"Lake prints for each): `{build.group(2)}` Then `lake lean` on `Round5Audit.lean` and `check_axioms.py` on its standard "
            f"output, against `ROUND5_AXIOMS.txt`: `{verdict}`. Then `leanchecker -v` on each of the three modules; Mathlib is not "
            f"replayed. These times are far shorter than on the author's workstation "
            f"(`producer_checks/raw/lean_autoresearch_local_first_run.txt`); the producer has not looked for the reason."
        ),
        "result": "pass",
    }
    note = (f"H61, H65 and H76 were compiled on the author's workstation (by the producer and by the verifier) and, since commit "
            f"`{head.group(3)}`, on a hosted runner by the workflow `lean-autoresearch` (run {head.group(1)}, "
            f"`producer_checks/raw/{AUTORESEARCH_RUN}`). The workflow `lean-niemeier` covers H62 and H71.")
    return row, note


def hosted_run() -> tuple[dict[str, str], str]:
    """Row and note about the run of the workflow on a hosted runner after the corrections, read from its summary."""
    text = (RAW / HOSTED_RUN).read_text(encoding="utf-8")
    if "RESULT: the run succeeded" not in text:
        fail(f"{HOSTED_RUN} does not end as expected")
    head = re.search(r"^workflow: (\S+) \| run (\d+) \| event (\S+) \| commit (\w+) \| completed, success$", text, flags=re.M)
    job = re.search(r"^job: .* \| success \| started (\S+) \| ended (\S+) \| (\d+ min \d+ s)$", text, flags=re.M)
    steps = re.search(r"^steps: (\d+), of which not successful: 0$", text, flags=re.M)
    controls = re.search(r"^controls step \| (controls: .*)$", text, flags=re.M).group(1)
    build = re.search(r"^build step \| (Build completed successfully \(\d+ jobs\)\.) \| job lines: (\d+) Replayed, (\d+) Built \| built: (.*)$", text, flags=re.M)
    log = re.search(r"job lines of Lake: (\d+) Replayed, (\d+) Ran, 0 Built \| lines that start with `warning: `: (\d+) \| lines that start "
                    r"with `info: `: (\d+), of which `#print axioms` messages of other files: (\d+) \| lines that start with a prime "
                    r"\(an entry without prefix\): 0$", text, flags=re.M)
    verdict = re.search(r"^axioms step \| (PASS: .*)$", text, flags=re.M).group(1)
    audit = re.search(r"^static audit step \| (Audit passed on \d+ file\(s\)\.)$", text, flags=re.M).group(1)
    if "restore step | cache restored from the key of an earlier run" not in text:
        fail(f"{HOSTED_RUN}: the sentence about the cache no longer matches")
    row = {
        "check": "Build on another machine, after the corrections",
        "by": "GitHub Actions, workflow lean-niemeier, hosted runner",
        "what": (
            f"Run {head.group(2)} on commit `{head.group(4)}` (pull request 13), the first with the new step: the {steps.group(1)} "
            f"steps succeeded, job time {job.group(3)}. The controls of `check_axioms.py` ran first: `{controls}`. The build was "
            f"restored from the cache of an earlier run (the build step printed {build.group(2)} `Replayed` lines and "
            f"{build.group(3)} `Built` line, `{build.group(4)}`): `{build.group(1)}` Then `lake lean Niemeier/Audit.lean` with its standard output sent to a "
            f"file, and `check_axioms.py` on that file: `{verdict}`. The log of that step, which shows the standard error, holds "
            f"{int(log.group(1)) + int(log.group(2))} job lines of Lake, {log.group(3)} lines that start with `warning: ` and "
            f"{log.group(5)} `#print axioms` messages of other files with the prefix `info: `; none of these reached the file, "
            f"or the check would have failed. `{audit}` Covers H62 and H71; does not compile H61, H65, H76."
        ),
        "result": "pass",
    }
    note = (f"The workflow ran with its new step on commit `{head.group(4)}` (run {head.group(2)}, hosted runner): every step "
            f"succeeded. It gives the script the standard output of `lake lean`; in one local run "
            f"(`producer_checks/raw/lake_streams.txt`) and in that hosted run (`producer_checks/raw/{HOSTED_RUN}`) the output held "
            f"nothing that the script refuses. In that hosted run the build was restored from a cache.")
    return row, note


def notes(commit: str, last_version_note: str, workflow_note: str, three_files_note: str) -> list[str]:
    """Notes of the record; the first one is written only if git confirms it."""
    repo = R5.parents[4]
    changed = subprocess.run(["git", "diff", "--name-only", commit, "--"] + FIVE, cwd=repo, capture_output=True,
                             text=True, check=True).stdout.split()
    lean_changed = subprocess.run(["git", "diff", "--name-only", commit, "--", "dualscale/lean", "dualscale/lean-niemeier"],
                                  cwd=repo, capture_output=True, text=True, check=True).stdout.split()
    lean_changed = [f for f in lean_changed if f.endswith(".lean")]
    if changed:
        fail(f"a file of the five hypotheses differs from the reviewed commit: {changed}")
    if lean_changed != ["dualscale/lean-niemeier/Niemeier/Audit.lean",
                        "dualscale/lean/DualScale/Elenchus/Autoresearch/Round5Audit.lean"]:
        fail(f"Lean files changed since the reviewed commit: {lean_changed}")
    return [
        "The five Lean files of the hypotheses are identical to the reviewed commit. The only Lean file changed after it is "
        "`Niemeier/Audit.lean` (two comment lines); one Lean file was added, `Round5Audit.lean`, which holds no proof: "
        "three imports and one `#print axioms` line per theorem or lemma of H61, H65 and H76.",
        "Changed after the reviewed commit: the script `check_axioms.py` and its controls (rewritten three times, then tightened), one step of the "
        "workflow, the written proof of H61 (one paragraph, one clause, the clause also in this article), counts and one title "
        "in the documents, code spans around the formulas of one sentence of the written proof of H62. The second look read "
        "all of these; the later looks read the script, its controls, the two paragraphs about them and the workflow file. "
        + last_version_note + " No second family has read this article.",
        three_files_note,
        workflow_note,
    ]


def main() -> int:
    report = (V / "REPORT.md").read_text(encoding="utf-8")
    meta = json.loads((V / "meta.json").read_text(encoding="utf-8"))
    verdict = report.split("## Overall Verdict", 1)[1].split("`", 2)[1]

    summary = (RAW / "verifier_outputs_summary.txt").read_text(encoding="utf-8")
    declarations = int(re.search(r"declarations in the five files: (\d+)", summary).group(1))
    with_entry = sum(int(n) for n in re.findall(r"(\d+) with an entry", summary))
    nonstandard = sum(int(n) for n in re.findall(r"(\d+) with a non-standard axiom", summary))
    if with_entry != declarations or nonstandard != 0:
        fail("the verifier's axiom outputs do not cover every declaration with standard axioms")
    said = re.search(r"all (\d+) declarations|(\d+) theorem/lemma declarations", report)
    mutants = len(list((V / "lean").glob("mut_*.lean.txt")))
    strict = 3 * len(re.findall(r"Mutants \(Step 2 — 3/3 strictly killed\)", report))
    not_counted = mutants - strict

    tagged = re.findall(r"^\s*\d+\. `(ERROR|GAP|NIT)`", report, flags=re.M)
    levels = {level: tagged.count(level) for level in ("ERROR", "GAP", "NIT")}
    mine = {level: sum(1 for r in meta["producer_checks"] if r["level"] == level) for level in levels}
    if levels != mine:
        fail(f"findings in the report {levels} and in meta.json {mine}")
    findings = sum(levels.values())
    verdicts = re.findall(r"^- \*\*(H\d\d)\*\*: `([A-Z ]+)`", report, flags=re.M)
    if [h for h, _ in verdicts] != ["H61", "H62", "H65", "H71", "H76"]:
        fail(f"per-hypothesis verdicts not found in the report: {verdicts}")
    per_hypothesis = ", ".join(f"{h} `{v}`" for h, v in verdicts)

    h65 = (RAW / "mutants_H65_fullimport_summary.txt").read_text(encoding="utf-8").strip().splitlines()
    in_place = sum(1 for line in h65 if re.search(r"inside `(\w+)` \(changed declaration: `\1`\)", line))
    if len(h65) != not_counted:
        fail("number of H65 mutants compiled again differs from the number the verifier did not count")
    located = re.search(r"mutants: (\d+); first error inside the changed declaration: (\d+)",
                        (RAW / "mutant_locations.txt").read_text(encoding="utf-8"))
    if int(located.group(1)) != mutants:
        fail("mutant_locations.txt does not cover every mutant")
    after_fix = (RAW / "check_axioms_after_fix.txt").read_text(encoding="utf-8").strip()
    entries = int(re.search(r"PASS: (\d+) entries, identical to the ledger", after_fix).group(1))
    tests_output = (RAW / "test_check_axioms.txt").read_text(encoding="utf-8")
    counted = re.search(r"controls: (\d+) cases \((\d+) that must pass, (\d+) that must be rejected\); (\d+) altered copies", tests_output)
    if counted is None or "\nOK\n" not in tests_output:
        fail("the controls of check_axioms.py did not pass")
    cases, altered = int(counted.group(1)), int(counted.group(4))
    caught = len(re.findall(r"^altered copy `.+`: caught by [1-9]\d* case", tests_output, flags=re.M))
    if caught != altered or len(re.findall(r"^altered copy `", tests_output, flags=re.M)) != altered:
        fail("an altered copy of check_axioms.py is caught by no case, or the list printed by the controls is not complete")

    v2 = {
        "check": "Cross-family verification (V2)",
        "by": "agy, Gemini Carbon (High): another model family, isolated worktree, same workstation",
        "what": (
            f"Two runs on the reviewed commit (the first was cut by a time limit before it wrote a report). It compiled the five "
            f"files, printed the axioms of their {declarations} theorems and lemmas (standard axioms only), compared each Lean "
            f"statement with the frozen hypothesis, recomputed each of the five with its own exact scripts, wrote {mutants} "
            f"mutants and compared the documents with the outputs. Verdict in its report: `{verdict}`; by hypothesis: "
            f"{per_hypothesis}. By its count Lean rejected {strict} mutants at the changed statement; it did not count the "
            f"other {not_counted} (H65) because of an import error of its own. {findings} findings: {levels['ERROR']} errors in "
            f"the script `check_axioms.py`, {levels['GAP']} gap in the written proof of H61, {levels['NIT']} remarks on counts "
            f"and wording. None of the {findings} is about a Lean statement or a Lean proof."
        ),
        "result": "pass with notes",
    }
    follow = {
        "check": "Follow-up of the V2 findings",
        "by": "producer (Claude), author's workstation",
        "what": (
            f"Each of the {findings} findings was confirmed with one command and corrected after the reviewed commit: "
            f"`check_axioms.py` (a first correction, which the second look below found incomplete), one paragraph and one clause of the written proof of "
            f"H61, the declaration counts of two files, one title, two comment headers of `Audit.lean`. `Audit.lean` was compiled again: {entries} "
            f"entries, identical to the ledger. The {not_counted} H65 mutants were compiled again with the imports of "
            f"`H65.lean`: Lean rejects {in_place} of {len(h65)}. Over the {mutants} mutants, the first error of Lean is inside "
            f"the changed declaration for {located.group(2)}."
        ),
        "result": "done; read again in the second look",
    }

    # ---- second look: the same verifier on the corrections
    D = R5 / "v2_agy_delta"
    delta = (D / "DELTA_REPORT.md").read_text(encoding="utf-8")
    delta_verdict = delta.split("## Verdict", 1)[1].split("`", 2)[1]
    delta_tagged = re.findall(r"^\d+\. \*\*`(ERROR|GAP|NIT)`", delta, flags=re.M)
    dl = {level: delta_tagged.count(level) for level in ("ERROR", "GAP", "NIT")}
    proof_ok = delta.count("**Correct and complete.**")
    attack = re.search(r"Summary: (\d+)/(\d+) matched sound expectation; (\d+) mismatch", (D / "raw/step1_attack_check_axioms.txt").read_text(encoding="utf-8"))
    again = re.search(r"Summary: (\d+)/(\d+) matched sound expectation; (\d+) mismatch",
                      (RAW / "verifier_attack_script_on_second_version.txt").read_text(encoding="utf-8"))
    confirmed = (RAW / "delta_findings_before_after.txt").read_text(encoding="utf-8")
    if "RESULT: as expected" not in confirmed:
        fail("delta_findings_before_after.txt does not end as expected")
    if proof_ok != 2:
        fail("the second report does not call both changes of the written proof correct and complete")
    times = re.search(r"started (\S+) ended (\S+) rc=(\d+)", (D / "times.txt").read_text(encoding="utf-8"))
    second = {
        "check": "Second look at the corrections (V2)",
        "by": "agy, Gemini Carbon (High): same verifier, given the patch and the corrected files",
        "what": (
            f"One run, {times.group(1)} to {times.group(2)}, exit code {times.group(3)}, no Lean. Verdict in its report: "
            f"`{delta_verdict}`, because of the script `check_axioms.py`. {sum(dl.values())} findings: {dl['ERROR']} errors (its own "
            f"attack script: {attack.group(3)} of {attack.group(2)} inputs got the wrong verdict; an empty list, an empty place "
            f"between commas, text after the closing bracket and two kinds of cut entries passed), {dl['GAP']} gap (the controls "
            f"still passed on a copy of the script that allowed every custom axiom except sorryAx), {dl['NIT']} remarks. It judges "
            f"the two changes to the written proof of H61 correct and complete (own exact check), the counts right, the workflow "
            f"step in the right directory, and the description of its first report accurate."
        ),
        "result": "fail on the audit script; the rest confirmed",
    }
    # ---- third look: the second version of the script
    D3 = R5 / "v2_agy_delta3"
    third_report = (D3 / "DELTA3_REPORT.md").read_text(encoding="utf-8")
    third_verdict = third_report.split("## Verdict", 1)[1].split("`", 2)[1]
    third_tagged = re.findall(r"^\d+\. \*\*`(ERROR|GAP|NIT)`", third_report, flags=re.M)
    tl = {level: third_tagged.count(level) for level in ("ERROR", "GAP", "NIT")}
    meta3 = json.loads((D3 / "meta.json").read_text(encoding="utf-8"))
    if tl != {level: sum(1 for r in meta3["producer_checks"] if r["level"] == level) for level in tl}:
        fail(f"findings of the third report {tl} and its meta.json disagree")
    step2 = (D3 / "raw/step2_new_attacks.txt").read_text(encoding="utf-8")
    bad_total, bad_passed = len(re.findall(r"\[BAD\] \[", step2)), len(re.findall(r"\[BAD\] \[MISMATCH\]", step2))
    clean_total, clean_refused = len(re.findall(r"\[CLEAN\] \[", step2)), len(re.findall(r"\[CLEAN\] \[MISMATCH\]", step2))
    earlier = re.search(r"Summary: (\d+)/(\d+) matched sound expectation", (D3 / "raw/step1_attack_check_axioms.txt").read_text(encoding="utf-8"))
    survived = re.search(r"(\d+)/(\d+) new weakened mutants SURVIVED all (\d+) controls", (D3 / "raw/step3_controls_and_mutants.txt").read_text(encoding="utf-8"))
    probes = re.search(r"Summary: (\d+)/(\d+) wording/workflow probes exposed", (D3 / "raw/step4_wording_audit.txt").read_text(encoding="utf-8"))
    times3 = re.search(r"started (\S+) ended (\S+) rc=(\d+)", (D3 / "times.txt").read_text(encoding="utf-8"))
    old_copies = re.search(r"Distinct from the (\d+) in `test_check_axioms.py`", third_report)
    if "passes its own %s-case / %s-mutant control suite" % (survived.group(3), old_copies.group(1)) not in third_report:
        fail("the third report does not say that the controls of the second version passed")
    second_follow = {
        "check": "Follow-up of the second look",
        "by": "producer (Claude), author's workstation",
        "what": (
            f"Findings confirmed with the producer's own inputs, then `check_axioms.py` rewritten (second version): a search for "
            f"the lines that look like an entry and are not one. On that version the verifier's attack script, with only the "
            f"path of its workspace changed, gave {again.group(1)} of {again.group(2)} expected verdicts, and the controls "
            f"({survived.group(3)} cases, {old_copies.group(1)} altered copies, counted in the verifier's third report) passed. "
            f"The third look, next row, found that version unsound as well."
        ),
        "result": "done; read again in the third look",
    }

    third = {
        "check": "Third look at the audit script (V2)",
        "by": "agy, Gemini Carbon (High): same verifier, given the second version, its controls, the two paragraphs and two real outputs",
        "what": (
            f"One run, {times3.group(1)} to {times3.group(2)}, exit code {times3.group(3)}, no Lean. Verdict in its report: "
            f"`{third_verdict}`. {sum(tl.values())} findings: {tl['ERROR']} errors, {tl['GAP']} gap, {tl['NIT']} remark. Its "
            f"{earlier.group(2)} earlier inputs now got the expected verdict ({earlier.group(1)} of {earlier.group(2)}) and both real "
            f"outputs passed, but {bad_passed} of {bad_total} new bad inputs passed, {clean_refused} of {clean_total} new clean "
            f"inputs were refused, {survived.group(1)} of {survived.group(2)} altered copies of the script that it wrote were seen by "
            f"no case of the {survived.group(3)}, and {probes.group(1)} of {probes.group(2)} probes of the wording and of the "
            f"workflow showed a false sentence or the refusal of a clean input."
        ),
        "result": "fail on the audit script",
    }
    # ---- fourth look: the third version of the script (read before the follow-up of the third look is written,
    #      because the numbers of that third version are those of the fourth look's own outputs)
    D4 = R5 / "v2_agy_delta4"
    fourth_report = (D4 / "DELTA4_REPORT.md").read_text(encoding="utf-8")
    fourth_verdict = fourth_report.split("## Verdict", 1)[1].split("`", 2)[1]
    fourth_tagged = re.findall(r"^\d+\. \*\*`(ERROR|GAP|NIT)`", fourth_report, flags=re.M)
    fl = {level: fourth_tagged.count(level) for level in ("ERROR", "GAP", "NIT")}
    meta4 = json.loads((D4 / "meta.json").read_text(encoding="utf-8"))
    if fl != {level: sum(1 for r in meta4["producer_checks"] if r["level"] == level) for level in fl}:
        fail(f"findings of the fourth report {fl} and its meta.json disagree")
    if f"(`{fl['ERROR']} ERROR`, `{fl['GAP']} GAP`, `{fl['NIT']} NIT`)" not in fourth_report:
        fail("the counts of findings written in the fourth report differ from its list")
    step1 = (D4 / "raw/step1_bad_inputs.txt").read_text(encoding="utf-8")
    prior = re.search(r"Prior bad inputs refused: (\d+)/(\d+)", step1)
    fresh = re.search(r"New bad inputs refused:\s+(\d+)/(\d+) \((\d+) passed with rc=0\)", step1)
    passed_real = len(re.findall(r"PASSED WITH rc=0: \w+ \[\(a\) output-only\]", step1))
    passed_altered = len(re.findall(r"PASSED WITH rc=0: \w+ \[\(b\) ", step1))
    if passed_real + passed_altered != int(fresh.group(3)):
        fail("the fourth look's list of passing bad inputs does not match its count")
    step2 = (D4 / "raw/step2_clean_and_evidence.txt").read_text(encoding="utf-8")
    clean4, clean4_ok = len(re.findall(r"\[REQUIRED_CLEAN\]", step2)), len(re.findall(r"\[REQUIRED_CLEAN\] \[OK\]", step2))
    survived4 = re.search(r"Summary: (\d+)/(\d+) new real-weakening copies SURVIVED all (\d+) controls",
                          (D4 / "raw/step3_controls_and_mutants.txt").read_text(encoding="utf-8"))
    held = re.search(r"Summary: (\d+)/(\d+) held unconditionally; (\d+) exposed minor qualifications",
                     (D4 / "raw/step4_wording_audit.txt").read_text(encoding="utf-8"))
    third_controls = re.search(r"controls: (\d+) cases \(\d+ that must pass, \d+ that must be rejected\); (\d+) altered copies",
                               json.loads((D4 / "raw/step3_results.json").read_text(encoding="utf-8"))["suite_last_line"])
    if int(third_controls.group(1)) != int(survived4.group(3)) or "Zero false sentences" not in (D4 / "stdout.txt").read_text(encoding="utf-8"):
        fail("the fourth look's outputs disagree on the controls it ran, or its summary does not say that no sentence is false")
    times4 = re.search(r"started (\S+) ended (\S+) rc=(\d+)", (D4 / "times.txt").read_text(encoding="utf-8"))

    if "RESULT: as expected" not in (RAW / "delta3_findings_before_after.txt").read_text(encoding="utf-8"):
        fail("delta3_findings_before_after.txt does not end as expected")
    third_follow = {
        "check": "Follow-up of the third look",
        "by": "producer (Claude), author's workstation",
        "what": (
            f"Findings confirmed with the producer's own inputs, then `check_axioms.py` rewritten a third time, as a whitelist: "
            f"every line of the output and of the ledger must be part of an entry exactly as Lean prints it, an empty line, a "
            f"status line of the local build script or, in the ledger, a comment. Build logs are no longer read, so some inputs "
            f"that the verifier had called clean are refused on purpose. Controls of that version: {third_controls.group(1)} cases "
            f"and {third_controls.group(2)} altered copies of the script (counted in the fourth look's output). Docstring and two "
            f"paragraphs rewritten. The fourth look, next row, read that version."
        ),
        "result": "done; read again in the fourth look",
    }
    fourth = {
        "check": "Fourth look at the audit script (V2)",
        "by": "agy, Gemini Carbon (High): same verifier, given the third version, its controls, the two paragraphs, the workflow "
              "file and the two streams of one real run of `lake lean`",
        "what": (
            f"One run, {times4.group(1)} to {times4.group(2)}, exit code {times4.group(3)}, no Lean. Verdict in its report: "
            f"`{fourth_verdict}`. {sum(fl.values())} findings: {fl['ERROR']} errors, {fl['GAP']} gap, {fl['NIT']} remarks. Its "
            f"{prior.group(2)} bad inputs of the earlier looks were refused ({prior.group(1)} of {prior.group(2)}). Of "
            f"{fresh.group(2)} new bad inputs, {fresh.group(1)} were refused; {passed_real} passed against the real ledger (status "
            f"lines with digits of another script; a carriage return at the very end of the file) and {passed_altered} with an "
            f"altered ledger (a carriage return inside a comment; odd names between guillemets); it classes the "
            f"{fresh.group(3)} as remarks. {clean4_ok} of {clean4} clean inputs were accepted; the other {clean4 - clean4_ok} are "
            f"the ledger given as the output (wrongly listed as clean in the producer's brief) and the output of the local build "
            f"script when it also compiles an import. {survived4.group(1)} of {survived4.group(2)} altered copies of the script "
            f"that it wrote were seen by no case of the {survived4.group(3)}. Wording: {held.group(1)} of {held.group(2)} probes "
            f"held, {held.group(3)} with a qualification, no false sentence by its count. In the two stream files Lake's own "
            f"messages are on the standard error, as the producer said; they do not show a warning of `Audit.lean` itself, a "
            f"build that is not replayed from a cache, or the hosted runner."
        ),
        "result": "pass with notes",
    }
    for name in ("delta4_findings_before_after.txt", "verifier_inputs_on_current_version_summary.txt",
                 "verifier_altered_copies_on_current_version.txt"):
        if "RESULT: as expected" not in (RAW / name).read_text(encoding="utf-8"):
            fail(f"{name} does not end as expected")
    if "RESULT: in this run Lake wrote" not in (RAW / "lake_streams.txt").read_text(encoding="utf-8"):
        fail("lake_streams.txt does not end as expected")
    inputs = (RAW / "verifier_inputs_on_current_version_summary.txt").read_text(encoding="utf-8")
    total = re.search(r"total over the six files: (\d+) of (\d+) refused; (\d+) of (\d+) accepted", inputs)
    on_purpose = int(re.search(r"that the current version refuses: (\d+)", inputs).group(1))
    if int(total.group(1)) != int(total.group(2)):
        fail("the verifier's inputs on the current version: an input that must be refused passes")
    copies = re.search(r"altered copies of the verifier: (\d+); applied as written: (\d+); replaced by a copy of the same rule: (\d+); "
                       r"rule removed, not run: (\d+); caught by no case: (\d+)",
                       (RAW / "verifier_altered_copies_on_current_version.txt").read_text(encoding="utf-8"))
    if int(copies.group(5)) != 0:
        fail("an altered copy of the verifier is caught by no case")
    fourth_follow = {
        "check": "Follow-up of the fourth look",
        "by": "producer (Claude), author's workstation",
        "what": (
            f"Findings confirmed with the producer's own inputs, then the script tightened, with no change of design: a carriage "
            f"return is accepted only right before a line feed; control characters and Unicode line separators are refused in "
            f"names; a name is not empty and does not start with a prime; status lines take ASCII digits and a plain module and "
            f"file name; a file that is not valid UTF-8 fails with a message. The docstring now says that the output of the local "
            f"build script is accepted only when the imports are already built. On the current version, the verifier's own "
            f"scripts of its third and fourth looks (only the path of the workspace changed; six output files, some inputs in "
            f"two of them): {total.group(1)} of the {total.group(2)} inputs that it expects refused are refused; {total.group(3)} "
            f"of the {total.group(4)} that it expects accepted are accepted, and the others are {on_purpose} distinct inputs "
            f"refused on purpose (listed in the record). Of its {copies.group(1)} altered copies, {copies.group(2)} apply as "
            f"written and {copies.group(3)} have a copy of the same rule in the controls; each of these is caught by a case; the "
            f"other {copies.group(4)} weaken rules that were removed with the reading of build logs. The controls are now {cases} "
            f"cases and {altered} altered copies of the script, each caught by at least one case; they remain examples. The real "
            f"outputs of Lean kept on the workstation pass."
        ),
        "result": "done; these last changes were read by no second family",
    }
    later = [third, third_follow, fourth, fourth_follow]
    last_version_note = ("The fourth look read the third version of the script and of its controls. What was changed after it (rules "
                         "tightened, cases and altered copies added, docstring and two paragraphs) was read by no second family.")
    sentences = [
        f"A third look, at the second version of that script: verdict `{third_verdict}`, {sum(tl.values())} findings "
        f"({tl['ERROR']} errors, {tl['GAP']} gap in the controls, {tl['NIT']} remark on the wording). The script was then "
        f"rewritten as a whitelist that no longer reads build logs.",
        f"A fourth look, at that third version: verdict `{fourth_verdict}`, {sum(fl.values())} findings ({fl['ERROR']} errors, "
        f"{fl['GAP']} gap in the controls, {fl['NIT']} remarks). The script and its controls were tightened after that report; "
        f"no second family has read these last changes.",
    ]

    path = R5 / "verification.json"
    record = json.loads(path.read_text(encoding="utf-8"))
    sentence = (
        f"A model of another family (Gemini Carbon (High), through the `agy` command line, on the author's workstation) "
        f"checked commit `{record['reviewed_commit']}`: verdict `{verdict}`, {findings} findings ({levels['ERROR']} errors in "
        f"the script `check_axioms.py`, {levels['GAP']} gap in the written proof of H61, {levels['NIT']} remarks on counts and "
        f"wording), none about a Lean statement or a Lean proof."
    )
    sentence2 = (
        f"The same verifier then read the corrections (second look, no Lean): verdict `{delta_verdict}`, {sum(dl.values())} "
        f"findings ({dl['ERROR']} errors in the corrected `check_axioms.py`, {dl['GAP']} gap in its controls, {dl['NIT']} remarks); "
        f"it judges the two changes to the written proof of H61 correct and complete."
    )
    sentences = [sentence, sentence2] + sentences
    (RAW / "summary_sentence.txt").write_text("\n".join(sentences) + "\n", encoding="utf-8")
    if "--check-docs" in sys.argv:
        repo = R5.parents[4]
        for rel in ("README.md", "docs/elenchus/autoresearch/DISCOVERIES.md"):
            for one in sentences:
                if one not in (repo / rel).read_text(encoding="utf-8"):
                    fail(f"{rel} does not hold a sentence of producer_checks/raw/summary_sentence.txt: {one[:60]}...")
        print("documents hold the generated sentences")
    hosted, workflow_note = hosted_run()
    ours = {follow["check"], second["check"], second_follow["check"], "Third look at the audit script (V2)",
            "Follow-up of the third look", "Fourth look at the audit script (V2)", "Follow-up of the fourth look", hosted["check"]}
    checks = [c for c in record["checks"] if c["check"] not in ours]
    index = next(i for i, c in enumerate(checks) if c["check"] == v2["check"])
    checks[index] = v2
    checks[index + 1:index + 1] = [follow, second, second_follow] + later
    first_build = next(i for i, c in enumerate(checks) if c["check"] == "Build on another machine")
    checks.insert(first_build + 1, hosted)
    three_row, three_note = autoresearch_run()
    checks = [c for c in checks if c["check"] != three_row["check"]]
    checks.insert(first_build + 2, three_row)
    record["checks"] = checks
    record["notes"] = notes(record["reviewed_commit"], last_version_note, workflow_note, three_note)
    path.write_text(json.dumps(record, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"verdict {verdict}; declarations {declarations}; mutants {mutants} ({strict} counted by the verifier, "
          f"{not_counted} compiled again, {in_place} rejected in place); findings {levels}; second look {delta_verdict} {dl}; third look {third_verdict} {tl}; fourth look {fourth_verdict} {fl}; "
          f"controls {cases} cases, {altered} altered copies; entries {entries}"
          + (f"; the report itself says {said.group(0)}" if said else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
