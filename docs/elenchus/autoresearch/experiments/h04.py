"""H04: for a prime modulus m, the coefficient sequence of (q^a,q^(m-a);q^m)/(q^b,q^(m-b);q^m) has a finite zero set.
Discovery window n<150, holdout 150<=n<NN. Composite moduli are controls (they show arithmetic progressions of zeros)."""
import time, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _qint import theta_ratio, emit
t0 = time.time()
NN = 1800
DISC = 150
rows = {}
bad = []
post = {}
maxz = 0
cases = 0
for m in (5, 7, 11, 13):
    for a in range(1, (m - 1) // 2 + 1):
        for b in range(1, (m - 1) // 2 + 1):
            if a == b:
                continue
            s = theta_ratio(NN, m, a, b)
            z = [n for n in range(1, NN) if s[n] == 0]
            cases += NN
            late = [n for n in z if n >= DISC]
            maxz = max([maxz] + z)
            rows["%d:%d/%d" % (m, a, b)] = len(z)
            if late:
                bad.append(((m, a, b), late[:5]))
                half = ((2 * b - a) % m == 0) or ((2 * b + a) % m == 0)
                # post-hoc description of the failure (NOT part of the pre-registered claim)
                post[(m, a, b)] = dict(b_is_plus_minus_a_over_2=half, late_zero_residues_mod_m=sorted({n % m for n in late}),
                                       n_late=len(late))
ok_claim = not bad
# controls: composite moduli, same claim, must be refuted (infinite zero APs)
ctrl = {}
for (m, a, b) in ((6, 2, 1), (8, 1, 3), (8, 3, 1), (9, 1, 4), (10, 4, 1), (10, 2, 4), (12, 2, 1)):
    s = theta_ratio(NN, m, a, b)
    late = [n for n in range(DISC, NN) if s[n] == 0]
    ctrl["%d:%d/%d" % (m, a, b)] = len(late) > 0      # True = claim refuted as expected
emit(id="H04", ok=ok_claim and all(ctrl.values()), range="n<%d, discovery n<%d" % (NN, DISC), cases=cases,
     controls_failed=sum(ctrl.values()), controls_total=len(ctrl), seconds=round(time.time() - t0, 2),
     detail=dict(zero_counts=rows, largest_zero_prime_modulus=maxz, late_zeros_prime=bad,
                 post_hoc={('%d:%d/%d' % k): v for k, v in post.items()},
                 all_late_pairs_have_b_pm_a_over_2=all(v['b_is_plus_minus_a_over_2'] for v in post.values()),
                 late_pairs_by_modulus=sorted({k[0] for k in post}), controls=ctrl))
