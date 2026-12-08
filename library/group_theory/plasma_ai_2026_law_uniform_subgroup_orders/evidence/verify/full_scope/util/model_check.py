"""Evaluate the finite law M_n of Problem 1163 and compare it with items 1 to 3.

The law M_n is the one that `Erdos1163.orderModelProbability` defines in
`Challenge.lean` of the external repository: a profile is a tuple (b, v, a, e, s)
of integers b, v, a, e >= 0 and s in {0, 1} with a + 2(b + v) + s + 4e = R,
R = floor(n / 2), and s = 0 when n is even; its weight is

    (1/8)^b / b! * (1/24)^v / v! * (1/2)^a / a! * (1/384)^e / e! * (1/6)^s;

given a profile, a linear subspace u of F_2^R is uniform, and the order is
2^(dim u + b + e) * 3^s.

The script computes the joint law of (k, s), k = dim u + b + e, under M_n, by
two routes: exact rational arithmetic (small n) and floating point in
logarithms (large n). It reports, for each n:

- M_n of the event of item 1 (the order is c_n 2^k) and of item 2 (the set of
  prime factors is Q_n);
- the mean and variance of k under M_n beside the centering mu_n and the
  scaling sigma_n of item 3, with r_n the positive root of the saddle equation
  R = r/2 + r^2/3 + r^4/96;
- the Kolmogorov distance between the law of (k - mu_n) / sigma_n under M_n
  and the standard normal law, and the same distance for three altered
  normalizations (negative controls).

It says nothing about the actual subgroups of S_n: it tests only whether items
1 to 3, with their constants, describe the law that item 4 names.

Run: python3 -I <this file> [n ...]
Exit status 0 when every leg passes, 1 otherwise.
"""

import math
import sys
from fractions import Fraction

EXACT_DEGREES = (2, 3, 20, 21, 100, 101, 400, 401)
FLOAT_DEGREES = (400, 401, 2000, 2001, 10000, 10001, 40000, 40001)
MASS_TOLERANCE = 1e-12


def saddle_root(R):
    """The positive root r of r/2 + r^2/3 + r^4/96 = R, for R >= 1."""

    def f(r):
        return r / 2 + r**2 / 3 + r**4 / 96

    lo, hi = 0.0, 1.0
    while f(hi) < R:
        hi *= 2
    for _ in range(200):
        mid = (lo + hi) / 2
        if f(mid) < R:
            lo = mid
        else:
            hi = mid
    if not abs(f(hi) - R) <= 1e-9 * R:
        raise ArithmeticError("saddle bisection did not converge")
    return hi


def light_integers(R):
    """Integers D_j = 12^j j! [x^j] exp(x/2 + x^2/24), for 0 <= j <= R.

    The series c(x) = exp(x/2 + x^2/24) has c' = (1/2 + x/12) c, which gives
    D_{j+1} = 6 D_j + 12 j D_{j-1}. Its coefficient [x^j] c is the total weight
    of the pairs (a, v) with a + 2v = j.
    """
    D = [1, 6]
    for j in range(1, R):
        D.append(6 * D[j] + 12 * j * D[j - 1])
    return D[: R + 1]


def markers(n):
    return (0, 1) if n % 2 == 1 else (0,)


def model_exact(n):
    """The law of (k, s) under M_n as exact rationals."""
    R = n // 2
    D = light_integers(R)
    light = [Fraction(D[j], 12**j * math.factorial(j)) for j in range(R + 1)]
    profile = {}
    for s in markers(n):
        for e in range((R - s) // 4 + 1):
            for b in range((R - s - 4 * e) // 2 + 1):
                weight = (
                    Fraction(1, 8**b * math.factorial(b))
                    * Fraction(1, 384**e * math.factorial(e))
                    * Fraction(1, 6**s)
                    * light[R - s - 4 * e - 2 * b]
                )
                profile[(b + e, s)] = profile.get((b + e, s), 0) + weight
    total = sum(profile.values())
    # Gaussian binomial coefficients: the number of d-dimensional subspaces.
    count = [1]
    for d in range(R):
        count.append(count[d] * (2 ** (R - d) - 1) // (2 ** (d + 1) - 1))
    subspaces = sum(count)
    law = {}
    for (K, s), weight in profile.items():
        for d in range(R + 1):
            key = (K + d, s)
            law[key] = law.get(key, 0) + weight / total * Fraction(count[d], subspaces)
    if sum(law.values()) != 1:
        raise ArithmeticError("exact law does not sum to 1")
    return law


def model_float(n):
    """The law of (k, s) under M_n in floating point, by logarithms."""
    R = n // 2
    D = light_integers(R)
    log_light = [math.log(D[j]) - j * math.log(12) - math.lgamma(j + 1) for j in range(R + 1)]
    log_b = [-b * math.log(8) - math.lgamma(b + 1) for b in range(R // 2 + 1)]
    log_e = [-e * math.log(384) - math.lgamma(e + 1) for e in range(R // 4 + 1)]
    top = -math.inf
    for s in markers(n):
        for e in range((R - s) // 4 + 1):
            rest = R - s - 4 * e
            for b in range(rest // 2 + 1):
                value = log_b[b] + log_e[e] + log_light[rest - 2 * b] - s * math.log(6)
                if value > top:
                    top = value
    profile = {s: [0.0] * (R // 2 + 1) for s in markers(n)}
    for s in markers(n):
        row = profile[s]
        for e in range((R - s) // 4 + 1):
            rest = R - s - 4 * e
            shift = log_e[e] - s * math.log(6) - top
            for b in range(rest // 2 + 1):
                row[b + e] += math.exp(log_b[b] + log_light[rest - 2 * b] + shift)
    total = sum(sum(row) for row in profile.values())
    log_count = [0.0]
    for d in range(R):
        log_count.append(
            log_count[d] + math.log(2 ** (R - d) - 1) - math.log(2 ** (d + 1) - 1)
        )
    peak = max(log_count)
    count = [math.exp(value - peak) for value in log_count]
    subspaces = sum(count)
    # Terms below 1e-30 of the whole are left out; the mass kept is checked.
    dims = [(d, count[d] / subspaces) for d in range(R + 1) if count[d] / subspaces > 1e-30]
    law = {}
    for s, row in profile.items():
        for K, weight in enumerate(row):
            if weight / total > 1e-30:
                for d, share in dims:
                    key = (K + d, s)
                    law[key] = law.get(key, 0.0) + weight / total * share
    if abs(sum(law.values()) - 1) > MASS_TOLERANCE:
        raise ArithmeticError("float law lost mass beyond the tolerance")
    return law


def normal_cdf(t):
    return 0.5 * (1 + math.erf(t / math.sqrt(2)))


def kolmogorov(cells, mu, sigma):
    """sup over real t of |P((k - mu) / sigma <= t) - Phi(t)|."""
    worst, below = 0.0, 0.0
    for k, mass in cells:
        phi = normal_cdf((k - mu) / sigma)
        worst = max(worst, abs(below - phi), abs(below + mass - phi))
        below += mass
    return worst


def summary(n, law):
    R = n // 2
    r = saddle_root(R)
    mu = 3 * R / 4 + r**2 / 24 - r / 8
    sigma = r / math.sqrt(24)
    parity = n % 2
    # The order is 2^k 3^s. It is c_n 2^j for some j >= 0 exactly when s is the
    # parity of n, and its set of prime factors is Q_n exactly when moreover k >= 1.
    item1 = float(sum(p for (k, s), p in law.items() if s == parity))
    item2 = float(sum(p for (k, s), p in law.items() if s == parity and k >= 1))
    by_k = {}
    for (k, s), p in law.items():
        by_k[k] = by_k.get(k, 0) + p
    cells = [(k, float(by_k[k])) for k in sorted(by_k)]
    mean = sum(k * p for k, p in cells)
    variance = sum((k - mean) ** 2 * p for k, p in cells)
    return {
        "n": n,
        "r": r,
        "mu": mu,
        "sigma": sigma,
        "item1": item1,
        "item2": item2,
        "mean": mean,
        "variance": variance,
        "ks": kolmogorov(cells, mu, sigma),
        # Negative controls: one constant of item 3 altered at a time.
        "ks_no_linear": kolmogorov(cells, mu + r / 8, sigma),
        "ks_crude_center": kolmogorov(cells, 3 * n / 8, sigma),
        "ks_scale_12": kolmogorov(cells, mu, r / math.sqrt(12)),
    }


def show(row):
    print(
        f"n={row['n']:6d} r={row['r']:8.4f} mu={row['mu']:11.4f} "
        f"sigma={row['sigma']:7.4f} | item1={row['item1']:.6f} "
        f"item2={row['item2']:.6f} | mean-mu={row['mean'] - row['mu']:+.4f} "
        f"var/sigma^2={row['variance'] / row['sigma'] ** 2:.4f} | "
        f"KS={row['ks']:.4f} KS[no -r/8]={row['ks_no_linear']:.4f} "
        f"KS[3n/8]={row['ks_crude_center']:.4f} KS[sqrt12]={row['ks_scale_12']:.4f}"
    )


def main(argv):
    failures = []

    # Leg 1: two instances derived by hand. n = 2: the profile a = 1 alone, and
    # the two subspaces of F_2, so orders 1 and 2 with probability 1/2 each.
    # n = 3: s = 0 (a = 1, weight 1/2) and s = 1 (a = 0, weight 1/6), so the
    # orders 1, 2, 3, 6 have probabilities 3/8, 3/8, 1/8, 1/8.
    hand = {
        2: {(0, 0): Fraction(1, 2), (1, 0): Fraction(1, 2)},
        3: {
            (0, 0): Fraction(3, 8),
            (1, 0): Fraction(3, 8),
            (0, 1): Fraction(1, 8),
            (1, 1): Fraction(1, 8),
        },
    }
    for n, expected in hand.items():
        if model_exact(n) != expected:
            failures.append(f"leg 1: exact law at n={n} differs from the hand value")
    print("leg 1 (hand instances n=2, n=3):", "FAIL" if failures else "pass")

    if argv:
        degrees = [int(word) for word in argv]
        exact_rows = []
        float_rows = [summary(n, model_float(n)) for n in degrees]
    else:
        exact_rows = [summary(n, model_exact(n)) for n in EXACT_DEGREES]
        float_rows = [summary(n, model_float(n)) for n in FLOAT_DEGREES]
    print("exact rational route:")
    for row in exact_rows:
        show(row)
    print("floating-point route:")
    for row in float_rows:
        show(row)

    # Leg 2: the two routes agree where both ran.
    before = len(failures)
    exact_by_n = {row["n"]: row for row in exact_rows}
    for row in float_rows:
        other = exact_by_n.get(row["n"])
        if other is None:
            continue
        for key in ("item1", "item2", "mean", "variance", "ks"):
            if abs(row[key] - other[key]) > 1e-9:
                failures.append(f"leg 2: routes differ at n={row['n']} in {key}")
    print("leg 2 (exact and float routes agree):", "FAIL" if len(failures) > before else "pass")

    # Leg 3: along each parity the item-1 and item-2 probabilities increase, the
    # standardized offset of the mean shrinks, the variance ratio approaches 1
    # and the Kolmogorov distance of item 3's normalization shrinks, while each
    # altered normalization does worse at the largest degree. A wrong constant
    # in mu_n or sigma_n fails this leg, as the three controls show.
    before = len(failures)
    for parity in (0, 1):
        rows = [row for row in float_rows if row["n"] % 2 == parity]
        for first, second in zip(rows, rows[1:]):
            if not second["item1"] >= first["item1"]:
                failures.append(f"leg 3: item 1 not increasing at n={second['n']}")
            if not second["item2"] >= first["item2"]:
                failures.append(f"leg 3: item 2 not increasing at n={second['n']}")
            if not second["ks"] < first["ks"]:
                failures.append(f"leg 3: KS not decreasing at n={second['n']}")
            offset = [abs(row["mean"] - row["mu"]) / row["sigma"] for row in (first, second)]
            if not offset[1] < offset[0]:
                failures.append(f"leg 3: mean offset not shrinking at n={second['n']}")
            ratio = [abs(row["variance"] / row["sigma"] ** 2 - 1) for row in (first, second)]
            if not ratio[1] < ratio[0]:
                failures.append(f"leg 3: variance ratio not approaching 1 at n={second['n']}")
        if rows:
            last = rows[-1]
            for key in ("ks_no_linear", "ks_crude_center", "ks_scale_12"):
                if not last[key] > 2 * last["ks"]:
                    failures.append(f"leg 3: control {key} not worse at n={last['n']}")
    print("leg 3 (items 1 to 3 against M_n, with controls):", "FAIL" if len(failures) > before else "pass")

    for line in failures:
        print(line)
    print("RESULT:", "FAIL" if failures else "PASS")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
