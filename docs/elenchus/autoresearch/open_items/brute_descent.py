"""Exact brute force around the descent 16 n <-> n for sums of k squares of values of a^2 + ab + c b^2.
Exit code 1 if a check fails. Integers only."""
import sys, itertools
def values(c, bound):
    """all values v of a^2+ab+cb^2 with v^2 <= bound (both signs of v when the form is indefinite)."""
    out = set()
    lim = int(bound ** 0.5) + 2
    R = 4 * lim + 8
    for a in range(-R, R + 1):
        for b in range(-R, R + 1):
            v = a * a + a * b + c * b * b
            if v * v <= bound:
                out.add(v)
    return out
def reach(c, k, N):
    """rep[j] = set of n <= N that are sums of exactly j squares of values (0 allowed), j = 0..k"""
    sq = sorted({v * v for v in values(c, N)})
    cur = {0}; reps = [cur]
    for _ in range(k):
        nxt = set()
        for s in cur:
            for q in sq:
                if s + q > N: break
                nxt.add(s + q)
        cur = nxt; reps.append(cur)
    return reps
ok = True
N = 16 * 400
# positive definite odd c: the equivalence must hold for k <= 7
for c in (1, 3, 5, 7, 11):
    reps = reach(c, 8, N)
    for k in range(1, 8):
        bad = [n for n in range(0, N // 16 + 1) if ((16 * n in reps[k]) != (n in reps[k]))]
        if bad: ok = False
        print(f"c={c} k={k}: n <= {N//16}, failures of the equivalence: {len(bad)}")
    bad8 = [n for n in range(0, N // 16 + 1) if ((16 * n in reps[8]) != (n in reps[8]))]
    print(f"c={c} k=8: failures: {bad8[:6]}")
    if c == 1 and 137 not in bad8: ok = False
# even c: failures are expected (control)
for c in (2, 4, 6):
    reps = reach(c, 7, N)
    for k in range(1, 8):
        bad = [n for n in range(0, N // 16 + 1) if ((16 * n in reps[k]) != (n in reps[k]))]
        print(f"c={c} k={k}: failures: {len(bad)} first: {bad[:5]}")
        if c == 2 and k == 4 and 31 not in bad: ok = False
v2 = sorted(v for v in values(2, 36) if v < 6)
print("values of a^2+ab+2b^2 below 6:", v2)
if v2 != [0, 1, 2, 4]: ok = False
print("OK" if ok else "FAILED"); sys.exit(0 if ok else 1)
