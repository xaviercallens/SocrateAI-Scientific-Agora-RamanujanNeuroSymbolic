"""H03 round1. Iter1: extend zero check to n<14000. Iter2: sign pattern mod 5 for n>=150 (structural reason for finite zero set).
Iter3: |u_n| growth within residue classes (last non-monotone index). Exact integers."""
import sys, os, time, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from _qint import theta_ratio
t0 = time.time(); N = 14000
u = theta_ratio(N, 5, 1, 2); v = theta_ratio(N, 5, 2, 1)
out = dict(N=N, seconds=round(time.time() - t0, 1))
out["zeros_u"] = [n for n in range(N) if u[n] == 0]; out["zeros_v"] = [n for n in range(N) if v[n] == 0]
for nm, s in (("u", u), ("v", v)):
    signs = {}; lastviol = {}; ndigits = {}
    for r in range(5):
        idx = [n for n in range(150, N) if n % 5 == r]
        signs[r] = sorted({(s[n] > 0) - (s[n] < 0) for n in idx})
        viol = [n for i, n in enumerate(idx[1:]) if abs(s[n]) <= abs(s[idx[i]])]
        lastviol[r] = max(viol) if viol else None
    # sign pattern over all n>=1 (not only >=150): last n where sign deviates from class sign
    cls = {r: signs[r][0] if len(signs[r]) == 1 else None for r in range(5)}
    dev = [n for n in range(1, N) if s[n] != 0 and cls[n % 5] is not None and ((s[n] > 0) - (s[n] < 0)) != cls[n % 5]]
    out[nm] = dict(class_signs_n_ge_150=signs, last_nonmonotone_abs_in_class=lastviol, last_sign_deviation=max(dev) if dev else None,
                   min_abs_n_ge_150=min(abs(s[n]) for n in range(150, N)))
print(json.dumps(out))
