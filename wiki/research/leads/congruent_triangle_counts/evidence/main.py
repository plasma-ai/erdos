"""Check the row ledger and the retained structural evidence.

Checked clauses:

1. Group-1 rows. For every coprime pair 0 < u < v <= 12 and the tile
   (a, b, c) = (uv, v^2 - u^2, v^2), each of the five target side triples of
   the row ledger (W, beta-isosceles, theta-isosceles, alpha-isosceles and the
   other scalene target) is a nondegenerate triangle, its angles are the
   stated combinations of the tile angles, and its area is the stated count
   D times the tile area at multiplier one.
2. Double-angle row. For every coprime pair with 0 < u < v < 2u, v <= 20, and
   the tile (u^2, v^2 - u^2, uv), the target (bu, bu, bv) with b = v^2 - u^2 has
   base angles alpha, and its area is b tile areas.
3. 120-degree rows. For every primitive triple with c^2 = a^2 + ab + b^2 and
   a, b <= 80 (both orders), the equilateral, F1, I120, F2, F3 and F4 side
   triples have the stated angles and area ratios.
4. 60-degree row. For every primitive triple with c^2 = a^2 - ab + b^2,
   a != b, a, b <= 80, the equilateral triangle of side ab has ab tile areas.
5. Short Group-1 arithmetic. Exhaust all nonnegative edge decompositions
   at the short scales stated in inflation_boundary.md, for f <= 20.
   This is finite corroboration, not the proof of the uniform theorem.
6. W224. Check the retained 224-tile positive witness by exact metrics,
   containment, pairwise nonoverlap and area; verify that it has one
   beta+3gamma vertex and no pure b/c whole-edge seam. The seam detector
   has a positive control, and the metric check has a perturbed input.
7. Reflected collars. Regenerate the two partial configurations in
   inflation_boundary.md, checking exact congruence, containment,
   nonoverlap, the unchanged exterior words and the hole boundary/area.
   No tiling or non-tiling of either hole is asserted.

The area identities are exact: 16 times the squared area is the integer
Heron product, and the check is the integer identity
heron(target) = D^2 * heron(tile). The angle identities are checked in
double precision with tolerance 1e-9 radians; this is a numerical
corroboration of the closed forms quoted from the sources, not a proof.

Not checked here: completeness of the classification, the uniform
boundary proof, or nonexistence of tilings at any open scale.

Run from the repository root:
    uv run --no-sync python wiki/research/leads/congruent_triangle_counts/evidence/main.py

Dependencies: the standard library and the installed root ``tools`` package.
Deterministic; input assets/w224.txt, no output files; runs in under a minute.
"""

from __future__ import annotations

import math
import sys

from util.structure import check_structure

from tools import Checker


def heron16(x: int, y: int, z: int) -> int:
    """Return 16 times the squared area of the triangle with sides x, y, z."""
    return (x + y + z) * (-x + y + z) * (x - y + z) * (x + y - z)


def angles(x: int, y: int, z: int) -> list[float]:
    """Return the angles opposite x, y, z."""
    a = math.acos((y * y + z * z - x * x) / (2 * y * z))
    b = math.acos((x * x + z * z - y * y) / (2 * x * z))
    return [a, b, math.pi - a - b]


def same_angles(got: list[float], want: list[float]) -> bool:
    """Compare two angle multisets in double precision."""
    return all(abs(p - q) < 1e-9 for p, q in zip(sorted(got), sorted(want)))


def check_row(
    checker: Checker,
    label: str,
    tile: tuple[int, int, int],
    target: tuple[int, int, int],
    count: int,
    want: list[float],
) -> None:
    """Check one target triple: nondegenerate, stated angles, stated count."""
    h_tile = heron16(*tile)
    h_target = heron16(*target)
    ok = h_tile > 0 and h_target > 0
    ok = ok and h_target == count * count * h_tile
    ok = ok and same_angles(angles(*target), want)
    checker.check(label, ok, f'tile {tile} target {target} count {count}')


def main() -> int:
    """Run every clause and return the exit code."""
    checker = Checker(quiet=True)
    n_rows = 0
    # clause 1: the five Group-1 targets
    for v in range(2, 13):
        for u in range(1, v):
            if math.gcd(u, v) != 1:
                continue
            a, b, c = u * v, v * v - u * u, v * v
            q, p = 2 * v * v - u * u, 3 * v * v - u * u
            al, be, _ = angles(a, b, c)
            rows = [
                ('W', (u * q, v * b, v**3), q, [2 * al, be, al + be]),
                ('beta', (v**3, v**3, u * p), p, [be, be, 3 * al]),
                ('theta', (b * v, b * v, b * u), b, [al + be, al + be, al]),
                ('alpha', (b * c, b * c, b * q), b * q, [al, al, al + 2 * be]),
                ('QP', (c * c, c * q, b * p), q * p, [al, 2 * al, 2 * be]),
            ]
            for name, target, count, want in rows:
                check_row(
                    checker, f'G1 {name} {(u, v)}', (a, b, c), target, count, want
                )
                n_rows += 1
    # clause 2: the double-angle isosceles row
    for v in range(2, 21):
        for u in range(1, v):
            if math.gcd(u, v) != 1 or not v < 2 * u:
                continue
            a, b, c = u * u, v * v - u * u, u * v
            al, _, _ = angles(a, b, c)
            target = (b * u, b * u, b * v)
            check_row(
                checker,
                f'double {(u, v)}',
                (a, b, c),
                target,
                b,
                [al, al, math.pi - 2 * al],
            )
            n_rows += 1
    # clause 3: the 120-degree rows, both orders of the short sides
    for a in range(1, 81):
        for b in range(1, 81):
            c = math.isqrt(a * a + a * b + b * b)
            if c * c != a * a + a * b + b * b or math.gcd(a, b) != 1:
                continue
            al, be, _ = angles(a, b, c)
            third = math.pi / 3
            rows = [
                ('eq120', (a * b, a * b, a * b), a * b, [third, third, third]),
                (
                    'F1',
                    (a * b, b * c, b * (a + b)),
                    b * (a + b),
                    [al, al + be, al + 2 * be],
                ),
                (
                    'I120',
                    (b * c, b * c, b * (a + 2 * b)),
                    b * (a + 2 * b),
                    [al, al, al + 3 * be],
                ),
                (
                    'F2',
                    (a * (a + 2 * b), b * (2 * a + b), c * c),
                    (a + 2 * b) * (2 * a + b),
                    [2 * al, 2 * be, al + be],
                ),
                (
                    'F3',
                    (c * c, c * (a + 2 * b), 3 * b * (a + b)),
                    3 * (a + 2 * b) * (a + b),
                    [al, 2 * al, 3 * be],
                ),
                (
                    'F4',
                    (a * c, b * (2 * a + b), c * (a + b)),
                    (2 * a + b) * (a + b),
                    [al, 2 * be, 2 * al + be],
                ),
            ]
            for name, target, count, want in rows:
                check_row(
                    checker, f'120 {name} {(a, b, c)}', (a, b, c), target, count, want
                )
                n_rows += 1
    # clause 4: the 60-degree equilateral row
    for a in range(1, 81):
        for b in range(1, 81):
            n2 = a * a - a * b + b * b
            c = math.isqrt(n2)
            if c * c != n2 or math.gcd(a, b) != 1 or a == b:
                continue
            third = math.pi / 3
            check_row(
                checker,
                f'60 eq {(a, b, c)}',
                (a, b, c),
                (a * b, a * b, a * b),
                a * b,
                [third, third, third],
            )
            n_rows += 1
    print(f'checked {n_rows} target triples')
    check_structure(checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
