"""Check seven banks of rational certificates for a local exclusion.

Lemma 4 on the owning card considers a set B with maximum n and a retained
member a <= n/r of it, for r = 13, 14 and 15. The paper's proof (pp. 3-7)
excludes such a member by a finite calculation over the parameter p = n/a:
861 records in seven banks, for p up to 85 (r = 13) and up to 68 (r = 14,
15). This program was written from that text, not from the author's
verifiers. It reads the six JSON banks and the four envelope weights, and
checks in exact rational arithmetic (integers and fractions.Fraction; no
floating point) that every record satisfies what the proof asks of it, and
that the records cover the ranges the proof assigns.

Constants (p. 2): c = 1/(r+1), E = 200 r^3, s = 1/r + 1/E,
rho = 1 - c - 1/(200 r^2), tau = 10^-6, n_loc = 10^6 r E.

The visit bound (eq. (1), p. 3). For phase u in [0,1) and visit index j put
v = j + u. If 1 < p - v and p/2 < v (the visit is eligible) then
    z <= min(1, 1 + [p - (1+rho) v + kappa] / k),
with k = ceil(p - v), kappa = ceil(3v - 2p) when v >= 2p/3, and
k = ceil(2v - p), kappa = 0 otherwise. An ineligible visit has the bound 1.

The phase partition (p. 4). The strip 0 <= u < 1 is cut by u = 0 and the
lines u = p + i, u = (2p + i)/3, u = (p + i)/2. A stratum is a singleton cut
or an open band between consecutive cuts. H[l][j] is an upper bound of the
visit bound on stratum l over the parameter cell. The mass bound of a
stratum is q_l = (largest width at either end of the cell)/s + 10^-8.

How a bound on a continuum is proved here. A stratum over an open cell is a
convex set in the (p, u) plane (a quadrilateral or a segment). The program
takes the center of that set, reads the eligibility, the branch and the two
ceilings there, and then confirms from the corners that they are the same on
the whole relative interior: each ceiling argument is affine, so if its
corner values all lie in [N-1, N] and the center value is not an integer,
the ceiling is N at every interior point; the sign conditions are confirmed
the same way. With the ceilings fixed the bound is affine in (p, u), so its
supremum is the largest corner value. If the center is ineligible the bound
1 is used, which is always valid. A cell whose lines cross inside it, or
leave the strip inside it, is refused. For a closed cell the same table is
used after confirming that each stratum has the same ceilings at the two end
parameters themselves.

Conditions checked, by bank:

A. Aggregate banks (p. 4, eq. (3)): r = 13 on [16, 85], r = 14 on [14, 68],
   r = 15 on [15, 68]. A record has lo, hi, m, h0 and lambda.
   A1. m is an integer, 2 <= m, m + 1 <= lo; for r = 13, m = floor(lo) - 1.
   A2. lambda >= 0.
   A3. With H[l][j] for 1 <= j < m sorted increasingly and 1 appended,
       h_l = max_i (H_sorted[l][i] - i lambda), R = sum_l q_l (h_l - h0)_+,
       the least value on [rho, 1] of
           t^2/2 - (h0 + m lambda) t + m lambda rho - lambda tau hi - R
       is positive. The quadratic is convex with vertex h0 + m lambda, so
       the least value is at the nearest point of [rho, 1].
   A4. For r = 15, h0 >= every h_l (so R = 0).
   A5. The stored gap, worst_t and excess equal the least value, its
       minimizer and R.

B. Dual banks for r = 13 (p. 4, eq. (4); p. 5): B153, B155, B154. A record
   has lo, hi and nonnegative weights y on named rows; m = floor(lo) - 1.
   The columns are the pairs (stratum l, level h) with h in {0, 1} and the
   nonnegative H[l][j], 1 <= j < m. The rows, with coefficient on column
   (l, h) and right side b, are read from the names (the paper does not
   define the names; see _index.md):
     massMax          coefficient 1, b = 1
     bandL            coefficient [l = L], b = q_L
     suffixK          coefficient #{1 <= j <= K : H[l][j] < h} - (K + 1),
                      b = tau hi - (K + 1) rho, needs 1 <= K < m
     graphG           coefficient (G - h)_+, b = G^2 / 2
     extI_J_S_H       extreme-arc row (p. 5): coefficient +1 if l lies in
                      the lifted phase arc from cut I to cut J and h <= H,
                      -1 if l can meet the label arc ((p, p+W] mod 1 for
                      S = -1, [p-W, p) mod 1 for S = +1) somewhere on the
                      closed cell; b = H; needs 0 <= W < 1 and H >= 0
     mixed            (B154 only) the extra mass-cap row: coefficient
                      [l = 9] (branch holes) or [l = 13] (branch empty),
                      b = the stored cap
   B1. every weight is >= 0 and every name is one of the above.
   B2. min(0, min over columns of (y^T A)) - y^T b > 0.
   B3. the stored gap equals that margin.
   B4. (B154) q = min(12/1000, w_- - (1 - 3 y_-)/10 - 1/10000) > 0 and the
       five displayed inequalities of p. 5 hold; cap = (w_+ - q)/s + 10^-7
       on branch holes and 0 on branch empty; band 9 is the physical
       interval (0, (p-15)/3) and band 13 is (p-15, (p-14)/3).

C. Envelope bank B197 (pp. 5-6): 25 closed cells of width 1/200 on
   [13, 105/8], with the four weights of weights197.json.
   C1. the weights are the paper's alpha, beta, gamma, zeta, positive, sum 1.
   C2. on each cell the seven bands have the printed endpoints, and each
       visit 1..10 has fixed ceilings on each band, also at the two end
       parameters.
   C3. with U_j the clipped larger end value of the visit bound at relative
       phase x, and cost(x) = min(0, min over z in {U_j} + {1} of
       alpha + beta (#{j : U_j < z} - 11) + gamma (g1 - z)_+ + zeta (g2 - z)_+),
       the trapezoid sum of cost with 64 parts on every interval between
       consecutive crossings of the end lines and the constants 1, g1, g2
       (a lower bound of the integral, the cost being concave there), times
       the largest band width, summed over bands and divided by s, minus
       14 * 11 beta / (s E), minus R(hi), is positive.

D. Coverage (p. 6 table, p. 7): the open cells of each bank tile its range
   and its single values are exactly the endpoints; B154 has both branches
   on each of three equal closed cells; the ranges of r = 13 chain from 13
   to 85 without a gap; the analytic tails (p. 7) start at 85 and at 68.

E. Printed numbers: the least margins of p. 6 and p. 7, the counts, the
   tail margins of p. 7, the correction constant of p. 6, and (not part of
   the certificate files) the constants of Theorem 1 and Section 6.

F. Controls: altered records and altered coverage must be refused.

The fixed input is the folder assets/ beside this script, which holds the
author's seven files unchanged; _index.md says where they come from. A path
to another copy of that folder, given as the argument, is read in its place.
All arithmetic is exact, on Python integers and fractions. Dependencies are
the standard library and the installed root tools package. The run takes about
a quarter of a minute. The check covers the finite calculation
only: it does not check the deductions of the proof that lead to conditions
A to D, and it says nothing about the theorem that uses the lemma. The exit
code is 0 only if every record passes, every range is covered, every printed
number agrees and every control is refused; failures exit nonzero under -O
too.
"""

from __future__ import annotations

import collections
import copy
import hashlib
import json
import pathlib
import sys
from fractions import Fraction as F

import tools

DEFAULT_DATA = pathlib.Path(__file__).resolve().parent / 'assets'

ONE = F(1)
ZERO = F(0)
LATTICE = F(1, 10**8)
# counts of what was examined, printed per file for comparison with other runs
STATS = collections.Counter()


class GeometryError(ArithmeticError):
    """The phase geometry of a cell is not what the proof assumes."""


# ----------------------------------------------------------------------------
# exact helpers
# ----------------------------------------------------------------------------


def rat(value) -> F:
    """Read an exact rational from a JSON string or integer; refuse floats."""
    if isinstance(value, bool) or isinstance(value, float):
        raise ValueError(f'not an exact rational: {value!r}')
    if isinstance(value, int):
        return F(value)
    if isinstance(value, str):
        return F(value)
    raise ValueError(f'not an exact rational: {value!r}')


def ceil(x: F) -> int:
    return -((-x.numerator) // x.denominator)


def floor(x: F) -> int:
    return x.numerator // x.denominator


class Consts:
    """The constants of p. 2 for one arity."""

    def __init__(self, r: int):
        self.r = r
        self.c = F(1, r + 1)
        self.E = 200 * r**3
        self.s = F(1, r) + F(1, self.E)
        self.rho = 1 - self.c - F(1, 200 * r * r)
        self.theta = self.rho * self.s
        self.tau = F(1, 10**6)
        self.delta = F(1, 2 * r * r * (r + 1))
        self.T = 128 * r * r * (r + 1)
        self.eta = self.c - self.theta
        self.nloc = 10**6 * r * self.E


# ----------------------------------------------------------------------------
# phase geometry
# ----------------------------------------------------------------------------

# a line is (A, B): the phase u = A p + B
TOP = (ZERO, ONE)
FAMILIES = ((F(1), F(1)), (F(2, 3), F(1, 3)), (F(1, 2), F(1, 2)))


def val(line, p):
    return line[0] * p + line[1]


def family_lines(lo, hi):
    """Every line u = p+i, (2p+i)/3, (p+i)/2 that can meet [0,1] for lo <= p <= hi."""
    out = []
    for slope, step in FAMILIES:
        first = floor((0 - slope * hi) / step) - 1
        last = ceil((1 - slope * lo) / step) + 1
        for i in range(first, last + 1):
            out.append((slope, i * step))
    return out


class Stratum:
    __slots__ = ('cut', 'lower', 'upper', 'verts', 'width')

    def __init__(self, cut, lower, upper, verts, width):
        self.cut = cut
        self.lower = lower
        self.upper = upper
        self.verts = verts
        self.width = width


class Geometry:
    """The strata of one parameter cell, numbered cuts first, then bands (p. 4)."""

    def __init__(self, lo: F, hi: F):
        self.lo = lo
        self.hi = hi
        if lo > hi:
            raise GeometryError('lo > hi')
        if lo == hi:
            values = {ZERO}
            for line in family_lines(lo, lo):
                v = val(line, lo)
                if 0 <= v < 1:
                    values.add(v)
            lines = [(ZERO, v) for v in sorted(values)]
        else:
            kept = {(ZERO, ZERO)}
            for line in family_lines(lo, hi):
                a, b = val(line, lo), val(line, hi)
                if (a <= 0 and b <= 0) or (a >= 1 and b >= 1):
                    continue
                if not (0 <= a <= 1 and 0 <= b <= 1):
                    raise GeometryError('a phase line leaves the strip inside the cell')
                kept.add(line)
            lines = sorted(kept, key=lambda ln: (val(ln, lo) + val(ln, hi), ln[0]))
            for first, second in zip(lines, lines[1:]):
                if not (
                    val(first, lo) <= val(second, lo)
                    and val(first, hi) <= val(second, hi)
                ):
                    raise GeometryError('two phase lines cross inside the cell')
        self.lines = lines
        ends = (lo, hi) if lo < hi else (lo,)
        cuts = []
        bands = []
        for index, line in enumerate(lines):
            cuts.append(
                Stratum(True, line, line, [(p, val(line, p)) for p in ends], ZERO)
            )
            upper = lines[index + 1] if index + 1 < len(lines) else TOP
            verts = [(p, val(line, p)) for p in ends]
            verts += [(p, val(upper, p)) for p in reversed(ends)]
            width = max(val(upper, p) - val(line, p) for p in ends)
            bands.append(Stratum(False, line, upper, verts, width))
        self.ncuts = len(cuts)
        self.strata = cuts + bands
        self.reg = None
        self.H = None

    def tables(self, jmax: int, rho: F):
        """Fill reg[l][j] and H[l][j] for 1 <= j <= jmax."""
        self.reg = []
        self.H = []
        for stratum in self.strata:
            regs = [None] + [regime(stratum.verts, j) for j in range(1, jmax + 1)]
            self.reg.append(regs)
            self.H.append(
                [None]
                + [bound(stratum.verts, j, rho, regs[j]) for j in range(1, jmax + 1)]
            )
        return self

    def q(self, index: int, s: F) -> F:
        """The mass bound q_l of p. 4."""
        return self.strata[index].width / s + LATTICE


def regime(verts, j):
    """Return None (bound 1 is used) or the ceilings (k, kappa) of visit j,
    proved constant on the relative interior of the convex hull of verts."""
    count = len(verts)
    centre = (sum(pt[0] for pt in verts) / count, sum(pt[1] for pt in verts) / count)

    def above_a(pt):  # p - v - 1 > 0  <=>  b > a
        return pt[0] - (j + pt[1]) - 1

    def below_half(pt):  # 2v - p > 0  <=>  b < n/2
        return 2 * (j + pt[1]) - pt[0]

    def branch(pt):  # 3v - 2p >= 0  <=>  b <= n/3
        return 3 * (j + pt[1]) - 2 * pt[0]

    def low_k(pt):  # p - v
        return pt[0] - (j + pt[1])

    if not (above_a(centre) > 0 and below_half(centre) > 0):
        return None
    if any(above_a(pt) < 0 or below_half(pt) < 0 for pt in verts):
        raise GeometryError('eligibility changes inside a stratum')

    def level(argument):
        centre_value = argument(centre)
        n = ceil(centre_value)
        if centre_value == n:
            if any(argument(pt) != n for pt in verts):
                raise GeometryError('a ceiling changes inside a stratum')
        elif any(not (n - 1 <= argument(pt) <= n) for pt in verts):
            raise GeometryError('a ceiling changes inside a stratum')
        return n

    side = branch(centre)
    if side > 0:
        if any(branch(pt) < 0 for pt in verts):
            raise GeometryError('the branch changes inside a stratum')
        k, kappa = level(low_k), level(branch)
    elif side < 0:
        if any(branch(pt) > 0 for pt in verts):
            raise GeometryError('the branch changes inside a stratum')
        k, kappa = level(below_half), 0
    else:
        if any(branch(pt) != 0 for pt in verts):
            raise GeometryError('the branch changes inside a stratum')
        k, kappa = level(low_k), 0
    if k < 1:
        raise GeometryError('nonpositive ceiling k')
    return (k, kappa)


def bound(verts, j, rho, reg):
    """The largest corner value of the visit bound with fixed ceilings, clipped at 1."""
    if reg is None:
        return ONE
    k, kappa = reg
    best = max(1 + (pt[0] - (1 + rho) * (j + pt[1]) + kappa) / k for pt in verts)
    return min(ONE, best)


def confirm_closed(geom: Geometry, jmax: int, rho: F, with_cuts: bool):
    """Confirm that the tables of an open cell hold at its two end parameters.

    At each end, every band of positive width there (and every cut, when
    asked) must be a stratum of the single-parameter geometry with the same
    ceilings for each eligible visit.
    """
    for end in (geom.lo, geom.hi):
        point = Geometry(end, end).tables(jmax, rho)
        cut_at = {}
        band_at = {}
        for index, stratum in enumerate(point.strata):
            low, high = val(stratum.lower, end), val(stratum.upper, end)
            if stratum.cut:
                cut_at[low] = index
            else:
                band_at[(low, high)] = index
        for index, stratum in enumerate(geom.strata):
            low, high = val(stratum.lower, end), val(stratum.upper, end)
            if stratum.cut:
                if not with_cuts:
                    continue
                other = cut_at.get(low)
            else:
                if low == high:
                    continue
                other = band_at.get((low, high))
            if other is None:
                raise GeometryError(
                    'a stratum is cut at an end parameter of a closed cell'
                )
            for j in range(1, jmax + 1):
                here = geom.reg[index][j]
                if here is not None and point.reg[other][j] != here:
                    raise GeometryError(
                        'ceilings differ at an end parameter of a closed cell'
                    )


# ----------------------------------------------------------------------------
# A. aggregate banks
# ----------------------------------------------------------------------------


def check_aggregate(rec: dict, k: Consts, lam_key: str, kind_required: bool):
    """Check conditions A1 to A5 on one record. Return (reasons, margin)."""
    reasons = []
    lo, hi = rat(rec['lo']), rat(rec['hi'])
    m = rec['m']
    if isinstance(m, bool) or not isinstance(m, int):
        return ['m is not an integer'], None
    h0 = rat(rec['h0'])
    lam = rat(rec[lam_key])
    if lo > hi:
        return ['lo > hi'], None
    kind = rec.get('kind')
    if kind_required or kind is not None:
        if kind not in ('open', 'point') or (kind == 'open') != (lo < hi):
            reasons.append('A0: kind does not match lo and hi')
    if not (m >= 2 and m + 1 <= lo):
        return reasons + ['A1: need 2 <= m and m + 1 <= lo'], None
    if k.r == 13 and m != floor(lo) - 1:
        reasons.append('A1: for r = 13 need m = floor(lo) - 1')
    if lam < 0:
        reasons.append('A2: lambda < 0')
    geom = Geometry(lo, hi).tables(m - 1, k.rho)
    STATS['strata'] += len(geom.strata)
    STATS['visit bounds'] += len(geom.strata) * (m - 1)
    excess = ZERO
    dominated = True
    peak = None
    for index in range(len(geom.strata)):
        row = sorted(geom.H[index][1:]) + [ONE]
        h_l = max(row[i] - i * lam for i in range(m))
        peak = h_l if peak is None else max(peak, h_l)
        if h_l > h0:
            dominated = False
            excess += geom.q(index, k.s) * (h_l - h0)
    if peak == h0:
        STATS['records where h0 equals the largest h_l'] += 1
    vertex = h0 + m * lam
    t = max(k.rho, min(ONE, vertex))
    margin = t * t / 2 - vertex * t + m * lam * k.rho - lam * k.tau * hi - excess
    if margin <= 0:
        reasons.append(f'A3: least value of the quadratic is {margin} <= 0')
    if k.r == 15 and not dominated:
        reasons.append('A4: h0 does not dominate every h_l')
    if rat(rec['gap']) != margin:
        reasons.append(f'A5: stored gap {rec["gap"]} differs from {margin}')
    if 'worst_t' in rec and rat(rec['worst_t']) != t:
        reasons.append(f'A5: stored worst_t {rec["worst_t"]} differs from {t}')
    if 'excess' in rec and rat(rec['excess']) != excess:
        reasons.append(f'A5: stored excess {rec["excess"]} differs from {excess}')
    return reasons, margin


# ----------------------------------------------------------------------------
# B. dual banks for r = 13
# ----------------------------------------------------------------------------


def arc_row(name: str, geom: Geometry):
    """Read an extreme-arc row (p. 5). Return (sources, targets, level).

    The source arc is the lifted phase arc from cut i1 to cut i2 (cut index
    i >= ncuts means cut i - ncuts moved up by one period), of width W < 1.
    A source stratum is one lying between the two cuts, the end cuts
    included. For S = -1 the labels have phases in (p, p + W] mod 1, for
    S = +1 in [p - W, p) mod 1. A target stratum is one that satisfies, at
    one end of the cell each, the two affine inequalities that any meeting
    with the label arc implies; this is a superset of the strata that meet
    the arc at some parameter of the closed cell.
    """
    parts = name[3:].split('_')
    if len(parts) != 4:
        raise ValueError(f'unreadable row name {name}')
    i1, i2, sign, level = int(parts[0]), int(parts[1]), int(parts[2]), F(parts[3])
    if sign not in (-1, 1) or not (0 <= i1 < i2) or level < 0:
        raise ValueError(f'unreadable row name {name}')
    n = geom.ncuts
    ends = (geom.lo, geom.hi)

    def lifted(i):
        turns, index = divmod(i, n)
        return tuple(val(geom.lines[index], p) + turns for p in ends)

    start, stop = lifted(i1), lifted(i2)
    width = tuple(stop[e] - start[e] for e in (0, 1))
    if not all(0 <= w < 1 for w in width):
        raise GeometryError(f'{name}: the arc width is not in [0, 1)')
    sources = set()
    for i in range(i1, i2 + 1):
        sources.add(i % n)
        if i < i2:
            sources.add(n + (i % n))
    if sign == -1:
        open_end = ends  # the arc is (A, B]
        closed_end = tuple(ends[e] + width[e] for e in (0, 1))
        a_side, b_side = open_end, closed_end
    else:
        a_side = tuple(ends[e] - width[e] for e in (0, 1))  # the arc is [A, B)
        b_side = ends
    targets = set()
    shifts = range(floor(min(a_side)) - 2, ceil(max(b_side)) + 2)
    for index, stratum in enumerate(geom.strata):
        low0 = tuple(val(stratum.lower, p) for p in ends)
        high0 = tuple(val(stratum.upper, p) for p in ends)
        for shift in shifts:
            low = tuple(x + shift for x in low0)
            high = tuple(x + shift for x in high0)
            if stratum.cut:
                if sign == -1:
                    hit = any(a_side[e] < low[e] for e in (0, 1)) and any(
                        low[e] <= b_side[e] for e in (0, 1)
                    )
                else:
                    hit = any(a_side[e] <= low[e] for e in (0, 1)) and any(
                        low[e] < b_side[e] for e in (0, 1)
                    )
            else:
                hit = any(low[e] < b_side[e] for e in (0, 1)) and any(
                    high[e] > a_side[e] for e in (0, 1)
                )
            if hit:
                targets.add(index)
                break
    return sources, targets, level


def dual_margin(weights: dict, geom: Geometry, m: int, k: Consts, mixed=None):
    """Return (reasons, margin) for condition B1 and the left side of eq. (4).

    ``mixed`` is None or (stratum index, right side) for the extra row of B154.
    """
    reasons = []
    rows = []  # (weight, kind, data, right side)
    for name, raw in weights.items():
        weight = rat(raw)
        if weight < 0:
            reasons.append(f'B1: negative weight on {name}')
        if name == 'massMax':
            rows.append((weight, 'mass', None, ONE))
        elif name.startswith('band'):
            index = int(name[4:])
            if not (0 <= index < len(geom.strata)):
                reasons.append(f'B1: {name} names no stratum')
                continue
            rows.append((weight, 'band', index, geom.q(index, k.s)))
        elif name.startswith('suffix'):
            count = int(name[6:])
            if not (1 <= count < m):
                reasons.append(f'B1: {name} needs 1 <= K < m = {m}')
                continue
            rows.append(
                (weight, 'suffix', count, k.tau * geom.hi - (count + 1) * k.rho)
            )
        elif name.startswith('graph'):
            g = F(name[5:])
            if g < 0:
                reasons.append(f'B1: {name} has g < 0')
                continue
            rows.append((weight, 'graph', g, g * g / 2))
        elif name.startswith('ext'):
            sources, targets, level = arc_row(name, geom)
            rows.append((weight, 'ext', (sources, targets, level), level))
            STATS['extreme-arc rows'] += 1
        elif name == 'mixed' and mixed is not None:
            rows.append((weight, 'band', mixed[0], mixed[1]))
        else:
            reasons.append(f'B1: unknown row name {name}')
    right = sum((weight * b for weight, _, _, b in rows), ZERO)
    least = None
    for index in range(len(geom.strata)):
        caps = geom.H[index]
        levels = {ZERO, ONE} | {cap for cap in caps[1:] if cap >= 0}
        STATS['columns'] += len(levels)
        for h in levels:
            total = ZERO
            for weight, kind, data, _ in rows:
                if kind == 'mass':
                    total += weight
                elif kind == 'band':
                    if data == index:
                        total += weight
                elif kind == 'suffix':
                    missing = sum(1 for j in range(1, data + 1) if caps[j] < h)
                    total += weight * (missing - (data + 1))
                elif kind == 'graph':
                    if data > h:
                        total += weight * (data - h)
                else:
                    sources, targets, level = data
                    if index in sources and h <= level:
                        total += weight
                    if index in targets:
                        total -= weight
            if least is None or total < least:
                least = total
    margin = min(ZERO, least) - right
    return reasons, margin


def check_dual(rec: dict, k: Consts, closed: bool = False):
    """Check B1 to B3 on a record of B153 or B155 (and the rows of B154)."""
    lo, hi = rat(rec['lo']), rat(rec['hi'])
    if lo > hi:
        return ['lo > hi'], None
    m = floor(lo) - 1
    if not (m >= 2 and m + 1 <= lo):
        return ['need 2 <= m and m + 1 <= lo'], None
    geom = Geometry(lo, hi).tables(m - 1, k.rho)
    STATS['strata'] += len(geom.strata)
    STATS['visit bounds'] += len(geom.strata) * (m - 1)
    STATS['weights equal to zero'] += sum(
        1 for raw in rec['weights'].values() if rat(raw) == 0
    )
    mixed = None
    reasons = []
    if closed:
        if not lo < hi:
            return ['a closed cell needs lo < hi'], None
        confirm_closed(geom, m - 1, k.rho, with_cuts=True)
        extra, mixed = check_b154_extra(rec, k, geom, lo, hi)
        reasons += extra
    more, margin = dual_margin(rec['weights'], geom, m, k, mixed)
    reasons += more
    if margin <= 0:
        reasons.append(f'B2: the margin of eq. (4) is {margin} <= 0')
    if rat(rec['gap']) != margin:
        reasons.append(f'B3: stored gap {rec["gap"]} differs from {margin}')
    return reasons, margin


def check_b154_extra(rec: dict, k: Consts, geom: Geometry, lo: F, hi: F):
    """Condition B4. Return (reasons, (stratum of the extra row, its right side))."""
    reasons = []
    q = rat(rec['q'])
    cap = rat(rec['cap'])
    branch = rec.get('branch')
    w_minus = (lo - 15) / 3
    w_plus = (hi - 15) / 3
    y_minus = lo - 15
    y_plus = (hi - 14) / 3
    r0 = hi / k.nloc
    if q != min(F(12, 1000), w_minus - (1 - 3 * y_minus) / 10 - F(1, 10000)):
        reasons.append('B4: q is not min(12/1000, w_- - (1 - 3y_-)/10 - 1/10000)')
    if q <= 0:
        reasons.append('B4: q <= 0')
    tests = (
        ('20q <= 9(w_- - R0)', 20 * q <= 9 * (w_minus - r0)),
        ('10q <= 1/4', 10 * q <= F(1, 4)),
        ('1 - 3y_- <= 10(w_- - q - R0)', 1 - 3 * y_minus <= 10 * (w_minus - q - r0)),
        ('11q <= 1 - 2y_+', 11 * q <= 1 - 2 * y_plus),
        ('1/2 <= 11(w_- - q - R0)', F(1, 2) <= 11 * (w_minus - q - r0)),
    )
    for label, holds in tests:
        if not holds:
            reasons.append(f'B4: {label} fails')
    # physical position is (p - u) mod 1: band 9 must be (0, (p-15)/3) and
    # band 13 must be (p-15, (p-14)/3)
    lines = geom.lines
    good = (
        geom.ncuts == 7
        and lines[2] == (F(2, 3), F(-10))
        and lines[3] == (F(1), F(-15))
        and lines[6] == (F(2, 3), F(-28, 3))
        and geom.strata[9].lower == lines[2]
        and geom.strata[9].upper == lines[3]
        and geom.strata[13].lower == lines[6]
        and geom.strata[13].upper == TOP
    )
    if not good:
        reasons.append('B4: bands 9 and 13 are not the physical intervals of p. 5')
    if branch == 'holes':
        if cap != (w_plus - q) / k.s + F(1, 10**7):
            reasons.append('B4: cap is not (w_+ - q)/s + 10^-7')
        mixed = (9, cap)
    elif branch == 'empty':
        if cap != 0:
            reasons.append('B4: cap is not 0 on the empty branch')
        mixed = (13, cap)
    else:
        reasons.append('B4: branch is neither holes nor empty')
        mixed = None
    return reasons, mixed


# ----------------------------------------------------------------------------
# C. the envelope bank B197
# ----------------------------------------------------------------------------

PAPER_WEIGHTS = tuple(
    F(x, 10**12) for x in (454214438767, 64887776967, 357538358933, 123359425333)
)
G1 = F(862061, 946400)
G2 = F(23, 25)
B197_LO = F(13)
B197_HI = F(105, 8)
B197_BANDS = (
    (ZERO, ZERO),
    (F(1, 2), F(-13, 2)),
    (F(2, 3), F(-26, 3)),
    (F(1), F(-13)),
    (F(2, 3), F(-25, 3)),
    (F(1, 2), F(-6)),
    (F(2, 3), F(-8)),
)


def envelope_cost(us, weights):
    """min(0, min over z in {U_j} + {1} of the per-residue cost) (p. 5)."""
    alpha, beta, gamma, zeta = weights
    best = ZERO
    for z in list(us) + [ONE]:
        missing = sum(1 for u in us if u < z)
        value = alpha + beta * (missing - 11)
        if G1 > z:
            value += gamma * (G1 - z)
        if G2 > z:
            value += zeta * (G2 - z)
        if value < best:
            best = value
    return best


def check_envelope_cell(lo: F, hi: F, weights, k: Consts, parts: int = 64):
    """Check C2 and C3 on one closed cell. Return (reasons, margin)."""
    alpha, beta, gamma, zeta = weights
    reasons = []
    geom = Geometry(lo, hi).tables(10, k.rho)
    if tuple(geom.lines) != B197_BANDS:
        return ['C2: the bands are not the seven printed ones'], None
    confirm_closed(geom, 10, k.rho, with_cuts=False)
    total = ZERO
    for b in range(geom.ncuts):
        stratum = geom.strata[geom.ncuts + b]
        regs = geom.reg[geom.ncuts + b]
        ends = {}
        for j in range(1, 11):
            if regs[j] is None:
                continue
            kk, kappa = regs[j]
            pair = []
            for p in (lo, hi):
                low = val(stratum.lower, p)
                width = val(stratum.upper, p) - low
                pair.append(
                    (
                        1 + (p - (1 + k.rho) * (j + low) + kappa) / kk,
                        -(1 + k.rho) * width / kk,
                    )
                )
            ends[j] = pair
        atoms = {(ONE, ZERO), (G1, ZERO), (G2, ZERO)}
        for pair in ends.values():
            atoms.update(pair)
        atoms = sorted(atoms)
        cuts = {ZERO, ONE}
        for i, (a0, a1) in enumerate(atoms):
            for b0, b1 in atoms[i + 1 :]:
                if a1 != b1:
                    x = (b0 - a0) / (a1 - b1)
                    if 0 < x < 1:
                        cuts.add(x)
        cuts = sorted(cuts)
        STATS['order intervals'] += len(cuts) - 1

        def uppers(x):
            out = []
            for j in range(1, 11):
                if j in ends:
                    out.append(min(ONE, max(c0 + c1 * x for c0, c1 in ends[j])))
                else:
                    out.append(ONE)
            return out

        integral = ZERO
        for x0, x1 in zip(cuts, cuts[1:]):
            step = (x1 - x0) / parts
            values = [
                envelope_cost(uppers(x0 + i * step), weights) for i in range(parts + 1)
            ]
            integral += step * (sum(values) - (values[0] + values[-1]) / 2)
            if any(
                values[i - 1] + values[i + 1] > 2 * values[i] for i in range(1, parts)
            ):
                reasons.append('C3: the cost is not concave between two crossings')
        total += stratum.width * integral
    budget = (
        alpha * F(k.E + 11, k.E + 13)
        + beta * (k.tau * hi - 11 * k.rho)
        + gamma * G1 * G1 / 2
        + zeta * G2 * G2 / 2
    )
    correction = 14 * 11 * beta / (k.s * k.E)
    margin = total / k.s - correction - budget
    if margin <= 0:
        reasons.append(f'C3: the margin is {margin} <= 0')
    return reasons, margin


def read_weights197(data: dict):
    """Condition C1. Return (reasons, weights)."""
    table = data['weights']
    names = ('cap', 's10', 'g862061/946400', 'g23/25')
    if tuple(table.keys()) != names and set(table.keys()) != set(names):
        return [f'C1: weight names are {sorted(table.keys())}'], None
    weights = tuple(rat(table[name]) for name in names)
    reasons = []
    if weights != PAPER_WEIGHTS:
        reasons.append("C1: the weights are not the paper's alpha, beta, gamma, zeta")
    if any(w <= 0 for w in weights) or sum(weights) != 1:
        reasons.append('C1: the weights are not positive with sum 1')
    return reasons, weights


def envelope_cells():
    return [(B197_LO + F(i, 200), B197_LO + F(i + 1, 200)) for i in range(25)]


# ----------------------------------------------------------------------------
# D. coverage
# ----------------------------------------------------------------------------


def tiling(cells, components):
    """Check that open cells tile each component and single values are the endpoints.

    ``cells`` is a list of (lo, hi); ``components`` a list of (start, stop).
    Return a list of reasons (empty when the coverage is exact).
    """
    reasons = []
    opens = sorted((lo, hi) for lo, hi in cells if lo < hi)
    points = sorted(lo for lo, hi in cells if lo == hi)
    if len(set(opens)) != len(opens) or len(set(points)) != len(points):
        reasons.append('a cell is repeated')
    wanted_points = []
    used = 0
    for start, stop in components:
        chain = [cell for cell in opens if start <= cell[0] and cell[1] <= stop]
        used += len(chain)
        if not chain or chain[0][0] != start or chain[-1][1] != stop:
            reasons.append(f'the open cells do not reach the ends of [{start}, {stop}]')
        for before, after in zip(chain, chain[1:]):
            if before[1] != after[0]:
                reasons.append(f'gap or overlap between {before[1]} and {after[0]}')
        wanted_points += [cell[0] for cell in chain] + ([chain[-1][1]] if chain else [])
    if used != len(opens):
        reasons.append('an open cell lies outside the range')
    if points != sorted(set(wanted_points)):
        reasons.append(
            'the single values are not exactly the endpoints of the open cells'
        )
    return reasons


def b154_coverage(recs):
    start, stop = F(1941, 128), F(973, 64)
    third = (stop - start) / 3
    wanted = sorted(
        (start + i * third, start + (i + 1) * third, branch)
        for i in range(3)
        for branch in ('empty', 'holes')
    )
    found = sorted((rat(r['lo']), rat(r['hi']), r.get('branch')) for r in recs)
    if found != wanted:
        return ['the records are not both branches on three equal closed cells']
    return []


# ----------------------------------------------------------------------------
# running a bank
# ----------------------------------------------------------------------------


class BankResult:
    def __init__(self, label):
        self.label = label
        self.count = 0
        self.passed = 0
        self.failures = []  # (record name, reasons)
        self.margins = []  # (lo, hi, margin, tag)
        self.coverage = []

    @property
    def ok(self):
        return self.count > 0 and self.passed == self.count and not self.coverage

    def least(self, want_open=None):
        chosen = [
            m
            for lo, hi, m, _ in self.margins
            if m is not None and (want_open is None or (lo < hi) == want_open)
        ]
        return min(chosen) if chosen else None


def run_records(label, recs, checker):
    result = BankResult(label)
    for position, rec in enumerate(recs):
        result.count += 1
        name = f'#{position} [{rec.get("lo")}, {rec.get("hi")}]'
        if 'branch' in rec:
            name += f' {rec["branch"]}'
        try:
            reasons, margin = checker(rec)
        except GeometryError as error:
            reasons, margin = [f'geometry: {error}'], None
        except (
            KeyError,
            ValueError,
            TypeError,
            ZeroDivisionError,
            IndexError,
        ) as error:
            reasons, margin = [f'malformed record: {error!r}'], None
        if reasons:
            result.failures.append((name, reasons))
        else:
            result.passed += 1
        try:
            result.margins.append(
                (rat(rec['lo']), rat(rec['hi']), margin, rec.get('branch'))
            )
        except (KeyError, ValueError, ZeroDivisionError):
            pass
    return result


def cells_of(recs):
    return [(rat(r['lo']), rat(r['hi'])) for r in recs]


K13, K14, K15 = Consts(13), Consts(14), Consts(15)


def run_b152_13(recs):
    result = run_records(
        'B152 r=13', recs, lambda rec: check_aggregate(rec, K13, 'lam', False)
    )
    result.coverage = tiling(cells_of(recs), [(F(16), F(85))])
    return result


def run_b152_14(recs):
    result = run_records(
        'B152 r=14', recs, lambda rec: check_aggregate(rec, K14, 'slope', True)
    )
    result.coverage = tiling(cells_of(recs), [(F(14), F(68))])
    return result


def run_b152_15(recs):
    result = run_records(
        'B152 r=15', recs, lambda rec: check_aggregate(rec, K15, 'slope', True)
    )
    result.coverage = tiling(cells_of(recs), [(F(15), F(68))])
    return result


B153_COMPONENTS = [(F(1685, 128), F(1941, 128)), (F(973, 64), F(16))]


def run_b153(data):
    recs = data['records']
    result = run_records('B153', recs, lambda rec: check_dual(rec, K13))
    result.coverage = tiling(cells_of(recs), B153_COMPONENTS)
    stored = [(rat(c[0]), rat(c[1])) for c in data.get('components', [])]
    if stored != B153_COMPONENTS or not all(
        c[2] is True and c[3] is True for c in data.get('components', [])
    ):
        result.coverage.append(
            'the stored components are not the two closed ranges of p. 6'
        )
    return result


def run_b155(data):
    recs = data['records']
    result = run_records('B155', recs, lambda rec: check_dual(rec, K13))
    result.coverage = tiling(cells_of(recs), [(F(105, 8), F(1685, 128))])
    if data.get('r') != 13:
        result.coverage.append('the file does not say r = 13')
    if data.get('fail') != []:
        result.coverage.append('the file lists failed cells')
    return result


def run_b154(recs):
    result = run_records('B154', recs, lambda rec: check_dual(rec, K13, closed=True))
    result.coverage = b154_coverage(recs)
    return result


def run_b197(data):
    result = BankResult('B197')
    reasons, weights = read_weights197(data)
    if weights is None:
        result.count = 25
        result.failures.append(('weights', reasons))
        return result
    for lo, hi in envelope_cells():
        result.count += 1
        try:
            cell_reasons, margin = check_envelope_cell(lo, hi, weights, K13)
        except GeometryError as error:
            cell_reasons, margin = [f'geometry: {error}'], None
        cell_reasons = reasons + cell_reasons
        if cell_reasons:
            result.failures.append((f'cell [{lo}, {hi}]', cell_reasons))
        else:
            result.passed += 1
        result.margins.append((lo, hi, margin, None))
    cells = envelope_cells()
    if (
        cells[0][0] != B197_LO
        or cells[-1][1] != B197_HI
        or any(a[1] != b[0] for a, b in zip(cells, cells[1:]))
    ):
        result.coverage.append('the 25 closed cells do not tile [13, 105/8]')
    return result


# ----------------------------------------------------------------------------
# E. printed numbers
# ----------------------------------------------------------------------------

PRINTED_MIN = {
    'B197': F(
        10203676512554210479965809136138041, 81404559665679650400000000000000000000
    ),
    'B155': F(61821641069130847, 1135680000000000000000),
    'B153': F(1949757360228421, 227136000000000000000),
    'B154': F(3268350365710407363899911, 4798389960000000000000000000),
    'B152 r=13': F(28428986503, 2366000000000),
}
PRINTED_OPEN_POINT = {
    'B152 r=14': (110, 111, F(9058829, 7056000000), F(18118099, 14112000000)),
    'B152 r=15': (
        106,
        107,
        F(9551961133, 3600000000000),
        F(795279181681, 24300000000000),
    ),
}
PRINTED_COUNTS = {
    'B197': 25,
    'B155': 81,
    'B153': 38,
    'B154': 6,
    'B152 r=13': 277,
    'B152 r=14': 221,
    'B152 r=15': 213,
}
PRINTED_TAIL = {
    13: (F(1, 85), F(3553380943, 1721594550000)),
    14: (F(1, 68), F(11374634107, 5818583400000)),
    15: (F(1, 68), F(4596123167, 178119900000)),
}
PRINTED_CORRECTION = F(1665452942153, 5633500000000000)
PRINTED_EPSILON = {
    13: F(16907, 311886120000),
    14: F(7843, 193616640000),
    15: F(5627, 182250000000),
}
PRINTED_C = {13: 356, 14: 378, 15: 400}
PRINTED_AMBIENT = {
    13: 143376349125503504928225025952174722362532,
    14: 761809445126295346175737956182669716407705,
    15: 3651680612152895656239062113322578935845040,
}
PRINTED_DIGITS = {13: 41, 14: 41, 15: 42}


def tail_margin(k: Consts, alpha: F):
    """The analytic tail of p. 7 at one alpha. Return (margin, side conditions hold)."""
    lam_minus, lam_plus = F(19, 80), F(49, 120)
    d0 = 1 - k.rho
    width = lam_plus - lam_minus - 2 * alpha
    lower = (1 - (d0 * (1 - lam_minus) + k.tau) / width) / 2
    upper = max(
        (d0 * (1 - lam_minus) + 2 * alpha) / (lam_minus + alpha),
        (d0 * (1 - lam_plus) + alpha) / (1 - 2 * lam_plus + alpha),
    )
    side = (
        width > 0
        and lower > 0
        and 2 * lam_minus > d0 * (1 - lam_minus)
        and 1 - 2 * lam_plus > d0 * (1 - lam_plus)
    )
    return lower - upper, side


def transfer_constants(k: Consts):
    """The constants of Lemma 7, Theorem 1 and Section 6 (pp. 7-10)."""
    r = k.r
    g = F(r - 3, (r + 1) * (r**3 - r**2 - 2))
    h = g - F(1, k.E)
    big_l = max(F(k.nloc), F(2 * k.T), F(2 * k.E + 1), F(ceil((2 * k.E + 1) / h)))
    c = 1
    while c**5 < big_l:
        c += 1
    eps = min(k.eta / 3, k.delta / 2, h / 8)
    n1 = ceil(
        max(
            big_l,
            F(3 * (k.E + 1)) / (2 * k.eta),
            F(4 * (2 * k.E + 1)) / k.delta,
            F(4 * (2 * k.E + 1)) / h,
            (4 * c / h) ** 5,
        )
    )
    m_star = ceil(max(F(3 * n1) / (2 * k.eta), 60 * (1 / k.eta + 2)))
    return c, eps, m_star, h


# ----------------------------------------------------------------------------
# main
# ----------------------------------------------------------------------------

FILES = (
    ('r13/rebuild152_13.json', 'B152 r=13', run_b152_13),
    ('r13/certificates153_scan.json', 'B153', run_b153),
    ('r13/rebuild154_13.json', 'B154', run_b154),
    ('r13/certificates155_13.json', 'B155', run_b155),
    ('r14-r15/certificates152_capacity.json', 'B152 r=14', run_b152_14),
    ('r14-r15/certificates152.json', 'B152 r=15', run_b152_15),
    ('weights197.json', 'B197', run_b197),
)


def controls(loaded, tally):
    """F. Altered records and altered coverage must be refused."""
    print('\n== controls: altered data must be refused ==')

    def refused(label, result, needle):
        texts = [reason for _, reasons in result.failures for reason in reasons]
        texts += result.coverage
        hit = (not result.ok) and any(needle in text for text in texts)
        tally.check(
            f'control: {label} -> refused ({needle})', hit, detail=str(texts[:2])
        )

    # aggregate banks
    recs = loaded['B152 r=13']
    rec = dict(recs[0], h0=str(rat(recs[0]['h0']) + F(1, 10)))
    refused(
        'B152 r=13, first record, h0 raised by 1/10',
        run_records('x', [rec], lambda x: check_aggregate(x, K13, 'lam', False)),
        'A3',
    )
    rec = dict(recs[0], m=recs[0]['m'] + 1)
    refused(
        'B152 r=13, first record, m raised by 1',
        run_records('x', [rec], lambda x: check_aggregate(x, K13, 'lam', False)),
        'A1',
    )
    rec = dict(recs[0], lam=str(rat(recs[0]['lam']) + F(1, 10**9)))
    refused(
        'B152 r=13, first record, lambda raised by 10^-9',
        run_records('x', [rec], lambda x: check_aggregate(x, K13, 'lam', False)),
        'A5',
    )
    rec = dict(recs[0], hi='35/2')
    refused(
        'B152 r=13, first record, hi moved from 33/2 to 35/2 (crosses p = 17)',
        run_records('x', [rec], lambda x: check_aggregate(x, K13, 'lam', False)),
        'geometry',
    )
    refused(
        'B152 r=13, one record removed',
        run_b152_13(recs[:5] + recs[6:]),
        'gap or overlap',
    )

    recs = loaded['B152 r=14']
    rec = dict(recs[1], h0=str(rat(recs[1]['h0']) + F(1, 10)))
    refused(
        'B152 r=14, first open record, h0 raised by 1/10',
        run_records('x', [rec], lambda x: check_aggregate(x, K14, 'slope', True)),
        'A3',
    )
    with_excess = next(r for r in recs if rat(r['excess']) != 0)
    rec = dict(with_excess, h0=str(rat(with_excess['h0']) - F(1, 100)))
    refused(
        'B152 r=14, first record with an excess, h0 lowered by 1/100',
        run_records('x', [rec], lambda x: check_aggregate(x, K14, 'slope', True)),
        'A3',
    )
    rec = dict(recs[1], slope='-1/1000')
    refused(
        'B152 r=14, first open record, slope made negative',
        run_records('x', [rec], lambda x: check_aggregate(x, K14, 'slope', True)),
        'A2',
    )

    recs = loaded['B152 r=15']
    rec = dict(recs[1], h0=str(rat(recs[1]['h0']) - F(1, 10)))
    refused(
        'B152 r=15, first open record, h0 lowered by 1/10',
        run_records('x', [rec], lambda x: check_aggregate(x, K15, 'slope', True)),
        'A4',
    )
    rec = dict(recs[1], slope=str(rat(recs[1]['slope']) / 2))
    refused(
        'B152 r=15, first open record, slope halved',
        run_records('x', [rec], lambda x: check_aggregate(x, K15, 'slope', True)),
        'A3',
    )
    altered = copy.deepcopy(recs)
    altered[3]['hi'] = '63/4'
    refused(
        'B152 r=15, one open cell shortened', run_b152_15(altered), 'gap or overlap'
    )

    # dual banks
    data = loaded['B153']
    rec = copy.deepcopy(data['records'][0])
    rec['weights']['massMax'] = str(rat(rec['weights']['massMax']) + F(1, 100))
    refused(
        'B153, first record, weight of massMax raised by 1/100',
        run_records('x', [rec], lambda x: check_dual(x, K13)),
        'B2',
    )
    rec = copy.deepcopy(data['records'][0])
    del rec['weights']['suffix9']
    refused(
        'B153, first record, row suffix9 dropped',
        run_records('x', [rec], lambda x: check_dual(x, K13)),
        'B2',
    )
    rec = copy.deepcopy(data['records'][0])
    rec['weights']['suffix12'] = '1/100'
    refused(
        'B153, first record, row suffix12 added (K = m)',
        run_records('x', [rec], lambda x: check_dual(x, K13)),
        'B1',
    )
    altered = copy.deepcopy(data)
    del altered['records'][20]
    refused('B153, one single value removed', run_b153(altered), 'single values')

    data = loaded['B155']
    rec = copy.deepcopy(data['records'][1])
    name = next(n for n in rec['weights'] if n.startswith('ext6_10'))
    del rec['weights'][name]
    refused(
        'B155, first open record, one extreme-arc row dropped',
        run_records('x', [rec], lambda x: check_dual(x, K13)),
        'B2',
    )
    rec = copy.deepcopy(data['records'][1])
    rec['weights']['ext6_14_-1_1/2'] = '1/100'
    refused(
        'B155, first open record, an arc of width over one period added',
        run_records('x', [rec], lambda x: check_dual(x, K13)),
        'geometry',
    )
    rec = copy.deepcopy(data['records'][1])
    rec['weights']['graph93/100'] = '-' + rec['weights']['graph93/100']
    refused(
        'B155, first open record, a weight made negative',
        run_records('x', [rec], lambda x: check_dual(x, K13)),
        'B1',
    )

    recs = loaded['B154']
    rec = dict(recs[0], q='1/250')
    refused(
        'B154, first record, q changed from 609/160000 to 1/250',
        run_records('x', [rec], lambda x: check_dual(x, K13, closed=True)),
        'B4',
    )
    rec = dict(recs[0], cap=str(rat(recs[0]['cap']) + F(1, 10)))
    refused(
        'B154, first record, cap raised by 1/10',
        run_records('x', [rec], lambda x: check_dual(x, K13, closed=True)),
        'B2',
    )
    rec = dict(recs[1], branch='holes')
    refused(
        'B154, second record, branch empty relabelled holes',
        run_records('x', [rec], lambda x: check_dual(x, K13, closed=True)),
        'B4',
    )
    refused('B154, one record removed', run_b154(recs[:5]), 'both branches')

    # envelope
    data = copy.deepcopy(loaded['B197'])
    table = data['weights']
    table['s10'], table['g23/25'] = table['g23/25'], table['s10']
    reasons, weights = read_weights197(data)
    cell_reasons, _ = check_envelope_cell(F(13), F(2601, 200), weights, K13)
    tally.check(
        'control: B197, weights s10 and g23/25 exchanged -> refused (C1 and C3)',
        any('C1' in x for x in reasons) and any('C3' in x for x in cell_reasons),
        detail=str(reasons + cell_reasons),
    )
    shifted = tuple(
        w + d for w, d in zip(PAPER_WEIGHTS, (F(-1, 100), F(1, 100), ZERO, ZERO))
    )
    cell_reasons, _ = check_envelope_cell(F(13), F(2601, 200), shifted, K13)
    tally.check(
        'control: B197, 1/100 moved from alpha to beta -> refused (C3)',
        any('C3' in x for x in cell_reasons),
        detail=str(cell_reasons),
    )


def main() -> int:
    """Check the certificate files and return the verdict code."""
    # parse the interface
    parser = tools.evidence_parser(
        'Check seven banks of rational certificates for a local exclusion.', quick=False
    )
    parser.add_argument(
        'data',
        nargs='?',
        type=pathlib.Path,
        default=DEFAULT_DATA,
        help='another copy of the folder of certificate files to check in place of the held one',
    )
    args = parser.parse_args()
    base = args.data
    tally = tools.Checker()
    print(f'data folder: {base.name}')

    print('\n== constants (p. 2 and p. 4) ==')
    for k in (K13, K14, K15):
        top = 85 if k.r == 13 else 68
        tally.check(
            f'r = {k.r}: eta > 0, n_loc >= 2T, and 1/(s a) <= {top}/(10^6 (E + r)) < 10^-8',
            k.eta > 0
            and k.nloc >= 2 * k.T
            and F(top, 10**6 * k.E) < LATTICE
            and F(top) / (k.s * k.nloc) < LATTICE,
        )

    results = {}
    loaded = {}
    rows = []
    for relative, label, runner in FILES:
        path = base / relative
        raw = path.read_bytes()
        digest = hashlib.sha256(raw).hexdigest()
        data = json.loads(raw)
        loaded[label] = data
        STATS.clear()
        result = runner(data)
        results[label] = result
        rows.append((relative, digest, result.count, result.passed))
        print(f'\n== {relative} ({label}) ==')
        print(f'  sha256 {digest}')
        print(f'  records {result.count}, passed {result.passed}')
        print(
            '  examined: ' + ', '.join(f'{STATS[key]} {key}' for key in sorted(STATS))
        )
        if label == 'B197':
            for lo, hi, margin, _ in result.margins:
                print(f'  cell [{lo}, {hi}] margin {margin}')
        for name, reasons in result.failures[:5]:
            print(f'  FAIL {name}: ' + '; '.join(reasons))
        if len(result.failures) > 5:
            print(f'  ... and {len(result.failures) - 5} more failing records')
        tally.check(
            f'{label}: every record passes',
            result.passed == result.count and result.count > 0,
        )
        tally.check(
            f'{label}: coverage', not result.coverage, detail='; '.join(result.coverage)
        )
        tally.check(
            f"{label}: the paper's count of {PRINTED_COUNTS[label]} records",
            result.count == PRINTED_COUNTS[label],
            detail=f'found {result.count}',
        )
        if label in PRINTED_MIN:
            least = result.least()
            print(f'  least margin {least}')
            tally.check(
                f'{label}: least margin equals the printed one',
                least == PRINTED_MIN[label],
            )
        else:
            n_open, n_point, min_open, min_point = PRINTED_OPEN_POINT[label]
            opens = sum(1 for lo, hi, _, _ in result.margins if lo < hi)
            points = sum(1 for lo, hi, _, _ in result.margins if lo == hi)
            print(f'  open cells {opens}, single values {points}')
            print(
                f'  least margin, open {result.least(True)}; single values {result.least(False)}'
            )
            tally.check(
                f'{label}: counts and least margins equal the printed ones',
                (opens, points, result.least(True), result.least(False))
                == (n_open, n_point, min_open, min_point),
            )

    print('\n== coverage of r = 13 as a whole and the analytic tails (pp. 6-7) ==')
    chain = [
        (B197_LO, B197_HI),
        (F(105, 8), F(1685, 128)),
        B153_COMPONENTS[0],
        (F(1941, 128), F(973, 64)),
        B153_COMPONENTS[1],
        (F(16), F(85)),
    ]
    tally.check(
        'r = 13: the bank ranges chain from 13 to 85 with shared endpoints only',
        chain[0][0] == 13
        and chain[-1][1] == 85
        and all(a[1] == b[0] for a, b in zip(chain, chain[1:])),
    )
    unresolved = [(rat(a), rat(b)) for a, b in loaded['B153'].get('unresolved', [])]
    merged = []
    for a, b in sorted(unresolved):
        if merged and merged[-1][1] == a:
            merged[-1] = (merged[-1][0], b)
        else:
            merged.append((a, b))
    tally.check(
        'B153: its list "unresolved" is exactly [13, 1685/128] and [1941/128, 973/64]',
        merged == [(F(13), F(1685, 128)), (F(1941, 128), F(973, 64))],
        detail=str(merged),
    )
    for k in (K13, K14, K15):
        alpha, printed = PRINTED_TAIL[k.r]
        margin, side = tail_margin(k, alpha)
        top = F(85) if k.r == 13 else F(68)
        tally.check(
            f'r = {k.r}: the bank stops at p = {top} = 1/alpha, where the tail margin is the printed {printed}',
            margin == printed and side and 1 / alpha == top and margin > 0,
            detail=f'found {margin}',
        )
    total = sum(result.count for result in results.values())
    passed = sum(result.passed for result in results.values())
    tally.check('the records number 861 in all', total == 861, detail=f'found {total}')

    print('\n== other printed numbers ==')
    tally.check(
        'p. 6: 14 * 11 beta / (s E) = 1665452942153/5633500000000000',
        14 * 11 * PAPER_WEIGHTS[1] / (K13.s * K13.E) == PRINTED_CORRECTION,
    )
    for k in (K13, K14, K15):
        c, eps, m_star, h = transfer_constants(k)
        tally.check(
            f'r = {k.r} (not certificate data): C = {PRINTED_C[k.r]}, epsilon_r, the ambient'
            f' threshold (r+1) M_* and the digit count of M_* are the printed ones',
            c == PRINTED_C[k.r]
            and eps == PRINTED_EPSILON[k.r]
            and (k.r + 1) * m_star == PRINTED_AMBIENT[k.r]
            and len(str(m_star)) == PRINTED_DIGITS[k.r]
            and 0 < h < k.c,
            detail=f'C = {c}, eps = {eps}, (r+1) M_* = {(k.r + 1) * m_star}',
        )

    try:
        controls(loaded, tally)
    except (
        GeometryError,
        KeyError,
        ValueError,
        TypeError,
        IndexError,
        StopIteration,
    ) as error:
        tally.check('controls could be built from the data', False, detail=repr(error))

    print('\n== summary ==')
    print(f'{"file":44} {"records":>7} {"passed":>6}  sha256')
    for relative, digest, count, good in rows:
        print(f'{relative:44} {count:7d} {good:6d}  {digest}')
    print(f'{"total":44} {total:7d} {passed:6d}')
    return tally.finish()


if __name__ == '__main__':
    sys.exit(main())
