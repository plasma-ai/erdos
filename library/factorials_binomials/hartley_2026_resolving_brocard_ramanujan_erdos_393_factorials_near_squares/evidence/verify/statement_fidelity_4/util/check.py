"""Finite comparison for Problem 393. Run with python3 -I util/check.py."""

from itertools import combinations
from math import factorial, isqrt, prod

N, X, B = 23, 10000, 18


def check(condition, *witness):
    if not condition:
        raise AssertionError(witness)


def problem(n):
    """Search increasing tuples with prescribed difference of the ends."""
    total = prod(range(1, n + 1))
    lefts = [1]
    remainder = total
    p = 2
    while remainder > 1:
        old = lefts.copy()
        power = 1
        while remainder % p == 0:
            power *= p
            remainder //= p
            lefts.extend(x * power for x in old)
        p += 1

    def interior(lo, hi, q):
        if q == 1:
            return ()
        if prod(range(lo, hi)) < q:
            return None
        for t in range(lo, hi):
            if q % t == 0:
                rest = interior(t + 1, hi, q // t)
                if rest is not None:
                    return (t,) + rest
        return None

    for m in range(1, n + 1):
        for x in lefts:
            y = x + m
            q, rem = divmod(total, x * y)
            if rem == 0:
                middle = interior(x + 1, y, q)
                if middle is not None:
                    return m, (x,) + middle + (y,)
    raise AssertionError(("no minimum", n))


def challenge(n):
    """Tabulate both predicates for widths 0..N by left end and subset product."""
    total = factorial(n)
    divisors = {1}
    for i in range(2, n + 1):
        ds = [d for d in range(1, i + 1) if i % d == 0]
        divisors = {u * d for u in divisors for d in ds}
    candidates = sorted(d for d in divisors if d <= isqrt(total) + N)
    starts = set()
    for u, v in zip(candidates, candidates[1:]):
        starts.update(range(max(0, v - N), u + 1))
    windows, spreads = set(), set()
    for a in starts:
        states = {(1, 0)}
        for width in range(N + 1):
            x = a + width
            if x != 0 and x in divisors:
                states |= {(q * x, min(2, c + 1)) for q, c in states
                           if total % (q * x) == 0}
            if (total, 2) in states:
                spreads.add(width)
                if a >= 1:
                    windows.add(width)
    return windows, spreads


def levels():
    f, h = {}, {}
    print("n problem IsWindow SpreadProduct f393  (first widths, - for empty)")
    for n in range(N + 1):
        if n >= 2:
            f[n], factors = problem(n)
            check(tuple(sorted(set(factors))) == factors and factors[0] >= 1
                  and factors[-1] - factors[0] == f[n] >= 1
                  and prod(factors) == factorial(n), "tuple", n, factors)
        windows, spreads = challenge(n)
        h[n] = min(windows, default=0)
        print(n, f.get(n, "-"), min(windows, default="-"),
              min(spreads, default="-"), h[n])
        for m in range(N + 1):
            expected = n >= 2 and m >= f[n]
            check((m in windows) == expected == (m in spreads),
                  "predicates", n, m, windows, spreads)
        check(h[n] == f.get(n, 0), "minimum", n)
        one, two = 1 in spreads, 2 in spreads
        check(one == (n in (2, 3)) == (f.get(n) == 1), "D1", n)
        check(two == (2 <= n <= 7), "width two", n)
        check((two and not one) == (n in (4, 5, 6, 7)) == (f.get(n) == 2),
              "D2", n)
    print("D passed,", (N + 1) ** 2, "width comparisons per predicate")
    return f, h


def consecutive():
    for t, page in [(2, {(2, 1), (3, 2)}),
                    (3, {(3, 1), (4, 2), (5, 4), (6, 8)})]:
        hits = set()
        for n in range(N + 1):
            total = factorial(n)
            for x in range(X + 1):
                p = x * (x + 1)
                if t == 3:
                    p *= x + 2
                if p == total:
                    hits.add((n, x))
        target = {2, 3} if t == 2 else {3, 4, 5, 6}
        check({n for n, x in hits} == target, "projection", t, hits)
        check(hits == page, "pairs", t, hits)
        print(t, "consecutive,", (N + 1) * (X + 1), "pairs,", sorted(hits))


def divisibility(f, h):
    hits, rejected = [], []
    for n in range(N + 1):
        for k in range(3, N + 2):
            r, rem = divmod(n + 1, factorial(k))
            if rem:
                continue
            if r != 1 and r < k + 1:
                rejected.append((k, n, r))
                continue
            hits.append((k, n, r))
            check(h[n] <= max(0, n - k), "Lean J(a)", k, n, r)
            check(n >= 2 and f[n] <= n - k, "page J(a)", k, n, r)
    page_cases = set()
    for k in range(3, N + 2):
        scale = prod(range(1, k + 1))
        for r in range(1, (N + 1) // scale + 1):
            if r == 1 or r >= k + 1:
                page_cases.add((k, scale * r - 1, r))
    check(set(hits) == page_cases, "quotients", hits, page_cases)
    check((3, 5, 1) in hits and (3, 23, 4) in hits, "branches", hits)
    print("J(a) (k,n,r)", hits, "excluded quotients", rejected)
    print("largest gap in prefix", max(n - f[n] for n in f))


def two_adic():
    by_product = {}
    for n in range(N + 1):
        by_product.setdefault(factorial(n), []).append(n)
    counts = [0, 0, 0]
    tight = 0
    for size in range(B + 1):
        for s in combinations(range(1, B + 1), size):
            for n in by_product.get(prod(s), ()):
                for a in range(1, (s[0] if s else B) + 1):
                    for b in range(s[-1] if s else a, B + 1):
                        counts[min(size, 2)] += 1
                        rhs = b - a + (b.bit_length() - 1) + 2 + bin(n).count("1")
                        check(n <= rhs, "Lean 8.3", n, a, b, s)
                        q, ones = n, 0
                        while q:
                            q, bit = divmod(q, 2)
                            ones += bit
                        floor = 0
                        while 2 ** (floor + 1) <= b:
                            floor += 1
                        check(n - (rhs - (b - a)) == n - ones - floor - 2,
                              "cutoffs", n, a, b, s)
                        check(b - a >= n - ones - floor - 2, "page weak", n, a, b, s)
                        check(2 ** max(0, n - ones - (b - a)) <= b,
                              "page sharp", n, a, b, s)
                        tight += int(n == b - a + floor + ones)
    check(all(counts) and tight > 0, "coverage", counts, tight)
    print("8.3 subsets", 2 ** B, "valid tuples by size 0,1,2+", counts,
          "tight at stronger integer cutoff", tight)


if __name__ == "__main__":
    print("N X B", N, X, B)
    page_values, lean_values = levels()
    consecutive()
    divisibility(page_values, lean_values)
    two_adic()
    print("No finite discrepancy.")
