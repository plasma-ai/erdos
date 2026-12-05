"""Independent exact checks for the nine-edge bound. Uses only the Python standard library."""

from collections import Counter
from itertools import combinations, combinations_with_replacement
from math import comb


def ceil_div(n, d):
    return -(-n // d)


def rounded(k):
    return 5 * k // 8, ceil_div(3 * k, 4)


def ceiling_checks():
    for k in [*range(1, 100_001), *(10**30 + j for j in range(8))]:
        a, t = rounded(k)
        assert 0 <= a < k and 3 * a <= 2 * k
        assert max(a, 2 * (k - a)) == 2 * ceil_div(3 * k, 8)
        assert 2 * (k - a) - t == int(1 <= (3 * k) % 8 <= 4)
        assert 3 * k <= 4 * t and t <= k
        if k >= 8:
            h, j = divmod(k, 8)
            assert ceil_div(7 * k, 8) == 7 * h + j
        for r in {9, 13, 97, t + 1, t + 2, t + 3}:
            assert (t + 1 >= r - 1) == (k >= 4 * (r - 3) // 3 + 1)
    for k in range(1, 129):
        for a in range(k + 1):
            for size_i in range(a + 1):
                if k - size_i > a:
                    size_x = k - size_i - a
                    assert (k - size_i) - size_x == a
                    assert size_i + 2 * size_x == 2 * k - size_i - 2 * a <= 2 * (k - a)


def vertex_subsets(n):
    return sorted(range(1 << n), key=int.bit_count)


def tau_on_ground(family, subsets):
    return next(mask.bit_count() for mask in subsets if all(mask & edge for edge in family))


def selection_checks():
    subsets = vertex_subsets(5)
    counts = Counter()
    for k in range(1, 6):
        pool = [mask for mask in subsets if mask.bit_count() == k]
        for family_size in range(1, len(pool) + 1):
            for family in combinations(pool, family_size):
                counts["families"] += 1
                tau = tau_on_ground(family, subsets)
                # A repeated edge is a valid position in the triple.
                good_maxima = [max((x & y).bit_count(), (x & z).bit_count(), (y & z).bit_count())
                               for x, y, z in combinations_with_replacement(family, 3)
                               if not (x & y & z)]
                for a in range(k + 1):
                    if good_maxima and min(good_maxima) <= a:
                        continue
                    assert tau <= max(a, 2 * (k - a))
                    counts["premises"] += 1
                    small_pairs = [(x, y) for x, y in combinations_with_replacement(family, 2)
                                   if (x & y).bit_count() <= a]
                    if not small_pairs:
                        for x in family:
                            for cover in subsets:
                                if cover & x == cover and cover.bit_count() == k - a:
                                    assert all(cover & edge for edge in family)
                    for x, y in small_pairs:
                        common = x & y
                        r = common.bit_count()
                        avoiding = [edge for edge in family if not (edge & common)]
                        assert all(max((edge & x).bit_count(), (edge & y).bit_count()) > a
                                   for edge in avoiding)
                        if k - r <= a:
                            assert not avoiding and tau <= r <= a
                            continue
                        pieces = [piece for piece in subsets if piece.bit_count() == k - r - a]
                        for left in pieces:
                            if left & (x ^ common) != left:
                                continue
                            for right in pieces:
                                if right & (y ^ common) == right:
                                    cover = common | left | right
                                    assert cover.bit_count() == 2 * k - r - 2 * a
                                    assert all(cover & edge for edge in family)
    return counts


MATCHINGS = (((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2)))


def incident_masks(n, rows):
    masks = [0] * n
    for index, row in enumerate(rows):
        for x in row:
            masks[x] |= 1 << index
    return masks


def concrete_certificate(k, p, q, groups, taken, residual_mass):
    # Build the three rows first, then compare the graph of actual two-covers
    # with the six predicted products, also testing a point outside all rows.
    atoms = []
    cursor = 0
    for size in (*p, *q):
        atoms.append(set(range(cursor, cursor + size)))
        cursor += size
    pair_atoms = atoms[:3]
    single_atoms = atoms[3:]
    rows = [single_atoms[i] | pair_atoms[(i + 1) % 3] | pair_atoms[(i + 2) % 3]
            for i in range(3)]
    for i in range(3):
        left, right = rows[(i + 1) % 3], rows[(i + 2) % 3]
        assert len(rows[i]) == k and left & right == pair_atoms[i]
        assert rows[i] - (left | right) == single_atoms[i]
    assert not set.intersection(*rows)

    _, t = rounded(k)
    residual = [set(part) for part in single_atoms]
    auxiliary = []
    for group in groups:
        block = set()
        for i in group:
            chosen = set(sorted(single_atoms[i])[:taken[i]])
            block.update(pair_atoms[i], chosen)
            residual[i] -= chosen
        assert len(block) <= t
        assert all(not (block & single_atoms[i]) or pair_atoms[i] <= block for i in range(3))
        auxiliary.append(block)

    four = [set() for _ in range(4)]
    for i, matching in enumerate(MATCHINGS):
        vertices = sorted(pair_atoms[i] | residual[(i - 1) % 3])
        middle = len(vertices) // 2
        for (v, w), half in zip(matching, [vertices[:middle], vertices[middle:]]):
            four[v].update(half)
            four[w].update(half)
    assert sum(map(len, four)) == 2 * residual_mass
    assert max(map(len, four)) <= ceil_div(residual_mass, 2) + 1
    blocks = auxiliary + four
    assert len(blocks) <= 6 and max(map(len, blocks)) <= t + 1

    # The complete k-uniform family on n points has tau=n-k+1 > t+1.
    n = max(cursor, k + t + 1)
    ground = set(range(n))
    avoided = [frozenset(sorted(ground - block)[:k]) for block in blocks]
    assert all(len(edge) == k and not (edge & block) for edge, block in zip(avoided, blocks))
    witness = set(map(frozenset, rows)) | set(avoided)
    assert len(witness) <= 9
    atom_type = [-1] * (n + 1)
    for i, atom in enumerate(atoms):
        for x in atom:
            atom_type[x] = i
    rows_hit = incident_masks(n + 1, rows)
    blocks_on = incident_masks(n + 1, blocks)
    witness_hit = incident_masks(n + 1, witness)
    all_hit = (1 << len(witness)) - 1
    assert 7 not in rows_hit and all_hit not in witness_hit
    for x, y in combinations(range(n + 1), 2):
        i, j = sorted((atom_type[x], atom_type[y]))
        predicted = 0 <= i < 3 and (i < j < 3 or j == i + 3)
        assert ((rows_hit[x] | rows_hit[y]) == 7) == predicted
        if predicted:
            assert blocks_on[x] & blocks_on[y]
        assert witness_hit[x] | witness_hit[y] != all_hit


def check_profile(k, p, materialize=False):
    a, t = rounded(k)
    p1, p2, p3 = p
    q = (k - p2 - p3, k - p1 - p3, k - p1 - p2)
    s = sum(p)
    d = tuple(p[i] + q[i] for i in range(3))
    d1, d2, d3 = d
    assert 0 <= p3 <= p2 <= p1 <= a and min(q) >= 0
    assert all(q[i] == k - s + p[i] and d[i] == k - s + 2 * p[i] for i in range(3))
    assert d1 >= d2 >= d3 and 2 * s + sum(q) == 3 * k

    if 2 * p1 <= k and d2 <= t:
        case, groups = "1", [(1,), (2,)]
        goals = [d2, d3]
        assert d3 <= d2 <= t
    elif 2 * p1 <= k:
        case, groups, goals = "2", [(1,), (0, 2)], [t, t]
        assert p2 <= t < d2
        assert p1 + p3 == k + p2 - d2
        assert 2 * (p1 + p3) <= 3 * k - 2 * t <= 2 * t
        assert d1 + d3 == 2 * k - 2 * p2 >= k >= t
    elif 4 * (p2 + p3) <= 3 * k:
        case, groups, goals = "3", [(0,), (1, 2)], [t, t]
        assert max(p1, p2 + p3) <= t
        assert d1 == k + p1 - (p2 + p3) and 4 * d1 > 3 * k
        assert d2 + d3 == 2 * k - 2 * p1 and 4 * (d2 + d3) >= 3 * k
        assert min(d1, d2 + d3) >= t
    else:
        case = "4a" if d1 <= t else "4b"
        groups, goals = [(0,)], [min(d1, t)]
        assert p1 <= t and 2 * p1 > k and 4 * (p2 + p3) > 3 * k

    taken = [0, 0, 0]
    for group, goal in zip(groups, goals):
        needed = goal - sum(p[i] for i in group)
        assert goal <= t and 0 <= needed <= sum(q[i] for i in group)
        for i in group:
            taken[i] = min(q[i], needed)
            needed -= taken[i]
        assert needed == 0
    remaining = [q[i] - taken[i] for i in range(3)]
    mass = s + sum(remaining)
    if case == "1":
        assert mass == s + q[0] == k + p1 and 2 * mass <= 3 * k <= 4 * t
    elif case in ("2", "3"):
        assert sum(taken) == 2 * t - s and mass == 3 * k - 2 * t
    elif case == "4a":
        assert taken[0] == q[0] and mass == 2 * k - p1 and 2 * mass < 3 * k
    else:
        assert taken[0] == t - p1 and mass == 3 * k - p2 - p3 - t
    assert 0 <= mass <= 2 * t
    sizes = [p[i] + remaining[(i - 1) % 3] for i in range(3)]
    odd = sum(size % 2 for size in sizes)
    total_ceil = sum(ceil_div(size, 2) for size in sizes)
    assert sum(sizes) == mass and 2 * total_ceil == mass + odd
    assert total_ceil - ceil_div(mass, 2) == odd // 2 <= 1
    assert total_ceil <= t + 1
    if materialize:
        concrete_certificate(k, p, q, groups, taken, mass)
    return case


def nearby(upper, values):
    return sorted({n + delta for n in values for delta in (-1, 0, 1) if 0 <= n + delta <= upper})


def profile_checks():
    for first, second in combinations(MATCHINGS, 2):
        assert all(len(set(e) & set(f)) == 1 for e in first for f in second)
    counts, large, concrete = Counter(), Counter(), 0
    for k in range(1, 97):
        a, _ = rounded(k)
        for p1 in range(a + 1):
            for p2 in range(min(p1, k - p1) + 1):
                for p3 in range(p2 + 1):
                    small = k <= 24
                    counts[check_profile(k, (p1, p2, p3), small)] += 1
                    concrete += int(small)
    for k in range(10**30, 10**30 + 8):
        a, t = rounded(k)
        for p1 in nearby(a, (0, k // 2, a)):
            cap = min(p1, k - p1)
            for p2 in nearby(cap, (0, 3 * k // 8, cap)):
                thresholds = (0, p2, 3 * k // 4 - p2, k + p1 - p2 - t, k + p2 - p1 - t)
                for p3 in nearby(p2, thresholds):
                    large[check_profile(k, (p1, p2, p3))] += 1
    for p in [(126, 4, 0), (128, 128, 0), (144, 95, 91), (144, 112, 110), (144, 102, 96)]:
        check_profile(256, p, True)
        concrete += 1
    return counts, large, concrete


def small_family_checks(k):
    n = 5
    subsets = vertex_subsets(n)
    pool = [edge for edge in subsets if 0 < edge.bit_count() <= k]
    two = [m for m in subsets if m.bit_count() <= 2]
    by_edge = {edge: sum(1 << i for i, m in enumerate(two) if m & edge) for edge in pool}
    counts = Counter()

    def has_two(family):
        covers = (1 << len(two)) - 1
        for edge in family:
            covers &= by_edge[edge]
        return bool(covers)

    def visit(clutter, candidates):
        counts["clutters"] += 1
        tau = tau_on_ground(clutter, subsets)
        closure = sum(any(e & f == e for e in clutter) for f in pool)
        represented = 1 << (closure - len(clutter))
        counts["families"] += represented
        # Checking the largest allowed subfamilies suffices by extension.
        has_p9 = all(has_two(part) for part in combinations(clutter, min(9, len(clutter))))
        if has_p9:
            assert tau <= rounded(k)[1] + 1
        if tau > rounded(k)[1] + 1:
            counts["high clutters"] += 1
            counts["high families"] += represented
        if tau > 2 and has_p9:
            counts["P9 with tau>2"] += 1
        for i, edge in enumerate(candidates):
            # Future candidates have at least as many points as this edge.
            tail = [f for f in candidates[i + 1:] if f & edge != edge]
            visit((*clutter, edge), tail)

    visit((), pool)
    assert counts["families"] == 1 << len(pool)
    return counts


def tau_for_each_subfamily(edges):
    # A transversal chooses some point of the first edge present. Deleting
    # every edge it hits gives a strictly smaller family mask.
    ground = set.union(*edges)
    hits = {x: sum(1 << i for i, edge in enumerate(edges) if x in edge) for x in ground}
    values = [0] * (1 << len(edges))
    for family in range(1, len(values)):
        first = (family & -family).bit_length() - 1
        values[family] = 1 + min(values[family & ~hits[x]] for x in edges[first])
    return values


def padding_checks():
    edges = [set(c) for n in range(1, 5) for c in combinations(range(4), n)]
    cursor = 4
    padded = []
    for edge in edges:
        end = cursor + 4 - len(edge)
        padded.append(edge | set(range(cursor, end)))
        cursor = end
    values = tau_for_each_subfamily(padded)
    original_masks = [sum(1 << x for x in edge) for edge in edges]
    subsets = vertex_subsets(4)
    for family, padded_tau in enumerate(values):
        original = [e for i, e in enumerate(original_masks) if family & (1 << i)]
        assert padded_tau == tau_on_ground(original, subsets)
    disjoint = [{2 * i, 2 * i + 1} for i in range(8)]
    assert tau_for_each_subfamily(disjoint)[-1] == 8 > max(rounded(2)[1] + 1, 2 * 2)
    return len(values)


def parity_example(q):
    p, c, d, e, f, a, b = range(1, 8)
    classes = {i: set(range((i - 1) * q, i * q)) for i in range(1, 8)}
    z = 7 * q
    ground = set(range(z + 1))
    weights = (1, q - 1, q - 1, q - 1, q - 1, 2, 1)
    xs = set().union(*(set(sorted(classes[i])[:w]) for i, w in enumerate(weights, 1)))
    assert len(xs) == 4 * q and z not in xs
    lines = {tuple(sorted((i, j, i ^ j))) for i, j in combinations(range(1, 8), 2)}
    blocks = []
    for line in sorted(lines):
        block = set.union(*(classes[i] for i in line))
        if line in ((p, c, d), (p, e, f)):
            extra = z
        else:
            need_x = len(block & xs) % 2 == 0
            extra = min(x for x in ground - block if (x in xs) == need_x)
        blocks.append(block | {extra})
    last = {z} | classes[a] | classes[b]
    blocks.append(last | set(sorted(ground - xs - last)[:q]))
    assert len(set(map(frozenset, blocks))) == 8
    for block in blocks:
        edge = ground - block
        assert len(block) == 3 * q + 1 and len(edge) == 4 * q and len(edge & xs) % 2 == 1
    incident = incident_masks(z + 1, blocks)
    assert all(incident[x] & incident[y] for x, y in combinations(ground, 2))


def context_checks():
    for k in range(2, 11):
        for t in range(2, 11):
            pairs = list(combinations(range(t + k), 2))
            missed = sum(x >= k and y >= k for x, y in pairs)
            assert missed == comb(t, 2) and len(pairs) == comb(t + k, 2)
            for r in range(3, 41):
                assert (r * missed < len(pairs)) == (r * t * (t - 1) < (k + t) * (k + t - 1))
    for k in [*range(4, 1001), 10**30, 10**30 + 1]:
        t = k // 2
        assert t >= 2 and 9 * t * (t - 1) < (k + t) * (k + t - 1)


def main():
    ceiling_checks()
    print("Selection", selection_checks(), flush=True)
    counts, large, concrete = profile_checks()
    print("Sorted profiles through 96", counts, sum(counts.values()), flush=True)
    print("Large boundary profiles", large, sum(large.values()), flush=True)
    print("Materialized certificates and witnesses", concrete, flush=True)
    for k in range(1, 5):
        print("Rank at most", k, small_family_checks(k), flush=True)
    print("Padded subfamilies", padding_checks(), flush=True)
    for q in [*range(2, 33), 43, 100]:
        parity_example(q)
    print("Parity examples checked for q=2..32,43,100", flush=True)
    context_checks()
    print("Published comparison arithmetic checked", flush=True)


if __name__ == "__main__":
    main()
