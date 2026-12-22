"""Prove the five strict bounds in Table 1 by comparing rationals to exp."""
from fractions import Fraction as R


def compare_exp(t, value):
    """Return the sign of exp(t) - value on [0, 2], or raise."""
    if not 0 <= t <= 2:
        raise ValueError(t)
    term = total = R(1)
    for n in range(1, 33):
        term = term * t / n
        total += term
    upper = total + (term * t / 33) / (1 - t / 34)
    if total > value:
        return 1
    if upper < value:
        return -1
    raise ArithmeticError(("undecided", t, value))


def log_interval(value):
    lo, hi = R(0), R(2)
    if compare_exp(lo, value) != -1 or compare_exp(hi, value) != 1:
        raise ValueError(value)
    for _ in range(64):
        t = (lo + hi) / 2
        if compare_exp(t, value) == 1:
            hi = t
        else:
            lo = t
    if hi - lo != R(1, 2**63):
        raise ArithmeticError(("incorrect width", lo, hi))
    return lo, hi


def prove(ab, qb, ao, qo, zo, c):
    if not (ab > 1 and qb > 1 and ao > 1 and 1 < qo < zo < 2 and c > 0):
        raise ValueError("base or slope")
    four, b, o, z = map(log_interval, (R(4), qb, qo, zo))
    rows = []
    for i in (0, 1):
        rows.append((
            ab * four[i] - R(5, 2),
            ao * z[i] - zo + 1,
            c * z[i] - 1,
            1 - c * o[1 - i],
            ab * b[i] + ao * o[i] + (qb + qo + 2) / (qb * qo) - 4,
        ))
    lower, upper = rows
    bounds = ("-1.1137042525", "0.0000042730", "0.0002111998",
              "0.0002180771", "-1.0004077237")
    scale = 10**14
    for j, threshold in enumerate(bounds):
        low = lower[j] * scale // 1
        high = -((-upper[j] * scale) // 1)
        if low >= high:
            raise ArithmeticError(("endpoints", j + 1))
        if j in (0, 4):
            holds = R(high, scale) < R(threshold)
        else:
            holds = R(low, scale) > R(threshold)
        if not holds:
            raise ArithmeticError(("Table 1", j + 1, low, high, threshold))
        print(j + 1, low, high)


if __name__ == "__main__":
    prove(*map(R, ("1.000001", "2.48933", "1.16312", "1.34288",
                   "1.34305", "3.3912")))
