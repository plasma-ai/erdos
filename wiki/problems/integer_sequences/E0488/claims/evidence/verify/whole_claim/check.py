"""Exact arithmetic for the two totient comparisons in the Problem 488 review."""

from math import prod


def check(condition, message):
    if not condition:
        raise SystemExit(message)


# Remove every odd composite below 257 by its smallest prime divisor.
odd = set(range(3, 257, 2))
for d in range(3, 17, 2):
    odd.difference_update(range(d * d, 257, 2 * d))
primes = sorted(odd)
check(len(primes) == 53, "wrong odd prime count")
print("Odd primes:", primes)

# Adjoin one new prime at a time, without grouping or rounding.
q = phi = 1
for p in reversed(primes):
    q *= p
    phi = p * phi - phi
print("Q =", q)
print("phi(Q) =", phi)
print("16 phi(Q) - 3 Q =", 16 * phi - 3 * q)
check(16 * phi > 3 * q, "strict ratio bound fails")
check(2007 * q <= 10000 * phi < 2008 * q, "decimal prefix fails")

# Audit the printed lower bounds against the specified prime intervals.
endpoints = (17, 41, 67, 97, 127, 157, 191, 227, 251)
bounds = (361, 803, 893, 928, 946, 958, 966, 971, 979)
lo = 2
for i, (hi, bound) in enumerate(zip(endpoints, bounds, strict=True)):
    group = [p for p in primes if lo < p <= hi]
    check(len(group) == (6 if i < 8 else 5) and group[-1] == hi,
          f"incorrect prime interval ending at {hi}")
    numerator = prod(p - 1 for p in group)
    denominator = prod(group)
    gap = 1000 * numerator - bound * denominator
    print(hi, numerator, denominator, gap)
    check(gap >= 0, f"incorrect lower bound ending at {hi}")
    lo = hi
check(lo == primes[-1], "incomplete coverage")
lower = prod(bounds)
print("Lower numerator =", lower)
check(lower == 199920751623771849605324544, "wrong product")
check(16 * lower > 3 * 10**27, "group comparison fails")
