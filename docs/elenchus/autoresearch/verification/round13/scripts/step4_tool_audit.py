#!/usr/bin/env python3
"""Step 4: Adversarial tool review of scripts/rama_v3.py and tests/test_rama_v3.py."""

from __future__ import annotations

import sys
from fractions import Fraction
from pathlib import Path

REPO = Path("/mnt/data/xdev-cache/agora-wt/agy/SocrateAI-Scientific-RajMathRecovery/round13-review")
sys.path.insert(0, str(REPO / "scripts"))
import rama_search as rs  # noqa: E402
import rama_v2 as v  # noqa: E402
import rama_v3 as w  # noqa: E402


def main() -> int:
    print("=== Step 4: Adversarial tool review of scripts/rama_v3.py ===")

    # 1. Verify _euler_int exactness across positive, negative, and boundary exponents
    for per in ([1, -2, 0, 3, -12, 12], [-5, 7, -11, 0, 12], [0, 0, -1, 0, 2]):
        s = rs.product_series(per, 80)
        e_int = w._euler_int(s, 12)
        e_frac = [int(x) for x in rs.euler_inverse([Fraction(x) for x in s])]
        assert e_int == e_frac, f"_euler_int mismatch for {per}"
    # Check bound enforcement at +-13
    s13 = rs.product_series([13, -1], 20)
    assert w._euler_int(s13, 12) is None and w._euler_int(s13, 13) is not None
    sn13 = rs.product_series([-13, 1], 20)
    assert w._euler_int(sn13, 12) is None and w._euler_int(sn13, 13) is not None
    # Note behaviour when c[0] != 1 (unvalidated precondition)
    bad_c0 = w._euler_int([2, 4, 6, 8], 12)
    print(f"[1] _euler_int exact for c[0]==1 (including negative floor div); on c=[2,4,6,8] (c[0]!=1) returns {bad_c0}.")

    # 2. Test dissection_v3 when len(series) is NOT divisible by m (e.g. len(u) = 151 or 301, m = 3)!
    u_151 = rs.product_series(w.FAMILIES["u"], 151)
    crashed_151 = None
    try:
        w.dissection_v3(u_151, (3,))
    except Exception as exc:
        crashed_151 = f"{type(exc).__name__}: {exc}"
    print(f"[2a] dissection_v3(u[:151], (3,)) result: {crashed_151}")
    assert crashed_151 is not None and "IndexError" in crashed_151

    # Also show silent last-coefficient corruption in pool_members when len(ser) == pool_n - 1!
    u_301 = rs.product_series(w.FAMILIES["u"], 301)
    u_303 = rs.product_series(w.FAMILIES["u"], 303)
    # Base s r=1 from u_301 has length 100, while pool_n for m=3 is 101 (len of r=0)
    base_100 = u_301[1::3]  # len 100
    base_101 = u_303[1::3]  # true len 101
    assert len(base_100) == 100 and len(base_101) == 101
    pool_from_100 = dict(w.pool_members([("s r=1", base_100, 15)], 101))
    pool_from_101 = dict(w.pool_members([("s r=1", base_101, 15)], 101))
    corrupted_key = "s r=1 * t3[15] / t2[15]"  # the exact pool member needed for A0!
    diff_last = pool_from_100[corrupted_key][100] != pool_from_101[corrupted_key][100]
    print(
        f"[2b] pool_members with len(ser)=100, pool_n=101 on '{corrupted_key}': "
        f"len(bare)={len(pool_from_100['s r=1'])}, "
        f"idx100_got={pool_from_100[corrupted_key][100]} vs true={pool_from_101[corrupted_key][100]} "
        f"(corrupted={diff_last})"
    )
    assert diff_last

    # 3. Test _passes_filter vs rs.search discrepancy on dilated products Y(x^2)
    # Take max_period = 15 (or 30): Y = product in x^2 of period 16 (dilation=2, period=16 <= 30 in x^2, period=32 > 30 in x)
    per16 = [1 if i in (0, 15) else 0 for i in range(16)]
    y_inner = rs.product_series(per16, 150)
    y_dil2 = [0] * 300
    for i, val in enumerate(y_inner):
        y_dil2[2 * i] = val
    rem_dil = [0] + y_dil2[:-1]  # x * Y(x^2)
    cand_rs, _ = rs.search(rem_dil, 30)
    passes_flt = w._passes_filter(rem_dil, 30)
    base_dummy = rs.product_series([1] + [0] * 14, 300)
    pool_dummy = w.pool_members([("B", base_dummy, 15)], 300)
    comp_dil = [a + b for a, b in zip(base_dummy, rem_dil)]
    hit_dil = w.two_product_stage(comp_dil, pool_dummy, 30)
    print(
        f"[3] Dilated Y (dilation=2, period=16 <= 30): rs.search accepts={cand_rs is not None} "
        f"(dilation={cand_rs.dilation if cand_rs else None}, len(period)={len(cand_rs.period) if cand_rs else None}), "
        f"_passes_filter={passes_flt}, two_product_stage accepts={hit_dil is not None}"
    )
    assert cand_rs is not None and not passes_flt and hit_dil is None

    # 4. Also test Y with scale=9 (>8) or exponent=15 (>EXPONENT_BOUND=12, <=MAX_EXPONENT=48)
    y_exp15 = [0] + rs.product_series([15, 0, 0, 0, 0], 299)
    cand_e15, _ = rs.search(y_exp15, 30)
    flt_e15 = w._passes_filter(y_exp15, 30)
    y_sc9 = [0] + [9 * c for c in rs.product_series([1, 0, 0, 0, 0], 299)]
    cand_sc9, _ = rs.search(y_sc9, 30)
    flt_sc9 = w._passes_filter(y_sc9, 30)
    print(
        f"[4] Exponent=15: rs.search={cand_e15 is not None}, _passes_filter={flt_e15}; "
        f"Scale=9: rs.search={cand_sc9 is not None}, _passes_filter={flt_sc9}"
    )

    # 5. Also test C = X + Y where both X and Y start at x^0 with +1 (so C[0] = 2, e = 0)
    y_unshifted = rs.product_series([0, 1, 0, 0, 1], 300)
    comp_e0 = [a + b for a, b in zip(base_dummy, y_unshifted)]
    hit_e0 = w.two_product_stage(comp_e0, pool_dummy, 30)
    print(f"[5] Unshifted sum C = X + Y (C[0] = 2, e = 0): two_product_stage accepts={hit_e0 is not None}")

    # 6. Check exact K3 threshold for H154 (dissection_v3 on u[:3*L]) vs H155 (cramer_components D on u[:3*L])
    print("\n--- Exact coefficient thresholds around 50 per component (P = 15) ---")
    for L in (47, 48, 49, 50, 51):
        u_short = rs.product_series(w.FAMILIES["u"], 3 * L)
        rows_s = w.dissection_v3(u_short, (3,))
        by_key = {(r["of"], r["r"]): r["stage"] for r in rows_s}
        d_short = w.cramer_components(u_short)["D"]
        d_cand, _ = rs.search(d_short, 30)
        print(
            f"  L={L} (3L={3*L}): H154 stages={by_key}, "
            f"H155 D accepted={d_cand is not None}"
        )

    return 0


if __name__ == "__main__":
    sys.exit(main())
