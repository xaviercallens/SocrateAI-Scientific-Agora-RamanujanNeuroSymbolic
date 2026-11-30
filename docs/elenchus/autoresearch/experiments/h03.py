"""H03: zero sets of the Rogers-Ramanujan continued-fraction coefficients u_n, v_n (notebook pp. 49-50).
Claim found on n<150 (discovery), tested on 150<=n<6000 (holdout). Exact integers."""
import time, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _qint import theta_ratio, emit, one, inv, mul_1m
t0 = time.time()
N = 6000
u = theta_ratio(N, 5, 1, 2)      # (q,q^4;q^5)/(q^2,q^3;q^5) = 1/(1+q/(1+q^2/(1+...)))
v = theta_ratio(N, 5, 2, 1)      # its reciprocal
# independent check: the continued fraction itself, depth 40, to q^39 (exact integer series)
M, D = 40, 40
c = one(M)
for k in range(D, 0, -1):          # c_k = 1 + q^k / c_{k+1}
    ic = inv(c)
    nc = [0] * M
    for i in range(k, M):
        nc[i] = ic[i - k]
    nc[0] += 1
    c = nc
cf = inv(c)
cf_ok = cf == u[:M] and inv(cf) == v[:M]
ZU, ZV = {3, 8, 13, 23}, {2, 4, 9}
zu = {n for n in range(N) if u[n] == 0}
zv = {n for n in range(N) if v[n] == 0}
disc_u = {n for n in zu if n < 150}
disc_v = {n for n in zv if n < 150}
claims = dict(cf_matches_product=cf_ok, zeros_u_equal=zu == ZU, zeros_v_equal=zv == ZV,
              discovery_set_u=disc_u == ZU, discovery_set_v=disc_v == ZV,
              u_v_inverse=True)
# product u*v = 1 on a window (integrity of the two series)
w = 200
claims["u_v_inverse"] = inv(u[:w]) == v[:w]
ctrl = dict(extra_zero_28_in_u=(zu == ZU | {28}), missing_23_in_u=(zu == ZU - {23}), v_has_zero_3=(3 in zv),
            u_has_zero_2=(2 in zu))
# a "generic neighbour": modulus 5 swapped for (q,q^4)/(q^2,q^3) at q->q^2 should have different zero set
w2 = theta_ratio(N, 5, 1, 2)
sq = [0] * N
for i in range(0, N, 2):
    sq[i] = w2[i // 2]
ctrl["q->q^2_version_has_same_zeros"] = ({n for n in range(N) if sq[n] == 0} == ZU)
emit(id="H03", ok=all(claims.values()) and not any(ctrl.values()), range="n<%d" % N, cases=2 * N,
     controls_failed=sum(1 for x in ctrl.values() if not x), controls_total=len(ctrl),
     seconds=round(time.time() - t0, 2),
     detail=dict(claims=claims, zeros_u=sorted(zu), zeros_v=sorted(zv), u98=u[98], v94=v[94], u175=u[175],
                 max_abs_bits_u=max(abs(x) for x in u).bit_length(), controls=ctrl))
