#!/usr/bin/env python3
"""Step 3: Independent compiler (zero imports from rama_v2 or rama_search) for all 28 specs,
comparison against docs/elenchus/lost_notebook/sequences.json (40 coefficients and latex field),
and execution of tests/test_rama_v2.py assertions."""
import json
import sys
from pathlib import Path

REPO = Path("/mnt/data/xdev-cache/agora-wt/agy/SocrateAI-Scientific-RajMathRecovery/round12-reading")
SPECS_PATH = REPO / "docs/elenchus/rama/compiled_specs.json"
SEQ_PATH = REPO / "docs/elenchus/lost_notebook/sequences.json"


# --- Completely independent q-series arithmetic (written from scratch) ---
def poly_add(a: list[int], b: list[int]) -> list[int]:
    return [x + y for x, y in zip(a, b)]


def poly_mul_one_minus(p: list[int], coeff: int, deg: int, limit: int) -> list[int]:
    """Multiply polynomial p(q) by (1 - coeff * q^deg) mod q^limit."""
    assert deg >= 0
    if deg == 0:
        return [x * (1 - coeff) for x in p]
    res = p[:]
    for i in range(limit - 1, deg - 1, -1):
        res[i] -= coeff * res[i - deg]
    return res


def poly_div_one_minus(p: list[int], coeff: int, deg: int, limit: int) -> list[int]:
    """Divide polynomial p(q) by (1 - coeff * q^deg) mod q^limit."""
    assert deg >= 1
    res = p[:]
    for i in range(deg, limit):
        res[i] += coeff * res[i - deg]
    return res


def independent_periodic_product(period: list[int], limit: int) -> list[int]:
    """Compute prod_{m >= 1} (1 - q^m)^(-a_m) mod q^limit where a_m = period[(m-1) mod P]
    using Euler's logarithmic derivative recurrence m c_m = sum_{k=1..m} (sum_{d|k} d a_d) c_{m-k}
    (completely different algorithm from rama_search.product_series!)."""
    P = len(period)
    sigma_a = [0] * limit
    for d in range(1, limit):
        ad = period[(d - 1) % P]
        if ad != 0:
            val = d * ad
            for k in range(d, limit, d):
                sigma_a[k] += val
    c = [0] * limit
    c[0] = 1
    for m in range(1, limit):
        s = 0
        for k in range(1, m + 1):
            s += sigma_a[k] * c[m - k]
        assert s % m == 0, f"non-integer coefficient at m={m}"
        c[m] = s // m
    return c


def independent_compile(spec: dict, limit: int) -> list[int]:
    """Compile a spec from compiled_specs.json to `limit` coefficients without calling rama_v2 or rama_search."""
    kind = spec["kind"]
    if kind == "component":
        m = spec["m"]
        r = spec["r"]
        per = [-x for x in spec["period"]] if spec.get("reciprocal", False) else list(spec["period"])
        total = m * (limit - 1) + r + 1
        full = independent_periodic_product(per, total)
        return [full[m * j + r] for j in range(limit)]

    assert kind == "sum"
    acc = [0] * limit
    acc[0] = spec.get("constant", 0)
    for part in spec["parts"]:
        A, B, C, D = part["exp"]
        assert D > 0
        n_start = part.get("from", 0)
        coef = part.get("coef", 1)
        alt = part.get("alternating", False)
        n = n_start
        while True:
            num_exp = A * n * n + B * n + C
            assert num_exp % D == 0
            q_pow = num_exp // D
            assert q_pow >= 0, f"negative exponent {q_pow} in {spec['id']}"
            # Check strict monotonicity beyond limit
            if q_pow >= limit and (2 * A * n + A + B > 0):
                break
            if q_pow < limit:
                term = [0] * limit
                term[q_pow] = coef * ((-1) ** n if alt else 1)
                zero_num = False
                for sigma, s0, s1, step, u, v in part.get("num", []):
                    L = u * n + v
                    assert L >= 0 and step >= 1
                    for j in range(L):
                        deg = s0 + s1 * n + j * step
                        if deg >= limit:
                            break
                        if deg == 0 and sigma == 1:
                            zero_num = True
                            break
                        term = poly_mul_one_minus(term, sigma, deg, limit)
                    if zero_num:
                        break
                if not zero_num:
                    for sigma, s0, s1, step, u, v in part.get("den", []):
                        L = u * n + v
                        assert L >= 0 and step >= 1
                        for j in range(L):
                            deg = s0 + s1 * n + j * step
                            if deg >= limit:
                                break
                            assert not (deg == 0 and sigma == 1), "zero in denominator"
                            term = poly_div_one_minus(term, sigma, deg, limit)
                    acc = poly_add(acc, term)
            n += 1
    return acc


def main() -> None:
    specs_doc = json.loads(SPECS_PATH.read_text(encoding="utf-8"))
    specs = specs_doc["specs"]
    raw_seq = json.loads(SEQ_PATH.read_text(encoding="utf-8"))

    # Map every id (including secondary ids in entry["ids"]) to its entry
    by_id = {}
    for key, entry in raw_seq.items():
        by_id[key] = entry
        for alias in entry.get("ids", []):
            by_id[alias] = entry

    print(f"Loaded {len(specs)} specs from compiled_specs.json; {len(raw_seq)} entries in sequences.json.")

    # Also compare our independent 400-term compile against rama_v2.compile_spec to cross-verify
    sys.path.insert(0, str(REPO / "scripts"))
    import rama_v2 as rv2  # used ONLY for cross-comparing its 400-term output against our independent compiler

    match_ledger_40 = 0
    match_rv2_400 = 0
    print("\n=== ALL 28 SPECS: LATEX TRANSCRIPTION vs SPEC READING & INDEPENDENT 40-COEFF CHECK ===")
    for idx, sp in enumerate(specs, 1):
        sid = sp["id"]
        entry = by_id[sid]
        ledger_40 = [int(c) for c in entry["coeffs"]]
        our_400 = independent_compile(sp, 400)
        rv2_400 = rv2.compile_spec(sp, 400)
        ok40 = (our_400[:40] == ledger_40)
        ok400 = (our_400 == rv2_400)
        match_ledger_40 += ok40
        match_rv2_400 += ok400
        print(f"[{idx:02d}] {sid} (page={entry.get('page')}, kind={entry.get('kind')}): "
              f"ledger_40_match={ok40}, rv2_400_match={ok400}")
        print(f"     spec.reading : {sp.get('reading')}")
        print(f"     ledger.latex : {entry.get('latex')}")
        for extra_k in ("lhs_latex", "rhs_latex", "description", "notes", "comment"):
            if entry.get(extra_k):
                print(f"     ledger.{extra_k}: {entry.get(extra_k)}")
        if not ok40:
            diff_i = next(i for i in range(40) if our_400[i] != ledger_40[i])
            print(f"     MISMATCH AT {diff_i}: ours={our_400[diff_i]}, ledger={ledger_40[diff_i]}")

    print(f"\nSUMMARY: {match_ledger_40}/{len(specs)} match ledger 40 coeffs; "
          f"{match_rv2_400}/{len(specs)} match rama_v2 to 400 coeffs.")

    # Run tests/test_rama_v2.py functions directly (without needing external pytest package)
    import rama_search as rs
    assert rv2.theta(1, 2, -1, -1, 120) == rs._qpoch(1, 1, 120)
    g_sp = {"kind": "sum", "parts": [{"exp": [1, 0, 0, 1], "den": [[1, 1, 0, 1, 1, 0]]}]}
    assert rv2.compile_spec(g_sp, 150) == rs.product_series([1, 0, 0, 1, 0], 150)
    g = rs.product_series([1, 0, 0, 1, 0], 150)
    r = rv2.theta_stage(g)
    assert r is not None and r["denominator"] == "f(-x)" and r["numerator"] == [[0, 1, 2, 3, -1, -1]]
    g[140] += 1
    assert rv2.theta_stage(g) is None
    gate = rv2.compiler_gate(rv2.load_specs())
    assert gate["ok"] and gate["agree"] == gate["specs"] == gate["canaries_refused"] == 28
    try:
        rs.decoys(1, 1, 200, d_periods=(13, 18), max_period=20)
        raise AssertionError("Expected ValueError for class D periods <= max_period")
    except ValueError:
        pass
    print("All 5 test functions in tests/test_rama_v2.py verified: PASS")


if __name__ == "__main__":
    main()
