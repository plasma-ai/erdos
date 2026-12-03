"""An exact replica of the zero-sum search in the source's published code.

The rules follow `treeSearch.py` of the code record: the root ordering is
1, ..., n with no recorded rows; the candidate intervals [i, j] of positions
have i < j and j - i <= n // 2; an interval is skipped when its incidence
vector is already a recorded row; a child records the interval and swaps
positions i - 1 and i (or j and j + 1 when i = 0); the breadth-first search
stops expanding a node once some certificate vector (e_i, e_i - e_j, or one
of the forbidden runs of the merged sequencing) lies in the rational row span
of its rows. Rational membership is tested by rank modulo the prime
2^61 - 1, which equals the rank over Q here: every minor of a matrix with
entries in {-1, 0, 1} and at most 14 rows has absolute value below 14^7 by
Hadamard's bound. Integer membership uses the exact lattice reduction. A
terminal node counts as closing only rationally when no certificate vector
lies in the integer span of its recorded rows together with the all-ones
relation, which every zero-sum set satisfies.

With `wrap` the search also branches on the arcs the published rules omit:
a prefix together with a suffix of the ordering, of total size 2 to
(n + 1) // 2 - 2. The complement of such an arc is an interior interval of
more than n // 2 + 1 positions, which the published cutoff leaves out; a
larger arc is the complement of an interval the published rules already
branch on, and in a zero-sum set the two relations are the same. Such a child
swaps positions s - 1 and s, where s is the prefix length.
"""

from __future__ import annotations

from collections import deque

from util.lattice import Lattice

P = (1 << 61) - 1


def span_basis(rows: list[list[int]]) -> dict[int, list[int]]:
    """Reduced echelon basis modulo P, keyed by pivot column."""
    basis: dict[int, list[int]] = {}
    for row in rows:
        v = [x % P for x in row]
        for c, b in basis.items():
            if v[c]:
                f = v[c]
                v = [(x - f * y) % P for x, y in zip(v, b)]
        piv = next((c for c, x in enumerate(v) if x), None)
        if piv is None:
            continue
        inv = pow(v[piv], -1, P)
        v = [x * inv % P for x in v]
        for c, b in basis.items():
            if b[piv]:
                f = b[piv]
                basis[c] = [(x - f * y) % P for x, y in zip(b, v)]
        basis[piv] = v
    return basis


def in_span(basis: dict[int, list[int]], u: list[int]) -> bool:
    """Whether u lies in the span of the basis modulo P."""
    v = [x % P for x in u]
    for c, b in basis.items():
        if v[c]:
            f = v[c]
            v = [(x - f * y) % P for x, y in zip(v, b)]
    return not any(v)


def forbidden_runs(n: int) -> list[list[int]]:
    """The published `generate_initial_cons`: runs that keep labels n-1, n together."""
    out = []
    for length in range(2, n):
        for start in range(0, n - length + 1):
            v = [0] * n
            v[start:start + length] = [1] * length
            if v[-2] == v[-1]:
                out.append(v)
    return out


def certificates(n: int) -> list[list[int]]:
    """Every certificate vector the published search tests."""
    out = []
    for i in range(n):
        v = [0] * n
        v[i] = 1
        out.append(v)
    for i in range(n - 1):
        for j in range(i + 1, n):
            v = [0] * n
            v[i], v[j] = 1, -1
            out.append(v)
    return out + forbidden_runs(n)


def run(n: int, wrap: bool = False) -> dict[str, int]:
    """Run the replica to exhaustion and return its counts."""
    certs = certificates(n)
    queue = deque([(list(range(1, n + 1)), [])])
    stats = dict(nodes=0, terminal=0, rational_only=0, childless=0,
                 skipped=0, depth=0)
    while queue:
        ordering, rows = queue.popleft()
        stats['nodes'] += 1
        stats['depth'] = max(stats['depth'], len(rows))
        if rows:
            basis = span_basis(rows)
            hits = [c for c in certs if in_span(basis, c)]
            if hits:
                stats['terminal'] += 1
                lat = Lattice(n)
                for r in rows:
                    lat.insert(r)
                lat.insert([1] * n)
                if not any(lat.contains(c) for c in hits) and not any(
                    lat.contains(c) for c in certs
                ):
                    stats['rational_only'] += 1
                continue
        children = 0
        skipped = False
        for i in range(n - 1):
            for j in range(i + 1, n):
                if j - i > n // 2:
                    continue
                v = [0] * n
                for t in range(i, j + 1):
                    v[ordering[t] - 1] = 1
                if v in rows:
                    skipped = True
                    continue
                nxt = ordering.copy()
                if i >= 1:
                    nxt[i], nxt[i - 1] = nxt[i - 1], nxt[i]
                else:
                    nxt[j], nxt[j + 1] = nxt[j + 1], nxt[j]
                queue.append((nxt, rows + [v]))
                children += 1
        if wrap:
            for s in range(1, n):
                for t in range(s, n - 1):
                    size = s + (n - 1 - t)
                    if size < 2 or size > (n + 1) // 2 - 2:
                        continue
                    v = [0] * n
                    for p in [*range(0, s), *range(t + 1, n)]:
                        v[ordering[p] - 1] = 1
                    if v in rows:
                        continue
                    nxt = ordering.copy()
                    nxt[s - 1], nxt[s] = nxt[s], nxt[s - 1]
                    queue.append((nxt, rows + [v]))
                    children += 1
        if children == 0:
            stats['childless'] += 1
        if skipped:
            stats['skipped'] += 1
    return stats
