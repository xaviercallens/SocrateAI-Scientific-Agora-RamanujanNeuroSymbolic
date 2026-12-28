"""Page 50 of the lost notebook, shared by H147, H148, H149: u = (q,q^4;q^5)/(q^2,q^3;q^5), v = 1/u (built as the
product with the opposite exponents, so no division), and the ten two-theta formulas as Ramanujan wrote them."""
from round11_lib import add, inverse, mul, poch, product_from_exponents, shift, theta_f


def uv(n: int) -> tuple[list[int], list[int]]:
    eu = {m: (-1 if m % 5 in (1, 4) else 1) for m in range(1, n) if m % 5}
    u = product_from_exponents(eu, n)
    v = product_from_exponents({m: -e for m, e in eu.items()}, n)
    return u, v


# (series, k): (sign, power of x in front, (a1, b1), power before the second theta, sign between, (a2, b2))
FORMULAS = {("u", 0): (1, 0, (34, 41), 3, 1, (16, 59)), ("u", 1): (-1, 0, (31, 44), 2, 1, (19, 56)),
            ("u", 2): (1, 0, (29, 46), 7, 1, (4, 71)), ("u", 3): (-1, 3, (14, 61), 1, -1, (11, 64)),
            ("u", 4): (-1, 0, (26, 49), 8, 1, (1, 74)), ("v", 0): (1, 0, (37, 38), 4, 1, (13, 62)),
            ("v", 1): (1, 0, (32, 43), 6, 1, (7, 68)), ("v", 2): (-1, 1, (23, 52), 7, -1, (2, 73)),
            ("v", 3): (-1, 0, (28, 47), 1, 1, (22, 53)), ("v", 4): (-1, 2, (17, 58), 3, -1, (8, 67))}


def numerator(form, m: int) -> list[int]:
    _, _, t1, e2, s2, t2 = form
    return add(theta_f(t1[0], t1[1], m, -1, -1), shift(theta_f(t2[0], t2[1], m, -1, -1), e2, m), n=m, signs=(1, s2))


def right_side(form, m: int, fdiv: list[int] | None = None) -> list[int]:
    sg, xp = form[0], form[1]
    fdiv = fdiv or inverse(poch(1, 1, m), m)
    return [sg * c for c in shift(mul(numerator(form, m), fdiv, m), xp, m)]
