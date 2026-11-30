#!/usr/bin/env python3
"""H18: Waring-type extremal sets. k=4 to 10^6, k=3 to 10^5. Exact integer DP."""
import json, time
t0 = time.time()
def gtable(k, N):
    pw = [i**k for i in range(1, int(round(N**(1/k)))+2) if i**k <= N]
    INF = 10**6; g = [0]+[INF]*N
    for n in range(1, N+1):
        g[n] = 1+min(g[n-p] for p in pw if p <= n)
    return g
N4 = 1_000_000
g4 = gtable(4, N4)
S19 = [n for n in range(1, N4+1) if g4[n] == 19]
S18 = [n for n in range(1, N4+1) if g4[n] >= 18]
S17 = [n for n in range(1, N4+1) if g4[n] >= 17]
claims = {
 "S19_exact": S19 == [79, 159, 239, 319, 399, 479, 559],
 "max_g4_is_19": max(g4[1:]) == 19,
 "max_S17_is_13792": max(S17) == 13792,
 "S18_subset_14_15_mod16": all(n % 16 in (14, 15) for n in S18),
 "small_n_formula_n_lt_81": all(g4[n] == n//16 + n % 16 for n in range(1, 81)),
}
N3 = 100_000
g3 = gtable(3, N3)
S9 = [n for n in range(1, N3+1) if g3[n] == 9]
S8 = [n for n in range(1, N3+1) if g3[n] == 8]
claims["cubes_S9"] = S9 == [23, 239]
claims["cubes_S8_15_elements_max_454"] = len(S8) == 15 and max(S8) == 454
# controls: perturbed statements must fail
ctrl = [
 S19 == [79, 159, 239, 319, 399, 479, 559, 639],
 all(n % 16 == 15 for n in S18),
 max(S17) == 13791,
 all(g4[n] == n//16 + n % 16 for n in range(1, 200)),   # formula must break beyond 81
 S9 == [23],
]
print(json.dumps({"id": "H18", "ok": all(claims.values()), "range": "k=4: n<=10^6; k=3: n<=10^5", "cases": N4+N3,
 "controls_failed": sum(ctrl), "controls_total": len(ctrl), "seconds": round(time.time()-t0, 1),
 "detail": {"claims": claims, "S18_size": len(S18), "S18_max": max(S18), "S18_first": S18[:12], "S17_size": len(S17), "S8_cubes": S8}}))
