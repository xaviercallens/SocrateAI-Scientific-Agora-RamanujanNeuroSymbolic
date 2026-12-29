"""Shared by H156 to H158 (round 13): count the components of a dissection accepted as single products, with the
three controls of the round (too few coefficients, three perturbed coefficients in the last third, shuffled tail)."""
from r13_common import count_products, shuffled_tail, slim, w


def run(series: list[int], m: int, short: int) -> dict:
    """The dissection of `series` modulo m (series and reciprocal), two-product stage included; the count of single
    products; and the three controls computed on the same series."""
    n = len(series)
    rows = w.dissection_v3(series, (m,))
    pert = list(series)
    for j in range(m):
        k = (2 * n) // 3 + j
        pert[k] += 1
    return {"rows": slim(rows), "products": count_products(rows), "components": len(rows),
            "K1 short": count_products(w.dissection_v3(series[:short], (m,), with_two=False)),
            "K2 perturbed": count_products(w.dissection_v3(pert, (m,), with_two=False)),
            "K3 shuffled tail": count_products(w.dissection_v3(shuffled_tail(series, 30, 1729), (m,),
                                                                 with_two=False))}
