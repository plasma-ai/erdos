"""Independent finite checks for the classification draft, Theorem 1.

Use python3 -IBS verify592.py /path/to/clocks.cert
"""
import sys
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import product

if not __debug__:
    raise RuntimeError("Assertions required")

# DFA rows store transitions, then a Boolean. All live states are
# nonnegative, the very last row is a rejecting sink indexed by -1.
def shrink(rows):
    # Start with acceptance, refine until the number of classes stabilizes.
    # The all-rejecting class, which includes the sink, is discarded last.
    width = len(rows[0]) - 1
    rows.append((-1,) * width + (False,))
    classes = [int(r[-1]) for r in rows]
    size = 1 + max(classes)
    while True:
        blocks = {}
        updated = []
        for i, r in enumerate(rows):
            if width == 3:
                k = classes[i], classes[r[0]], classes[r[1]], classes[r[2]]
            else:
                k = classes[i], classes[r[0]], classes[r[1]], classes[r[2]], classes[r[3]]
            updated.append(blocks.setdefault(k, len(blocks)))
        classes = updated
        if len(blocks) == size:
            break
        size = len(blocks)
    dead = classes[-1]
    out = [None] * size
    if classes[0] != dead:
        def new(i):
            return -1 if i == dead else i - (i > dead)
        for i, r in enumerate(rows):
            if classes[i] != dead:
                out[new(classes[i])] = tuple(new(classes[x]) for x in r[:-1]) + r[-1:]
    else:
        out = [None]
    out[-1] = (-1,) * width + (False,)
    return tuple(out)


def explore(seed, edges):
    todo = [seed]
    seen = {seed: 0, None: -1}
    rows = []
    for node in todo:
        row = []
        moves, final = edges(node)
        for dst in moves:
            if dst not in seen:
                seen[dst] = len(todo)
                todo.append(dst)
            row.append(seen[dst])
        rows.append(tuple(row) + (final,))
    return shrink(rows)


def combine(a, b, remove=False):
    assert len(a[0]) == len(b[0])
    def step(node):
        p, q = node
        s, t = a[p], b[q]
        return ([(x, y) if x >= 0 and (remove or y >= 0) else None
                 for x, y in zip(s[:-1], t[:-1])], s[-1] and t[-1] != remove)
    return explore((0, 0), step)


odd = shrink([(1, 1, 1, False), (0, 0, 0, True)])


def empty(a):
    if len(a) != 1:
        # A shortest surviving string is evidence against coverage.
        paths = {0: ""}
        queue = [0]
        for u in queue:
            assert not a[u][-1], ("uncovered", paths[u])
            for c, v in enumerate(a[u][:-1]):
                if v >= 0 and v not in paths:
                    paths[v] = paths[u] + "012|"[c]
                    queue.append(v)
        raise AssertionError("Untrimmed DFA")


def reverse(a):
    before = [[set() for _ in range(3)] for _ in a]
    for i, row in enumerate(a[:-1]):
        for c, j in enumerate(row[:3]):
            if j >= 0:
                before[j][c].add(i)
    def step(states):
        return [frozenset.union(frozenset(), *(before[s][c] for s in states)) or None
                for c in range(3)], 0 in states
    return explore(frozenset(i for i, r in enumerate(a) if r[-1]), step)


def annotate(a):
    # Prove validity on the original alphabet before recoding into 4 symbols.
    queue = [(0, False, 0, 0)]
    seen = set(queue)
    for i, pending, bars, parity in queue:
        if a[i][-1]:
            assert not pending and bars == 3 and parity
        for c, j in enumerate(a[i][:3]):
            if j < 0:
                continue
            if pending:
                assert c != 2
                dest = (j, False, bars + c, parity ^ (1 - c))
            else:
                dest = (j, c == 2, bars, parity ^ (c != 2))
            assert dest[2] <= 3
            if dest not in seen:
                queue.append(dest)
                seen.add(dest)
    return recode(a)


def recode(a):
    def step(i):
        p, q, s, final = a[i]
        return [v if v >= 0 else None for v in (p, q, a[s][0], a[s][1])], final
    return explore(0, step)


def erase(a):
    def closure(nodes):
        reach = set()
        for u in nodes:
            while u >= 0 and u not in reach:
                reach.add(u)
                u = a[u][3]
        return frozenset(reach) or None
    def step(states):
        return ([closure(a[s][c] for s in states) for c in range(3)],
                any(a[s][-1] for s in states))
    return explore(closure([0]) or frozenset(), step)


# A reader is a concatenation of fixed symbols and alternating interiors.
# Each block has its own small automaton. Carry the set of all simultaneous
# parses, dropping through a finished block even before reading a symbol.
pairs = ("AB", "AC", "BC")


def split_guide(word, side):
    assert len(word) % 3 == 0 and len(word) >= 6 and set(word) <= set("0123")
    if side != "R":
        assert word.startswith("033")
    if side != "L":
        assert word.endswith("033")
    caps = [dict(zip(pairs[int(word[i])], map(int, word[i+1:i+3])))
            for i in range(0, len(word), 3)]
    joints = []
    for u, v in zip(caps, caps[1:]):
        letter, = set(u) & set(v)
        joints.append((letter, min(u[letter], v[letter], 2)))
    def endpoint(u, free):
        if not free:
            return [("A", 0)]
        return [(x, h) for x in u for h in range(min(2, u[x]) + 1)]
    for first, last in product(endpoint(caps[0], side == "R"), endpoint(caps[-1], side == "L")):
        ports = [first] + joints + [last]
        outputs = []
        for pair in pairs:
            sequence = []
            for i, d in enumerate(caps):
                if "".join(d) != pair:
                    x, = set(d).intersection(pair)
                    sequence.append(d[x])
                    continue
                (a, h), (b, k) = ports[i:i+2]
                if i == 0:
                    sequence.append(h)
                # Encode the literal obligations by two bits.
                todo = sum(1 << j for j, x in enumerate(pair)
                           if d[x] < 3 and (x, d[x]) not in ((a, h), (b, k)))
                sequence.append((tuple(d.values()), 1 - pair.index(a), pair.index(b), todo))
                if i == len(caps)-1:
                    sequence.append(k)
            outputs.append(tuple(sequence))
        yield tuple(outputs)


@lru_cache(maxsize=8192)
def reader(alternatives, side, cut, flexible):
    # Compile the individual block automata into an epsilon NFA.
    # 0 is the one accepting state. Transition labels 0..2 are literals,
    # 3 is a guard and accepts some legal actual height.
    edges = [(0, 0, 0, 0)]
    starts = 0
    for sequence in alternatives:
        tail = 1
        for block in sequence[::-1]:
            if type(block) is int:
                edges.append(tuple(tail if c == block or c == 3 else 0 for c in range(4)))
                tail = 1 << (len(edges)-1)
                continue
            caps, initial, stop, missing = block
            offset = len(edges)
            def enter(x, m):
                return (1 << (offset + 4*x + m)) | (tail if x == stop and not m else 0)
            for x, m in product(range(2), range(4)):
                lim = caps[x]
                moves = []
                for c in (0, 1, 2, min(lim, 2)):
                    moves.append(enter(1-x, m & ~(1 << x) if c == lim else m) if c <= lim else 0)
                edges.append(tuple(moves))
            tail = enter(initial, missing)
        starts |= tail

    def advance(bits, c):
        out = 0
        while bits:
            bit = bits & -bits
            bits -= bit
            out |= edges[bit.bit_length()-1][c]
        return out

    def pad(s):
        return advance(advance(s, 3), 3)
    if side != "R":
        starts = pad(starts)
    if side == "W":
        return explore(starts, lambda s: ([advance(s, c) or None for c in range(3)],
                                          bool(pad(s) & 1)))

    # A nonnegative bar counter means the cut is still ahead.
    # On the left, after the cut the state is the minimum acceptable
    # subsequent digit. On the right, before it, remember the last digit.
    def step(node):
        n, s = node
        if side == "R":
            if n >= 0:
                if n:
                    bar = n-1, s
                else:
                    init = starts
                    if flexible:
                        for c in range(s+1):
                            init |= advance(starts, c)
                    bar = -1, init
                return [(n, c) for c in range(3)] + [bar], False
            return ([(-1, advance(s, c)) for c in range(3)] + [node], bool(pad(s) & 1))
        if n >= 0:
            if n:
                bar = n-1, s
            elif s & 1:
                bar = -1, 0
            elif flexible:
                bar = next(((-1, c) for c in range(3) if advance(s, c) & 1), None)
            else:
                bar = None
            return [(n, advance(s, c)) for c in range(3)] + [bar], False
        return [(-1, 0) if c >= s else None for c in range(3)] + [node], True
    return explore((cut, 2 if side == "R" else starts), step)


def restrict(a, word, side="W", order="XYZ", controls="---"):
    parses = list(split_guide(word, side))
    for i, alternatives in enumerate(zip(*parses)):
        single = reader(tuple(sorted(set(alternatives))), side,
                        order.index("XYZ"[i]), controls[i] == side)
        a = combine(a, single)
    return a


def table(fields):
    n, *rest = map(int, fields)
    assert 0 < n and len(rest) == 4*n
    rows = [tuple(rest[i:i+4]) for i in range(0, len(rest), 4)]
    for row in rows:
        assert row[-1] in (0, 1) and min(row[:3]) >= 0 and max(row[:3]) < n
    return shrink(rows)


def clocks(filename):
    libraries = {}
    active = None
    stack = []
    domain = pending = odd
    counts = Counter()
    peak = 0
    with open(filename, encoding="ascii") as stream:
        for n, line in enumerate(stream, 1):
            op, *args = line.split()
            counts[op] += 1
            if op == "u":
                assert active is None and not stack and domain == pending == odd
                active, order, controls, side = args[:4]
                assert active not in libraries and sorted(order) == list("XYZ")
                assert len(controls) == 3 and set(controls) <= set("LR") and side in ("L", "R")
                domain = pending = annotate(table(args[4:]))
                local_cost = 0
            elif op == "U":
                assert active and not stack and not args
                empty(pending)
                libraries[active] = domain, order, controls, ("L" if side == "R" else "R"), local_cost
                active = None
                domain = pending = odd
            elif op in ("<", "~"):
                t = table(args)
                if active:
                    assert op == "<"
                    t = recode(t)
                stack.append((domain, pending, t, op))
                if op == "~":
                    empty(combine(t, odd, True))
                    domain = pending = t
                else:
                    domain = pending = combine(pending, t)
            elif op == ">":
                assert not args
                empty(pending)
                domain, old, t, how = stack.pop()
                pending = combine(old, reverse(t) if how == "~" else t, True)
            elif op == "r":
                assert not active and not args
                empty(combine(domain, reverse(domain), True))
                pending = combine(pending, reverse(pending))
            elif op == "g":
                assert args
                for word in args:
                    cost = len(word)//3
                    if active:
                        local_cost = max(local_cost, cost)
                        counts["part"] += 1
                        hit = restrict(pending, word, side, order, controls)
                    else:
                        peak = max(peak, cost)
                        counts["whole"] += 1
                        hit = restrict(pending, word)
                    pending = combine(pending, hit, True)
            else:
                assert not active and op in ("h", "j")
                name, word = args
                base, order, controls, side, extra = libraries[name]
                peak = max(peak, len(word)//3 + extra)
                hit = erase(restrict(base, word, side, order, controls))
                pending = combine(pending, reverse(hit) if op == "j" else hit, True)
            if n % 5000 == 0:
                print(n, "remaining live states", len(pending)-1, flush=True)
    assert not stack and active is None and domain == odd
    empty(pending)
    print(n, counts, "peak", peak, "empty residual")
    assert (n, len(libraries), counts["whole"], counts["part"], counts["h"] + counts["j"], peak) == (
        64948, 26, 34671, 11492, 15164, 35)


if __name__ == "__main__":
    clocks(sys.argv[1])
