"""Exact check of the frozen quarter packet. Read all numerical inputs as text."""

from argparse import ArgumentParser
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from pathlib import Path
import re


HERE = Path(__file__).resolve().parents[3] / 'assets' / 'quarter'
V = range(29)


def check(ok, message):
    if not ok:
        raise ValueError(message)


# Complex field with t = eta, u = i sqrt(3), s = sqrt(5).
# The monomials t^i u^j s^k have i < 4, j,k < 2.
class Poly(dict):
    def __init__(self, value):
        if isinstance(value, dict):
            super().__init__((key, x) for key, x in value.items() if x)
        else:
            super().__init__({(0, 0, 0): Q(value)} if value else {})

    def __add__(self, other):
        terms = Counter(self)
        terms.update(Poly(other))
        return Poly(terms)

    __radd__ = __add__

    def __mul__(self, other):
        terms = Counter()
        for ((a, b, c), x), ((d, e, f), y) in product(self.items(), Poly(other).items()):
            i, j, k = a + d, b + e, c + f
            z = x * y * (-3)**(j // 2) * 5**(k // 2)
            j, k = j % 2, k % 2
            # t^4 = 527 - 415 t^2 / 4
            while i >= 4:
                terms[i - 4, j, k] += 527 * z
                z *= Q(-415, 4)
                i -= 2
            terms[i, j, k] += z
        return Poly(terms)

    __rmul__ = __mul__

    def __sub__(self, other):
        return self + (-1) * other

    def __truediv__(self, n):
        return self * Q(1, n)

    def conjugate(self):
        return Poly({(i, j, k): (-1)**(i + j) * x for (i, j, k), x in self.items()})


def graph():
    t, u, s = (Poly({index: Q(1)}) for index in [(1, 0, 0), (0, 1, 0), (0, 0, 1)])
    r = (-8*t*t - 415) / 79
    w = (1 + u) / 2
    z = (5 + r*u / 3) / 6
    wz = w*z
    p = 3 + Q(17, 8)*w - Q(7, 8)*z + 2*wz + s*(Q(-1, 4) + w/8 - z/8 + wz/4)
    q = Q(11, 4) + Q(13, 8)*w - z/8 + 2*wz + (t/8)*(z + wz - w)

    # Use the [17] table to generate the vertices. Check the supplied vtx separately.
    source = (HERE / 'subject.md').read_text(encoding='utf-8')
    table = source.split(r'\begin{pmatrix}')[1].split(r'\end{pmatrix}')[0]
    rows = [list(map(int, line.split('&'))) for line in table.strip().split(r'\\')]
    check(len(rows) == 4 and all(len(row) == 27 for row in rows), 'Moser table')
    base = [a + b*w + c*z + d*wz for a, b, c, d in zip(*rows)]
    vtx = (HERE / 'data/G29Vertices.lean.txt').read_text(encoding='utf-8')
    vector = vtx.partition('noncomputable def vtx :')[2].partition(']')[0]
    raw = [re.findall(r'-?[0-9]+(?:/[0-9]+)?', line)
           for line in vector.splitlines() if 'baseVert' in line]
    for i, (point, values) in enumerate(zip(base, raw, strict=True), 1):
        a, b, c, d = map(Q, values)
        check(point == a + b*r + c*u + d*u*r/3, f'base vertex {i}')

    coordinates = [p, q, *base]
    groups = defaultdict(list)
    distance = [[0]*29 for _ in V]
    for i, j in combinations(V, 2):
        h = coordinates[i] - coordinates[j]
        norm = h*h.conjugate()
        check(norm, f'duplicate vertex {i} {j}')
        groups[tuple(sorted(norm.items()))].append((i, j))
    unit = tuple(Poly(1).items())
    for label, key in enumerate([unit] + [key for key in groups if key != unit], 1):
        for i, j in groups[key]:
            distance[i][j] = distance[j][i] = label

    edges = groups[unit]
    check(len(edges) == 51 and [e for e in edges if e[0] < 2] == [(0, 4), (1, 4)],
          'unit distances')
    repeated = [pairs for key, pairs in groups.items()
                if key != unit and len(pairs) > 1 and pairs[0][0] < 2]
    check(repeated == [[(0, 12), (7, 14), (9, 19), (22, 27)], [(1, 25), (4, 7)]],
          'new equal distances')
    print('Distance classes', len(groups), 'edges', len(edges), 'new repetitions', repeated)
    triangles = Counter(tuple(sorted(distance[i][j] for i, j in combinations(triple, 2)))
                        for triple in combinations(V, 3))
    for triple in combinations(V, 3):
        if triple[0] < 2:
            key = tuple(sorted(distance[i][j] for i, j in combinations(triple, 2)))
            check(triangles[key] == 1, f'repeated triangle {triple}')
    return distance, edges


def independent_sets(edges):
    left, right = range(14), range(14, 29)
    internal = [2**a + 2**b for a, b in edges if b in left]
    external = [2**a + 2**b for a, b in edges if a in right]
    cross = [(a, b) for a, b in edges if a in left and b in right]
    lows = [m for m in range(2**14) if all(m & e != e for e in internal)]
    highs = [m for m in range(0, 2**29, 2**14) if all(m & e != e for e in external)]
    for a in lows:
        bad = 0
        for i, j in cross:
            if a & 2**i:
                bad |= 2**j
        for b in highs:
            if not b & bad:
                yield a + b


def read_rows(mode):
    text = (HERE / 'data/CertificateData.lean.txt').read_text(encoding='utf-8')
    arrays = {}
    for name in ('congLStr', 'congRStr', 'yStr', 'amatStr', 'bmatStr'):
        head = f'def {name} : String := '
        field, = [line[len(head):] for line in text.splitlines() if line.startswith(head)]
        check(field[0] == field[-1] == '"', name)
        arrays[name] = list(map(int, field[1:-1].split()))
    constants = []
    for name in ('certNum', 'certDen'):
        head = f'def {name} : Int := '
        value, = [int(line[len(head):]) for line in text.splitlines() if line.startswith(head)]
        constants.append(value)
    n, d = constants
    check(d > 0 and Q(n, d) > Q(40007, 10000), 'objective threshold')
    if mode == 'mask':
        arrays['congLStr'][0] = 0

    def blocks(values):
        it = iter(values)
        return zip(*([it]*12), strict=True)

    rows = list(zip(arrays['congLStr'], arrays['congRStr'], arrays['yStr'],
                    blocks(arrays['amatStr']), blocks(arrays['bmatStr']), strict=True))
    check(len(rows) == 16859, 'dual rows')
    return n, d, rows


def verify_rows(rows, distance, independent, mode):
    components = {}

    def root(mask):
        while mask in components:
            mask = components[mask]
        return mask

    def positions(mask):
        return {v for v in V if 2**v & mask}

    for i, (left, right, _, a, b) in enumerate(rows):
        check(left in independent and right in independent, f'dependent row {i}')
        check(positions(left) == set(a) and positions(right) == set(b), f'row masks {i}')
        pairs = set(zip(a, b))
        check(len(pairs) == len(set(a)) == len(set(b)), f'padding {i}')
        if mode == 'map' and len(pairs) == 3:
            # Preserve both masks and cardinalities, spoil the bijection's metric.
            (x, u), (y, v), (z, w) = sorted(pairs)
            if distance[x][z] != distance[y][z]:
                pairs = {(x, v), (y, u), (z, w)}
        for (x, u), (y, v) in combinations(pairs, 2):
            check(distance[x][y] == distance[u][v], f'nonisometry {i}')
        l, r = root(left), root(right)
        check(l != r, f'redundant comparison {i}')
        components[l] = r

    # Enumerate all independent partial isometries, taking the source
    # vertices in increasing order. Skip only branches forced to stay equal.
    counts = Counter()

    def extend(left, right, options):
        if left != right:
            check(root(left) == root(right), f'missing comparison {left} {right}')
            counts[left.bit_count()] += 1
        elif all(i == j for i, j in options):
            return
        for x, y in options:
            allowed = [(a, b) for a, b in options if a > x and distance[a][x] > 1
                       and distance[a][x] == distance[b][y]]
            extend(left + 2**x, right + 2**y, allowed)

    extend(0, 0, list(product(V, V)))
    print('Comparisons', len(components), 'directed maps with different supports', sorted(counts.items()))


def check_slacks(n, d, rows, zeta):
    check(Q(n, d) > Q(40007, 10000), 'test objective below threshold')
    for left, right, y, _, _ in rows:
        zeta[left] += y
        zeta[right] -= y
    for i in reversed(V):
        bit = 2**i
        for mask in zeta:
            if bit & mask:
                zeta[mask] += zeta[mask - bit]

    def direct(mask):
        return d - n*(mask % 2) + sum(y*((mask & a == a) - (mask & b == b))
                                     for a, b, y, _, _ in rows)

    for mask in zeta:
        zeta[mask] += d - n*(mask % 2)
    least = min((slack, mask) for mask, slack in zeta.items())
    at_p = min((slack, mask) for mask, slack in zeta.items() if mask % 2)
    for mask in [0, 1, least[1], at_p[1]]:
        check(zeta[mask] == direct(mask), f'direct slack {mask}')
        print('Mask', mask, 'signed row sum', zeta[mask] - d + n*(mask % 2))
    print('Objective', Q(n, d), 'excess', Q(n, d) - Q(40007, 10000),
          'min', least, 'at p', at_p, 'zeros', sum(s == 0 for s in zeta.values()))
    check(least[0] >= 0, f'failed constraint {least}')


if __name__ == '__main__':
    parser = ArgumentParser()
    parser.add_argument('--mode', choices=['mask', 'map'], default=None)
    parser.add_argument('--raise-by', type=int, default=0)
    args = parser.parse_args()
    distance, edges = graph()
    zeta = dict.fromkeys(independent_sets(edges), 0)
    print('Independent sets by size', sorted(Counter(m.bit_count() for m in zeta).items()))
    check(len(zeta) == 498168, 'atom count')
    n, d, rows = read_rows(args.mode)
    verify_rows(rows, distance, zeta, args.mode)
    check_slacks(n + args.raise_by, d, rows, zeta)
