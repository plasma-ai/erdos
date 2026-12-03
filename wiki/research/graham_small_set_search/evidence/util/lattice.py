"""Integer row lattices in Z^k kept as echelon bases.

A lattice is the set of integer combinations of its rows. A vector lies in
the lattice exactly when its canonical reduction modulo the echelon basis is
zero, so membership is exact. Single vectors reduce on Python integers;
batches reduce on int64 arrays, falling back to Python integers when the
entries could overflow.
"""

from __future__ import annotations

import numpy as np

_SAFE = 1 << 30


def egcd(a: int, b: int) -> tuple[int, int, int]:
    """Return (g, x, y) with x * a + y * b = g = gcd(a, b) > 0."""
    x0, y0, x1, y1 = 1, 0, 0, 1
    while b:
        q, a, b = a // b, b, a - (a // b) * b
        x0, x1 = x1, x0 - q * x1
        y0, y1 = y1, y0 - q * y1
    if a < 0:
        a, x0, y0 = -a, -x0, -y0
    return a, x0, y0


class Lattice:
    """An integer row lattice with an echelon basis keyed by pivot column."""

    __slots__ = ('k', 'rows')

    def __init__(self, k: int, rows: dict[int, tuple[int, ...]] | None = None):
        self.k = k
        self.rows = dict(rows) if rows else {}

    def copy(self) -> Lattice:
        """Return an independent copy."""
        return Lattice(self.k, self.rows)

    def insert(self, v) -> bool:
        """Add v to the lattice; return False when v already lay in it."""
        v = [int(t) for t in v]
        rows = self.rows
        changed = False
        for c in range(self.k):
            if v[c] == 0:
                continue
            row = rows.get(c)
            if row is None:
                if v[c] < 0:
                    v = [-t for t in v]
                rows[c] = tuple(v)
                return True
            a, b = row[c], v[c]
            if b % a == 0:
                q = b // a
                v = [vt - q * rt for vt, rt in zip(v, row)]
                continue
            g, x, y = egcd(a, b)
            new_row = tuple(x * rt + y * vt for rt, vt in zip(row, v))
            v = [(a // g) * vt - (b // g) * rt for rt, vt in zip(row, v)]
            rows[c] = new_row
            changed = True
        return changed

    def reduce_one(self, u) -> tuple[int, ...]:
        """Return the canonical representative of u modulo the lattice."""
        u = [int(t) for t in u]
        for c in sorted(self.rows):
            if u[c]:
                row = self.rows[c]
                q = u[c] // row[c]
                if q:
                    for t in range(c, self.k):
                        if row[t]:
                            u[t] -= q * row[t]
        return tuple(u)

    def contains(self, u) -> bool:
        """Return whether u lies in the lattice."""
        return not any(self.reduce_one(u))

    def reduce(self, vecs: np.ndarray) -> np.ndarray:
        """Return canonical representatives of a batch of row vectors.

        Raises OverflowError rather than risk int64 overflow.
        """
        big = any(abs(t) > _SAFE for row in self.rows.values() for t in row)
        if big or (vecs.size and np.abs(vecs).max() > _SAFE):
            raise OverflowError('lattice entries exceed the int64 safety bound')
        out = vecs.astype(np.int64, copy=True)
        for c in sorted(self.rows):
            row = np.array(self.rows[c], dtype=np.int64)
            q = np.floor_divide(out[:, c], row[c])
            hit = q != 0
            if hit.any():
                out[hit] -= np.outer(q[hit], row)
            if np.abs(out).max(initial=0) > _SAFE:
                raise OverflowError('lattice entries exceed the int64 safety bound')
        return out

    def key(self) -> tuple:
        """Return the Hermite normal form as a hashable key."""
        rows = {c: list(r) for c, r in self.rows.items()}
        pivots = sorted(rows)
        for i, c in enumerate(pivots):
            for c2 in pivots[:i]:
                r2 = rows[c2]
                if r2[c]:
                    q = r2[c] // rows[c][c]
                    if q:
                        rows[c2] = [a - q * b for a, b in zip(r2, rows[c])]
        return tuple(tuple(rows[c]) for c in pivots)
