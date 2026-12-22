"""Independent exact test of (22) and Table 1 via bounds for exp on [0, 1]."""

from fractions import Fraction as Q


def exp_interval(u):
    if not 0 <= u <= 1:
        raise ValueError("exp requires 0 <= u <= 1")
    term = total = Q(1)
    for k in range(1, 25):
        term *= u / k
        total += term
    # In the omitted sum the ratios after its first term are at most 1/26.
    return total, total + term * u / 25 * Q(26, 25)


def log_interval(x):
    if not 1 < x < Q(8, 3):  # exp(1) exceeds the sum through order 3
        raise ValueError("expected log in (0, 1)")
    scale = 10**18
    lo, hi = 0, scale
    while hi - lo > 1:
        mid = (hi + lo) // 2
        a, b = exp_interval(Q(mid, scale))
        if b < x:
            lo = mid
        elif a > x:
            hi = mid
        else:
            raise ArithmeticError("exp precision insufficient")
    return Q(lo, scale), Q(hi, scale)


def verify():
    ah, zh, qh = map(Q, ("1.0001", "1.0001", "2.48909"))
    at, zt, qt = map(Q, ("1.16312", "1.34305", "1.34288"))
    c = Q("3.3912")
    if not (min(ah, at, qh, qt) > 1 and 1 < zh < 2 and 1 < zt < 2 and c > 0):
        raise ValueError("inadmissible parameters")
    lh = log_interval(zh)[0]
    lt = log_interval(zt)[0]
    uh = log_interval(qh)[1]
    ut = log_interval(qt)[1]
    bounds = (
        (ah * lh - zh + 1, "0.000000004999833"),
        (at * lt - zt + 1, "0.000004273057"),
        (c * lt - 1, "0.000211199868"),
        (1 - c * ut, "0.000218077141"),
        (3 - ah * uh - at * ut - (2 + qh + qt) / (qh * qt), "0.000317439143"),
    )
    for i, (lower, target) in enumerate(bounds, 1):
        if not lower > Q(target) > 0:
            raise ArithmeticError(f"Table 1 row {i} not established")
        print(i, "margin > ", lower * 10**18 // 1, "* 10^-18")


if __name__ == "__main__":
    verify()
