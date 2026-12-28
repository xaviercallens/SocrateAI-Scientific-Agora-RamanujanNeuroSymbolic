#!/usr/bin/env python3
"""Step 1 independent numerical audit: verify every number in the four reviewed texts against raw repository sources."""
from __future__ import annotations

import hashlib
import json
import re
import subprocess
from collections import Counter
from fractions import Fraction
from math import comb, factorial
from pathlib import Path

REPO = Path("/mnt/data/xdev-cache/agora-wt/agy/SocrateAI-Scientific-RajMathRecovery/ram-review-r8-book")
OUT = Path("/mnt/data/xdev-cache/agora-wt/agy-review-r8-book-out")
AR = REPO / "docs/elenchus/autoresearch"


def read_jsonl(p: Path) -> list[dict]:
    return [json.loads(line) for line in p.read_text(encoding="utf-8").splitlines() if line.strip()]


def count_axioms_entries(p: Path) -> tuple[int, int, int]:
    """Return (total_entries, no_axiom_count, nonstandard_count) from a *_AXIOMS.txt ledger or audit output."""
    lines = [ln for ln in p.read_text(encoding="utf-8").splitlines() if not ln.startswith("#")]
    text = "\n".join(lines)
    allowed = {"propext", "Classical.choice", "Quot.sound"}
    pat = re.compile(
        r"^'([^']+)' (?:depends on axioms: \[([^\]]+)\]|(does not depend on any axioms))$",
        re.M,
    )
    total = 0
    no_ax = 0
    nonstd = 0
    for m in pat.finditer(text):
        total += 1
        if m.group(3):
            no_ax += 1
        else:
            axs = {a.strip() for a in m.group(2).split(",") if a.strip()}
            if not axs <= allowed:
                nonstd += 1
    if total == 0:
        raise ValueError(f"No entries parsed in {p}")
    return total, no_ax, nonstd


def main() -> None:
    report: dict[str, object] = {"mismatches": [], "checks": []}

    def check(label: str, actual: object, expected: object) -> None:
        ok = (actual == expected) and (type(actual) is type(expected))
        report["checks"].append({"label": label, "actual": actual, "expected": expected, "ok": ok})
        if not ok:
            report["mismatches"].append({"label": label, "actual": actual, "expected": expected})

    # 1. All results/H*.json -> full register (H01..H143) and restricted register (H01..H88)
    result_files = sorted((AR / "results").glob("H*.json"), key=lambda p: int(p.stem[1:]))
    results = [json.loads(p.read_text(encoding="utf-8")) for p in result_files]
    check("Total result files H01..H143", len(results), 143)
    c_all = Counter(r["status"] for r in results)
    check("Full register keep", c_all["keep"], 42)
    check("Full register known", c_all["known"], 65)
    check("Full register false", c_all["false"], 22)
    check("Full register discard", c_all["discard"], 14)

    r88 = [r for r in results if int(r["id"][1:]) <= 88]
    check("Restricted register H01..H88 count", len(r88), 88)
    c_88 = Counter(r["status"] for r in r88)
    check("H01..H88 keep", c_88["keep"], 19)
    check("H01..H88 known", c_88["known"], 45)
    check("H01..H88 false", c_88["false"], 18)
    check("H01..H88 discard", c_88["discard"], 6)
    # Rounds 6 to 8 count (H77..H88)
    r6_8 = [r for r in r88 if int(r["id"][1:]) >= 77]
    check("Rounds 6..8 count (H77..H88)", len(r6_8), 12)
    # Check rounds of H01..H88 vs H89..H143!
    rounds_le88 = {str(r.get("round") or "2").split()[0].replace("-deep", "") for r in r88}
    rounds_gt88 = {str(r.get("round") or "2").split()[0].replace("-deep", "") for r in results if int(r["id"][1:]) > 88}
    report["rounds_le88"] = sorted(rounds_le88, key=int)
    report["rounds_gt88"] = sorted(rounds_gt88, key=int)
    # Verify H01..H88 is EXACTLY rounds 1..8!
    max_id_round_le8 = max(int(r["id"][1:]) for r in results if int(str(r.get("round") or "2").split()[0].replace("-deep", "")) <= 8)
    min_id_round_gt8 = min(int(r["id"][1:]) for r in results if int(str(r.get("round") or "2").split()[0].replace("-deep", "")) > 8)
    check("Max ID in rounds 1..8 is 88", max_id_round_le8, 88)
    check("Min ID in rounds >8 is 89", min_id_round_gt8, 89)

    # Check scores of every kept hypothesis in H01..H88 against Table 2 of paper_round8
    paper_facts = (OUT / "paper_round8_generated/facts.tex").read_text(encoding="utf-8")
    paper_tables = (OUT / "paper_round8_generated/tables.tex").read_text(encoding="utf-8")
    kept88 = {r["id"]: r for r in r88 if r["status"] == "keep"}
    for m in re.finditer(r"^(H\d+) & ([LCF]) & (\d+) &", paper_tables, re.M):
        hid, lev, sc = m.group(1), m.group(2), int(m.group(3))
        check(f"Paper Table 2 score for {hid}", kept88[hid]["score"], sc)

    # Check 2026-12-28 review changes in results/*.json
    for hid, exp_status in [("H68", "known"), ("H84", "known"), ("H85", "known"), ("H45", "keep"), ("H12", "keep"), ("H14", "keep"), ("H42", "keep")]:
        d = json.loads((AR / "results" / f"{hid}.json").read_text(encoding="utf-8"))
        check(f"{hid}.json status on 2026-12-28", d["status"], exp_status)
        check(f"{hid}.json has review_2026_12_28", bool(d.get("review_2026_12_28")), True)

    # 2. Check all *_AXIOMS.txt ledgers against ci_run.json, book, and H45.md
    ci_run = json.loads((AR / "paper_principles/ci_run.json").read_text(encoding="utf-8"))
    ledgers = [
        ("ROUND5_AXIOMS.txt", REPO / "dualscale/lean/DualScale/Elenchus/Autoresearch/ROUND5_AXIOMS.txt"),
        ("ROUND8_AXIOMS.txt", REPO / "dualscale/lean/DualScale/Elenchus/Autoresearch/ROUND8_AXIOMS.txt"),
        ("OPEN_ITEMS_AXIOMS.txt", REPO / "dualscale/lean/DualScale/Elenchus/Autoresearch/OPEN_ITEMS_AXIOMS.txt"),
        ("JOURNAL_V1_AXIOMS.txt", REPO / "dualscale/lean/DualScale/Elenchus/Autoresearch/JOURNAL_V1_AXIOMS.txt"),
        ("SPHERICAL_DESIGN_AXIOMS.txt", REPO / "dualscale/lean/DualScale/Elenchus/Autoresearch/SPHERICAL_DESIGN_AXIOMS.txt"),
        ("ROUND9_KERNELS_AXIOMS.txt", REPO / "dualscale/lean/DualScale/Elenchus/Autoresearch/ROUND9_KERNELS_AXIOMS.txt"),
        ("E8_SPHERICAL_DESIGN_AXIOMS.txt", REPO / "dualscale/lean/DualScale/Elenchus/Autoresearch/E8_SPHERICAL_DESIGN_AXIOMS.txt"),
        ("H45_COMPLETE_AXIOMS.txt", REPO / "dualscale/lean/DualScale/Elenchus/Autoresearch/H45_COMPLETE_AXIOMS.txt"),
    ]
    for idx, (lname, lpath) in enumerate(ledgers):
        tot, no_ax, nonstd = count_axioms_entries(lpath)
        check(f"{lname} nonstandard axioms == 0", nonstd, 0)
        exp_line = f"PASS: {tot} entries, identical to the ledger; {tot - no_ax} with no axiom other than propext, Classical.choice, Quot.sound; {no_ax} with no axiom"
        check(f"ci_run.json pass_lines[{idx}] vs {lname}", ci_run["pass_lines"][idx], exp_line)

    # Also check lean-niemeier ledgers!
    rd_tot, rd_no_ax, rd_nonstd = count_axioms_entries(REPO / "dualscale/lean-niemeier/ROOT_DESIGN_AXIOMS.txt")
    ax_tot, ax_no_ax, ax_nonstd = count_axioms_entries(REPO / "dualscale/lean-niemeier/AXIOMS.txt")
    check("ROOT_DESIGN_AXIOMS.txt nonstandard == 0", rd_nonstd, 0)
    check("lean-niemeier AXIOMS.txt nonstandard == 0", ax_nonstd, 0)
    check("Book FilEntrees vs ROOT_DESIGN_AXIOMS.txt", rd_tot, 59)
    check("Book FilSansAxiome vs ROOT_DESIGN_AXIOMS.txt", rd_no_ax, 0)
    e8_tot, e8_no_ax, _ = count_axioms_entries(REPO / "dualscale/lean/DualScale/Elenchus/Autoresearch/E8_SPHERICAL_DESIGN_AXIOMS.txt")
    check("Book EhuitEntrees vs E8_SPHERICAL_DESIGN_AXIOMS.txt", e8_tot, 125)
    check("Book EhuitSansAxiome vs E8_SPHERICAL_DESIGN_AXIOMS.txt", e8_no_ax, 4)
    h45_tot, h45_no_ax, _ = count_axioms_entries(REPO / "dualscale/lean/DualScale/Elenchus/Autoresearch/H45_COMPLETE_AXIOMS.txt")
    check("Book & H45.md MockEntrees vs H45_COMPLETE_AXIOMS.txt", h45_tot, 43)
    check("Book MockSansAxiome vs H45_COMPLETE_AXIOMS.txt", h45_no_ax, 0)

    # Check historical ci_run.json at commit 92fe7ff for run 52250582660 (cited in H45.md) and commit ae59378 (cited in c10_verification.tex)
    ci_92fe = json.loads(subprocess.check_output(["git", "-C", str(REPO), "show", "92fe7ff:docs/elenchus/autoresearch/paper_principles/ci_run.json"], text=True))
    check("H45.md run 52250582660 in commit 92fe7ff", ci_92fe["run"], 52250582660)
    check("c10_verification.tex commit ae59378 in run 52250582660", ci_92fe["commit"][:7], "ae59378")
    check("run 52250582660 conclusion", ci_92fe["conclusion"], "success")

    # 3. Check paper_round8 Table 10 (Lean files: thm count, #print axioms count, sha256[:12])
    for m in re.finditer(r"\\lean\{([^}]+)\} & (\d+) & (\d+) & [^&]+ & \\lean\{([0-9a-f]{12})\}", paper_tables):
        fname, n_thm, n_ax, sha12 = m.group(1).replace(r"\_", "_"), int(m.group(2)), int(m.group(3)), m.group(4)
        fpath = REPO / "dualscale/lean/DualScale/Elenchus/Autoresearch" / fname
        raw = fpath.read_bytes()
        txt = raw.decode("utf-8")
        actual_sha12 = hashlib.sha256(raw).hexdigest()[:12]
        # Count declarations carefully (ignoring comments too, to see if comment lines could fool regex!)
        regex_thm = len(re.findall(r"^(?:private |protected )?(?:theorem|lemma) ", txt, re.M))
        regex_ax = len(re.findall(r"^#print axioms", txt, re.M))
        check(f"Paper Table 10 {fname} sha256[:12]", actual_sha12, sha12)
        check(f"Paper Table 10 {fname} thm count", regex_thm, n_thm)
        check(f"Paper Table 10 {fname} #print axioms count", regex_ax, n_ax)

    # 4. Check book Appendix B (table_sources.tex: lines, quoted statements, sha256[:12], depot.bib sha[:16])
    book_sources = (OUT / "book_parcours_generated/table_sources.tex").read_text(encoding="utf-8")
    for m in re.finditer(r"\\nolinkurl\{([^}]+)\} & (\d+) & (\d+) & \\texttt\{([0-9a-f]{12})\}", book_sources):
        rel, n_lines, n_quoted, sha12 = m.group(1), int(m.group(2)), int(m.group(3)), m.group(4)
        fpath = REPO / rel
        raw = fpath.read_bytes()
        check(f"Book Appendix B {rel} sha256[:12]", hashlib.sha256(raw).hexdigest()[:12], sha12)
        check(f"Book Appendix B {rel} line count", len(raw.decode("utf-8").splitlines()), n_lines)
    bib_sha16 = hashlib.sha256((REPO / "dualscale/refs/bib/dualscale.bib").read_bytes()).hexdigest()[:16]
    check("Book BibDuDepotSha", bib_sha16, "59f6a4df505486dc")

    # 5. Check open_hypotheses_review numbers quoted in book c11_ouvert.tex & REGISTER.md
    h12_out = (AR / "open_hypotheses_review/outputs/h12_n_below_160000_output.txt").read_text(encoding="utf-8")
    h14_out = (AR / "open_hypotheses_review/outputs/h14_D_below_100000_output.txt").read_text(encoding="utf-8")
    h42_out = (AR / "open_hypotheses_review/outputs/h42_m60_to_260_output.txt").read_text(encoding="utf-8")
    report["open_hyp_outputs_preview"] = {
        "h12": h12_out.strip(),
        "h14": h14_out.strip(),
        "h42_tail": "\n".join(h42_out.strip().splitlines()[-8:]),
    }

    # 6. Check elenchus_checks/README.md regenerating via make_readme.py (diff check without mutating worktree!)
    readme_actual = (REPO / "dualscale/rust/elenchus_checks/README.md").read_text(encoding="utf-8")
    # Verify max_rss_kb conversion in make_readme.py:
    # Line 113: meta['max_rss_kb'] // 1024 -> 492268 // 1024 = 480 (exact is 480.73 -> 481 if rounded!)
    # Line 171: round(norm_meta['max_rss_kb'] / 1024) -> round(34692 / 1024) = round(33.8789) = 34
    meta = json.loads((REPO / "dualscale/rust/elenchus_checks/OUTPUT.meta.json").read_text(encoding="utf-8"))
    norm_meta = json.loads((REPO / "dualscale/rust/elenchus_checks/NORM_SQUARES_OUTPUT.meta.json").read_text(encoding="utf-8"))
    report["rust_rss_note"] = {
        "elenchus_checks_kb": meta["max_rss_kb"],
        "elenchus_checks_exact_mib": meta["max_rss_kb"] / 1024,
        "elenchus_checks_floor_mib": meta["max_rss_kb"] // 1024,
        "norm_squares_kb": norm_meta["max_rss_kb"],
        "norm_squares_exact_mib": norm_meta["max_rss_kb"] / 1024,
        "norm_squares_round_mib": round(norm_meta["max_rss_kb"] / 1024),
    }

    # 7. Check H45.md numbers against results/H45.json and hypothesis_h45/outputs/
    h45_json = json.loads((AR / "results/H45.json").read_text(encoding="utf-8"))
    check("H45.json round2 N == 12000", h45_json["round2"]["N"], 12000)
    check("H45.json round2 seconds rounds to 186", round(h45_json["round2"]["seconds"]), 186)
    check("H45.json round1 range n<=6000", h45_json["run"]["range"].startswith("n<=6000"), True)
    check("H45.json score == 9", h45_json["score"], 9)
    check("H45.json subscores E3 N1 V2 F3", h45_json["subscores"], {"E": 3, "N": 1, "V": 2, "F": 3})

    # 8. Check the three evidence folders' raw logs/outputs (not just flags!) for book Chapter 10
    for folder, steps_name, exact_name in [
        ("thread_tau_designs", "steps.jsonl", "thread_exact_output.jsonl"),
        ("open_item_o6b_e8", "lake_steps.jsonl", "e8_exact_output.jsonl"),
        ("hypothesis_h45", "lake_steps.jsonl", "h45_exact_output.jsonl"),
    ]:
        fdir = AR / folder / "outputs"
        steps = read_jsonl(fdir / steps_name)
        exact = read_jsonl(fdir / exact_name)
        muts = read_jsonl(fdir / "mutants_output.jsonl")
        # Verify audit_output.txt directly against count_axioms_entries!
        aud_tot, aud_no_ax, aud_nonstd = count_axioms_entries(fdir / "audit_output.txt")
        aud_step = next(r for r in steps if r["step"] == "audit_lean")
        check(f"{folder} audit_output.txt entries vs step", aud_tot, aud_step["entries"])
        check(f"{folder} audit_output.txt no_axiom vs step", aud_no_ax, aud_step["entries_with_no_axiom"])
        check(f"{folder} audit_output.txt nonstd == 0", aud_nonstd, 0)
        # Verify exact rows count directly!
        non_summary = [r for r in exact if not r.get("summary")]
        summary = [r for r in exact if r.get("summary")][0]
        check(f"{folder} exact rows count", len(non_summary), summary["rows"])
        ctrl_rows = [r for r in non_summary if r.get("control") or r.get("expected") is False or "control" in str(r.get("check", ""))]
        report[f"{folder}_exact_controls_check"] = {"summary_controls": summary["controls"], "heuristic_ctrl_rows": len(ctrl_rows)}
        # Verify mutants directly!
        changed = [m for m in muts if m["expected"] == "fail"]
        same = [m for m in muts if m["expected"] == "ok"]
        check(f"{folder} all changed mutants returncode != 0", all(m.get("returncode", 0) != 0 for m in changed), True)
        check(f"{folder} all intact witnesses returncode == 0", all(m.get("returncode", -1) == 0 for m in same), True)

    out_path = OUT / "step1_numbers_report.json"
    out_path.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Checks run: {len(report['checks'])}, mismatches: {len(report['mismatches'])}")
    if report["mismatches"]:
        print("MISMATCHES:", json.dumps(report["mismatches"], indent=2))
    print("open_hyp_outputs_preview:", json.dumps(report["open_hyp_outputs_preview"], indent=2))
    print("rust_rss_note:", json.dumps(report["rust_rss_note"], indent=2))


if __name__ == "__main__":
    main()
