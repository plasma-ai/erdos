"""Verify the seed certificate and the squarefree family for Erdős 470(i).

Full command from the repository root:
    uv run --no-sync python wiki/research/erdos_470/evidence/main.py

Python 3.11+ in the repository environment. The only repository dependency
is the shared evidence harness. All calculations use exact Python integers.
The full run takes under a minute on the tested machines, reads no data files and writes to stdout.

1. Reconstruct the proper divisors of the product m of the primes from 11
   through 37. Check the middle interval of subset sums, the largest gap
   below its lower endpoint, and the two exceptional excess witnesses.
2. For each subset of the 12 primes from 41 through 89, skip that subset and
   append successive primes to m until appending the next would make it
   abundant. For each resulting deficient core c, enumerate the primes q
   above its last factor for which cq is abundant. Verify at the two endpoints
   the interval conditions implying that every such cq is semiperfect.
   Report distinct cores and products, the largest q, and the extrema.

3. Check all multipliers with prime factors above 630 and at most five
   distinct prime factors for the excess-630 construction. Exponent tails
   are excluded using exact rational bounds. Also rule out every six-base
   multiplier whose four least primes are 631, 641, 643 and 647.

The arbitrary-exponent induction and the implication from these interval
checks to semiperfectness are proved on the owning research page. Only the
specified squarefree family is counted. All run modes use full coverage.
"""

from bisect import bisect_right
from dataclasses import dataclass
from itertools import combinations
from math import gcd, isqrt, prod

from tools import Checker, evidence_parser
from util.excess630 import verify_excess630
from util.six_prefix import verify_six_prefix


LOW = 183
MAX_GAP = 10
SEED_END = 37


def require(condition, message):
    """An invalid intermediate obligation stops the calculation in every mode."""
    if not condition:
        raise ValueError(message)


def primes_through(limit):
    sieve = bytearray(b'\x01') * (limit + 1)
    sieve[:2] = b'\x00\x00'
    for p in range(2, isqrt(limit) + 1):
        if sieve[p]:
            sieve[p * p::p] = bytes(1 + (limit - p * p) // p)
    return [p for p in range(2, limit + 1) if sieve[p]]


def verify_seed(checker, seed):
    m = prod(seed)
    sigma = prod(p + 1 for p in seed)
    divisors = sorted(prod(subset) for size in range(len(seed))
                      for subset in combinations(seed, size))
    require(len(divisors) == len(set(divisors)) == 255, 'wrong proper-divisor count')
    require(sum(divisors) == sigma - m, 'wrong sum of proper divisors')

    # A one bit at position t means t is a sum of distinct processed divisors.
    cutoff = bisect_right(divisors, 1499)
    sums, total = 1, 0
    for d in divisors[:cutoff]:
        sums |= sums << d
        total += d
    require(total >= 2 * LOW, 'empty central interval')
    require(all((sums >> t) & 1 for t in range(LOW, total - LOW + 1)),
            'initial bitset misses a value in the central interval')
    low_sums = [t for t in range(LOW + 1) if (sums >> t) & 1]
    require(low_sums[0] == 0 and low_sums[-1] == LOW, 'missing fringe endpoints')
    require(max(b - a for a, b in zip(low_sums, low_sums[1:])) == MAX_GAP,
            'wrong maximum gap among low sums')
    for d in divisors[cutoff:]:
        require(d <= total - 2 * LOW + 1, f'interval lift fails at divisor {d}')
        total += d

    checker.check('all 255 proper divisors give the stated central interval and fringe',
                  (m, total) == (35_336_848_261, 17_614_601_339))
    checker.check('the prime bound and the margin for adding missing divisors hold',
                  (total - 2 * LOW + 1) // MAX_GAP == 1_761_460_097
                  and 3 * total - m >= 2 * LOW - 1)
    stride = gcd(sigma, 2 * m)
    possible = {n for n in range(1, LOW) if n % stride == 0 and n % 4 == 2}
    witnesses = ((1, 37), (11, 13, 17, 19, 23, 31))
    checker.check('the two small positive excesses have distinct proper-divisor witnesses',
                  stride == 38 and sigma % 4 == 0 and m % 2 == 1
                  and possible == {38, 114} == {sum(w) for w in witnesses}
                  and all(len(w) == len(set(w)) and set(w) <= set(divisors)
                          for w in witnesses))
    return m, sigma, total


@dataclass(frozen=True)
class Core:
    value: int
    sigma: int
    family_sum: int
    last_prime: int
    upper_bound: int


def generate_cores(small_primes, seed_values):
    # Exhaustion of the prime table triggers an error, and the terminal sieve
    # below uses the resulting exact upper bound, independent of this table.
    optional = [p for p in small_primes if 41 <= p <= 89]
    require(len(optional) == 12, 'wrong number of optional primes')
    tail = small_primes[bisect_right(small_primes, SEED_END):]
    for size in range(len(optional) + 1):
        for omitted in combinations(optional, size):
            m, sigma, total = seed_values
            last = SEED_END
            for p in tail:
                if p in omitted:
                    continue
                if sigma * (p + 1) > 2 * m * p:
                    break
                require(MAX_GAP * p <= total - 2 * LOW + 1,
                        f'prime lift fails for core {m} and prime {p}')
                m *= p
                sigma *= p + 1
                total *= p + 1
                last = p
            else:
                raise ValueError(f'prime table exhausted for omitted set {omitted}')
            deficit = 2 * m - sigma
            require(deficit > 0, f'core {m} is not deficient')
            yield Core(m, sigma, total, last, (sigma - 1) // deficit)


def verify_family(checker, cores):
    checker.check('all 4096 omission choices give distinct deficient cores',
                  len(cores) == len({c.value for c in cores}) == 4096)
    primes = primes_through(max(c.upper_bound for c in cores))
    count, largest_prime = 0, 0
    extrema = []
    for c in cores:
        start = bisect_right(primes, c.last_prime)
        stop = bisect_right(primes, c.upper_bound)
        require(stop > start, f'no terminal prime for core {c.value}')
        first_prime, last_prime = primes[start], primes[stop - 1]
        deficit = 2 * c.value - c.sigma
        # The excess sigma(c) - q*deficit decreases in q. The certified
        # upper endpoint (q+1)*family_sum-LOW increases in q.
        require(c.sigma - last_prime * deficit >= LOW,
                f'excess below central interval for core {c.value}')
        require(c.sigma - first_prime * deficit <= (1 + first_prime) * c.family_sum - LOW,
                f'excess above central interval for core {c.value}')
        require(MAX_GAP * last_prime <= c.family_sum - 2 * LOW + 1,
                f'terminal prime lift fails for core {c.value}')
        # Removing the largest prime recovers c uniquely. Removing a smaller
        # prime produces a still lower abundancy ratio since cq is squarefree.
        count += stop - start
        largest_prime = max(largest_prime, last_prime)
        extrema.extend((c.value * first_prime, c.value * last_prime))

    checker.check('the bounded terminal intervals certify 1,191,873 primitive abundant products',
                  count == 1_191_873, f'found {count}')
    checker.check('the largest terminal prime is 3,061,951', largest_prime == 3_061_951,
                  f'found {largest_prime}')
    minimum, maximum = min(extrema), max(extrema)
    checker.check('the two extrema have 55 and 164 digits',
                  len(str(minimum)) == 55 and len(str(maximum)) == 164)
    print(f'Minimum = {minimum}\nMaximum = {maximum}')


def main():
    evidence_parser('Check the seed and the squarefree Erdős 470(i) family', quick=False).parse_args()
    checker = Checker()
    small_primes = primes_through(10_000)
    seed = [p for p in small_primes if 11 <= p <= SEED_END]
    seed_values = verify_seed(checker, seed)
    verify_family(checker, list(generate_cores(small_primes, seed_values)))
    verify_excess630(checker)
    verify_six_prefix(checker)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
