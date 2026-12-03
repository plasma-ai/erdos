"""Exact finite checks for the inflation boundary and seam post-mortems.

This module does not search for tilings or prove uniform nonexistence.
It checks the retained 224-tile witness completely, tests the pure b/c
seam detector on a positive control, regenerates two partial collars,
and exhausts short side decompositions for coprime 0 < e < f <= 20.
All arithmetic here is integral or rational; geometry uses an affine
coordinate frame, so determinant signs and separating axes are exact.
"""

from __future__ import annotations

from collections import Counter, defaultdict
from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations
from math import gcd, lcm
from pathlib import Path

from tools import Checker

Point = tuple[Fraction, Fraction]
Triangle = tuple[Point, Point, Point]
Line = tuple[int, int, int]
Metric = tuple[int, int, int]


def point(x: int | Fraction, y: int | Fraction) -> Point:
    """Construct one point in the affine coordinate frame."""
    return Fraction(x), Fraction(y)


def cross(p: Point, q: Point, r: Point) -> Fraction:
    """Return the signed doubled area of pqr in the affine frame."""
    return (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])


def ccw(p: Point, q: Point, r: Point) -> Triangle:
    """Orient a nondegenerate triangle counterclockwise."""
    det = cross(p, q, r)
    if det == 0:
        raise ValueError('degenerate triangle')
    return (p, q, r) if det > 0 else (p, r, q)


def edges(poly: tuple[Point, ...]) -> list[tuple[Point, Point]]:
    """Return the directed edges of a polygon."""
    return list(zip(poly, poly[1:] + poly[:1]))


def area2(poly: tuple[Point, ...]) -> Fraction:
    """Return doubled signed area in the affine frame."""
    return sum((p[0] * q[1] - p[1] * q[0] for p, q in edges(poly)), Fraction())


def distance2(p: Point, q: Point, metric: Metric) -> Fraction:
    """Evaluate A dx^2 + B dx dy + C dy^2 exactly."""
    dx, dy = q[0] - p[0], q[1] - p[1]
    aa, ab, bb = metric
    return aa * dx * dx + ab * dx * dy + bb * dy * dy


def correct_metric(tri: Triangle, sides: tuple[int, int, int], metric: Metric) -> bool:
    """Test all three squared lengths, independent of vertex order."""
    return sorted(distance2(p, q, metric) for p, q in edges(tri)) == sorted(
        s * s for s in sides
    )


def contained(tri: Triangle, target: Triangle) -> bool:
    """Test containment in a closed counterclockwise target triangle."""
    return all(cross(p, q, v) >= 0 for p, q in edges(target) for v in tri)


def disjoint_interiors(first: Triangle, second: Triangle) -> bool:
    """Use the separating-axis criterion for two convex triangles."""
    for axis in (0, 1):
        aa = [v[axis] for v in first]
        bb = [v[axis] for v in second]
        if max(aa) <= min(bb) or max(bb) <= min(aa):
            return True
    return any(
        all(cross(p, q, v) <= 0 for v in other)
        for own, other in ((first, second), (second, first))
        for p, q in edges(own)
    )


def line_of(p: Point, q: Point) -> tuple[Line, int]:
    """Canonical integral supporting-line equation and monotone axis."""
    dx, dy = q[0] - p[0], q[1] - p[1]
    coeffs = (dy, -dx, dx * p[1] - dy * p[0])
    den = lcm(*(x.denominator for x in coeffs))
    aa, bb, cc = (int(x * den) for x in coeffs)
    common = gcd(gcd(aa, bb), cc)
    if common == 0:
        raise ValueError('zero-length edge')
    aa, bb, cc = aa // common, bb // common, cc // common
    if aa < 0 or (aa == 0 and bb < 0):
        aa, bb, cc = -aa, -bb, -cc
    return (aa, bb, cc), 0 if bb != 0 else 1


def boundary_balanced(polys: list[tuple[int, tuple[Point, ...]]]) -> bool:
    """Test cancellation of directed boundaries, including T-junctions.

    On each supporting line, interval indicators are encoded by their
    start/end differences. Their sum vanishes exactly when every atom
    between consecutive endpoints has zero coefficient.
    """
    events: dict[Line, Counter[Fraction]] = defaultdict(Counter)
    for coefficient, poly in polys:
        for p, q in edges(poly):
            line, axis = line_of(p, q)
            sign = coefficient if p[axis] < q[axis] else -coefficient
            lo, hi = sorted((p[axis], q[axis]))
            events[line][lo] += sign
            events[line][hi] -= sign
    return all(value == 0 for counts in events.values() for value in counts.values())


@dataclass(frozen=True)
class Edge:
    """A whole edge projected to a monotone axis of its supporting line."""

    lo: Fraction
    hi: Fraction
    sign: int
    label: str


def edge_inventory(
    triangles: list[Triangle], sides: tuple[int, int, int], metric: Metric
) -> tuple[dict[Line, list[Edge]], dict[Point, Counter[str]]]:
    """Extract whole edges and angle multiplicities from exact geometry."""
    labels = dict(zip((s * s for s in sides), 'abc'))
    lines: dict[Line, list[Edge]] = defaultdict(list)
    angles: dict[Point, Counter[str]] = defaultdict(Counter)
    for tri in triangles:
        for i in range(3):
            p, q = tri[i], tri[(i + 1) % 3]
            label = labels[distance2(p, q, metric)]
            angles[tri[(i + 2) % 3]][label] += 1
            line, axis = line_of(p, q)
            lo, hi = sorted((p[axis], q[axis]))
            lines[line].append(Edge(lo, hi, 1 if p[axis] < q[axis] else -1, label))
    return lines, angles


def pure_runs(bank: list[Edge], label: str) -> list[set[Fraction]]:
    """Whole-edge endpoints of maximal contiguous runs of one label."""
    runs: list[set[Fraction]] = []
    current: set[Fraction] = set()
    end: Fraction | None = None
    for edge in sorted(bank, key=lambda item: (item.lo, item.hi)):
        if edge.label != label or edge.lo != end:
            if current:
                runs.append(current)
            current = set()
        if edge.label == label:
            current.update((edge.lo, edge.hi))
            end = edge.hi
        else:
            end = None
    if current:
        runs.append(current)
    return runs


def pure_bc_seams(
    lines: dict[Line, list[Edge]],
) -> list[tuple[Line, Fraction, Fraction]]:
    """Find pure b versus pure c whole-edge seams in either orientation.

    A pure run covers every interval between its endpoints. Two such
    runs on opposite banks contain a whole-edge seam precisely when
    they have two distinct common endpoints. This tests all subchains,
    not only maximal collinear components or primitive relations.
    """
    result: list[tuple[Line, Fraction, Fraction]] = []
    for line, inventory in lines.items():
        for sign in (-1, 1):
            bb = pure_runs([edge for edge in inventory if edge.sign == sign], 'b')
            cc = pure_runs([edge for edge in inventory if edge.sign == -sign], 'c')
            for first in bb:
                for second in cc:
                    common = sorted(first & second)
                    if len(common) >= 2:
                        result.append((line, common[0], common[-1]))
    return result


def load_w224() -> list[Triangle]:
    """Read the retained rational-coordinate witness, ignoring comments."""
    path = Path(__file__).resolve().parents[1] / 'assets' / 'w224.txt'
    triangles = []
    for line in path.read_text().splitlines():
        if not line.strip() or line.startswith('#'):
            continue
        numbers = [Fraction(item) for item in line.split()]
        if len(numbers) != 6:
            raise ValueError('each witness row must have six rational coordinates')
        p, q, r = ((numbers[i], numbers[i + 1]) for i in (0, 2, 4))
        triangles.append(ccw(p, q, r))
    return triangles


def check_w224(checker: Checker) -> None:
    """Validate the complete positive witness before using its seam data."""
    triangles = load_w224()
    target = ccw(point(0, 0), point(60, 0), point(Fraction(68, 3), Fraction(224, 3)))
    sides, metric = (6, 5, 9), (1, 0, 2)
    checker.check('W224 count', len(triangles) == 224)
    checker.check(
        'W224 tile metrics', all(correct_metric(t, sides, metric) for t in triangles)
    )
    checker.check('W224 containment', all(contained(t, target) for t in triangles))
    checker.check(
        'W224 pairwise nonoverlap',
        all(
            disjoint_interiors(first, second)
            for first, second in combinations(triangles, 2)
        ),
    )
    checker.check(
        'W224 area coverage', sum(area2(t) for t in triangles) == area2(target)
    )
    checker.check(
        'W224 boundary cancellation',
        boundary_balanced([(1, t) for t in triangles] + [(-1, target)]),
    )
    checker.check(
        'W224 target sides',
        sorted(distance2(p, q, metric) for p, q in edges(target))
        == [60**2, 108**2, 112**2],
    )
    # The area argument proves coverage: a nonempty relative complement
    # of a finite closed, contained tile union would have positive area.
    if not all(correct_metric(t, sides, metric) for t in triangles):
        return
    lines, angles = edge_inventory(triangles, sides, metric)
    climbers = [
        p for p, counts in angles.items() if counts == Counter({'b': 1, 'c': 3})
    ]
    checker.check('W224 beta plus three gamma vertex', len(climbers) == 1)
    checker.check('W224 no pure b/c whole-edge seam', not pure_bc_seams(lines))
    # A coordinate perturbation must not pass the tile metric test.
    first = triangles[0]
    perturbed = ccw(
        point(first[0][0] + Fraction(1, 10), first[0][1]), first[1], first[2]
    )
    checker.check(
        'W224 metric negative control', not correct_metric(perturbed, sides, metric)
    )
    # A length-45 seam with nine 5-edges against five 9-edges must be found.
    control = [Edge(Fraction(5 * i), Fraction(5 * (i + 1)), 1, 'b') for i in range(9)]
    control += [Edge(Fraction(9 * i), Fraction(9 * (i + 1)), -1, 'c') for i in range(5)]
    checker.check(
        'pure b/c seam positive control',
        pure_bc_seams({(0, 1, 0): control}) == [((0, 1, 0), Fraction(0), Fraction(45))],
    )
    print(f'W224: exact tiling, {len(climbers)} beta+3gamma vertex, no pure b/c seam')


def reflected_collar(
    e: int, f: int, k: int, slot: int
) -> tuple[list[Triangle], tuple[Point, ...]]:
    """Regenerate the partial placement defined in inflation_boundary.md."""
    if not (gcd(e, f) == 1 and 0 < e < f and f // e + 2 <= slot <= k - 2 and k <= f):
        raise ValueError('parameters outside the stated reflected-collar range')
    collar = []
    for i in range(k):
        for j in range(k - i):
            if i == 0 or j == 0 or i + j == k - 1:
                collar.append(ccw(point(i, j), point(i + 1, j), point(i, j + 1)))
            if i + j <= k - 2 and (i == 0 or j == 0 or i + j == k - 2):
                if (i, j) != (slot - 1, 0):
                    collar.append(
                        ccw(point(i + 1, j), point(i + 1, j + 1), point(i, j + 1))
                    )
    yy = point(slot, 0)
    aa = point(slot - Fraction(f, e), Fraction(f, e))
    bb = point(slot, Fraction(e, f))
    collar.append(ccw(yy, aa, bb))
    raw_hole = (
        point(1, 1),
        point(slot - 1, 1),
        aa,
        bb,
        point(slot, 1),
        point(k - 2, 1),
        point(1, k - 2),
    )
    hole = tuple(p for i, p in enumerate(raw_hole) if i == 0 or p != raw_hole[i - 1])
    return collar, hole


def check_collars(checker: Checker) -> None:
    """Check two positive partial configurations, without filling their holes."""
    for e, f, k, slot in ((3, 7, 7, 4), (4, 9, 9, 5)):
        collar, hole = reflected_collar(e, f, k, slot)
        aa, bb, cc = e * f, f * f - e * e, f * f
        metric = (bb * bb, bb * (2 * f * f - e * e), cc * cc)
        target = ccw(point(0, 0), point(k, 0), point(0, k))
        label = f'collar {(e, f, k, slot)}'
        checker.check(f'{label} count', len(collar) == 6 * k - 9)
        checker.check(
            f'{label} tile metrics',
            all(correct_metric(t, (aa, bb, cc), metric) for t in collar),
        )
        checker.check(f'{label} containment', all(contained(t, target) for t in collar))
        checker.check(
            f'{label} nonoverlap',
            all(
                disjoint_interiors(first, second)
                for first, second in combinations(collar, 2)
            ),
        )
        checker.check(f'{label} hole area', area2(hole) == (k - 3) ** 2)
        checker.check(
            f'{label} complement boundary',
            boundary_balanced([(1, t) for t in collar] + [(1, hole), (-1, target)]),
        )
        # Each original side keeps k edges, each of its own label.
        boundary_counts = []
        for p, q in edges(target):
            supported = [
                (u, v)
                for t in collar
                for u, v in edges(t)
                if cross(p, q, u) == cross(p, q, v) == 0
            ]
            boundary_counts.append(len(supported))
            checker.check(
                f'{label} exterior metric {len(boundary_counts)}',
                all(
                    distance2(u, v, metric) * k * k == distance2(p, q, metric)
                    for u, v in supported
                ),
            )
        checker.check(f'{label} exterior counts', boundary_counts == [k, k, k])
        print(
            f'{label}: {len(collar)} nonoverlapping tiles, unfilled hole of {(k - 3) ** 2} tile areas'
        )


def words(length: int, a: int, b: int, c: int) -> set[tuple[int, int, int]]:
    """Enumerate all nonnegative solutions x a + y b + z c = length."""
    result = set()
    for x in range(length // a + 1):
        rest = length - x * a
        for y in range(rest // b + 1):
            z, remainder = divmod(rest - y * b, c)
            if remainder == 0:
                result.add((x, y, z))
    return result


def check_short_arithmetic(checker: Checker) -> None:
    """Bounded falsification checks; the uniform proof is in the page."""
    members = 0
    for f in range(2, 21):
        for e in range(1, f):
            if gcd(e, f) != 1:
                continue
            members += 1
            a, b, c = e * f, f * f - e * e, f * f
            for j in range(1, f):
                checker.check(
                    f'short a {(e, f, j)}', words(j * a, a, b, c) == {(j, 0, 0)}
                )
                checker.check(
                    f'short b {(e, f, j)}', words(j * b, a, b, c) == {(0, j, 0)}
                )
                checker.check(
                    f'short c {(e, f, j)}',
                    all(y == 0 for _, y, _ in words(j * c, a, b, c)),
                )
            checker.check(
                f'wall c after one c {(e, f)}',
                all(y == 0 for _, y, z in words(f * c, a, b, c) if z >= 1),
            )
            # The hypotheses j<f and the one known end edge are essential:
            # both pure short-side readings acquire alternatives at j=f.
            checker.check(
                f'a wall control {(e, f)}', (0, 0, e) in words(f * a, a, b, c)
            )
            checker.check(
                f'b wall control {(e, f)}', (f - e, 0, f - e) in words(f * b, a, b, c)
            )
    print(f'short-length arithmetic: all {members} coprime members with f <= 20')


def check_structure(checker: Checker) -> None:
    """Run every structural finite check from the single evidence entry point."""
    check_short_arithmetic(checker)
    check_w224(checker)
    check_collars(checker)
