"""Independent negative-construction checks for the classification draft.

Use python3 -IBS negative592.py
"""
from collections import Counter
from functools import lru_cache

if not __debug__:
    raise RuntimeError("Assertions required")

# Each test lists two maxima. X, Y, Z are coded 0, 1, 2.
rows = [
    ("L", "01000010201000010", ("000121000", "10000001"),
     [(4, 2, 6), (16, 18, 14), (5, 9), (7, 9), (13, 11), (15, 11)],
     [(0, 2, 1, 6), (0, 18, 1, 14), (0, 9, 2, 14), (0, 11, 2, 6)],
     [40, 40, 104, 104], 2694),
    ("M", "0101102001002011010", ("0012002100", "110010011"),
     [(3, 5, 11), (19, 17, 11)],
     [(1, 11, 2, 5), (1, 11, 2, 17), (1, 17, 2, 5), (1, 5, 2, 17)],
     [720, 720, 80, 80], 3341),
    ("U", "00101202000121200111000", ("011000220100", "00220110110"),
     [(7, 9), (16, 14)], [(0, 9, 2, 14)], [95776], 5346),
    ("Q", "00002101310120000", ("002030200", "00111100"),
     [], [], [], 1373)
]
pairs = ("AB", "AC", "BC")


def geometry(name, p, displayed, chains):
    # Record the path of each actual fork. A proper prefix comparison
    # suffices to force an inequality for ALL embeddings of the shape.
    forks = {}
    special = "LMU".index(name) if name != "Q" else -1
    height = 4 if name == "Q" else 3
    for side in range(2):
        text = p[side::2]
        assert text == displayed[side] and len(text) + 1 <= 13
        if name == "L":
            shapes = ([((1, (1, 1)), 1), (1, ((1, 1), 1))] if not side
                      else [((((1, 1), 1), 1), ((1, 1), 1))])
        elif name == "M":
            shapes = [((1, 1), 1), (1, (1, 1))]
            shapes = [(shapes[0], shapes[1])] if side else []
        elif name == "U":
            shapes = [((1, (1, 1)), 1) if not side else (((1, 1), 1), 1)]
        else:
            shapes = []

        def walk(tree, path):
            assert len(path) <= 4
            if tree == 1:
                return []
            left, right = tree
            return walk(left, path + "0") + [path] + walk(right, path + "1")

        def divide(a, b, band):
            if band < 0:
                assert a == b
                return
            gaps = [j for j in range(a, b) if int(text[j]) == band]
            stops = [a-1] + gaps + [b]
            tips = len(gaps) + 1 + (band == height-1)
            if band != special:
                assert tips <= 16
            else:
                tree = shapes.pop(0) if tips > 2 else (1, 1) if tips == 2 else 1
                nodes = walk(tree, "")
                assert len(nodes) == tips-1
                if name == "M" and side:
                    assert [j-i for i, j in zip(stops, stops[1:])] == [1, 1, 3, 3, 1, 1]
                for j, path in zip(gaps, nodes):
                    forks[2 + side + 2*j] = (side, a, path)
            for i, j in zip(stops, stops[1:]):
                divide(i+1, j, band-1)

        divide(0, len(text), height-1)
        assert not shapes
    for chain in chains:
        for small, big in zip(chain, chain[1:]):
            *u, x = forks[small]
            *v, y = forks[big]
            assert u == v and x.startswith(y) and len(x) > len(y)


def triangles(name, p, displayed, chains, tests, expected, states):
    geometry(name, p, displayed, chains)
    n = len(p) + 4
    assert n % 2
    cap = [9, 9] + list(map(int, p)) + [9, 9]
    lower = {(j, i) for i in range(2, n-2) for j in range(2, n-2) if cap[j] < cap[i]}
    for chain in chains:
        lower.update(zip(chain, chain[1:]))
    while True:
        more = {(i, k) for i, j in lower for h, k in lower if h == j}
        if more <= lower:
            break
        lower.update(more)
    for a, i, b, j in tests:
        assert pairs[a][i % 2] == pairs[b][j % 2]

    # Counts consumed from the right and current unmet obligations.
    # For auditing the forward state statistic only, also allow leftward indexing.
    start = ("", (0, 0, 0), frozenset())

    def advance(state, backward):
        previous, counts, deficits = state
        for letter in "ABC":
            if letter == previous:
                continue
            nxt, missing = list(counts), set(deficits)
            covered = {}
            for q, pair in enumerate(pairs):
                if letter not in pair:
                    continue
                j = counts[q]
                if j == 0 or pair[(j-1) % 2] != letter:
                    if q in missing or j == n or letter != pair[j % 2]:
                        break
                    nxt[q] += 1
                    if 3 <= nxt[q] <= n-2:
                        missing.add(q)
                covered[q] = n-nxt[q] if backward else nxt[q]-1
            else:
                assert sum(nxt) > sum(counts) and len(covered) == 2
                # A literal obligation can be discharged here exactly
                # when the other containing projection permits this band.
                for q, i in covered.items():
                    if all(cap[i] <= cap[j] for j in covered.values()):
                        missing.discard(q)
                yield (letter, tuple(nxt), frozenset(missing)), covered

    @lru_cache(None)
    def paths(state):
        if min(state[1]) == n:
            assert not state[2]
            return 1
        return sum(paths(t) for t, _ in advance(state, True))

    def words(state, suffix):
        if min(state[1]) == n:
            yield suffix
        else:
            for t, _ in advance(state, True):
                if paths(t):
                    yield from words(t, t[0] + suffix)

    # Rebuild all group position sets from the words, independently of
    # the generating indices. Upper bounds are checked by witnesses.
    counts = [0] * len(tests)
    lengths = Counter()
    for w in words(start, ""):
        lengths[len(w)] += 1
        assert all(x != y for x, y in zip(w, w[1:]))
        sets = []
        bounds = [max(map(int, p))] * len(w)
        for pair in pairs:
            groups = []
            prev = ""
            for pos, letter in enumerate(w):
                if letter in pair:
                    if prev != letter:
                        assert letter == pair[len(groups) % 2]
                        groups.append(set())
                    groups[-1].add(pos)
                    prev = letter
            assert len(groups) == n
            for i, group in enumerate(groups):
                for pos in group:
                    bounds[pos] = min(bounds[pos], cap[i])
            sets.append(groups)
        for groups in sets:
            for i in range(2, n-2):
                assert max(bounds[x] for x in groups[i]) == cap[i]
        def below(q, i):
            return set().union(*(sets[q][k] for k in range(n) if (k, i) in lower))
        for t, (a, i, b, j) in enumerate(tests):
            if sets[a][i] <= below(b, j) and sets[b][j] <= below(a, i):
                counts[t] += 1
                break
        else:
            raise AssertionError(("surviving word", name, w))
    assert counts == expected and sum(counts) == paths(start)

    # Forward diagnostic. This does not discharge the reverse enumeration.
    queue = [(start, tuple(range(len(tests))))]
    visited = set(queue)
    for state, live in queue:
        for nxt, in_group in advance(state, False):
            remain = []
            for t in live:
                a, i, b, j = tests[t]
                if in_group.get(a) == i and (in_group[b], j) not in lower:
                    continue
                if in_group.get(b) == j and (in_group[a], i) not in lower:
                    continue
                remain.append(t)
            z = nxt, tuple(remain)
            if z not in visited:
                queue.append(z)
                visited.add(z)
    print(name, paths(start), counts, "lengths", sorted(lengths.items()),
          "backward states", paths.cache_info().currsize, "forward", len(visited), flush=True)
    assert len(visited) == states


if __name__ == "__main__":
    for row in rows:
        triangles(*row)
