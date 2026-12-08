"""Grader's check of items 1 to 3 against the finite law M_n by factorial moments.

The finite law M_n is the one that `Erdos1163.orderModelProbability` defines in
`Challenge.lean` of the external repository. This script does not enumerate
profiles. It uses the coefficients c_j of the series

    C(x) = exp(x/2 + x^2/8 + x^2/24 + x^4/384) = exp(x/2 + x^2/6 + x^4/384),

which satisfy c_j = (1/j) (c_{j-1}/2 + c_{j-2}/3 + c_{j-4}/96), and the
identity that turns a factorial moment of a profile coordinate into a shifted
coefficient: for a coordinate with weight (1/d)^k / k! and degree m per unit,
E[k(k-1)...(k-i+1)] = (1/d)^i * (shifted coefficient) / (coefficient).

With g(m) = sum over the allowed values s of (1/6)^s c_{R-s-m} (s = 0 only for
even n), the factorial moments of (b, e) under the profile weights are

    E[b]      = g(2) / (8 g(0))          E[e]      = g(4) / (384 g(0))
    E[b(b-1)] = g(4) / (64 g(0))         E[e(e-1)] = g(8) / (384^2 g(0))
    E[b e]    = g(6) / (8 * 384 g(0)).

The exponent of 2 is k = dim u + b + e, with u uniform among the subspaces of
F_2^R and independent of the profile, so its mean and variance are the sums of
those of dim u and of b + e. The script prints, for each degree n: r_n, the
probability M_n(s = parity) of the event of item 1, the mean of k minus mu_n,
and the variance of k over sigma_n^2, where mu_n and sigma_n are the centering
and scaling of item 3. Two routes compute the coefficients: exact rational
arithmetic (small n) and floating point with the scaling d_j = c_j r^j (large
n). It says nothing about the actual subgroups of S_n.

Run: python3 -I <this file>
Exit status 0 when every leg passes, 1 otherwise.
"""

import decimal
import math
import sys
from fractions import Fraction

EXACT_DEGREES = (21, 101, 400, 401)
FLOAT_DEGREES = (21, 101, 400, 401, 2001, 10000, 10001, 40000, 40001)


def saddle_root(R):
    """The positive root of r/2 + r^2/3 + r^4/96 = R (R >= 1), by bisection."""
    lo, hi = 0.0, 1.0
    f = lambda r: r / 2 + r**2 / 3 + r**4 / 96
    while f(hi) < R:
        hi *= 2
    for _ in range(300):
        mid = (lo + hi) / 2
        if f(mid) < R:
            lo = mid
        else:
            hi = mid
    if not abs(f(hi) - R) <= 1e-9 * R:
        raise ArithmeticError("saddle bisection did not converge")
    return hi


def coefficients_exact(R):
    c = [Fraction(1)]
    for j in range(1, R + 1):
        total = c[j - 1] / 2
        if j >= 2:
            total += c[j - 2] / 3
        if j >= 4:
            total += c[j - 4] / 96
        c.append(total / j)
    return c


def coefficients_scaled(R, s):
    """d_j = c_j s^j, so that c_{R-m} / c_R = d_{R-m} s^m / d_R."""
    # The values d_j reach about exp(r^4 / 384), beyond the range of a double,
    # so the recurrence runs in decimal arithmetic with a wide exponent range.
    context = decimal.Context(prec=60, Emax=10**7, Emin=-(10**7))
    one, s = context.create_decimal(1), context.create_decimal(s)
    d = [one]
    for j in range(1, R + 1):
        total = context.divide(context.multiply(d[j - 1], s), 2)
        if j >= 2:
            total = context.add(total, context.divide(context.multiply(d[j - 2], s**2), 3))
        if j >= 4:
            total = context.add(total, context.divide(context.multiply(d[j - 4], s**4), 96))
        d.append(context.divide(total, j))
    return d


def profile_moments(n, ratio):
    """ratio(m) = c_{R-m} / c_R. Returns E[b + e] and Var[b + e]."""
    R = n // 2
    markers = (0, 1) if n % 2 == 1 else (0,)

    def g(m):
        return sum(ratio(s + m) / 6**s for s in markers if R - s - m >= 0)

    g0 = g(0)
    Eb = g(2) / (8 * g0)
    Ee = g(4) / (384 * g0)
    Ebb = g(4) / (64 * g0)
    Eee = g(8) / (384**2 * g0)
    Ebe = g(6) / (8 * 384 * g0)
    mean = Eb + Ee
    var = Ebb + Eee + 2 * Ebe + mean - mean**2
    p_odd_marker = (ratio(1) / 6) / g0 if n % 2 == 1 else 0.0
    return mean, var, p_odd_marker


def subspace_moments(R):
    """Mean and variance of dim u for u uniform among the subspaces of F_2^R."""
    log_count = [0.0]
    for d in range(R):
        log_count.append(
            log_count[d] + math.log(2 ** (R - d) - 1) - math.log(2 ** (d + 1) - 1)
        )
    peak = max(log_count)
    weight = [math.exp(v - peak) for v in log_count]
    total = sum(weight)
    mean = sum(d * w for d, w in enumerate(weight)) / total
    var = sum((d - mean) ** 2 * w for d, w in enumerate(weight)) / total
    return mean, var


def row(n, route):
    R = n // 2
    r = saddle_root(R)
    if route == "exact":
        c = coefficients_exact(R)
        ratio = lambda m: float(c[R - m] / c[R]) if R - m >= 0 else 0.0
    else:
        d = coefficients_scaled(R, r)
        ratio = lambda m: float(d[R - m] * decimal.Decimal(r) ** m / d[R]) if R - m >= 0 else 0.0
    mean_be, var_be, p_marker = profile_moments(n, ratio)
    mean_u, var_u = subspace_moments(R)
    mu = 3 * R / 4 + r**2 / 24 - r / 8
    sigma2 = r**2 / 24
    return {
        "n": n,
        "r": r,
        "item1": 1.0 if n % 2 == 0 else p_marker,
        "mean_offset": mean_be + mean_u - mu,
        "var_ratio": (var_be + var_u) / sigma2,
        "approx": r / (r + 6) if n % 2 == 1 else 1.0,
    }


def show(x):
    print(
        f"n={x['n']:6d} r={x['r']:8.4f} item1={x['item1']:.6f} "
        f"r/(r+6)={x['approx']:.6f} mean-mu={x['mean_offset']:+.4f} "
        f"var/sigma^2={x['var_ratio']:.4f}"
    )


def main():
    failures = []
    print("exact rational coefficients:")
    exact = [row(n, "exact") for n in EXACT_DEGREES]
    for x in exact:
        show(x)
    print("scaled floating-point coefficients:")
    flt = [row(n, "float") for n in FLOAT_DEGREES]
    for x in flt:
        show(x)

    # Leg 1: the two routes agree where both ran.
    by_n = {x["n"]: x for x in exact}
    for x in flt:
        y = by_n.get(x["n"])
        if y is None:
            continue
        for key in ("item1", "mean_offset", "var_ratio"):
            if abs(x[key] - y[key]) > 1e-7:
                failures.append(f"leg 1: routes differ at n={x['n']} in {key}")
    print("leg 1 (routes agree):", "FAIL" if failures else "pass")

    # Leg 2: along each parity the odd-marker probability matches r/(r+6) to
    # 1e-3 relative error at the largest degree, the variance ratio falls
    # toward 1, and the mean offset stays below 0.3. An altered scaling
    # (sigma^2 = r^2/12) would give a ratio near 1/2 and fails the second test.
    before = len(failures)
    for parity in (0, 1):
        rows = [x for x in flt if x["n"] % 2 == parity]
        last = rows[-1]
        if parity == 1 and abs(last["item1"] - last["approx"]) > 1e-3 * last["approx"]:
            failures.append("leg 2: odd-degree event differs from r/(r+6)")
        if not abs(last["var_ratio"] - 1) < 0.05:
            failures.append(f"leg 2: variance ratio not near 1 at n={last['n']}")
        if not abs(last["mean_offset"]) < 0.3:
            failures.append(f"leg 2: mean offset too large at n={last['n']}")
        for first, second in zip(rows, rows[1:]):
            if not abs(second["var_ratio"] - 1) < abs(first["var_ratio"] - 1):
                failures.append(f"leg 2: variance ratio not approaching 1 at n={second['n']}")
    print("leg 2 (limits of the constants):", "FAIL" if len(failures) > before else "pass")

    for line in failures:
        print(line)
    print("RESULT:", "FAIL" if failures else "PASS")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
