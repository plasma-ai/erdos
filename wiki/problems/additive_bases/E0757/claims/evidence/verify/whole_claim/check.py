"""Independent finite checks for the written argument, sections 1–16."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product
from math import isqrt

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def subsets(points, *sizes):
    for size in sizes or range(len(points) + 1):
        for choice in combinations(points, size):
            yield frozenset(choice)


def system(spec):
    return frozenset(frozenset(map(int, code)) for code in spec.split())


def union(edges):
    return frozenset().union(*edges)


def degrees(edges):
    return Counter(p for edge in edges for p in edge)


def linear(edges):
    return all(len(e & f) <= 1 for e, f in combinations(edges, 2))


def hits(points, edges):
    return all(points & e for e in edges)


def rename(edges, mapping):
    return frozenset(frozenset(mapping.get(x, x) for x in e) for e in edges)


def sparse(edges):
    return all(len(union(es)) >= len(es) + 2 for es in subsets(edges) if es)


def circuit(edges):
    return len(union(edges)) == len(edges) + 1 and all(
        len(union(es)) >= len(es) + 2 for es in subsets(edges) if es and es != edges)


def kind(edges):
    d = degrees(edges)
    shape = sorted(d.values())
    if shape == [2] * 6 + [3]:
        return 'F'
    if shape == [2] * 6 + [3] * 2 and all(sum(d[x] == 3 for x in e) == 1 for e in edges):
        return 'Q'


F = system("601 623 645 024 135")
Q = system("601 712 623 734 645 750")


def middle_checks():
    # Bound every minor of the augmented matrix by 2*(sqrt(6))^6.
    prime = 1009
    assert prime > 2 * 6**3 and all(prime % i for i in range(2, isqrt(prime) + 1))
    for edges, expected in ((F, 54), (Q, 95)):
        n = len(union(edges))
        assert n == len(edges) + 2 and linear(edges) and sparse(edges)
        assert all(len(union(es)) >= len(es) + 3 for es in subsets(edges)
                   if 2 <= len(es) < len(edges))
        counts = Counter()
        for mid in product(*edges):
            if len(set(mid)) < len(edges):
                continue
            # Start with the coordinate forms on all variables. Each equation
            # eliminates one parameter from all forms, unless already implied.
            forms = [[int(i == j) for j in range(n)] for i in range(n)]
            for e, b in zip(edges, mid):
                a, c = e - {b}
                law = [(x + z - 2*y) % prime for x, y, z in zip(forms[a], forms[b], forms[c])]
                if any(law):
                    j = max(range(n), key=law.__getitem__)
                    inv = pow(law[j], -1, prime)
                    forms = [[(v - row[j]*inv*u) % prime for u, v in zip(law, row)] for row in forms]
            if len(set(map(tuple, forms))) < n:
                counts["point"] += 1
            else:
                sums = {tuple((x+y) % prime for x, y in zip(a, b))
                        for a, b in combinations(forms, 2)}
                assert len(sums) < n*(n-1)//2, mid
                counts["four"] += 1
        assert sum(counts.values()) == expected
        print("middles", kind(edges), dict(counts))


def sharpness():
    start = {0, 49, 75, 83, 98, 101, 117, 119, 121, 159, 269}
    copies = [start]
    for _ in range(18):
        copies.append({101 + Fraction(18, 269)*p for p in copies[-1]})
    points = union(copies)
    assert len(points) == 173 and 200000 < 10**6 and 200000*269**5 < 10**18
    triads = {frozenset((a, b, (a+b)//2)) for a, b in combinations(start, 2)
              if (a+b) % 2 == 0 and (a+b)//2 in start}
    assert len(triads) == 9 and linear(triads) and all(not {0, 269} <= t for t in triads)
    expected = set(triads)
    for _ in range(18):
        triads = {frozenset(101 + Fraction(18, 269)*p for p in t) for t in triads}
        expected.update(triads)
    seen = {}
    repeated = set()
    for a, b in combinations(sorted(points), 2):
        if b-a in seen:
            t = frozenset((a, b, *seen[b-a]))
            assert len(t) == 3 and t not in repeated, t
            repeated.add(t)
        seen[b-a] = (a, b)
    assert len(repeated) == 171 and repeated == expected and linear(repeated)
    print("levels", len(points), len(seen), len(repeated))

    def state(selection, pair):
        return sum(1 << i for i, x in enumerate(pair) if x in selection)

    table = [[-1]*4 for _ in range(4)]
    for S in subsets(start):
        if len({b-a for a, b in combinations(sorted(S), 2)}) == len(S)*(len(S)-1)//2:
            i = state(S, [0, 269])
            j = state(S, [101, 119])
            table[i][j] = max(table[i][j], len(S - {0, 269}))
    assert table == [[5, 6, 6, 6]] + [[4, 5, 5, 5]]*3
    values = [0, 1, 1, 2]
    for k in range(19):
        values = [max(v + w for v, w in zip(values, column)) for column in zip(*table)]
        assert values == [6 + 5*k] + [7 + 5*k]*3
        assert Fraction(max(values), 11+9*k) == Fraction(5, 9) + Fraction(8, 9*(11+9*k))
    print("states", table, "last ratio", Fraction(max(values), 173))


blocks = (
    system("134 235 367 468 479 589"),
    system("134 235 367 468 569 789"),
    system("183 284 856 879 357 469"),
)
ends = {1, 2}
inside = set(range(3, 10))


def block_tests():
    incompatible = []
    for edges, universals in zip(blocks, ("6789", "6789", "5679")):
        D = degrees(edges)
        assert linear(edges) and sum(D[i] for i in inside) == 16
        assert min(D[i] for i in inside) >= 2
        outer = [e for e in edges if e & ends]
        shared, = outer[0] & outer[1]
        assert D[shared] >= 3 and all(D[i] == 1 for i in ends)
        high = {i for i in inside if D[i] >= 3}
        assert all(edges == blocks[0] and e == frozenset({1, 3, 4})
                   for e in edges if len(high & e) >= 2 and e & ends)
        for es in subsets(edges):
            if es:
                assert len(union(es) & inside) > len(es)
            if len(es) >= 2:
                assert len(union(es)) >= len(es) + 3
        allowed = []
        for S, needed in zip(subsets([1, 2]), (3, 3, 3, 2)):
            options = [A for A in subsets(inside) if hits(A | S, edges)]
            assert min(map(len, options)) == needed
            choices = [A for A in options if len(A) == needed]
            assert union(choices) == (inside if needed == 3 else set(map(int, universals)))
            allowed.append(choices)
        bad = []
        for pair in subsets(inside, 2):
            assert any(pair <= A for A in allowed[1] + allowed[2])
            if not any(pair <= A for A in allowed[0]):
                assert any(pair <= e for e in edges)
                assert pair & union(allowed[3]) and pair not in allowed[3]
                bad.append(pair)
        incompatible.append(bad)

    # Remove one edge of F and attach the two new ends around any repeated point.
    # Fix each order of the new ends, permitting one swap of the table labels.
    arm_models = set()
    for edges in blocks:
        for p in permutations(range(7)):
            for order in ((7, 8), (8, 7)):
                arm_models.add(rename(edges, dict(zip(range(1, 10), order + p))))
    cases = 0
    for T in F:
        rest = F - {T}
        minima = [a for a in subsets(range(7), 2) if hits(a, rest)]
        assert union(minima) == set(range(7)) - T
        for w in T:
            for a, b in permutations(T - {w}):
                test = rest | {frozenset([7, w, a]), frozenset([8, w, b])}
                assert test in arm_models
                cases += 1
    print("blocks", list(map(len, incompatible)), "ordered expansions", cases)
    return incompatible


def two_blocks(incompatible):
    # Search by splitting the budget 2+3, 3+2, ..., directly on the two interiors.
    counts = Counter()
    for i, first in enumerate(blocks):
        for second in blocks:
            for pair in incompatible[i]:
                for u, v in permutations(pair):
                    right = rename(second, {1: u, 2: v, **{x: x+7 for x in inside}})
                    for h, w in permutations(range(10, 17), 2):
                        left = rename(first, {1: h, 2: w})
                        both = left | right
                        if not linear(both):
                            continue
                        counts["linear"] += 1
                        # Every cover uses at least two on each side. Group by end status.
                        options = []
                        for domain, local, opposite in (
                            (inside, left, {u, v}),
                            (range(10, 17), right, {h, w}),
                        ):
                            hits_local = []
                            for A in subsets(domain, 2, 3, 4):
                                need = union(e for e in local if not (A & e)) - set(domain)
                                if hits(A | need, local):
                                    hits_local.append((A, A & opposite, need))
                            options.append(hits_local)
                        required = set(subsets(range(3, 17), 2))
                        least = 7
                        for a, offered, needed in options[0]:
                            for b, other, need in options[1]:
                                if len(a) + len(b) <= 6 and need <= offered and needed <= other:
                                    least = min(least, len(a) + len(b))
                                    required.difference_update(subsets(a | b, 2))
                            if least < 6:
                                break
                        assert least <= 6
                        if least == 6:
                            assert not required, (both, required)
                            counts["six"] += 1
    assert counts == {"linear": 3564, "six": 100}
    print("two blocks", dict(counts))


def cubic_patterns():
    counts = Counter()
    failures = set()
    for i, local in enumerate(blocks, 1):
        parts = [x for x in subsets(inside, 1, 2)
                 if len(x) == 1 or not any(x <= e for e in local)]
        for n in (2, 3):
            for choice in combinations(parts, n):
                if len(union(choice)) != sum(map(len, choice)) or len(union(choice)) < 3:
                    continue
                counts[n] += 1
                if n == 2:
                    for end in ends:
                        assert any(hits(S | {end}, local) and hits(S, choice)
                                   for S in subsets(inside, 3))
                    continue
                enlarged = [e if len(e) == 2 else e | {10+j} for j, e in enumerate(choice)]
                outside = (union(enlarged) - inside) | ends
                if any(hits(S | T, local | set(enlarged))
                       for k in (2, 3) for S in subsets(inside, k)
                       for T in subsets(outside, 4-k)):
                    continue
                failures.add((i, tuple(sorted(''.join(map(str, sorted(e))) for e in choice))))
                links = {e | {0} for e in enlarged}
                assert max(degrees(local | links).values()) >= 4
                if len(union(choice)) == 6:
                    small = {e for e in local if e.isdisjoint(ends)} | links
                    assert linear(small) and circuit(small)
                    found = [es for es in subsets(small, 5) if kind(es) == 'F']
                    assert len(found) == len({union(es) for es in found}) == 3
                    assert max(len(x & y) for x, y in combinations(found, 2)) > 1
                else:
                    row = union(choice)
                    assert row in local and degrees(local)[8] >= 4
                    for x in row:
                        assert degrees(local)[x] == 2 and any({8, x} <= e for e in local)
    assert counts == {2: 140, 3: 430}
    assert failures == {(1, ("38", "57", "69")), (1, ("39", "56", "78")),
                        (2, ("38", "49", "57")), (2, ("39", "47", "58")),
                        (3, ("36", "47", "59")), (3, ("39", "45", "67")),
                        (3, ("3", "5", "7")), (3, ("4", "6", "9"))}
    print("cubic", dict(counts), sorted(failures))


def overlaps():
    canonical = system("016 038 057 127 148 236 347 456")
    exposed = {2, 5, 8}
    assert circuit(canonical) and linear(canonical)
    canonical_points = union(canonical)
    assert {x for x, v in degrees(canonical).items() if v == 2} == exposed
    variants = {rename(canonical, dict(zip(sorted(exposed) + sorted(canonical_points-exposed), p + q)))
                for p in permutations(range(3)) for q in permutations(range(3, 9))}
    for required in subsets(exposed):
        for edges in (canonical, canonical - system("038")):
            assert min(len(A) for A in subsets(canonical_points)
                       if required <= A and hits(A, edges)) == [3, 3, 4, 5][len(required)]

    # Glue by number of common vertices, without designating T.
    for left, right in ((F, F), (F, Q), (Q, Q)):
        counts = Counter()
        rooted = set()
        first, second = union(left), union(right)
        for k in range(4, min(len(first), len(second)) + 1):
            for domain in subsets(second, k):
                overlap = [e for e in right if e <= domain]
                if len(overlap) < k - 3:
                    continue
                fresh = dict(zip(second-domain, range(8, 16)))
                for p in permutations(first, k):
                    identify = dict(zip(domain, p))
                    if sum(frozenset(map(identify.get, e)) in left for e in overlap) != k-3:
                        continue
                    other = rename(right, {**fresh, **identify})
                    H = left | other
                    if not linear(H):
                        continue
                    d = degrees(H)
                    if max(d.values()) > 4 or not circuit(H):
                        continue
                    counts["circuit"] += 1
                    obstructions = [es for es in subsets(H, 5, 6) if kind(es)]
                    common = set.intersection(*map(set, obstructions))
                    core = set.intersection(*map(lambda es: set(union(es)), obstructions))
                    if not common or any(d[x] > 3 for x in core):
                        continue
                    counts["survives"] += 1
                    root = frozenset([0, 1, 6])
                    if root <= domain and frozenset(identify[x] for x in root) == root and root in common:
                        rooted.add(H)
                    assert [kind(es) for es in obstructions] == ["Q"]*3
                    assert len(core) == 6 and all(d[x] == 3 for x in core)
                    assert len(d) == 9 and all(d[x] == 2 for x in d.keys()-core)
                    mapping = dict(zip(sorted(d.keys()-core) + sorted(core), range(9)))
                    assert rename(H, mapping) in variants
        assert bool(counts["survives"]) == (left == right == Q)
        assert rooted == ({canonical} if left == right == Q else set())
        print("glue", kind(left), kind(right), dict(counts), "anchored", len(rooted))


def partitions():
    # Restricted growth strings for indexed set partitions.
    rim = set(range(6))
    Q_points = union(Q)
    families = set()
    for word in product(*(range(i+1) for i in range(6))):
        if any(word[i] > max(word[:i])+1 for i in range(1, 6)):
            continue
        if any(word[i] == word[i-1] for i in range(6)):
            continue
        groups = frozenset(frozenset(j for j in rim if word[j] == label)
                           for label in set(word))
        families.add(groups)
    representatives = set()
    for L in families:
        if not any(rename(L, {x: (a*x+b) % 6 for x in rim}) in representatives
                   for a in (-1, 1) for b in rim):
            representatives.add(L)
    assert len(representatives) == 12
    passed = []
    for L in families:
        offers = [e for e in L if len(e) < 3]
        # For every internal selection and every support met on the outside,
        # compute the uncovered obligations. A one-edge saving has exactly one.
        choices = {}
        for S in subsets(offers):
            by_misses = {}
            for A in subsets(Q_points):
                missing = frozenset(e for e in Q | L if e not in S and A.isdisjoint(e))
                if len(missing) <= 1:
                    key = next(iter(missing), None)
                    by_misses.setdefault(key, []).append(A)
            choices[S] = by_misses
        cost = {S: min(map(len, tab[None])) for S, tab in choices.items()}
        for k in range(3, cost[frozenset()] + 1):
            triples = set(subsets(Q_points, 3))
            need = {(e, x) for e in Q | L for x in rim - e}
            for S, table in choices.items():
                inside_budget = min(k, cost[S])
                for e, covers in table.items():
                    for A in covers:
                        if len(A) == inside_budget - (e is not None):
                            if e is None:
                                triples.difference_update(subsets(A, 3))
                            else:
                                need.difference_update((e, x) for x in A)
            if not triples and not need:
                passed.append((sorted("".join(map(str, sorted(e))) for e in L), k))
    assert {tuple(x) for x, k in passed} == {tuple("012345"), ("024", "135")}
    print("partitions", len(families), "orbits", len(representatives), "passed", sorted(passed))


def merger():
    rim = set(range(6))
    new = system("012 745")
    old_covers = [S for S in subsets(union(F)) if hits(S, F)]
    new_covers = [A for A in subsets(union(new)) if hits(A, new)]
    slack = Counter()
    for C in subsets(rim):
        after = {0 if x == 3 else x for x in C}
        base = min(len(S) for S in old_covers if C <= S)
        changed = min(len(A) for A in new_covers if after <= A)
        assert changed == max(1, len(after & {0, 1, 2})) + max(1, len(after & {4, 5}))
        assert base <= changed + 1, C
        slack[changed + 1 - base] += 1
    print("merger slack", dict(slack))
    # Additional local attacks on the multiple double-arm deductions.
    for left, right, private, costs in (("03", "12", "45", ("025", "134")),
                                         ("03", "25", "14", ("124", "134")),
                                         ("03", "25", "14", ("124", "134", "025"))):
        arms = system(f"{left} {right} " + (private if len(costs) == 3 else " ".join(private)))
        exceptional = set()
        for S in system(" ".join(costs)):
            assert S in old_covers
            missing, = (e for e in arms if e.isdisjoint(S))
            exceptional.add(missing)
        assert exceptional == (arms if len(costs) == 3 else system("4 5" if right == "12" else "03 25"))
    assert min(len(S) for S in old_covers if {0, 1, 2} <= S) == 4
    assert not any(len(S) == 3 and 4 in S and hits(S, system("03 25")) for S in old_covers)


def profiles():
    # Overestimate the feasible piece inventories of Lemma 7. P is rounded
    # up to zero if negative. Counts only use slot, value and position bounds.
    scenarios = {
        (4, 0, 0, 3): {(3, 1)},
        (3, 0, 1, 3): {(3,)},
        (3, 2, 0, 3): {(4, 2), (3, 3)},
        (3, 1, 0, 3): {(4,), (3, 1)},
        (5, 0, 0, 2): {(3, 2), (3, 1, 1)},
    }
    for (d, j, f, value), expected in scenarios.items():
        slots = d+j-1
        positions = 2*d+3*j
        required = value+2*(d+j)-7+f
        outcomes = set()

        def visit(left, room, items):
            if sum(x[0] for x in items) >= required:
                if left or all(v < 2 or c == 2 or i > 5 + (slots <= 3)
                               for v, c, i in items):
                    outcomes.add(tuple(sorted((x[0] for x in items), reverse=True)))
            for c in range(1, min(2, left)+1):
                for i in range(c+1, room+1):
                    for v in range(1+(2*i+3*c)//6):
                        if v >= 2 and c == 1 and i < 5:
                            continue
                        visit(left-c, room-i, items + [(v, c, i)])
        visit(slots, positions, [])
        assert outcomes == expected, (d, j, f, outcomes)
        print("profile", (d, j, f, value), sorted(outcomes))


if __name__ == "__main__":
    profiles()
    middle_checks()
    sharpness()
    two_blocks(block_tests())
    cubic_patterns()
    overlaps()
    partitions()
    merger()
