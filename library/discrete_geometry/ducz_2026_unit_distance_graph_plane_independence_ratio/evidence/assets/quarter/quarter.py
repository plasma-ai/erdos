"""Offline check of the finite rational certificate in Ducz and Varga, Lemma 1.

Run python3 -I quarter.py with Python 3.11 or later, standard library only.
Allow about 15 seconds. Inputs in data/ are inert source text.
Use --fail-mask or --fail-objective separately for in-memory controls.
Check the lower bound on G29 using rational coordinates in a radical basis
and integer slacks. Optimality and the blow-ups are outside this calculation.
"""

import argparse
import re
from collections import Counter
from fractions import Fraction
from itertools import combinations
from pathlib import Path


DATA = Path(__file__).resolve().parent / 'data'
N = 29


def require(condition, message):
    if not condition:
        raise ValueError(message)


def square(vector):
    # Coefficients on squarefree monomials in r=sqrt(33), s=sqrt(5),
    # h=sqrt((415+79*r)/24), indexed by the respective bits 1, 2, 4.
    result = [0] * 8
    for i, a in enumerate(vector):
        for j, b in enumerate(vector):
            if a and b:
                term = a * b
                if i & j & 1:
                    term *= 33
                if i & j & 2:
                    term *= 5
                k = i ^ j
                if i & j & 4:
                    result[k] += term * Fraction(415, 24)
                    result[k ^ 1] += term * Fraction(79, 24) * (33 if k & 1 else 1)
                else:
                    result[k] += term
    return result


def moser(a, b, c, d):
    # a + b*w1 + c*w3 + d*w1*w3, in the form x + i*sqrt(3)*y.
    x = (Fraction(12*a + 6*b + 10*c + 5*d, 12), Fraction(-d, 12))
    y = (Fraction(6*b + 5*d, 12), Fraction(2*c + d, 36))
    return x, y


def geometry():
    text = (DATA / 'G29Vertices.lean.txt').read_text(encoding='utf-8')
    table = text.split('noncomputable def vtx ', 1)[1].split(']', 1)[0]
    base = []
    for line in table.splitlines():
        if '(baseVert ' in line:
            values = line.split('(baseVert ')[1].replace('(', '').replace(')', '').rstrip(',')
            r, s, u, v = map(Fraction, values.split())
            base.append(((r, s) + (0,) * 6, (u, v / 3) + (0,) * 6))
    require(len(base) == N - 2, 'Expected 27 base points.')

    # The two added points use the paper's coordinates, with eta=i*sqrt(3)*h.
    px, py = moser(24, 17, -7, 16)
    sx, sy = moser(-2, 1, -1, 2)
    qx, qy = moser(22, 13, -1, 16)
    hx, hy = moser(0, -1, 1, 1)
    p = (px + sx + (0,) * 4, py + sy + (0,) * 4)
    q = (qx + (0, 0) + tuple(-3*t for t in hy) + (0, 0), qy + (0, 0) + hx + (0, 0))
    points = [(tuple(Fraction(t, 8) for t in x), tuple(Fraction(t, 8) for t in y)) for x, y in (p, q)]
    points += base
    distances = [[None] * N for _ in points]
    neighbors = [0] * N
    for i, j in combinations(range(N), 2):
        x, y = points[i]
        u, v = points[j]
        dx = square([a - b for a, b in zip(x, u, strict=True)])
        dy = square([a - b for a, b in zip(y, v, strict=True)])
        d = tuple(a + 3*b for a, b in zip(dx, dy, strict=True))
        require(any(d), f'Coincident vertices {i} and {j}.')
        distances[i][j] = distances[j][i] = d
        if d == (1,) + (0,) * 7:
            neighbors[i] |= 1 << j
            neighbors[j] |= 1 << i
    require(neighbors[:2] == [1 << 4, 1 << 4], 'Unexpected new neighbors.')
    return distances, neighbors


def witness(distances, damage):
    text = (DATA / 'CertificateData.lean.txt').read_text(encoding='utf-8')
    num = int(re.search(r'^def certNum : Int := (\d+)$', text, re.M)[1])
    den = int(re.search(r'^def certDen : Int := (\d+)$', text, re.M)[1])
    require(den > 0 and 10000 * num > 40007 * den, 'Insufficient objective.')
    arrays = {key: list(map(int, raw.split())) for key, raw in
              re.findall(r'^def (\w+) : String := "([0-9 -]+)"$', text, re.M)}
    count = len(arrays['yStr'])
    require(count == 16859, 'Unexpected number of rows.')
    for key in ['amatStr', 'bmatStr', 'congLStr', 'congRStr']:
        size = 12 * count if key in ('amatStr', 'bmatStr') else count
        require(len(arrays[key]) == size, f'Unexpected length of {key}.')
    if damage:
        arrays['congLStr'][0] ^= 1

    weights = Counter()
    for row, value in enumerate(arrays['yStr']):
        block = slice(row * 12, row * 12 + 12)
        left, right = arrays['amatStr'][block], arrays['bmatStr'][block]
        for positions, key in [(left, 'congLStr'), (right, 'congRStr')]:
            require(all(0 <= v < N for v in positions), f'Index out of range in row {row}.')
            mask = sum(1 << v for v in set(positions))
            require(mask == arrays[key][row], f'Mask mismatch in row {row}.')
        for i, j in combinations(range(12), 2):
            require(distances[left[i]][left[j]] == distances[right[i]][right[j]],
                    f'Distance mismatch in row {row}.')
        weights[arrays['congLStr'][row]] += value
        weights[arrays['congRStr'][row]] -= value
    return num, den, weights


def check(neighbors, num, den, weights):
    # Form all independent sets by adding one vertex at a time.
    atoms = [0]
    for i, adjacent in enumerate(neighbors):
        atoms += [a | (1 << i) for a in atoms if not a & adjacent]
    require(len(atoms) == 498168, 'Unexpected count of independent sets.')
    slacks = {a: den - num * (a & 1) for a in atoms}

    # Add each signed coefficient to all independent extensions of its support.
    def add(mask, free, value):
        slacks[mask] += value
        while free:
            vertex = free.bit_length() - 1
            bit = 1 << vertex
            free ^= bit
            add(mask | bit, free & ~neighbors[vertex], value)

    for support, value in weights.items():
        require(support in slacks, f'Dependent support {support}.')
        if value:
            free = ((1 << N) - 1) ^ support
            for i in range(N):
                if support & (1 << i):
                    free &= ~neighbors[i]
            add(support, free, value)
    least = min(slacks.values())
    require(least >= 0, f'Negative scaled slack {least} at mask {min(slacks, key=slacks.get)}.')
    print('Edges', sum(row.bit_count() for row in neighbors) // 2)
    print('Independent sets', len(atoms))
    print('Scaled objective', num, den)
    print('Minimum slack', least, 'zero count', sum(s == 0 for s in slacks.values()),
          'minimizing mask', min(slacks, key=slacks.get))
    print('Minimum at p', min((v, a) for a, v in slacks.items() if a & 1))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument('--fail-mask', action='store_true')
    group.add_argument('--fail-objective', action='store_true')
    args = parser.parse_args()
    distances, neighbors = geometry()
    numerator, denominator, weights = witness(distances, args.fail_mask)
    if args.fail_objective:
        numerator += denominator
    check(neighbors, numerator, denominator, weights)
