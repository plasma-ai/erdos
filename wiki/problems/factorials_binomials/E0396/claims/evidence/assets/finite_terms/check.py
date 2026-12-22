"""Independent finite checks for Problem 396. Standard Python 3.10+."""

from math import comb, isqrt, prod
from sys import argv

TERMS = (
    2, 2480, 8178, 45153, 3648841, 7979090, 101130029,
    339949252, 1019547844, 17609764994, 1070858041585,
    5048891644646, 18253129921842, 359503904702190,
    2394789405254721, 20021368432952099,
)


def trial_primes(limit):
    flags = bytearray([1]) * (limit + 1)
    flags[0:2] = bytes(2)
    for p in range(2, isqrt(limit) + 1):
        if flags[p]:
            flags[p*p::p] = bytes((limit - p*p) // p + 1)
    return [i for i, flag in enumerate(flags) if flag]


def middle(n, p):
    total = 0
    q = p
    while q <= 2*n:
        total += (2*n)//q - 2*(n//q)
        q *= p
    return total


def factor_block(n, k):
    factors = {}
    for value in range(n-k, n+1):
        for p in primes:
            if p*p > value:
                break
            while value % p == 0:
                factors[p] = factors.get(p, 0) + 1
                value //= p
        if value > primes[-1]**2:
            p = primes[-1] + 2
            while p*p <= value:
                while value % p == 0:
                    factors[p] = factors.get(p, 0) + 1
                    value //= p
                p += 2
        if value > 1:
            factors[value] = factors.get(value, 0) + 1
    return factors


def witness(n, k):
    if n <= k:
        raise ValueError("zero in the block")
    factors = factor_block(n, k)
    if prod(p**e for p, e in factors.items()) != prod(range(n-k, n+1)):
        raise ArithmeticError("factor mismatch")
    if any(middle(n, p) < e for p, e in factors.items()):
        raise ArithmeticError((k, n))
    print(k, n, "p:required:available", " ".join(
        f"{p}:{e}:{middle(n,p)}" for p, e in sorted(factors.items())
    ))


def check(n, k):
    if n <= k:
        return False
    return all(middle(n, p) >= e for p, e in factor_block(n, k).items())


def blocked(lo, hi, cutoff):
    """Flag integers in [lo,hi] with a prime factor above cutoff."""
    mask = bytearray(hi-lo+1)
    split = 2_000_000
    for p in primes:
        if p > min(split, hi):
            break
        if p > cutoff:
            start = (-lo) % p
            mask[start::p] = bytes([1]) * ((hi-lo-start)//p + 1)
    for multiplier in range(1, hi//(split+1) + 1):
        a = max(split+1, (lo+multiplier-1)//multiplier)
        b = hi//multiplier
        if a > b:
            continue
        flags = bytearray([1]) * (b-a+1)
        for p in primes:
            if p*p > b:
                break
            start = (-a) % p
            flags[start::p] = bytes((b-a-start)//p + 1)
        slots = slice(a*multiplier-lo, None, multiplier)
        merged = int.from_bytes(mask[slots], "little") | int.from_bytes(flags, "little")
        mask[slots] = merged.to_bytes(len(flags), "little")
    return mask


def minimum(k, bound):
    cutoff = max(2*k, isqrt(2*bound))
    if cutoff >= 2_000_000 or isqrt(bound) > primes[-1]:
        raise ValueError("outside the search domain")
    tested = 0
    for first in range(k+1, bound+1, 5_000_000):
        last = min(first + 4_999_999, bound)
        mask = blocked(first-k, last, cutoff)
        block = bytes(k+1)
        pos = mask.find(block)
        while pos != -1:
            n = first + pos
            tested += 1
            if check(n, k):
                print("minimum", k, n, "survivors through first hit", tested)
                if n != bound:
                    raise ArithmeticError("earlier solution")
                return
            pos = mask.find(block, pos+1)
    raise ArithmeticError("missing solution")


primes = trial_primes(2_000_000)
if argv[1:] == ["minimal"]:
    for k, n in enumerate(TERMS[:7], 1):
        minimum(k, n)
elif not argv[1:]:
    for n in range(1, 151):
        for k in range(1, min(n, 17)):
            if check(n,k) != (comb(2*n,n) % prod(range(n-k,n+1)) == 0):
                raise ArithmeticError("direct check failed")
    for k, n in enumerate(TERMS, 1):
        witness(n, k)
    witness(210, 1)
else:
    raise SystemExit("expected no arguments or minimal")
