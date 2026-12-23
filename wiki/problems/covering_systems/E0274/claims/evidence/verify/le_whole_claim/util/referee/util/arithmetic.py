"""Exact reciprocal, shifted-set and subgroup-index bounds."""
from collections import defaultdict
from fractions import Fraction as Q
from functools import cache
from itertools import combinations
from math import gcd, isqrt, lcm, prod


def require(ok, subject):
    if not ok:
        raise ValueError(subject)


@cache
def divisors(n):
    ds = [d for d in range(1, isqrt(n) + 1) if n % d == 0]
    return tuple(sorted(set(ds) | {n // d for d in ds}))


@cache
def primes(n):
    return tuple(p for p in divisors(n) if len(divisors(p)) == 2)


def pi_factor(ps):
    return prod(Q(p, p - 1) for p in ps)


def minimum(ds):
    return tuple(sorted({d for d in ds if all(d == e or d % e for e in ds)}))


def subsets(xs):
    for n in range(len(xs) + 1):
        yield from combinations(xs, n)


def discount(g, previous):
    return Q(1) - max((Q(gcd(g, t), t) for t in previous), default=0)


@cache
def gp(ds):
    """Minimize over the last block. Earlier blocks do not see it."""
    if not ds:
        return Q(0)
    best = 1 - prod(1 - Q(1, d) for d in ds)
    for block in subsets(ds):
        if not block:
            continue
        g = gcd(*block)
        if g == 1 and len(block) == len(ds):
            continue
        prefix = tuple(d for d in ds if d not in block)
        price = gp(tuple(d // g for d in block)) / g
        best = min(best, gp(prefix) + discount(g, prefix) * price)
    return best


def mixed_classes(ds):
    return ({d for d in ds if d % 5 == 0 and d > 5},
            {d for d in ds if d == 5},
            {d for d in ds if d % 5})


def coprime_part(d, ps):
    for p in ps:
        while d % p == 0:
            d //= p
    return d


@cache
def mixed_bound(ds, ps):
    """Non-ps parts are fixed in each slice."""
    slices = defaultdict(lambda: [set(), set(), set()])
    for j, group in enumerate(mixed_classes(ds)):
        for d in group:
            t = coprime_part(d, ps)
            slices[t][j].add(d // t)
    constants = [Q(0)] * 3
    for t, classes in slices.items():
        generic, a, b = map(minimum, classes)
        constants[0] += gp(generic) / t
        for j, extras in enumerate([a, b], 1):
            constants[j] += sum((discount(x, generic) * Q(1, x*t) for x in extras), Q(0))
    return (constants[0] + max(constants[1:])) * pi_factor(ps)


def maximal_families(xs):
    """Enumerate maximal intersecting families of prime supports by pivoting."""
    graph = {x: {y for y in xs if x != y and gcd(x, y) > 1} for x in xs}

    def walk(family, candidates, excluded):
        if not (candidates or excluded):
            yield family
            return
        pivot = max(candidates | excluded, key=lambda x: len(candidates & graph[x]))
        for x in sorted(candidates - graph[pivot]):
            yield from walk(family + (x,), candidates & graph[x], excluded & graph[x])
            candidates.remove(x)
            excluded.add(x)

    yield from walk((), set(xs), set())


def support_bounds(ds):
    groups = defaultdict(set)
    for d in ds:
        groups[prod(primes(d))].add(d)
    for family in maximal_families(groups):
        yield set().union(*(groups[x] for x in family))


def weight(ds):
    common = lcm(*ds)
    return Q(sum(common // d for d in ds), common)


def index_bound(ds):
    return max(weight(s) for s in support_bounds(ds))


def index_set(ds, r):
    return {h*l for h in divisors(r) for l in (1,) + ds if h*l > 1}


def decode(rows):
    data = {}
    for row in rows:
        n, i, count, maxima, indices = row.rstrip('\n').split(' ')
        n, i, count = int(n), int(i), int(count)
        require((n, i) not in data, 'duplicate core')
        maximal = tuple(map(int, maxima.split(',')))
        plus = tuple(d for d in divisors(n) if any(d % m == 0 for m in maximal))
        full = not (n == 30720 or (n == 21504 and i >= 5))
        require((count > 0) == full and (indices != '-') == full, (n, i, count))
        ds = tuple(map(int, indices.split(','))) if full else plus
        require(set(maximal) <= set(ds) <= set(plus) and n in ds and
                ds == tuple(sorted(set(ds))) and min(ds) >= 5, (n, i, ds))
        data[n, i] = ds
    return data


def split_bound(ds):
    """Test three concrete support decompositions. Return unscaled bound."""
    supports = {prod(primes(d)) for d in ds}
    if supports <= {2, 6, 7, 14, 21, 42}:
        generic = (14, 24)
        singles = {2: 8, 21: 7}
    elif supports <= {2, 5, 6, 10, 15, 30} and 2 in supports:
        generic = (10,)
        singles = {2: 16, 5: 5, 6: 6, 15: 15}
    elif supports <= {3, 5, 6, 10, 15, 30}:
        generic = (15,)
        singles = {3: 81, 5: 5, 6: 6, 10: 10}
    else:
        return None
    used = set()
    for d in ds:
        rad = prod(primes(d))
        # Treat support {7} as {3,7}, safely overestimating compatibility.
        if rad == 7:
            rad = 21
        if rad in singles and d % singles[rad] == 0:
            used.add(rad)
        elif not any(d % x == 0 for x in generic):
            return None
    c = gp(generic)
    prices = {rad: discount(singles[rad], generic)/singles[rad] for rad in used}
    if generic == (10,) and {2,6} <= used:
        # Joint peel of shifts 16 and 6 against 10, with the common extra factor 5.
        delta = Q(4,5)/lcm(16,6)
        c += delta
        prices[2] -= delta
        prices[6] -= delta
    return c + max(sum(prices[q] for q in clique) for clique in maximal_families(used))
