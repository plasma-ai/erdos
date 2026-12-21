"""Exact six-base exclusion for the excess-630 construction with fixed prefix.

The repository's evidence/main.py calls verify_six_prefix(checker). The four
least bases are 631, 641, 643, 647. The two remaining primes and all six
positive exponents are unrestricted. The full check takes a few seconds,
uses Python integers, reads no data files, and requires util.excess630.
"""

from dataclasses import dataclass
from math import prod

from util.excess630 import Census, check_boxes, rough_primes


COEFFICIENTS = (32656, 32865, 105)


@dataclass
class PrefixCensus:
    boxes: int = 0
    splits: int = 0
    terminal_calls: int = 0


def reject_equality(bases, exponents):
    # Composite final bases are also tested. Any equality, prime or composite,
    # stops this certificate and reports the exact candidate for inspection.
    raise ValueError(f'equality in six-base check: {tuple(zip(bases, exponents))}')


def check_prefix_box(bases, powers, exponents, free, prefixes, terminals):
    a, b, c = COEFFICIENTS
    prefixes.boxes += 1
    sigmas = [(p * k - 1) // (p - 1) for p, k in zip(bases, powers)]
    sigma = prod(sigmas)
    d = b * prod(powers) - a * sigma
    if d <= 0:
        return
    # F at the lower corner with sixth exponent one gives d*q >= a*sigma-c.
    low = max(bases[-1] + 1, (a * sigma - c + d - 1) // d)
    un = prod(p if i in free else sigmas[i] for i, p in enumerate(bases))
    ud = prod(p - 1 if i in free else powers[i] for i, p in enumerate(bases))
    upper_deficit = b * ud - a * un
    if upper_deficit > 0:
        # The limiting sixth-base ratio gives upper_deficit*q < b*ud.
        high = (b * ud - 1) // upper_deficit
        if low > high:
            return
        if not free or high - low <= 3:
            # Treat every odd q as a formal geometric-sum base. This includes
            # all prime q without using a primality test for the sixth base.
            for q in range(low | 1, high + 1, 2):
                prefixes.terminal_calls += 1
                check_boxes(bases + (q,), powers + [q], exponents + [1],
                            free | {5}, terminals, COEFFICIENTS, reject_equality)
            return
    if not free:
        raise ValueError('a point with positive deficit must bound its sixth base')

    # Split a free exponent at its first value. The remaining branch retains
    # its entire infinite tail. Stop once q can be checked in a short interval.
    i = min(free, key=lambda j: (bases[j] - 1) * powers[j])
    prefixes.splits += 1
    check_prefix_box(bases, powers, exponents, free - {i}, prefixes, terminals)
    higher_powers = powers.copy()
    higher_exponents = exponents.copy()
    higher_powers[i] *= bases[i]
    higher_exponents[i] += 1
    check_prefix_box(bases, higher_powers, higher_exponents, free, prefixes, terminals)


def verify_six_prefix(checker):
    base = (631, 641, 643, 647)
    a, b, _ = COEFFICIENTS
    u, v = prod(base), prod(p - 1 for p in base)
    cutoff = 15_490
    # For fifth base p and larger sixth base q, their limiting product is
    # at most (p/(p-1))^2, decreasing with p. Every p>=cutoff is excluded.
    if a * u * cutoff**2 > b * v * (cutoff - 1)**2:
        raise ValueError('unproved upper bound for the fifth prime')
    fifth_primes = [p for p in rough_primes(cutoff - 1) if p > base[-1]]
    checker.check('the fixed least four primes leave 1690 possible fifth primes',
                  len(fifth_primes) == 1690)

    prefixes, terminals = PrefixCensus(), Census()
    for p in fifth_primes:
        five = base + (p,)
        check_prefix_box(five, list(five), [1] * 5, set(range(5)), prefixes, terminals)
    checker.check('all fixed-four prefix regions yield bounded checks or an exclusion',
                  prefixes.boxes == len(fifth_primes) + 2 * prefixes.splits == 153_026
                  and prefixes.terminal_calls == 75_732, str(prefixes))
    checker.check('all terminal exponent regions close with no excess-630 equality',
                  terminals.boxes == prefixes.terminal_calls + 2 * terminals.splits == 423_682
                  and terminals.equalities == 0, str(terminals))
