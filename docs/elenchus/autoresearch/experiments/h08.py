#!/usr/bin/env python3
"""H08 (calibration, known): Watson's third-order identities, exact integer arithmetic.

 (W1) 2*phi(-q) - f(q) = f(q) + 4*psi(-q) = theta_4(0,q) / prod_{n>=1}(1+q^n)
 (W2) (q;q)_inf * f(q) = 1 + 4*sum_{n>=1} (-1)^n q^{n(3n+1)/2} / (1+q^n)
 (W2') bilateral form: f(q) = (2/(q;q)_inf) sum_{n in Z} (-1)^n q^{n(3n+1)/2}/(1+q^n)
Series are computed from their defining q-hypergeometric sums (not from the identities),
truncated at q^(N-1). A finite agreement is evidence, not a proof. Exact integers only.
Prints one JSON line. Runs in a few seconds, single process.
"""
import json, sys, time

N = int(sys.argv[1]) if len(sys.argv) > 1 else 2000


def one():
    return [1] + [0] * (N - 1)


def shift(a, k):
    return [0] * k + a[: N - k] if k < N else [0] * N


def div1(a, m, s):  # a / (1 + s*q^m)
    b = list(a)
    for i in range(m, N):
        b[i] -= s * b[i - m]
    return b


def total(term):
    tot = [0] * N
    n = 0
    while True:
        t = term(n)
        if t is None:
            return tot
        tot = [x + y for x, y in zip(tot, t)]
        n += 1


def f_series():  # sum q^{n^2} / (-q;q)_n^2
    def t(n):
        if n * n >= N:
            return None
        a = shift(one(), n * n)
        for k in range(1, n + 1):
            a = div1(div1(a, k, +1), k, +1)
        return a
    return total(t)


def phi_series():  # sum q^{n^2} / (-q^2;q^2)_n
    def t(n):
        if n * n >= N:
            return None
        a = shift(one(), n * n)
        for k in range(1, n + 1):
            a = div1(a, 2 * k, +1)
        return a
    return total(t)


def psi_series():  # sum_{n>=1} q^{n^2} / (q;q^2)_n
    def t(n):
        if n * n >= N:
            return None
        if n == 0:
            return [0] * N
        a = shift(one(), n * n)
        for k in range(1, n + 1):
            a = div1(a, 2 * k - 1, -1)
        return a
    return total(t)


def mulser(a, b):
    out = [0] * N
    for i, x in enumerate(a):
        if x:
            for j in range(N - i):
                out[i + j] += x * b[j]
    return out


def theta(sign):  # sum_{n in Z} sign^n q^{n^2}
    a = [0] * N
    n = 0
    while n * n < N:
        a[n * n] += (sign ** n) * (1 if n == 0 else 2)
        n += 1
    return a


def prod_inv_plus():  # prod (1+q^n)^{-1}
    s = one()
    for n in range(1, N):
        for i in range(n, N):
            s[i] -= s[i - n]
    return s


def qinf():  # prod (1-q^n)
    s = one()
    for n in range(1, N):
        for i in range(N - 1, n - 1, -1):
            s[i] -= s[i - n]
    return s


def negq(a):
    return [x * (-1) ** i for i, x in enumerate(a)]


def appell_half(sign_alt=True, coef=4):  # 1 + coef*sum_{n>=1} (+-1)^n q^{n(3n+1)/2}/(1+q^n)
    R = one()
    for n in range(1, N):
        e = n * (3 * n + 1) // 2
        if e >= N:
            break
        k = 0
        while e + n * k < N:
            R[e + n * k] += coef * ((-1) ** n if sign_alt else 1) * (-1) ** k
            k += 1
    return R


def appell_bilateral(half=2, sign_alt=True):  # 1 + 2*sum_{n in Z\{0}} ...
    R = [0] * N
    for n in range(-200, 201):
        if n == 0:
            continue
        e = n * (3 * n + 1) // 2
        base, m = (e, n) if n > 0 else (e - n, -n)
        k = 0
        while base + m * k < N:
            if base + m * k >= 0:
                R[base + m * k] += half * ((-1) ** n if sign_alt else 1) * (-1) ** k
            k += 1
    R[0] += 1
    return R


def main():
    t0 = time.time()
    f, phi, psi = f_series(), phi_series(), psi_series()
    rhs = mulser(theta(-1), prod_inv_plus())
    lhs1 = [2 * a - b for a, b in zip(negq(phi), f)]
    lhs2 = [a + 4 * b for a, b in zip(f, negq(psi))]
    L = mulser(qinf(), f)
    tests = {
        "W1a_2phi(-q)-f=theta4/prod(1+q^n)": lhs1 == rhs,
        "W1b_f+4psi(-q)=theta4/prod(1+q^n)": lhs2 == rhs,
        "W2_(q)f=1+4sum_half": L == appell_half(),
        "W2p_(q)f=bilateral": L == appell_bilateral(),
    }
    # controls: perturbed statements that must FAIL
    controls = {
        "ctrl_2phi(q)-f": [2 * a - b for a, b in zip(phi, f)] != rhs,
        "ctrl_f-4psi(-q)": [a - 4 * b for a, b in zip(f, negq(psi))] != rhs,
        "ctrl_f+4psi(q)": [a + 4 * b for a, b in zip(f, psi)] != rhs,
        "ctrl_theta3_instead_of_theta4": lhs1 != mulser(theta(1), prod_inv_plus()),
        "ctrl_prod(1-q^n)^-1": lhs1 != mulser(theta(-1), _inv_minus()),
        "ctrl_coef_3_instead_of_4": L != appell_half(coef=3),
        "ctrl_no_alternating_sign": L != appell_half(sign_alt=False),
        "ctrl_bilateral_no_sign": L != appell_bilateral(sign_alt=False),
        "ctrl_f_replaced_by_phi": mulser(qinf(), phi) != appell_half(),
    }
    ok = all(tests.values())
    cf = sum(1 for v in controls.values() if v)
    print(json.dumps({
        "id": "H08", "ok": bool(ok), "range": f"q^0..q^{N-1}", "cases": len(tests) * N,
        "controls_failed": cf, "controls_total": len(controls),
        "seconds": round(time.time() - t0, 2),
        "detail": {"tests": tests, "controls_refuted": controls,
                   "note": "controls_failed = number of perturbed statements correctly refuted (want = controls_total). "
                           "Finite agreement is evidence, not proof; identities are Watson 1936 (known)."}}))


def _inv_minus():  # prod (1-q^n)^{-1} = partition numbers
    s = one()
    for n in range(1, N):
        for i in range(n, N):
            s[i] += s[i - n]
    return s


if __name__ == "__main__":
    main()
