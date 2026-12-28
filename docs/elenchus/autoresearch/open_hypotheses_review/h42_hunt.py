"""H42: sign of M(m,n) - N(m,n) (crank minus rank) near n = m^2, exact integers.

N(m,n): coefficient of q^n in (1/(q)_inf) sum_{k>=1} (-1)^{k-1} q^{k(3k-1)/2 + |m|k} (1 - q^k)
M(m,n): coefficient of q^n in (1/(q)_inf) sum_{k>=1} (-1)^{k-1} q^{k(k-1)/2 + |m|k} (1 - q^k)   (n > 1)
"""
import sys
from multiprocessing import Pool

def partitions(N: int) -> list[int]:
    p = [0] * (N + 1); p[0] = 1
    pent = []
    k = 1
    while True:
        a = k * (3 * k - 1) // 2
        if a > N: break
        s = 1 if k % 2 else -1
        pent.append((a, s)); b = k * (3 * k + 1) // 2
        if b <= N: pent.append((b, s))
        k += 1
    for n in range(1, N + 1):
        t = 0
        for a, s in pent:
            if a > n: break
            t += s * p[n - a]
        p[n] = t
    return p

def sparse(m: int, N: int, crank: bool) -> list[tuple[int, int]]:
    out = {}
    k = 1
    while True:
        e = (k * (k - 1) // 2 if crank else k * (3 * k - 1) // 2) + m * k
        if e > N: break
        s = 1 if k % 2 else -1
        out[e] = out.get(e, 0) + s
        if e + k <= N: out[e + k] = out.get(e + k, 0) - s
        k += 1
    return sorted(out.items())

P: list[int] = []

def coef(sp, n):
    return sum(c * P[n - e] for e, c in sp if e <= n)

def work(args):
    m, lo, hi = args
    sm = sparse(m, hi, True); sn = sparse(m, hi, False)
    rows = []
    for n in range(lo, hi + 1):
        d = coef(sm, n) - coef(sn, n)        # M - N
        rows.append((n, (d > 0) - (d < 0)))
    return m, rows

def init(n):
    global P
    P = partitions(n)

if __name__ == "__main__":
    m0, m1 = int(sys.argv[1]), int(sys.argv[2])
    lo_f, hi_f = float(sys.argv[3]), float(sys.argv[4])
    Nmax = int(hi_f * m1 * m1) + 2
    tasks = [(m, max(2, int(lo_f * m * m)), int(hi_f * m * m) + 1) for m in range(m0, m1 + 1)]
    with Pool(int(sys.argv[5]) if len(sys.argv) > 5 else 3, initializer=init, initargs=(Nmax,)) as pool:
        for m, rows in pool.imap(work, tasks):
            pos = [n for n, s in rows if s > 0]
            last_pos = max(pos) if pos else None
            above = [n for n in pos if n >= m * m]
            print(m, "last n with M>N in window:", last_pos, "ratio", None if last_pos is None else round(last_pos / (m * m), 5),
                  "M>N at n>=m^2:", above[:5], "window", rows[0][0], rows[-1][0], flush=True)
