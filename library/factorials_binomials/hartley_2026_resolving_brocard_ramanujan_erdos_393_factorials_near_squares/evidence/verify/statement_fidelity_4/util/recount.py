"""Small exact cross-checks for the grade. Run with python3 -I util/recount.py."""

from math import factorial, isqrt


def widths(q, lower=2, first=None):
    # Finish with q. For a single nonunit the factor 1 is necessary.
    if q >= lower:
        yield q - (first or 1)
    for x in range(lower, isqrt(q) + 1):
        if q % x == 0:
            yield from widths(q // x, x + 1, first or x)


print("Minima for 2 through 12", [min(widths(factorial(n))) for n in range(2, 13)])

# Count subsets by product within each interval, retaining multiplicities.
totals = [0, 0, 0]
tight = []
for a in range(1, 19):
    counts = {1: 1}
    for b in range(a, 19):
        for p, c in list(counts.items()):
            counts[p * b] = counts.get(p * b, 0) + c
        for n in range(24):
            q = factorial(n)
            hits = counts.get(q, 0)
            if not hits:
                continue
            empty, single = int(q == 1), int(a <= q <= b)
            totals[0] += empty
            totals[1] += single
            totals[2] += hits - empty - single
            # Compare the 2-part of n! directly with b times 2^(b-a).
            part = q & -q
            if part > b << (b - a):
                raise ArithmeticError((a, b, n))
            if b << (b - a) < 2 * part:
                tight.append((n, a, b, hits))
print("By size", totals)
print("Tight (n, a, b, multiplicity)", tight)
