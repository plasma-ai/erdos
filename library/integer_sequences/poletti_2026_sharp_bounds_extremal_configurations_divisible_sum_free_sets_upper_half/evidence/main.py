"""Search small maxima for upper-half sets with property P_r.

A set has property P_r when no member divides a sum of exactly r strictly
larger members, repetitions allowed. For r = 3 and every maximum M from 1
to 72, and for r = 4 and every M from 1 to 80, enumerate every set in
(M/2, M] with maximum M and property P_r that has at least
Q = ceil(M / (r + 1)) members. Check that a set with more than Q members
exists exactly at M = 3, 7, 8, 11 (r = 3) and at M = 4, 5, 10 (r = 4), and
that for 32 <= M <= 72 (r = 3) and 41 <= M <= 80 (r = 4) the sets with Q
members are exactly the interval [f + 1, M] and, when M = r mod (r + 1),
the set [f, M] without M - 1, where f = M - Q; at M = 31 and M = 40 they
are not.

Every maximum searched lies far below the threshold 128 r^2 (r + 1) of
Theorem 2 on the owning card, which claims nothing there. The search shows
how that statement behaves at small maxima and proves no case of it.

Use the repository environment; dependencies are the standard library and
the installed root tools package. See _index.md for the complete command.
The default is the full search, about a minute; --quick stops
at M = 56 (r = 3) and M = 60 (r = 4) and takes a few seconds. The search
is exhaustive and deterministic, in exact integer arithmetic. Failures
exit nonzero under -O too.
"""

from __future__ import annotations

import itertools
import sys

import tools

__all__ = [
    'zero_in_fold',
    'has_property',
    'admissible_sets',
    'stated_extremal',
    'main',
]

# fix the arities searched, each with its full and its quick largest maximum
_LARGEST = {3: (72, 56), 4: (80, 60)}
# record the maxima at which a set with more than Q members exists
_EXCEEDS = {3: [3, 7, 8, 11], 4: [4, 5, 10]}
# record the least maximum from which the largest sets are the stated ones
_STATED_FROM = {3: 32, 4: 41}
# bound the maxima on which the search is compared with direct enumeration
_DIRECT_LARGEST = 18


def zero_in_fold(residues: set[int], modulus: int, r: int) -> bool:
    """Return whether zero is a sum of exactly r of the residues."""
    full = (1 << modulus) - 1
    reach = 0
    for residue in residues:
        reach |= 1 << residue
    for _ in range(r - 1):
        step = 0
        for residue in residues:
            step |= (reach << residue) | (reach >> (modulus - residue))
        reach = step & full
    return bool(reach & 1)


def has_property(members: tuple[int, ...], r: int) -> bool:
    """Return whether the set has property P_r, by listing every sum."""
    for pivot in members:
        larger = [member for member in members if member > pivot]
        for summands in itertools.combinations_with_replacement(larger, r):
            if sum(summands) % pivot == 0:
                return False
    return True


def admissible_sets(r: int, maximum: int, least: int) -> list[tuple[int, ...]]:
    """Return every set in the upper half with property P_r and enough members.

    The sets have the given maximum, lie in (maximum/2, maximum] and have at
    least ``least`` members; each is listed from its maximum downward.
    """
    low = (maximum // 2) + 1
    found: list[tuple[int, ...]] = []
    chosen = [maximum]

    def extend(candidate: int) -> None:
        """Decide the candidate and every smaller one."""
        # stop when the remaining candidates cannot reach the least size
        if len(chosen) + (candidate - low + 1) < least:
            return
        if candidate < low:
            found.append(tuple(chosen))
            return
        # leave the candidate out
        extend(candidate - 1)
        # take the candidate when no sum of r chosen members is a multiple
        residues = {member % candidate for member in chosen}
        if (0 not in residues) and not zero_in_fold(residues, candidate, r):
            chosen.append(candidate)
            extend(candidate - 1)
            chosen.pop()

    extend(maximum - 1)
    return found


def stated_extremal(r: int, maximum: int) -> set[tuple[int, ...]]:
    """Return the sets that Theorem 2 names as the ones with Q members."""
    size = -(-maximum // (r + 1))
    floor = maximum - size
    stated = {tuple(range(maximum, floor, -1))}
    if maximum % (r + 1) == r:
        shifted = tuple(
            member for member in range(maximum, floor - 1, -1) if member != maximum - 1
        )
        stated.add(shifted)
    return stated


def _direct_sets(r: int, maximum: int, least: int) -> set[tuple[int, ...]]:
    """Return the same sets as the search, by testing every subset."""
    low = (maximum // 2) + 1
    below = range(maximum - 1, low - 1, -1)
    found: set[tuple[int, ...]] = set()
    for count in range(max(least - 1, 0), len(below) + 1):
        for rest in itertools.combinations(below, count):
            members = (maximum, *rest)
            if has_property(members, r):
                found.add(members)
    return found


def main() -> int:
    """Run the search and return its verdict code."""
    # parse the interface and choose the ranges
    parser = tools.evidence_parser(
        'Search small maxima for upper-half sets with property P_r.'
    )
    args = parser.parse_args()
    checker = tools.Checker()

    # exercise both predicates on the paper's two examples
    first = (5, 6, 9)
    second = (5, 7, 8)
    checker.check('{5, 6, 9} has property P_3', has_property(first, 3))
    checker.check('{5, 6, 9} lacks property P_2', not has_property(first, 2))
    checker.check('{5, 7, 8} has property P_3', has_property(second, 3))
    checker.check('15 = 6 + 9 is found modulo 5', zero_in_fold({1, 4}, 5, 2))
    checker.check(
        'no triple sum of 6, 9 is zero modulo 5', not zero_in_fold({1, 4}, 5, 3)
    )

    # compare the search with direct enumeration on the smallest maxima
    for r in _LARGEST:
        agree = True
        for maximum in range(1, _DIRECT_LARGEST + 1):
            least = -(-maximum // (r + 1))
            searched = set(admissible_sets(r, maximum, least))
            agree = agree and (searched == _direct_sets(r, maximum, least))
        checker.check(
            f'r = {r}: search equals direct enumeration for M <= {_DIRECT_LARGEST}',
            agree,
        )

    # search every maximum of each arity and compare with the recorded facts
    for r, (full, quick) in _LARGEST.items():
        largest = quick if args.quick else full
        exceeds: list[int] = []
        differs: list[int] = []
        sets_seen = 0
        for maximum in range(1, largest + 1):
            size = -(-maximum // (r + 1))
            found = admissible_sets(r, maximum, size)
            sets_seen += len(found)
            if any(len(members) > size for members in found):
                exceeds.append(maximum)
            at_size = {members for members in found if len(members) == size}
            if at_size != stated_extremal(r, maximum):
                differs.append(maximum)
        print(
            f'r = {r}: maxima 1 to {largest}; sets with at least Q members: {sets_seen}'
        )
        checker.check(
            name=f'r = {r}: a set exceeds Q exactly at M = {_EXCEEDS[r]}',
            ok=exceeds == _EXCEEDS[r],
            detail=f'found at: {exceeds}',
        )
        start = _STATED_FROM[r]
        checker.check(
            name=f'r = {r}: the sets with Q members are as stated for M >= {start}',
            ok=all(maximum < start for maximum in differs),
            detail=f'differ at: {differs}',
        )
        checker.check(
            name=f'r = {r}: they are not as stated at M = {start - 1}',
            ok=(start - 1) in differs,
        )
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
