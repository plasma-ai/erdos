"""A complete search for the zero-sum lifting step, with exact certificates.

Setting (Proposition 4.1 of the source, zero-sum case): in an abelian group,
A = {a1, a2, x_2, ..., x_{k-1}} consists of k distinct nonzero elements,
x_1 = a1 + a2 differs from every x_j, and (x_1, ..., x_{k-1}) is a cyclic
ordering of A' = {x_1, ..., x_{k-1}} with no proper arc summing to zero (a
sequencing of the zero-sum set A'). The claim is that A has a sequencing.

The search refutes a counterexample. A node is a lattice L of integer vectors
u for which u . a = 0 has been forced. Every forced relation holds in every
group satisfying the rows of L, and Z^k / L is the universal such group, so a
known non-equality fails in all of them exactly when its vector lies in L. A
node closes when L contains e_i, e_i - e_j, a proper arc of the A' cycle, or
x_1 - x_j. Otherwise the search chooses a cyclic ordering of A none of whose
proper arcs lies in L. A counterexample has a zero-sum proper arc in that
ordering, and since the total is zero it has one of length at most k / 2;
the search branches on every such arc, each branch adding one relation not
in L. Lattices strictly increase along a branch, so every branch is finite.
"""

from __future__ import annotations

import random

import numpy as np

from util.lattice import Lattice


class ZeroSumSearch:
    """Refute a counterexample to the zero-sum lifting step at size k."""

    def __init__(self, k: int, seed: int = 0, budget: int = 200000):
        self.k = k
        self.rng = random.Random(seed)
        self.budget = budget
        a1, a2 = k - 2, k - 1
        eye = np.eye(k, dtype=np.int64)
        forbidden = [eye[i] for i in range(k)]
        for i in range(k):
            for j in range(i + 1, k):
                forbidden.append(eye[i] - eye[j])
        # The A' cycle: x_1 = a1 + a2, then x_2, ..., x_{k-1} = labels 0..k-3.
        xs = [eye[a1] + eye[a2]] + [eye[t] for t in range(k - 2)]
        m = len(xs)
        for start in range(m):
            acc = np.zeros(k, dtype=np.int64)
            for length in range(1, m):
                acc = acc + xs[(start + length - 1) % m]
                forbidden.append(acc.copy())
        for j in range(1, m):
            forbidden.append(xs[0] - xs[j])
        self.forbidden = np.unique(np.array(forbidden), axis=0)
        self.arc_spec = []
        for length in range(2, k // 2 + 1):
            starts = range(k // 2) if 2 * length == k else range(k)
            for start in starts:
                self.arc_spec.append((start, length))
        self.memo: dict[tuple, bool] = {}
        self.nodes = 0
        self.max_depth = 0
        self.stuck = 0

    def arc_matrix(self, order: list[int]) -> np.ndarray:
        """Indicator vectors of the short cyclic arcs of an ordering."""
        k = self.k
        mat = np.zeros((len(self.arc_spec), k), dtype=np.int64)
        for idx, (start, length) in enumerate(self.arc_spec):
            for t in range(length):
                mat[idx, order[(start + t) % k]] = 1
        return mat

    def closed(self, lat: Lattice) -> bool:
        """Whether the lattice contains a known nonzero vector."""
        return bool((~lat.reduce(self.forbidden).any(axis=1)).any())

    def open_arcs(self, lat: Lattice, order: list[int], known) -> int | None:
        """Short arcs not immediately refuted, or None when a proper arc lies in L."""
        k = self.k
        prefix = np.zeros((k, k), dtype=np.int64)
        for t in range(1, k):
            prefix[t] = prefix[t - 1]
            prefix[t, order[t - 1]] += 1
        if len({r.tobytes() for r in lat.reduce(prefix)}) < k:
            return None
        count = 0
        for r in lat.reduce(self.arc_matrix(order)):
            if r.tobytes() not in known and (-r).tobytes() not in known:
                count += 1
        return count

    def valid_order(self, lat: Lattice) -> list[int] | None:
        """Backtracking search for an ordering with no proper arc in L."""
        k = self.k
        order: list[int] = []
        used = [False] * k
        steps = [0]

        def extend(prefix: tuple[int, ...], seen: set) -> bool:
            if len(order) == k:
                return True
            steps[0] += 1
            if steps[0] > self.budget:
                raise TimeoutError
            labels = [0] if not order else self.rng.sample(range(k), k)
            for label in labels:
                if used[label]:
                    continue
                nxt = list(prefix)
                nxt[label] += 1
                r = lat.reduce_one(nxt)
                if len(order) < k - 1 and r in seen:
                    continue
                used[label] = True
                order.append(label)
                seen.add(r)
                if extend(r, seen):
                    return True
                seen.discard(r)
                order.pop()
                used[label] = False
            return False

        zero = (0,) * k
        try:
            found = extend(zero, {zero})
        except TimeoutError:
            return None
        return order.copy() if found else None

    def choose_order(self, lat: Lattice, base: list[int]) -> list[int] | None:
        """A valid ordering near the base one, hill-climbed to few open arcs."""
        known = {r.tobytes() for r in lat.reduce(self.forbidden)}
        k = self.k
        current = list(base)
        score = self.open_arcs(lat, current, known)
        if score is None:
            for i in range(k):
                cand = list(base)
                j = (i + 1) % k
                cand[i], cand[j] = cand[j], cand[i]
                score = self.open_arcs(lat, cand, known)
                if score is not None:
                    current = cand
                    break
        if score is None:
            found = self.valid_order(lat)
            if found is None:
                return None
            current, score = found, self.open_arcs(lat, found, known)
        improved = True
        while improved and score:
            improved = False
            pairs = [(i, j) for i in range(k) for j in range(i + 1, k)]
            self.rng.shuffle(pairs)
            for i, j in pairs:
                cand = current.copy()
                cand[i], cand[j] = cand[j], cand[i]
                s2 = self.open_arcs(lat, cand, known)
                if s2 is not None and s2 < score:
                    current, score = cand, s2
                    improved = True
                    break
        return current

    def solve(self, lat: Lattice, order: list[int], depth: int) -> bool:
        """Return whether every counterexample satisfying the lattice is refuted."""
        key = lat.key()
        hit = self.memo.get(key)
        if hit is not None:
            return hit
        self.nodes += 1
        self.max_depth = max(self.max_depth, depth)
        if self.closed(lat):
            self.memo[key] = True
            return True
        chosen = self.choose_order(lat, order)
        if chosen is None:
            self.stuck += 1
            self.memo[key] = False
            return False
        ok = True
        arcs = self.arc_matrix(chosen)
        for idx in range(len(self.arc_spec)):
            child = lat.copy()
            if not child.insert(arcs[idx]) or not self.solve(child, chosen, depth + 1):
                ok = False
                break
        self.memo[key] = ok
        return ok

    def run(self) -> bool:
        """Search from the lattice of the zero-sum relation alone."""
        lat = Lattice(self.k)
        lat.insert([1] * self.k)
        return self.solve(lat, list(range(self.k)), 0)
