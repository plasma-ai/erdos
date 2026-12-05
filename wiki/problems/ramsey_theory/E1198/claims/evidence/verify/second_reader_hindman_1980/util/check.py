"""Independent exact checks for the derivation in the entry put to the reader."""


def product(values):
    result = 1
    for value in values:
        result *= value
    return result


def colour(x):
    """Evaluate both unions in Hindman's Definition 2.3(j)."""
    assert x > 0
    a = x.bit_length() - 1
    high = 1 << a
    assert high <= x < 2 * high
    d = (x & -x).bit_length() - 1
    assert x % (1 << d) == 0 and x % (2 << d) != 0

    gap = 2 * high - x
    c = (gap - 1).bit_length() - 1
    # Double the bounds so c = -1 is handled using integers.
    assert (1 << (c + 1)) < 2 * gap <= (1 << (c + 2))
    B0, B1 = a - c <= d, a - c > d

    A0 = x == high
    C0 = C1 = False
    if not A0:
        b = (x - high).bit_length() - 1
        assert high + (1 << b) <= x < high + (2 << b)
        C0, C1 = a - b <= d, a - b > d

    square, threshold = x * x, 2 * high * high
    assert square != threshold
    A1 = not A0 and a % 2 == 1 and square < threshold
    A2 = not A0 and a % 2 == 1 and square > threshold
    A3 = not A0 and a % 2 == 0 and square < threshold
    A4 = not A0 and a % 2 == 0 and square > threshold
    assert sum((A0, A1, A2, A3, A4)) == 1
    even, odd = x % 2 == 0, x % 2 == 1
    J0 = A1 or (A2 and B1 and even) or (A3 and C1 and even) or A4
    J1 = A0 or (A2 and B0) or (A2 and B1 and odd) or (A3 and C1 and odd) or (A3 and C0)
    assert J0 != J1
    return int(J1)


def check_partition():
    counts = [0, 0]
    for x in range(1, 2**18 + 1):
        counts[colour(x)] += 1
    for a in (31, 127, 512, 2048, 4095):
        high = 1 << a
        threshold = 2 * high * high
        lo, hi = high, 2 * high
        while hi - lo > 1:
            mid = (lo + hi) // 2
            if mid * mid < threshold:
                lo = mid
            else:
                hi = mid
        assert lo * lo < threshold < hi * hi
        for x in (high - 1, high, high + 1, lo, hi, 2 * high - 1, 2 * high):
            colour(x)
    assert (colour(1), colour(6), colour(20)) == (1, 0, 1)
    print("Partition on [1, 2^18], counts in J0 and J1:", *counts)


def expression_shapes(n):
    """Partition any chosen subset of n positions into unordered nonempty blocks."""
    shapes = [()]
    for position in range(n):
        bit = 1 << position
        extended = []
        for shape in shapes:
            extended.append(shape)             # leave this position unused
            extended.append(shape + (bit,))    # start its own block
            for j, block in enumerate(shape):  # insert it into an existing block
                extended.append(shape[:j] + (block | bit,) + shape[j + 1:])
        shapes = extended
    return [s for s in shapes if len(s) >= 2 or (len(s) == 1 and s[0].bit_count() >= 2)]


def expression_values(seq, shapes):
    products = [1]
    for x in seq:
        products += [p * x for p in products]
    return {sum(products[block] for block in shape) for shape in shapes}


def make_blocks(seq):
    assert all(left < right for left, right in zip(seq, seq[1:]))
    blocks = [x * y for x, y in zip(seq[1::2], seq[2::2])]
    assert len(blocks) == (len(seq) - 1) // 2
    for i, value in enumerate(blocks, start=1):
        assert 0 < seq[2 * i - 1] < seq[2 * i]
        assert value == seq[2 * i - 1] * seq[2 * i]
    for i in range(1, len(blocks)):
        intermediate = seq[2 * i + 1] * seq[2 * i]
        assert blocks[i - 1] < intermediate < blocks[i]
    assert len(set(blocks)) == len(blocks)
    return blocks


def check_product(seq, blocks, selected):
    positions = [s for i in selected for s in (2 * i, 2 * i + 1)]
    assert len(set(positions)) == 2 * len(selected) >= 2
    assert min(positions) >= 2 and max(positions) <= len(seq)
    value = product(blocks[i - 1] for i in selected)
    assert value == product(seq[s - 1] for s in positions)
    return value


def check_pair_sum(seq, blocks, i, j):
    left, right = (2 * i, 2 * i + 1), (2 * j, 2 * j + 1)
    assert max(left) < min(right) and len(set(left + right)) == 4
    assert 2 <= min(left) and max(right) <= len(seq)
    value = blocks[i - 1] + blocks[j - 1]
    assert value == sum(product(seq[s - 1] for s in pair) for pair in (left, right))
    return value


def check_all_selections(seq, admissible=None):
    blocks = make_blocks(seq)
    r = len(blocks)
    products = pairs = 0
    for mask in range(1, 1 << r):
        selected = [i for i in range(1, r + 1) if mask & (1 << (i - 1))]
        value = check_product(seq, blocks, selected)
        if admissible is not None:
            assert value in admissible
        products += 1
    for i in range(1, r + 1):
        for j in range(i + 1, r + 1):
            value = check_pair_sum(seq, blocks, i, j)
            if admissible is not None:
                assert value in admissible
            pairs += 1
    assert products == 2**r - 1 and pairs == r * (r - 1) // 2
    return products, pairs


def check_short_sequences():
    shapes = [expression_shapes(n) for n in range(8)]
    sequences = expressions = products = pairs = 0
    for mask in range(1, 1 << 11):
        n = mask.bit_count()
        if n > 7:
            continue
        seq = tuple(x for x in range(11) if mask & (1 << x))
        values = expression_values(seq, shapes[n])
        product_count, pair_count = check_all_selections(seq, values)
        sequences += 1
        expressions += len(shapes[n])
        products += product_count
        pairs += pair_count
    print("Small sequences, expression evaluations, product checks, sum checks:",
          sequences, expressions, products, pairs)
    assert 2 * 3 == 6 and 6 in expression_values(tuple(range(1, 8)), shapes[7])
    for seq, t in (((1, 2), 1), ((3, 6), 0)):
        assert {colour(v) for v in expression_values(seq, shapes[len(seq)])} == {t}
    assert colour(3) == 1
    for colour_of_zero in (0, 1):
        seq = tuple(range(7))
        values = expression_values(seq, shapes[7])
        assert 0 in values
        assert {colour(v) if v else colour_of_zero for v in values} == {0, 1}
        assert {colour(v) for v in make_blocks(seq)} == {0, 1}


def check_large_sequences():
    seq = tuple(s**3 + s + 1 for s in range(1, 38))
    products, pairs = check_all_selections(seq)
    print("18 blocks, product checks and sum checks:", products, pairs)

    # a_s = s - 1 gives a_1 = 0 and a_2 = 1.
    seq = tuple(range(8193))
    blocks = make_blocks(seq)
    full = check_product(seq, blocks, range(1, 4097))
    assert full == product(range(1, 8193))
    for selected in ((4096,), (1, 4096), (2, 17, 513, 4095)):
        check_product(seq, blocks, selected)
    for i, j in ((1, 2), (1, 4096), (4095, 4096)):
        check_pair_sum(seq, blocks, i, j)
    print("4096 blocks, bit length of the product of all blocks:", full.bit_length())


if __name__ == "__main__":
    check_partition()
    check_short_sequences()
    check_large_sequences()
