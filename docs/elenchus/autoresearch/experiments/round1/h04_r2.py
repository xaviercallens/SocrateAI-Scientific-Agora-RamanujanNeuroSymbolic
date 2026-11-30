"""H04 round1 iter3: largest zero per pair, window-relative. New statement S4: for every prime m<=13 and every ordered pair the zero set is finite
with max zero <= 400 (test n<1800 incl. m=11,13). S5: for m>=17 is the max zero below 400 too, or does it reach the window end?"""
import sys, os, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from _qint import theta_ratio
out = {}
for m, N in ((5, 2500), (7, 2500), (11, 2500), (13, 2500), (17, 2500), (19, 2500), (23, 2500)):
    mx = []; reach = 0
    for a in range(1, (m - 1) // 2 + 1):
        for b in range(1, (m - 1) // 2 + 1):
            if a == b: continue
            s = theta_ratio(N, m, a, b)
            z = [n for n in range(N) if s[n] == 0]
            mx.append((z[-1] if z else -1, a, b, len(z)))
    out[m] = dict(max_zero_overall=max(mx), n_pairs=len(mx), pairs_with_max_zero_gt_400=sum(1 for x in mx if x[0] > 400),
                  top5=sorted(mx, reverse=True)[:5], N=N)
print(json.dumps(out))
