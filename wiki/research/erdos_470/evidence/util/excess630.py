"""Exact verification of the five-base obstruction in the excess-630 route.

Called by the owning evidence/main.py. Requires only the repository Checker
when run through that entry point; all mathematical arithmetic is integral.
The domain includes every positive exponent. A run takes a few tens of seconds.
"""

from bisect import bisect_left, bisect_right
from dataclasses import dataclass
from math import isqrt, prod


@dataclass
class Census:
    supports: int = 0
    boxes: int = 0
    splits: int = 0
    equalities: int = 0
    deepest_exponent: int = 1


def rough_primes(bound):
    """All primes p in (630, bound], by exact trial division."""
    return [p for p in range(631, bound + 1, 2)
            if all(p % d for d in range(3, isqrt(p) + 1, 2))]


def check_boxes(primes, powers, exponents, free, census, coefficients, found):
    """Partition all remaining exponents and report every equality via found()."""
    a, b, c = coefficients
    census.boxes += 1
    sigmas = [(k * p - 1) // (p - 1) for p, k in zip(primes, powers)]
    lower_sign = a * prod(sigmas) - c - b * prod(powers)
    if lower_sign == 0:
        census.equalities += 1
        found(primes, exponents)
    if lower_sign >= 0 or not free:
        return
    # A free exponent tending to infinity removes the c/t correction.
    upper_numerator = upper_denominator = 1
    for i, p in enumerate(primes):
        if i in free:
            upper_numerator *= p
            upper_denominator *= p - 1
        else:
            upper_numerator *= sigmas[i]
            upper_denominator *= powers[i]
    if a * upper_numerator <= b * upper_denominator:
        return
    # Partition [e,infinity) into {e} and [e+1,infinity). Prefer the
    # factor with the widest interval for sigma(p**e)/p**e.
    i = min(free, key=lambda j: (primes[j] - 1) * powers[j])
    census.splits += 1
    check_boxes(primes, powers, exponents, free - {i}, census, coefficients, found)
    higher_powers = powers.copy()
    higher_exponents = exponents.copy()
    higher_powers[i] *= primes[i]
    higher_exponents[i] += 1
    census.deepest_exponent = max(census.deepest_exponent, higher_exponents[i])
    check_boxes(primes, higher_powers, higher_exponents, free, census, coefficients, found)


def candidate_supports(table, a, b, c, chosen=(), start=0, un=1, ud=1, ln=1, ld=1):
    """Enumerate increasing five-prime supports whose ratio interval can hit b."""
    # un/ud bounds abundancy strictly above, and ln/ld is the exponent-one
    # ratio. ld is also the product of the chosen primes.
    remaining = 5 - len(chosen)
    if remaining == 1:
        # q < b*ud/(b*ud-a*un), by the strict upper ratio. Also
        # q >= (a*ln-c)/(b*ld-a*ln), by F at the exponent-one vertex.
        den = b * ud - a * un
        low_den = b * ld - a * ln
        if min(den, low_den) <= 0:
            raise ValueError(f'nonpositive terminal denominator at {chosen}')
        largest = (b * ud - 1) // den
        smallest = (a * ln - c + low_den - 1) // low_den
        first = max(start, bisect_left(table, smallest))
        for q in table[first:bisect_right(table, largest)]:
            yield chosen + (q,)
        return
    for j in range(start, len(table)):
        p = table[j]
        # All remaining bases are at least p. Their limiting abundancy
        # factors are therefore at most p/(p-1).
        if a * un * p**remaining <= b * ud * (p - 1)**remaining:
            break
        yield from candidate_supports(table, a, b, c, chosen + (p,), j + 1,
                                      un * p, ud * (p - 1), ln * (p + 1), ld * p)


def verify_excess630(checker):
    a, b, c = 32656, 32865, 105
    core = 98_595
    divisors = [n for n in range(1, core + 1) if core % n == 0]
    bits = 1
    mask = (1 << 631) - 1
    for d in divisors:
        if d <= 630:
            bits = (bits | (bits << d)) & mask
    checker.check('the 98595 core gives the required coefficients and cannot represent 630',
                  core == 3**2 * 5 * 7 * 313 and sum(divisors) == 6 * a
                  and 2 * core == 6 * b and 630 == 6 * c
                  and bits >> 630 == 0)

    least = rough_primes(650)[:4]
    un, ud = prod(least), prod(p - 1 for p in least)
    if least != [631, 641, 643, 647] or b * ud <= a * un:
        raise ValueError('the maximal four-prime limiting ratio failed')
    bound = (b * ud - 1) // (b * ud - a * un)
    checker.check('at most four bases fall below target, and a fifth is at most 7745',
                  bound == 7745)
    census = Census()

    def reject_solution(primes, exponents):
        raise ValueError(f'excess-630 multiplier found: {tuple(zip(primes, exponents))}')

    for support in candidate_supports(rough_primes(bound), a, b, c):
        census.supports += 1
        check_boxes(support, list(support), [1] * 5, set(range(5)), census,
                    (a, b, c), reject_solution)
    checker.check('all 130580 viable supports close without an excess-630 multiplier',
                  census.supports == 130580 and census.equalities == 0,
                  f'supports {census.supports}; equalities {census.equalities}')
    checker.check('all exponent boxes close under exact bounds, with no cutoff',
                  census.boxes == 2159842 and census.splits == 1014631
                  and census.boxes == census.supports + 2 * census.splits
                  and census.deepest_exponent == 4, str(census))

    # Positive control for a mixed-exponent equality away from the lower vertex.
    toy = Census()
    found = set()
    check_boxes((5, 7), [5, 7], [1, 1], {0, 1}, toy, (5, 7, 1585),
                lambda _, exponents: found.add(tuple(exponents)))
    checker.check('a planted mixed-exponent equation detects 5^3 * 7^2', (3, 2) in found)
