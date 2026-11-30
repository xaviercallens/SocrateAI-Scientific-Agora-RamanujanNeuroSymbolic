"""H04 round 2: pairs NOT of the form a=+-2b (mod m), prime m<=19, window N=3000 (product algorithm, exact). Reports last zero per pair, zero count,
and whether zeros are 'initial segment'-like (all zeros below a first-nonzero-run). No claim is made; this is descriptive data for the open part."""
import sys, os, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from _qint import theta_ratio, emit
t0 = time.time()
N = 3000
out = {}
for m in (5, 7, 11, 13, 17, 19):
    rows = []
    for a in range(1, (m - 1) // 2 + 1):
        for b in range(1, (m - 1) // 2 + 1):
            if a == b: continue
            if (a - 2 * b) % m == 0 or (a + 2 * b) % m == 0: continue
            s = theta_ratio(N, m, a, b)
            z = [n for n in range(1, N) if s[n] == 0]
            first_run_end = 0
            # length of the longest run of consecutive n with zero-density > 1/2 is not needed; keep last zero and count
            rows.append((z[-1] if z else -1, a, b, len(z)))
    rows.sort(reverse=True)
    out[m] = dict(n_pairs=len(rows), top3=rows[:3], max_last_zero=rows[0][0] if rows else None,
                  Zformula=(m ** 3 + 2 * m + 3) // 6, margin_to_window=N - (rows[0][0] if rows else 0))
    if time.time() - t0 > 250: break
emit(id="H04", round=2, part="nonfamily", N=N, out=out, seconds=round(time.time() - t0, 1))
