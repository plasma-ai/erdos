"""Check a bank of rational certificates for a local exclusion.

Lemma 3 on the owning card considers a set B in [1, n] and a member a of it,
with alpha = a / n. For 1/60 <= alpha <= 1/16 the paper's proof rests on a
file of 177 rows, each for an open interval of alpha or for one value of
alpha. A row names an integer m, distinct period indices j_1, ..., j_q, and
rationals h_0 and mu. This program reads that file and checks every row
against the conditions the proof states, with constants D' = 2943/50000,
rho = 1 - D' and tau = 10^-6:

1. the rows for open intervals tile (1/60, 1/16) without gap or overlap,
   and the rows for single values are exactly the 89 endpoints, which are
   1/N for 16 <= N <= 60 and 2/N for odd N from 33 to 119;
2. alpha < 1 - m alpha, and each selected period, the values beta with
   1 - (j + 1) alpha < beta <= 1 - j alpha, has j <= m - 1 and lies at or
   above alpha and below 1/2, on the closed interval of the row;
3. mu >= 0 and h_0 + q mu >= 1;
4. for the i-th period (i from 1), the paper's upper bound for z_b is at
   most h_0 + (i - 1) mu at every point of the period and every alpha of
   the row, where the bound is 1 + (beta + k_2 alpha - rho (1 - beta)) /
   (k_1 alpha) with k_1 = ceil(beta / alpha) and
   k_2 = ceil((1 - 3 beta) / alpha) for beta <= 1/3, and
   k_1 = ceil((1 - 2 beta) / alpha) and k_2 = 0 for beta > 1/3;
5. t^2 / 2 - t h_0 - mu ((t - rho) m + tau / alpha) > 0 for every t in
   [rho, 1] and every alpha of the row.

Condition 4 is checked without sampling. For an open interval the region of
(alpha, beta) is a quadrilateral. Its lower edge and its two ends in alpha
are not part of the region; the corners on them are used all the same, which
can only raise the bound found. The quadrilateral is cut along beta = 1/3
and along every line on which one of the three ceiling arguments is an
integer, so that both ceilings are constant inside
each piece; this is confirmed on each piece from the arguments at its
corners. With the ceilings fixed the bound is a ratio of two affine
functions with positive denominator, so its supremum over a convex piece is
attained at a corner, and the largest corner value over all pieces bounds
the paper's bound inside every piece. It bounds it on the cuts and on the
upper edge of the period as well, where a ceiling takes the value of one
side. For beta <= 1/3 the piece just below the point has the same k_1 and a
k_2 at least as large, and the bound grows with k_2. For beta > 1/3 the
piece reached by moving to larger alpha at the same beta, or to smaller
alpha along the upper edge when the point is on it, has the same k_1. The
point lies in that closed piece, so the piece's corner values bound the
exact value there. For a single value of alpha the period is cut at the
same points, the bound is linear in beta on each part, and the exact value
at every cut is taken as well. Condition 5 is checked at the least alpha of
the row, where tau / alpha is largest, and at the point of [rho, 1] nearest
h_0 + m mu, where the convex quadratic in t is least.

The program also recomputes the two margins the paper prints for the bank,
its margin for alpha <= 1/60 and its lower bound for r eta'', and compares
the minimizer and the margin each row records with its own.

The fixed input is assets/certificates149.json beside this script, the
author's file unchanged; _index.md says where it comes from. A path given as
the argument is read in its place. All arithmetic is exact, on Python
fractions. Dependencies are the standard library and the installed root
tools package. The run takes about a second. The check covers the finite
calculation only: it does not check the deductions of the proof that lead
to conditions 1 to 5, and it says nothing about the theorems that use the
lemma. Failures exit nonzero under -O too.
"""

from __future__ import annotations

import collections.abc
import fractions
import hashlib
import itertools
import json
import math
import pathlib
import sys

import tools

__all__ = [
    'ceiling',
    'fixed_bound',
    'exact_bound',
    'split',
    'constant_pieces',
    'region_supremum',
    'point_supremum',
    'least_margin',
    'examine',
    'main',
]

Fraction = fractions.Fraction
Point = tuple[Fraction, Fraction]
Argument = collections.abc.Callable[[Point], Fraction]

# fix the paper's constants D', rho'' = 1 - D' and tau'
_DEFICIT = Fraction(2943, 50000)
_RHO = 1 - _DEFICIT
_TAU = Fraction(1, 10**6)
# fix the range of alpha that the bank covers
_LEFT = Fraction(1, 60)
_RIGHT = Fraction(1, 16)
# fix the two values of beta at which the bound changes form or ends
_THIRD = Fraction(1, 3)
_HALF = Fraction(1, 2)
# record the margins the paper prints: open rows, single values, small alpha, r eta''
_PRINTED_OPEN = Fraction(161883367, 360000000000)
_PRINTED_POINT = Fraction(555389827, 35156250000)
_PRINTED_SMALL = Fraction(343931, 62900000)
_PRINTED_ETA = Fraction(787231, 43520000000)


def ceiling(value: Fraction) -> int:
    """Return the least integer at or above a rational."""
    return -(-value.numerator // value.denominator)


def fixed_bound(alpha: Fraction, beta: Fraction, first: int, second: int) -> Fraction:
    """Return the paper's bound for z_b with the two ceilings given."""
    return 1 + (beta + (second * alpha) - (_RHO * (1 - beta))) / (first * alpha)


def _ratio_low(point: Point) -> Fraction:
    """Return beta / alpha, whose ceiling is k_1 for beta <= 1/3."""
    return point[1] / point[0]


def _tail_low(point: Point) -> Fraction:
    """Return (1 - 3 beta) / alpha, whose ceiling is k_2 for beta <= 1/3."""
    return (1 - (3 * point[1])) / point[0]


def _ratio_high(point: Point) -> Fraction:
    """Return (1 - 2 beta) / alpha, whose ceiling is k_1 for beta > 1/3."""
    return (1 - (2 * point[1])) / point[0]


def exact_bound(alpha: Fraction, beta: Fraction) -> Fraction:
    """Return the paper's bound for z_b at one point, with its own ceilings."""
    point = (alpha, beta)
    if beta <= _THIRD:
        return fixed_bound(
            alpha, beta, ceiling(_ratio_low(point)), ceiling(_tail_low(point))
        )
    return fixed_bound(alpha, beta, ceiling(_ratio_high(point)), 0)


def split(
    polygon: list[Point], intercept: Fraction, slope: Fraction
) -> tuple[list[Point], list[Point]]:
    """Split a convex polygon along the line beta = intercept + slope alpha.

    Return the part on or below the line and the part on or above it. A part
    without interior is returned empty.
    """
    # measure each corner's height above the line
    sides = [beta - intercept - (slope * alpha) for alpha, beta in polygon]
    if all(side >= 0 for side in sides):
        return [], polygon
    if all(side <= 0 for side in sides):
        return polygon, []
    # walk the boundary and add the crossing point of each edge that crosses
    below: list[Point] = []
    above: list[Point] = []
    count = len(polygon)
    for index in range(count):
        start, end = polygon[index], polygon[(index + 1) % count]
        at_start, at_end = sides[index], sides[(index + 1) % count]
        if at_start <= 0:
            below.append(start)
        if at_start >= 0:
            above.append(start)
        if (at_start * at_end) < 0:
            share = at_start / (at_start - at_end)
            crossing = (
                start[0] + (share * (end[0] - start[0])),
                start[1] + (share * (end[1] - start[1])),
            )
            below.append(crossing)
            above.append(crossing)
    return below, above


def _cut(
    polygon: list[Point], argument: Argument, intercept: Fraction, step: Fraction
) -> list[list[Point]]:
    """Cut a polygon along every line on which a ceiling argument is an integer.

    The argument takes the integer value i on the line
    beta = intercept + i * step * alpha. Only the integers strictly between
    its least and largest corner values can cut the polygon.
    """
    values = [argument(point) for point in polygon]
    parts = [polygon]
    for level in range(math.floor(min(values)) + 1, ceiling(max(values))):
        halves = [split(part, intercept, level * step) for part in parts]
        parts = [half for pair in halves for half in pair if half]
    return parts


def _level(polygon: list[Point], argument: Argument) -> int:
    """Return the ceiling of an argument inside a polygon, proved constant.

    The argument is a ratio of affine functions with positive denominator, so
    on a convex polygon it lies between its corner values. When those lie in
    [k - 1, k] its ceiling is k at every interior point.
    """
    values = [argument(point) for point in polygon]
    level = ceiling(max(values))
    if min(values) < (level - 1):
        raise ArithmeticError('a ceiling is not constant on a piece')
    return level


def constant_pieces(polygon: list[Point]) -> list[tuple[list[Point], int, int]]:
    """Cut a convex polygon into pieces on which both ceilings are constant.

    Return each piece with the values of k_1 and k_2 inside it.
    """
    found: list[tuple[list[Point], int, int]] = []
    # separate the two forms of the bound at beta = 1/3
    low, high = split(polygon, _THIRD, Fraction(0))
    if low:
        # cut where beta / alpha is an integer, then where (1 - 3 beta) / alpha is
        for part in _cut(low, _ratio_low, Fraction(0), Fraction(1)):
            for piece in _cut(part, _tail_low, _THIRD, Fraction(-1, 3)):
                found.append(
                    (piece, _level(piece, _ratio_low), _level(piece, _tail_low))
                )
    if high:
        # cut where (1 - 2 beta) / alpha is an integer
        for piece in _cut(high, _ratio_high, _HALF, Fraction(-1, 2)):
            found.append((piece, _level(piece, _ratio_high), 0))
    return found


def region_supremum(low: Fraction, high: Fraction, period: int) -> tuple[Fraction, int]:
    """Bound the paper's bound over one period and a closed interval of alpha.

    Return the largest corner value over the pieces with constant ceilings,
    and the number of pieces.
    """
    polygon = [
        (low, 1 - ((period + 1) * low)),
        (high, 1 - ((period + 1) * high)),
        (high, 1 - (period * high)),
        (low, 1 - (period * low)),
    ]
    pieces = constant_pieces(polygon)
    values = [
        fixed_bound(alpha, beta, first, second)
        for piece, first, second in pieces
        for alpha, beta in piece
    ]
    return max(values), len(pieces)


def point_supremum(alpha: Fraction, period: int) -> tuple[Fraction, int]:
    """Return the supremum of the paper's bound over one period at one alpha.

    The period is the set of beta with lower < beta <= upper. Return the
    supremum and the number of parts the period is cut into.
    """
    lower = 1 - ((period + 1) * alpha)
    upper = 1 - (period * alpha)
    # collect every beta in the period at which a ceiling argument is an integer
    cuts = {lower, upper, _THIRD}
    for level in range(ceiling(lower / alpha), math.floor(upper / alpha) + 1):
        cuts.add(level * alpha)
    for level in range(
        ceiling((1 - (3 * upper)) / alpha), math.floor((1 - (3 * lower)) / alpha) + 1
    ):
        cuts.add((1 - (level * alpha)) / 3)
    for level in range(
        ceiling((1 - (2 * upper)) / alpha), math.floor((1 - (2 * lower)) / alpha) + 1
    ):
        cuts.add((1 - (level * alpha)) / 2)
    ordered = sorted(cut for cut in cuts if lower <= cut <= upper)
    # bound each open part by its ends, and take the exact value at each cut
    values: list[Fraction] = []
    for start, end in itertools.pairwise(ordered):
        segment = [(alpha, start), (alpha, end)]
        if end <= _THIRD:
            first = _level(segment, _ratio_low)
            second = _level(segment, _tail_low)
        else:
            first = _level(segment, _ratio_high)
            second = 0
        values.append(fixed_bound(alpha, start, first, second))
        values.append(fixed_bound(alpha, end, first, second))
        values.append(exact_bound(alpha, end))
    return max(values), len(ordered) - 1


def least_margin(
    h0: Fraction, slope: Fraction, m: int, alpha: Fraction
) -> tuple[Fraction, Fraction]:
    """Return the least value on [rho, 1] of the quadratic of condition 5.

    The quadratic is t^2 / 2 - t h_0 - mu ((t - rho) m + tau / alpha). It is
    convex with vertex h_0 + m mu, so its least value on the interval is at
    the nearest point of the interval. Return that point and the value.
    """

    def value(t: Fraction) -> Fraction:
        """Evaluate the quadratic at t."""
        return ((t * t) / 2) - (t * h0) - (slope * (((t - _RHO) * m) + (_TAU / alpha)))

    nearest = max(_RHO, min(Fraction(1), h0 + (m * slope)))
    return nearest, value(nearest)


def _cell(record: dict) -> tuple[Fraction, Fraction]:
    """Return the two ends of the interval of alpha a row covers."""
    return Fraction(record['lo']), Fraction(record['hi'])


def examine(records: list[dict]) -> dict:
    """Check conditions 2 to 5 on every row.

    Return, under ``fails``, the rows that fail each condition by name; under
    ``least``, the least margin of condition 5 for each kind of row; under
    ``room``, the least room under a bound of condition 4 with its period;
    and the numbers of ``periods`` and ``pieces`` examined.
    """
    fails: dict[str, list[str]] = {
        'indices': [],
        'window': [],
        'saturation': [],
        'bound': [],
        'margin': [],
        'recorded': [],
    }
    least: dict[str, Fraction | None] = {'open': None, 'point': None}
    room: tuple[Fraction, str] | None = None
    periods_seen = 0
    pieces_seen = 0
    for record in records:
        low, high = _cell(record)
        name = f'{record["kind"]} {record["lo"]} {record["hi"]}'
        m = record['m']
        periods = record['periods']
        h0 = Fraction(record['h0'])
        slope = Fraction(record['slope'])
        # condition 2: the integer m and the indices of the periods
        indices_ok = (
            isinstance(m, int)
            and (m >= 1)
            and (len(periods) > 0)
            and all(isinstance(period, int) for period in periods)
            and (len(set(periods)) == len(periods))
            and all(1 <= period <= (m - 1) for period in periods)
        )
        if not indices_ok:
            fails['indices'].append(name)
            continue
        # condition 2: the window of each period at both ends of the row
        window_ok = all(alpha < (1 - (m * alpha)) for alpha in (low, high))
        for period in periods:
            for alpha in (low, high):
                window_ok = window_ok and (alpha <= (1 - ((period + 1) * alpha)))
                window_ok = window_ok and ((1 - (period * alpha)) < _HALF)
        if not window_ok:
            fails['window'].append(name)
            continue
        # condition 3: the slope and the saturation
        if (slope < 0) or ((h0 + (len(periods) * slope)) < 1):
            fails['saturation'].append(name)
        # condition 4: the bound on every selected period
        for position, period in enumerate(periods):
            if low < high:
                supremum, count = region_supremum(low, high, period)
            else:
                supremum, count = point_supremum(low, period)
            allowed = h0 + (position * slope)
            periods_seen += 1
            pieces_seen += count
            if supremum > allowed:
                fails['bound'].append(f'{name} j={period}')
            if (room is None) or ((allowed - supremum) < room[0]):
                room = (allowed - supremum, f'{name} j={period}')
        # condition 5: the quadratic at the least alpha of the row
        nearest, margin = least_margin(h0, slope, m, low)
        if margin <= 0:
            fails['margin'].append(name)
        kind = record['kind']
        if (least[kind] is None) or (margin < least[kind]):
            least[kind] = margin
        # compare the minimizer and the margin the row records
        recorded = (Fraction(record['worst_t']), Fraction(record['gap']))
        if recorded != (nearest, margin):
            fails['recorded'].append(name)
    return {
        'fails': fails,
        'least': least,
        'room': room,
        'periods': periods_seen,
        'pieces': pieces_seen,
    }


def main() -> int:
    """Check the certificate file and return the verdict code."""
    # parse the interface and read the file
    parser = tools.evidence_parser(
        'Check a bank of rational certificates for a local exclusion.', quick=False
    )
    held = pathlib.Path(__file__).resolve().parent / 'assets' / 'certificates149.json'
    parser.add_argument(
        'certificates',
        nargs='?',
        type=pathlib.Path,
        default=held,
        help='another copy of certificates149.json to check in place of the held one',
    )
    args = parser.parse_args()
    checker = tools.Checker()
    raw = args.certificates.read_bytes()
    print(f'input {args.certificates.name} sha256 {hashlib.sha256(raw).hexdigest()}')
    records = json.loads(raw)

    # exercise the bound and the cutting on cases worked by hand
    quarter = Fraction(1, 4)
    checker.check(
        'control: the bound at alpha = 1/16, beta = 1/4 has k_1 = 4, k_2 = 4',
        exact_bound(Fraction(1, 16), quarter)
        == 1 + (quarter + Fraction(4, 16) - (_RHO * 3 * quarter)) * 4,
    )
    checker.check(
        'control: the bound at alpha = 1/16, beta = 2/5 has k_1 = 4',
        exact_bound(Fraction(1, 16), Fraction(2, 5))
        == 1 + (Fraction(2, 5) - (_RHO * Fraction(3, 5))) * 4,
    )
    square = [
        (Fraction(1), Fraction(0)),
        (Fraction(2), Fraction(0)),
        (Fraction(2), Fraction(1)),
        (Fraction(1), Fraction(1)),
    ]
    lower_part, upper_part = split(square, Fraction(-1), Fraction(1))
    checker.check(
        'control: a diagonal splits a square into two triangles',
        (len(lower_part), len(upper_part)) == (3, 3),
    )
    crossed = True
    try:
        _level(
            [(Fraction(1, 16), Fraction(1, 8)), (Fraction(1, 16), quarter)], _ratio_low
        )
    except ArithmeticError:
        crossed = False
    checker.check('control: a segment that crosses a cut is rejected', not crossed)

    # check the kinds of the rows and the ends of their intervals
    kinds = [record['kind'] for record in records]
    opens = sorted(
        (record for record in records if record['kind'] == 'open'), key=_cell
    )
    points = sorted(
        (record for record in records if record['kind'] == 'point'), key=_cell
    )
    checker.check(
        'the file has 177 rows: 88 open intervals and 89 single values',
        (len(records), len(opens), len(points)) == (177, 88, 89)
        and set(kinds) == {'open', 'point'},
    )
    checker.check(
        'every open row has lo < hi and every single value has lo = hi',
        all(_cell(record)[0] < _cell(record)[1] for record in opens)
        and all(_cell(record)[0] == _cell(record)[1] for record in points),
    )

    # condition 1: the rows cover the range
    ends = [_cell(record) for record in opens]
    tiled = bool(ends) and (ends[0][0] == _LEFT) and (ends[-1][1] == _RIGHT)
    tiled = tiled and all(
        before[1] == after[0] for before, after in itertools.pairwise(ends)
    )
    checker.check('the open intervals tile (1/60, 1/16) end to end', tiled)
    breakpoints = [low for low, _ in ends] + [_RIGHT]
    checker.check(
        'the single values are exactly the 89 ends of the open intervals',
        [_cell(record)[0] for record in points] == breakpoints,
    )
    listed = {Fraction(1, n) for n in range(16, 61)}
    listed |= {Fraction(2, n) for n in range(33, 120, 2)}
    checker.check(
        'the ends are 1/N for 16 <= N <= 60 and 2/N for odd N from 33 to 119',
        set(breakpoints) == listed,
    )

    # conditions 2 to 5, row by row
    found = examine(records)
    fails = found['fails']
    least = found['least']
    print(
        f'periods checked: {found["periods"]}; '
        f'pieces with constant ceilings: {found["pieces"]}'
    )
    print(f'least margin, open intervals: {least["open"]}')
    print(f'least margin, single values: {least["point"]}')
    if found['room'] is not None:
        print(
            f'least room under a period bound: {found["room"][0]} at {found["room"][1]}'
        )
    checker.check(
        'every row has an integer m and distinct period indices from 1 to m - 1',
        not fails['indices'],
        detail=f'rows: {fails["indices"]}',
    )
    checker.check(
        'alpha < 1 - m alpha, and each period lies at or above alpha and below 1/2',
        not fails['window'],
        detail=f'rows: {fails["window"]}',
    )
    checker.check(
        'mu >= 0 and h_0 + q mu >= 1 on every row',
        not fails['saturation'],
        detail=f'rows: {fails["saturation"]}',
    )
    checker.check(
        'the bound for z_b is at most h_0 + (i - 1) mu on every selected period',
        (found['periods'] > 0) and not fails['bound'],
        detail=f'periods: {fails["bound"]}',
    )
    checker.check(
        'the quadratic of condition 5 is positive on [rho, 1] on every row',
        not fails['margin'],
        detail=f'rows: {fails["margin"]}',
    )
    checker.check(
        'each row records the minimizer and the margin found here',
        not fails['recorded'],
        detail=f'rows: {fails["recorded"]}',
    )
    checker.check(
        'the least margin over the open intervals is the printed 161883367/360000000000',
        least['open'] == _PRINTED_OPEN,
        detail=f'found: {least["open"]}',
    )
    checker.check(
        'the least margin over the single values is the printed 555389827/35156250000',
        least['point'] == _PRINTED_POINT,
        detail=f'found: {least["point"]}',
    )

    # confirm that the row checks refuse altered rows
    if opens and points:
        step = Fraction(1, 10**9)
        for label, record in (('open', opens[0]), ('single-value', points[0])):
            lowered = dict(record, h0=str(Fraction(record['h0']) - step))
            checker.check(
                f'control: the first {label} row with h_0 lowered by 10^-9 is refused',
                bool(examine([lowered])['fails']['bound']),
            )
        widened = dict(opens[0], periods=[1, *opens[0]['periods']])
        checker.check(
            'control: the first open row with the period j = 1 added is refused',
            bool(examine([widened])['fails']['window']),
        )
        longer = dict(opens[0], m=opens[0]['m'] + 1)
        checker.check(
            'control: the first open row with m raised by 1 has another margin',
            bool(examine([longer])['fails']['recorded']),
        )

    # recompute the paper's two printed constants outside the bank
    small_lower = (
        1 - (((Fraction(3, 4) * _DEFICIT) + _TAU) / (Fraction(3, 16) - (2 * _LEFT)))
    ) / 2
    small_upper = max(
        ((Fraction(3, 4) * _DEFICIT) + (2 * _LEFT)) / (Fraction(1, 4) + _LEFT),
        ((Fraction(9, 16) * _DEFICIT) + _LEFT) / (Fraction(1, 8) + _LEFT),
    )
    checker.check(
        'at alpha = 1/60 the lower bound exceeds the upper by the printed 343931/62900000',
        (small_lower - small_upper) == _PRINTED_SMALL,
        detail=f'found: {small_lower - small_upper}',
    )
    eta = Fraction(16, 17) - (_RHO * (1 + Fraction(1, 200 * 16 * 16)))
    checker.check(
        'at r = 16 the value of r eta is the printed 787231/43520000000',
        eta == _PRINTED_ETA,
        detail=f'found: {eta}',
    )
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
