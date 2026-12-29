#!/usr/bin/env python3
"""Step 6: Exhaustive audit of all 9 result JSONs, hypothesis Result sections, ROUND13.md,
prior_art/README.md, log_round13.tsv, REGISTER.md, and CORRECTIONS.md."""

from __future__ import annotations

import json
import re
import sys
from collections import Counter
from fractions import Fraction
from pathlib import Path

REPO = Path("/mnt/data/xdev-cache/agora-wt/agy/SocrateAI-Scientific-RajMathRecovery/round13-review")
AUTORES = REPO / "docs/elenchus/autoresearch"
sys.path.insert(0, str(REPO / "scripts"))
import rama_search as rs  # noqa: E402
import rama_v2 as v  # noqa: E402


def main() -> int:
    print("=== Step 6: Prose, count, and metadata audit ===")

    # 1. Verify H160.md line 22 period claim for f(x^3, x^5) / f(-x) in +x vs -x
    N = 120
    num = v.theta(3, 5, 1, 1, N)
    den_inv = v.inverse(v.theta(1, 2, -1, -1, N), N)
    q_pos = v.mul(num, den_inv, N)
    q_neg = [c * (-1 if i % 2 else 1) for i, c in enumerate(q_pos)]
    per_pos = rs.smallest_period(rs.euler_inverse([Fraction(c) for c in q_pos]), 30)
    per_neg = rs.smallest_period(rs.euler_inverse([Fraction(c) for c in q_neg]), 30)
    print(f"[1] f(x^3,x^5)/f(-x): Euler period in +x = {per_pos}, Euler period in -x = {per_neg}")
    assert per_pos == 16 and per_neg == 8

    # 2. Check whether 'below' appears anywhere above '## Result' in H154.md and H155.md
    for hid in ("H153", "H154", "H155"):
        md = (AUTORES / f"hypotheses/{hid}.md").read_text(encoding="utf-8")
        above = md.split("\n## Result\n")[0]
        has_below = "below" in above.lower()
        print(f"[2] {hid}.md above '## Result' contains 'below': {has_below}")

    # 3. Verify every detailed count and pool_size quoted in status_note / Result / ROUND13.md
    # H153: 10 components m=2,3 all stage=='product'; m=4: 7 single products, 8 equal transcriptions, s r=1 refused, pool_size=209
    h153 = json.loads((AUTORES / "results/H153.json").read_text())
    c23 = h153["run_detail"]["components m = 2, 3"]
    c4 = h153["run_detail"]["(c) m = 4, reported"]
    eq4 = h153["run_detail"]["(c) m = 4 components equal to the transcriptions"]
    print(
        f"[3.H153] m=2,3 len={len(c23)} products={sum(r['stage']=='product' for r in c23)} "
        f"lengths={sorted({r['length'] for r in c23})}; "
        f"m=4 len={len(c4)} products={sum(r['stage']=='product' for r in c4)} "
        f"two_prod={sum(r['stage']=='two products' for r in c4)} "
        f"refused={[(r['of'], r['r'], r.get('pool_size')) for r in c4 if r['stage'] is None]} "
        f"eq4_all={all(eq4.values())}"
    )

    # H154: 6 components m=3: 4 single products (period 15), 2 two-product (second_period 15, rebuilt_equal True, pool_size 228)
    h154 = json.loads((AUTORES / "results/H154.json").read_text())
    c_154 = h154["run_detail"]["components"]
    print(
        f"[3.H154] len={len(c_154)} products={[(r['of'], r['r'], r['period']) for r in c_154 if r['stage']=='product']} "
        f"two_prod={[(r['of'], r['r'], r['first'], r['first_coefficient'], r['second_period'], r['rebuilt_equal'], r['pool_size']) for r in c_154 if r['stage']=='two products']}"
    )

    # H155: D expression, period, first coefficients
    h155 = json.loads((AUTORES / "results/H155.json").read_text())
    print(
        f"[3.H155] D={h155['run_detail']['D is a product']} "
        f"numerators={h155['run_detail']['(reported) numerators']}"
    )

    # H156: GG m=3: 2 single products (s r=2, 1/s r=0, period 24), 1 two-product (1/s r=1, rebuilt_equal), 3 refused, pool_size 314
    h156 = json.loads((AUTORES / "results/H156.json").read_text())
    r156 = h156["run_detail"]["rows"]
    print(
        f"[3.H156] products={[(r['of'], r['r'], r['period']) for r in r156 if r['stage']=='product']} "
        f"two_prod={[(r['of'], r['r'], r['second_period'], r['rebuilt_equal']) for r in r156 if r['stage']=='two products']} "
        f"refused={[(r['of'], r['r'], r.get('pool_size')) for r in r156 if r['stage'] is None]}"
    )

    # H157: R71, R72, R73 m=3: for each t, 3 single products (period 21); 8 of 9 others two-product (rebuilt_equal), only 1/s r=2 of R72 refused
    h157 = json.loads((AUTORES / "results/H157.json").read_text())
    for t_key, block in h157["run_detail"]["by t"].items():
        rows_t = block["rows"]
        print(
            f"[3.H157.{t_key}] products={[(r['of'], r['r'], r['period']) for r in rows_t if r['stage']=='product']} "
            f"two_prod={[(r['of'], r['r'], r['second_period'], r['rebuilt_equal']) for r in rows_t if r['stage']=='two products']} "
            f"refused={[(r['of'], r['r'], r.get('pool_size'), r.get('why')) for r in rows_t if r['stage'] is None]}"
        )

    # H158: u m=6: 2 single products (s r=3, 1/s r=1, period 30), 2 two-product (s r=5, 1/s r=3), 8 refused (pool_size 482)
    h158 = json.loads((AUTORES / "results/H158.json").read_text())
    r158 = h158["run_detail"]["rows"]
    print(
        f"[3.H158] products={[(r['of'], r['r'], r['period']) for r in r158 if r['stage']=='product']} "
        f"two_prod={[(r['of'], r['r'], r['second_period'], r['rebuilt_equal']) for r in r158 if r['stage']=='two products']} "
        f"refused={[(r['of'], r['r'], r.get('pool_size'), r.get('why')) for r in r158 if r['stage'] is None]}"
    )

    # 4. Check Result section in H153.md..H161.md vs results/H153.json..H161.json
    print("\n=== 4. Checking hypotheses/H153..H161.md Result sections vs results/H153..H161.json ===")
    for num in range(153, 162):
        hid = f"H{num}"
        md = (AUTORES / f"hypotheses/{hid}.md").read_text(encoding="utf-8")
        res = json.loads((AUTORES / f"results/{hid}.json").read_text(encoding="utf-8"))
        res_sec = md.split("\n## Result\n")[1]
        assert f"Status `{res['status']}`" in res_sec, f"{hid}: status mismatch in md"
        sb = res["score_breakdown"]
        assert f"score {res['score']} (E={sb['E']}, N={sb['N']}, V={sb['V']}, F={sb['F']})" in res_sec, f"{hid}: score mismatch in md"
        assert f"{res['run']['seconds']} s, exit code {res['exit_code']}" in res_sec, f"{hid}: seconds/exit mismatch in md"
        assert res["status_note"] in res_sec, f"{hid}: status_note not verbatim in md"
        assert f"Cases: {res['run']['cases']} ({res['run']['range']}). Controls: {res['controls']}" in res_sec, f"{hid}: cases/controls mismatch in md"
        assert res["what_is_and_is_not_shown"] in res_sec, f"{hid}: what_is_and_is_not_shown mismatch in md"
        print(
            f"  [{hid}] md<->json verbatim OK | score_F_reason={res['score_reasons']['F']!r} | "
            f"lean_plan={res['lean_plan']!r}"
        )

    # 5. Check REGISTER.md and CORRECTIONS.md global & per-theme counts
    print("\n=== 5. Checking REGISTER.md and CORRECTIONS.md counts ===")
    all_res = []
    for p in sorted((AUTORES / "results").glob("H*.json"), key=lambda q: int(q.stem[1:])):
        d = json.loads(p.read_text(encoding="utf-8"))
        all_res.append((p.stem, d["status"]))
    tot_counts = Counter(st for _, st in all_res)
    print(f"Total results/*.json: {len(all_res)} -> {dict(tot_counts)}")

    reg_text = (AUTORES / "REGISTER.md").read_text(encoding="utf-8")
    for m in re.finditer(r"^### ([A-F])\. (.*?) \((\d+): (.*?)\)$", reg_text, flags=re.M):
        th, name, n_str, breakdown = m.groups()
        n_stated = int(n_str)
        parts = [int(x.split()[0]) for x in breakdown.split(", ")]
        print(f"  Theme {th} ({name}): stated total={n_stated}, breakdown='{breakdown}', sum={sum(parts)}, match={n_stated == sum(parts)}")

    cor_text = (AUTORES / "CORRECTIONS.md").read_text(encoding="utf-8")
    cor_rows = [ln for ln in cor_text.splitlines() if re.match(r"^\| H\d+ \|", ln)]
    print(f"CORRECTIONS.md H-rows: {len(cor_rows)} (expected {tot_counts['false']} false + 1 H86 = {tot_counts['false'] + 1})")

    # 6. Check ROUND13.md post-run observation: "[7][8] - x[2][13] is not a single product of period at most 60"
    # Verify independently!
    p78 = rs.product_series([0, 0, 0, 0, 0, 0, -1, -1, 0, 0, 0, 0, 0, 0, 0], 250)
    p2_13 = rs.product_series([0, -1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, -1, 0, 0], 250)
    factor_minus = [a - b for a, b in zip(p78, [0] + p2_13[:-1])]
    factor_plus = [a + b for a, b in zip(p78, [0] + p2_13[:-1])]
    cand_minus, _ = rs.search(factor_minus, 60)
    cand_plus, _ = rs.search(factor_plus, 60)
    print(
        f"[6] [7][8] - x[2][13] product up to period 60: {cand_minus}; "
        f"opposite-sign [7][8] + x[2][13] product: {cand_plus.expression if cand_plus else None} (period {len(cand_plus.period) if cand_plus else None})"
    )
    assert cand_minus is None and cand_plus is not None and len(cand_plus.period) == 15

    return 0


if __name__ == "__main__":
    sys.exit(main())
