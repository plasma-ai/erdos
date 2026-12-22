"""Independent probes of the symbolic recipient formulas in Lemma 22."""

from collections import Counter
from itertools import combinations, product

if not __debug__:
    raise RuntimeError("Assertions required")


def ribbons(x, y):
    # 0,1,2 are single recipients. 3 denotes both partners.
    r = len(x)
    if x[-1] == max(x):
        return 1, [
            ([1]*r + [2]*r + [3], x*2),
            ([0]*(r-1) + [3] + [2]*r, y+x),
            ([0]*r + [1]*r, y+(0,)+y)]
    if x[0]:
        return 2, [
            ([3] + [2]*r + [1]*r, x*2),
            ([2]*r + [3] + [0]*(r-1), x+y),
            ([1]*r + [0]*r, y+(0,)+y)]
    last = max(i for i in range(r) if x[i])
    first = next((i for i in range(last, r-1) if y[i]), r-1)
    middle = first-last
    suffix = r-first-1
    return 3, [
        ([1]*(last+1) + [2]*r + [1]*middle + [3] + [1]*suffix,
         x[:last+1] + x[:-1] + (0,)*(middle+1+suffix)),
        ([0]*last + [3] + [0]*middle + [2]*r + [0]*suffix,
         y[:last] + (0,)*(middle+1) + x[1:] + y[first:]),
        ([0]*(r-1) + [3] + [1]*(r-1), y*2)]


def intervals(u, v):
    assert len(u & v) <= 1
    assert any(not a or max(a)-min(a)+1 == len(a) for a in (u, v))


def check(x, y):
    case, views = ribbons(x, y)
    # Recover the moves only from the requests and priority order.
    queue = [0, 1, 2]
    pairs = {p: [] for p in combinations(queue, 2)}
    seen = [0, 0, 0]
    doubles = 0
    while queue:
        owner = queue.pop(0)
        rec, _ = views[owner]
        closed = seen[owner] == len(rec)
        if closed:
            targets = [j for j in range(3) if j != owner]
        else:
            t = rec[seen[owner]]
            seen[owner] += 1
            if t == 3:
                doubles += 1
                assert len(queue) == 2
                targets = queue[:]
            else:
                assert queue[0] == t
                targets = [t]
            queue.insert(len(targets), owner)
        for j in targets:
            pairs[min(owner, j), max(owner, j)].append((owner, closed))
    assert doubles <= 3
    for (a, b), events in pairs.items():
        assert events[:-2] == [(a, False), (b, False)]*len(x) + [(a, False)]
        assert events[-2:] == [(b, True), (a, True)]

    # In two layers, the gap on restriction is 1 exactly for a change
    # in child number. Check intervals on both the root and each fiber.
    for owner, (req, gaps) in enumerate(views):
        child = [0]
        for z in gaps:
            child.append(child[-1] + z)
        assert len(child) == len(req)
        roots = []
        fibers = [[] for _ in range(1+child[-1])]
        for other in range(3):
            if owner == other:
                continue
            leaves = [i for i, t in enumerate(req) if t in (other, 3)]
            numbers = [child[i] for i in leaves]
            assert tuple(int(u != v) for u, v in zip(numbers, numbers[1:])) == (x if owner < other else y)
            roots.append(set(numbers))
            for block in fibers:
                block.append(set())
            for i in leaves:
                fibers[child[i]][-1].add(i)
        intervals(*roots)
        for block in fibers:
            intervals(*block)
    return case


if __name__ == "__main__":
    results = Counter()
    for r in range(1, 9):
        for x in product((0, 1), repeat=r):
            for y in product((0, 1), repeat=r-1):
                results[check(x, y)] += 1
    print("Exhaustive, r = 1 to 8", sorted(results.items()))
    assert sum(results.values()) == 2 * (4**8 - 1) // 3
    # Force both small and large private blocks and extreme branch positions.
    probes = set()
    for r in (3, 4, 5, 30, 100, 500):
        for i in (1, r//2, r-2):
            for s in (i, r-2, r-1):
                for dense in (False, True):
                    x = tuple(int(k == i or (dense and 0 < k < i)) for k in range(r))
                    y = tuple(int(k == s or (dense and (k < i or k > s))) for k in range(r-1))
                    probes.add((x, y))
                    probes.add(((1,)+x[1:], y))
                    probes.add((x[:-1]+(1,), y))
                    probes.add(((0,)*r, y))
    print("Boundary probes", sorted(Counter(check(x, y) for x, y in probes).items()))
