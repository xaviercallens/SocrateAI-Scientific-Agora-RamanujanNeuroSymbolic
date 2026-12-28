#!/usr/bin/env python3
"""Step 6: Final prose, near-miss completeness, and register/corrections count audit."""
import json
import subprocess
from collections import Counter
from pathlib import Path

REPO = Path("/mnt/data/xdev-cache/agora-wt/agy/SocrateAI-Scientific-RajMathRecovery/round12-reading")


def main() -> None:
    seqs = json.loads((REPO / "docs/elenchus/lost_notebook/sequences.json").read_text(encoding="utf-8"))
    by_id = {}
    for k, e in seqs.items():
        by_id[k] = e
        for a in e.get("ids", []):
            by_id[a] = e

    specs_ids = {
        s["id"]
        for s in json.loads((REPO / "docs/elenchus/rama/compiled_specs.json").read_text(encoding="utf-8"))["specs"]
    }
    near = [
        json.loads(line)
        for line in (REPO / "docs/elenchus/rama/ledger_near_misses.jsonl").read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]

    print(f"=== 1. ALL {len(near)} NEAR MISSES IN ledger_near_misses.jsonl (COMPILED vs UNCOMPILED) ===")
    for r in near:
        nid = r["id"]
        e = by_id[nid]
        tag = "COMPILED" if nid in specs_ids else "NOT_COMPILED"
        print(f"  [{tag:12s}] {nid} (page={e.get('page')}, kind={e.get('kind')}): {e.get('latex')}")

    # 2. Check REGISTER.md and CORRECTIONS.md against make_register.py in-memory (without writing to repo!)
    res_files = sorted((REPO / "docs/elenchus/autoresearch/results").glob("H*.json"), key=lambda p: int(p.stem[1:]))
    statuses = Counter()
    for p in res_files:
        d = json.loads(p.read_text(encoding="utf-8"))
        statuses[d["status"]] += 1
    print(f"\n=== 2. RESULT FILES COUNT ({len(res_files)}) ===")
    print("  status counts:", dict(statuses))

    # Run make_register.py logic check by comparing REGISTER.md and CORRECTIONS.md against fresh generation in temp
    # Wait: make_register.py writes directly to AR / REGISTER.md if executed, so do NOT execute make_register.py!
    # Instead verify key lines in REGISTER.md and CORRECTIONS.md directly:
    reg_txt = (REPO / "docs/elenchus/autoresearch/REGISTER.md").read_text(encoding="utf-8")
    cor_txt = (REPO / "docs/elenchus/autoresearch/CORRECTIONS.md").read_text(encoding="utf-8")
    expected_summary = (
        f"**{len(res_files)} hypotheses**: {statuses['keep']} `keep`, {statuses['known']} `known`, "
        f"{statuses['false']} `false`, {statuses['discard']} `discard`."
    )
    print("  REGISTER summary line present:", expected_summary in reg_txt)
    print("  CORRECTIONS header count present:", f"{statuses['false']} statements are `false`" in cor_txt)
    for hid in ("H150", "H151", "H152"):
        d = json.loads((REPO / f"docs/elenchus/autoresearch/results/{hid}.json").read_text(encoding="utf-8"))
        print(f"  {hid}: status={d['status']}, score={d['score']}, in REGISTER={f'| {hid} |' in reg_txt}, "
              f"in CORRECTIONS={f'| {hid} |' in cor_txt}")

    # 3. Verify H151 identified_below and checked_below for all 22 entries in H151
    import sys
    sys.path.insert(0, str(REPO / "scripts"))
    import rama_v2 as rv2
    specs = {s["id"]: s for s in rv2.load_specs()}
    D = rv2.denominators(400)
    h151_res = json.loads((REPO / "docs/elenchus/autoresearch/results/H151.json").read_text(encoding="utf-8"))
    windows = Counter()
    by_win = {}
    for eid, info in h151_res["run_detail"]["by entry"].items():
        ser = rv2.compile_spec(specs[eid], 400)
        sh, sg, body = rv2._normalise(ser)
        dname = info["expression"].split(" / ")[1]
        r = rv2.theta_stage(body, {dname: D[dname]})
        w = (r["identified_below"], r["checked_below"], sh)
        windows[w] += 1
        by_win.setdefault(w, []).append(eid)
    print("\n=== 3. EXACT (identified_below, checked_below, shift) ACROSS ALL 22 ENTRIES OF H151 ===")
    for k, cnt in sorted(windows.items()):
        print(f"  {k}: {cnt} entries -> {by_win[k]}")

    # 4. Verify git status is completely clean
    st = subprocess.check_output(["git", "-C", str(REPO), "status", "--short"]).decode().strip()
    print(f"\n=== 4. GIT WORKTREE CLEAN: {st == ''} ({st!r}) ===")


if __name__ == "__main__":
    main()
