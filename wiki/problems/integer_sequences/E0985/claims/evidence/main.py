"""Check that every odd prime through 2791 has a prime primitive root below it.

The claim page beside this folder rests on a published bound for the primes
above 2791 and on this finite check for the 405 odd primes through 2791,
which together cover the modified Statement of Problem 985. The check lists
the primes through 2791 by trial division. For each odd prime ``p`` it looks
for a prime ``q < p`` of order ``p - 1`` modulo ``p``: ``q`` has that order
exactly when ``q ** ((p - 1) // ell)`` is not 1 modulo ``p`` for every prime
``ell`` dividing ``p - 1``. It checks that 405 odd primes were examined, the
last of them 2791, and that each has such a ``q``.

Run from the repository root:
    uv run --no-sync python wiki/problems/integer_sequences/E0985/claims/evidence/main.py

Dependencies are the standard library and the installed root ``tools``
package. There are no file inputs, output files, random choices or reduced
modes, and the arithmetic is exact integer arithmetic. Expected runtime is
under a second. Failed obligations exit nonzero, including under
``python -O``.
"""

from __future__ import annotations

import math
import sys

import tools

__all__ = [
    'BOUND',
    'ODD_PRIMES',
    'least_prime_primitive_root',
    'main',
]

# the largest prime the published bound leaves to a direct check
BOUND = 2791
# the number of odd primes through the bound, as the claim page states it
ODD_PRIMES = 405


def least_prime_primitive_root(p: int, primes: list[int]) -> int | None:
    """Return the least prime below the odd prime ``p`` that is a primitive root modulo ``p``, or ``None``."""
    # q has order p - 1 exactly when no power (p - 1) / ell of it is 1 modulo p
    exponents = [(p - 1) // ell for ell in primes if (p - 1) % ell == 0]
    for q in primes:
        if q >= p:
            break
        if all(pow(q, exponent, p) != 1 for exponent in exponents):
            return q
    return None


def main() -> int:
    """Check every odd prime through the bound and return the exit code."""
    # parse the fixed interface and list the primes through the bound by trial division
    parser = tools.evidence_parser(
        'Check a prime primitive root below every odd prime through 2791.',
        quick=False,
    )
    parser.parse_args()
    checker = tools.Checker()
    primes = [
        n
        for n in range(2, BOUND + 1)
        if all(n % divisor for divisor in range(2, math.isqrt(n) + 1))
    ]
    checker.check(
        f'{ODD_PRIMES} odd primes through {BOUND}',
        (len(primes) - 1 == ODD_PRIMES) and (primes[-1] == BOUND),
        f'{len(primes) - 1} odd primes through {primes[-1]}',
    )

    # look for a prime primitive root below each odd prime
    missing = [p for p in primes[1:] if least_prime_primitive_root(p, primes) is None]
    checker.check(
        'every odd prime through the bound has a prime primitive root below it',
        not missing,
        f'none below {missing[:5]}',
    )
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
