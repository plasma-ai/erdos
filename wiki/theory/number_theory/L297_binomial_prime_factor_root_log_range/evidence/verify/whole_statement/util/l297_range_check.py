"""Finite cross-checks of L297 and of the sentences of its proof page.

This program is a reviewer's attack leg, not part of the proof. It checks, for
every integer n up to a bound, the condition

    (R)  1 + c * sqrt(n) * log(n) <= k <= n / 2      (c = 22/25 by default)

and, wherever (R) has a solution k, that the interval [n - k + 1, n] holds a
prime for the smallest such k (so for every such k, since the interval grows
with k). Every prime in that interval exceeds n / 2 >= k and so divides
binom(n, k); this is the main assertion of L297 on the checked range.

It also checks, on finite ranges of k, the three sentences of the proof's
Section 6 that can be checked by computation: the first instance (n, k) =
(54, 27), the range 2k <= n <= k^2 / (4 (log k)^2) inside (R) for k >= 9, and
the bound n < (625/484) k^2 / (log k)^2 with the claimed lower bound for the
largest n.

Comparisons of 1 + c sqrt(n) log(n) with an integer are made in floating point
and, when the two lie within 1e-6, again with 60-digit decimal arithmetic; the
program raises if even that cannot separate them.

The constant is a parameter so that the legs can be shown to fail: with
--constant 0.05 the prime-window leg finds windows without a prime, and the
first-instance leg reports a different first pair.

Usage:
    python3 -I l297_range_check.py [--n-max N] [--k-max K] [--constant C]

The exit status is 0 when every leg passes and 1 when any leg fails.
"""

import argparse
import math
import sys
from decimal import Decimal, getcontext

getcontext().prec = 60

MARGIN = 1e-6


def threshold_float(n, constant):
    # 1 + c sqrt(n) log(n) in floating point
    return 1.0 + constant * math.sqrt(n) * math.log(n)


def threshold_decimal(n, constant_decimal):
    # 1 + c sqrt(n) log(n) in 60-digit decimal arithmetic
    d = Decimal(n)
    return Decimal(1) + constant_decimal * d.sqrt() * d.ln()


def threshold_le(n, k, constant, constant_decimal):
    """Return whether 1 + c sqrt(n) log(n) <= k, exactly enough to be certain."""
    value = threshold_float(n, constant)
    if abs(value - k) > MARGIN:
        return value <= k
    exact = threshold_decimal(n, constant_decimal)
    if abs(exact - Decimal(k)) < Decimal(10) ** -40:
        raise RuntimeError(f"cannot separate threshold from k at n={n}, k={k}")
    return exact <= Decimal(k)


def smallest_k(n, constant, constant_decimal):
    """Return the least integer k with 1 + c sqrt(n) log(n) <= k."""
    k = max(1, math.ceil(threshold_float(n, constant)) - 1)
    while not threshold_le(n, k, constant, constant_decimal):
        k += 1
    while k > 1 and threshold_le(n, k - 1, constant, constant_decimal):
        k -= 1
    return k


def sieve(limit):
    flags = bytearray([1]) * (limit + 1)
    flags[0] = 0
    flags[1] = 0
    for p in range(2, math.isqrt(limit) + 1):
        if flags[p]:
            flags[p * p :: p] = bytearray(len(range(p * p, limit + 1, p)))
    return flags


def leg_windows(n_max, constant, constant_decimal):
    """Check (R)'s first solution and a prime in every window, for 1 <= n <= n_max."""
    flags = sieve(n_max)
    first_pair = None
    pairs_n = 0
    gaps_after_first = []
    failures = []
    last_prime = 0
    for n in range(1, n_max + 1):
        if flags[n]:
            last_prime = n
        if n == 1:
            # 1 + c sqrt(1) log(1) = 1 > 1/2, so no k
            continue
        k = smallest_k(n, constant, constant_decimal)
        if k > n // 2:
            if first_pair is not None:
                gaps_after_first.append(n)
            continue
        pairs_n += 1
        if first_pair is None:
            first_pair = (n, k)
        if last_prime < n - k + 1:
            failures.append((n, k))
    return first_pair, pairs_n, gaps_after_first, failures


def largest_n_for_k(k, constant, constant_decimal):
    """Return the largest n >= 2k with (R) for this k, or None when there is none."""
    if not threshold_le(2 * k, k, constant, constant_decimal):
        return None
    low = 2 * k
    high = 4 * k
    while threshold_le(high, k, constant, constant_decimal):
        low = high
        high *= 2
    # threshold_le(low) holds and threshold_le(high) fails; the threshold increases in n
    while high - low > 1:
        mid = (low + high) // 2
        if threshold_le(mid, k, constant, constant_decimal):
            low = mid
        else:
            high = mid
    return low


def leg_section_6(k_max, constant, constant_decimal):
    """Check the range and reach sentences of the proof's Section 6 for 9 <= k <= k_max."""
    failures = []
    for k in range(9, k_max + 1):
        log_k = math.log(k)
        upper_range = k * k / (4 * log_k * log_k)
        reach = (625 / 484) * k * k / (log_k * log_k)
        n_top = largest_n_for_k(k, constant, constant_decimal)
        # The range sentence: every n in [2k, k^2/(4 (log k)^2)] satisfies (R)
        top_of_range = math.floor(upper_range)
        if top_of_range >= 2 * k:
            if not threshold_le(top_of_range, k, constant, constant_decimal):
                failures.append(("range", k, top_of_range))
            if n_top is None or not (upper_range - 1 < n_top):
                failures.append(("lower bound for N_k", k, n_top))
        # The reach sentence: every n with (R) for this k has n < (625/484) k^2/(log k)^2
        if n_top is not None and not (n_top < reach):
            failures.append(("reach", k, n_top))
    return failures


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--n-max", type=int, default=10_000_000)
    parser.add_argument("--k-max", type=int, default=20_000)
    parser.add_argument("--constant", type=str, default="0.88")
    args = parser.parse_args()
    constant_decimal = Decimal(args.constant)
    constant = float(constant_decimal)

    passed = True

    first_pair, pairs_n, gaps_after_first, failures = leg_windows(args.n_max, constant, constant_decimal)
    print(f"constant {args.constant}, n <= {args.n_max}")
    print(f"  first n with a solution k of (R), with its least k: {first_pair}")
    print(f"  values of n with a solution: {pairs_n}")
    print(f"  values of n after the first with no solution: {gaps_after_first[:10]} ({len(gaps_after_first)} in all)")
    print(f"  windows [n - k + 1, n] at the least k with no prime: {len(failures)}")
    if failures:
        print(f"  first windows without a prime: {failures[:5]}")
        passed = False
    if first_pair != (54, 27):
        print("  first-instance leg FAILS: the first pair is not (54, 27)")
        passed = False
    else:
        print("  first-instance leg passes: the first pair is (54, 27)")

    section_failures = leg_section_6(args.k_max, constant, constant_decimal)
    print(f"Section 6 range and reach sentences, 9 <= k <= {args.k_max}: {len(section_failures)} failures")
    if section_failures:
        print(f"  first failures: {section_failures[:5]}")
        passed = False

    print("PASS" if passed else "FAIL")
    sys.exit(0 if passed else 1)


if __name__ == "__main__":
    main()
