#!/usr/bin/env python3
"""H52: taxicab numbers of two positive k-th powers (unordered pairs a<=b, two DISTINCT pairs).
 k=3: smallest is 1729;  k=4: smallest is 635318657;  k=5: none <= 9e18 (numpy int64 exact, sorted-duplicate test).
Controls: k=2 smallest is 50 (so 'smallest is huge' is not general); allowing a negative base gives 91 for cubes; 
perturbed targets (1728, 635318656, 1729+1) are not representable twice. Exact integer arithmetic."""
import json, time
import numpy as np
t0 = time.time()
def smallest_two_ways(k, B):
    seen = {}; best = None
    b = 1
    while b**k <= B:
        for a in range(1, b+1):
            s = a**k+b**k
            if s > B: break
            seen.setdefault(s, []).append((a, b))
        b += 1
    two = sorted(s for s, v in seen.items() if len(v) >= 2)
    return (two[0], seen[two[0]]) if two else (None, None), len(two)
r3, c3 = smallest_two_ways(3, 10**7)
r4, c4 = smallest_two_ways(4, 10**10)
r2, _ = smallest_two_ways(2, 1000)
# k=5 up to B5
B5 = 9*10**18
bmax = 1
while (bmax+1)**5 <= B5: bmax += 1
chunks = []
for b in range(1, bmax+1):
    a = np.arange(1, b+1, dtype=np.int64)
    s = a**5 + np.int64(b)**5
    s = s[s <= B5]
    chunks.append(s)
allv = np.concatenate(chunks); allv.sort()
dups5 = int(np.count_nonzero(allv[1:] == allv[:-1]))
npairs5 = int(allv.size)
# control: with one negative base allowed, cubes: smallest positive n with two reps a^3+b^3, b>0, a any integer, a!=... (pairs (a,b) with a<=b as integers)
rep = {}
for b in range(1, 200):
    for a in range(-b+1, b+1):          # |a|<b keeps the sum positive
        s = a**3+b**3
        if s > 0: rep.setdefault(s, set()).add((min(a, b), max(a, b)))
two_signed = min(s for s, v in rep.items() if len(v) >= 2)
def iroot(m, k):
    lo, hi = 0, 1
    while hi**k <= m: hi *= 2
    while hi-lo > 1:
        mid = (lo+hi)//2
        if mid**k <= m: lo = mid
        else: hi = mid
    return lo
def exact_reps(n, k):
    out = []
    a = 1
    while 2*a**k <= n:
        r = n-a**k; b = iroot(r, k)
        if b**k == r: out.append((a, b))
        a += 1
    return out
ok = (r3[0] == 1729 and r4[0] == 635318657 and dups5 == 0)
ctrl = {"k=2 smallest": r2[0] == 50, "signed cubes smallest": two_signed == 91,
        "1728 two ways": len(exact_reps(1728, 3)) >= 2, "635318656 two ways": len(exact_reps(635318656, 4)) >= 2, "1730 two ways": len(exact_reps(1730, 3)) >= 2}
# a control 'fails' as expected when: k=2 gives 50 != 1729-type huge (true), signed gives 91 != 1729 (true), perturbed not two ways (False)
exp = {"k=2 smallest": True, "signed cubes smallest": True, "1728 two ways": False, "635318656 two ways": False, "1730 two ways": False}
cf = sum(1 for k in ctrl if ctrl[k] != exp[k])
print(json.dumps({"id": "H52", "ok": ok, "range": "k=3: n<=1e7; k=4: n<=1e10; k=5: n<=9e18 (%d pairs)" % npairs5, "cases": npairs5+c3+c4,
  "controls_failed": cf, "controls_total": len(ctrl), "seconds": round(time.time()-t0, 1),
  "detail": {"k3": [r3[0], r3[1]], "k3_count_two_ways_below_1e7": c3, "k4": [r4[0], r4[1]], "k4_count_two_ways_below_1e10": c4,
             "k5_duplicate_sums_below_9e18": dups5, "k2_smallest": r2[0], "signed_cubes_smallest": two_signed}}))
