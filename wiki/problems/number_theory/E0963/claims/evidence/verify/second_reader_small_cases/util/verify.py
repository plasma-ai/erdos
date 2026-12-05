"""Exact checks for the four clauses of the E0963 small-case entry."""

from itertools import combinations, product
from math import comb, isqrt


def dimension_table(values):
    """Maximum cardinality of a dissociated submask of each mask."""
    dims = bytearray(1 << len(values))

    def extend(start, mask, sums, size):
        dims[mask] = size
        for j in range(start, len(values)):
            x = values[j]
            translated = sums << x if x >= 0 else sums >> -x
            if not sums & translated:
                extend(j + 1, mask | (1 << j), sums | translated, size + 1)

    # Bit (offset + s) represents the actual signed subset sum s.
    offset = -sum(x for x in values if x < 0)
    extend(0, 0, 1 << offset, 0)
    for j in range(len(values)):
        bit = 1 << j
        for first in range(bit, len(dims), 2 * bit):
            for mask in range(first, first + bit):
                smaller = dims[mask - bit]
                if dims[mask] < smaller:
                    dims[mask] = smaller
    return dims


def all_sums(values):
    sums = [0]
    for x in values:
        sums += [s + x for s in sums]
    return sums


def direct_free(values):
    return len(set(all_sums(values))) == 1 << len(values)


def direct_dimension(values):
    for k in range(len(values), -1, -1):
        for subset in combinations(values, k):
            if direct_free(subset):
                return k, subset


def largest_by_extension(values):
    """Search a single large signed window without allocating a table of submasks."""
    best = ()
    offset = -sum(x for x in values if x < 0)

    def visit(start, chosen, sums):
        nonlocal best
        if len(chosen) > len(best):
            best = chosen
        for j in range(start, len(values)):
            if len(chosen) + len(values) - j <= len(best):
                break
            x = values[j]
            moved = sums << x if x >= 0 else sums >> -x
            if not sums & moved:
                visit(j + 1, (*chosen, x), sums | moved)

    visit(0, (), 1 << offset)
    assert direct_free(best)
    return best


def odd_mask(numbers):
    return sum(1 << ((x - 1) // 2) for x in numbers)


def pos_mask(numbers):
    return sum(1 << (x - 1) for x in numbers)


def triple_values(triple):
    p, q, r = triple
    return {abs(i * p + j * q + k * r) for i, j, k in product((-1, 1), repeat=3)}


def check_odd_window(odds, dims):
    minima = [len(odds) + 1] * (len(odds) + 1)
    counts = [0] * len(minima)
    maxima = [0] * 5
    for mask, d in enumerate(dims):
        size = mask.bit_count()
        counts[size] += 1
        minima[size] = min(minima[size], d)
        if d <= 4:
            assert 2 * size <= 1 << d
            maxima[d] = max(maxima[d], size)
        assert size < 5 or d >= 4
        assert size < 9 or d >= 5
    assert counts == [comb(len(odds), k) for k in range(len(minima))]
    print("Odd window: subsets, 5-sets/min d, 9-sets/min d, maxima at d=0..4:",
          len(dims), (counts[5], minima[5]), (counts[9], minima[9]), maxima)


def check_local_steps(odds, dims):
    # Test full signed supports independently of the dimension calculation.
    for size in range(1, 6):
        patterns = [(*s, 1) for s in product((-1, 1), repeat=size - 1)]
        for xs in combinations(odds, size):
            relations = {s for s in patterns if sum(v * x for v, x in zip(s, xs)) == 0}
            predicted = set()
            if size == 4:
                a, b, c, d = xs
                if a + b + c == d:
                    predicted.add((-1, -1, -1, 1))
                if a + d == b + c:
                    predicted.add((1, -1, -1, 1))
            assert relations == predicted

    first_two = b_branch = c_branch = 0
    for a, b, c, d, e in combinations(odds, 5):
        if dims[odd_mask((a, b, c, d))] == 4 or dims[odd_mask((a, b, c, e))] == 4:
            continue
        first_two += 1
        assert (d, e) == (b + c - a, a + b + c)
        assert c < d < e
        b_dep = dims[odd_mask((a, b, d, e))] < 4
        c_dep = dims[odd_mask((a, c, d, e))] < 4
        if b_dep:
            b_branch += 1
            assert b == 3 * a
        if c_dep:
            c_branch += 1
            assert c == 3 * a or c == a
        assert not (b_dep and c_dep)
    assert min(first_two, b_branch, c_branch) > 0

    for triple in combinations(range(1, 81), 3):
        p, q, r = triple
        small = {v for v in triple_values(triple) if v < p}
        t = abs(p + q - r)
        assert small == ({t} if t < p else set())

    values = {t: triple_values(t) for t in combinations(odds, 3)}
    extensions = replacements = 0
    for four in combinations(odds, 4):
        u, v, w, m = four
        mask = odd_mask(four)
        if dims[mask] == 4:
            candidates = set()
            for t in combinations(four, 3):
                assert len({s for s in values[t] if s < u}) <= 1
                candidates.update(values[t])
            assert len({s for s in candidates if 0 < s < u}) <= 4
            for x in odds:
                if x in four:
                    continue
                dependent = dims[mask | odd_mask((x,))] < 5
                assert dependent == (x in candidates)
                extensions += dependent
        else:
            assert abs(v + w - m) == u
            for a in odds:
                if a >= u:
                    break
                replacements += 1
                new = (a, v, w, m)
                assert dims[odd_mask(new)] == 4
                assert not any(s < a for s in values[(v, w, m)])
                small = {s for t in combinations(new, 3) for s in values[t] if 0 < s < a}
                assert len(small) <= 3
    assert min(extensions, replacements) > 0
    print("Local checks: first two quadruples dependent, b-branch, c-branch,",
          "dependent extensions, replacements, positive triples:",
          first_two, b_branch, c_branch, extensions, replacements, comb(80, 3))


def check_layers(positives, dims, odd_dims):
    by_val = {}
    for x in positives:
        power = x & -x
        by_val.setdefault(power, []).append(x)
    layers = []
    for power, xs in sorted(by_val.items()):
        full = pos_mask(xs)
        sub = full
        while sub:
            normalized = [x // power for x in xs if sub & pos_mask((x,))]
            assert dims[sub] == odd_dims[odd_mask(normalized)]
            sub = (sub - 1) & full
        layers.append(full)

    maxima = [0] * 5
    for mask, d in enumerate(dims):
        r = 0
        for layer in layers:
            part = mask & layer
            if part:
                r += 1
                assert 1 <= dims[part] <= d - r + 1
        assert r <= d
        if d <= 4:
            size = mask.bit_count()
            assert size <= (1 << d) - (1 << (d - r)) <= (1 << d) - 1
            maxima[d] = max(maxima[d], size)
    print("Positive window: subsets, maxima at d=0..4:", len(dims), maxima)


def check_signed_window(half, dims, pos_dims):
    reverse = [0] * (1 << half)
    for mask in range(len(reverse)):
        reverse[mask] = sum(1 << (half - j - 1) for j in range(half) if mask >> j & 1)
    low = len(reverse) - 1
    maxima = [0] * 5
    for mask, d in enumerate(dims):
        magnitudes = reverse[mask & low] | (mask >> (half + 1))
        size = mask.bit_count()
        assert d == pos_dims[magnitudes]
        assert size <= 2 * magnitudes.bit_count() + 1
        if d <= 4:
            assert size <= (1 << (d + 1)) - 1
            maxima[d] = max(maxima[d], size)
        if size:
            assert size.bit_length() - 1 <= d
    for p in range(1 << half):
        symmetric = (p << (half + 1)) | (1 << half) | reverse[p]
        assert symmetric.bit_count() == 2 * p.bit_count() + 1
        assert dims[symmetric] == pos_dims[p]
    print("Signed window: subsets, maxima at d=0..4:", len(dims), maxima)


def sign(x):
    return (x > 0) - (x < 0)


def quadratic_sign(a, b):
    """Sign of a + b sqrt(2), with exact integer comparisons."""
    if not a or not b or sign(a) == sign(b):
        return sign(a) or sign(b)
    return sign(a) * sign(a * a - 2 * b * b)


def check_realization():
    # Each pair denotes (a+b sqrt(2))/12. The Pell pair tests near cancellation.
    h, k = 665857, 470832
    assert h * h - 2 * k * k == 1
    xs = [(0, 0), (1, 0), (-1, 0), (0, 1), (0, -1), (1, 1),
          (1, -1), (2, 1), (h, -k), (-h, k), (h + 1, -k)]
    scale = 10**24
    root = isqrt(2 * scale * scale)
    assert root * root < 2 * scale * scale < (root + 1) ** 2
    ys = [scale * a + root * b for a, b in xs]
    assert len(set(ys)) == len(xs)
    counts = [0, 0, 0]
    for coeffs in product((-1, 0, 1), repeat=len(xs)):
        a = sum(c * x[0] for c, x in zip(coeffs, xs))
        b = sum(c * x[1] for c, x in zip(coeffs, xs))
        image = sum(c * y for c, y in zip(coeffs, ys))
        original = quadratic_sign(a, b)
        if original:
            # 1/scale bounds the coordinate error. Test the proof's half-gap margin.
            margin_a = original * scale * a - 2 * (abs(a) + abs(b))
            assert quadratic_sign(margin_a, original * scale * b) > 0
        else:
            assert (a, b) == (0, 0)
        assert sign(image) == original
        counts[original + 1] += 1
    assert sum(counts) == 3 ** len(xs)
    print("Quadratic realization: negative, zero, positive ternary sums:", counts)


def check_examples():
    # Check the dimension table against literal subset lists and test greedy maximality.
    toy = (-7, -3, -1, 0, 1, 2, 5, 9)
    dims = dimension_table(toy)
    subsets = [tuple(x for j, x in enumerate(toy) if mask >> j & 1)
               for mask in range(1 << len(toy))]
    for mask, a in enumerate(subsets):
        assert dims[mask] == direct_dimension(a)[0]
        for b in subsets:
            if not set(b) <= set(a) or not direct_free(b):
                continue
            if any(direct_free((*b, x)) for x in a if x not in b):
                continue
            span = {sum(e * x for e, x in zip(coeffs, b))
                    for coeffs in product((-1, 0, 1), repeat=len(b))}
            assert set(a) <= span and len(a) <= len(span) <= 3 ** len(b)

    for d in range(101):
        for r in range(d + 1):
            total = sum(1 << (d - i) for i in range(1, r + 1))
            assert total == (1 << d) - (1 << (d - r)) <= (1 << d) - 1
            assert 2 * ((1 << d) - 1) + 1 == (1 << (d + 1)) - 1
    for n in range(1, 129):
        a = range(-(n // 2), n - n // 2)
        floor = n.bit_length() - 1
        assert (1 << floor) <= n < (1 << (floor + 1))
        witness = tuple(-(1 << j) for j in range(floor))
        assert len(a) == n and all(x in a for x in witness)
        assert len(set(all_sums(witness))) == 1 << floor
    for d in range(5):
        for n in range(1, (1 << (d + 1))):
            assert n.bit_length() - 1 <= d
    assert [n.bit_length() - 1 for n in (1, 31, 32, 63, 64)] == [0, 4, 5, 5, 6]
    assert direct_free(tuple(3**j for j in range(9)))
    assert 81 > 3 + 9 + 27
    assert 4 * 6 < 32 < 8 * 6 and 3 < 2**2 and 3**3 < 32 < 3**4

    # Separate widely spaced valuation layers, using ordinary subset-sum lists.
    powers = (0, 2, 37, 201, 1024)
    scaled = ((1, 3, 5, 7), (3, 9), (1, 5, 9), (5,), (3, 7))
    layers = [tuple(x << k for x in t) for k, t in zip(powers, scaled)]
    xs = sum(layers, ())
    dimension, _ = direct_dimension(xs)
    for i, layer in enumerate(layers):
        local, witness = direct_dimension(layer)
        assert local == direct_dimension(scaled[i])[0] <= dimension - i
        for earlier in product(*layers[:i]):
            assert direct_free((*earlier, *witness))
    assert len(layers) <= dimension

    example = (*range(1, 11), 12, 13, 15)
    d, witness = direct_dimension(example)
    failures = sum(not direct_free(t) for t in combinations(example, 5))
    assert d == 4 and failures == comb(13, 5) == 1287
    interval = direct_dimension(tuple(range(1, 14)))
    assert interval[0] == 5
    print("BAKKAOUI: dimension, witness, dependent 5-sets:", d, witness, failures)
    print("Interval [1,13]: dimension, witness:", *interval)
    print("Centered intervals 1..128: all witnesses passed; wide-layer dimension:", dimension)
    for n in (32, 63, 64):
        witness = largest_by_extension(tuple(range(-(n // 2), n - n // 2)))
        assert len(witness) >= n.bit_length() - 1
        print(f"Centered {n}-set: exact dimension {len(witness)}, witness {witness}")


def main():
    odds = tuple(range(1, 44, 2))
    positives = tuple(range(1, 21))
    half = 10
    odd_dims = dimension_table(odds)
    check_odd_window(odds, odd_dims)
    check_local_steps(odds, odd_dims)
    pos_dims = dimension_table(positives)
    check_layers(positives, pos_dims, odd_dims)
    signed_dims = dimension_table(tuple(range(-half, half + 1)))
    check_signed_window(half, signed_dims, pos_dims)
    check_realization()
    check_examples()


if __name__ == "__main__":
    main()
