"""Check the witness and the search measurements of the small-set audit.

Checked clauses:

1. Rational certificates (rational_certificates.md). The ten binary rows
   have integer sums 11 under a = (1, ..., 10), determinant 11, the displayed
   integer combination equal to 11 e_1, e_1 in the rational row span but not
   in the span modulo 11, and the displayed ordering of F_11 minus zero has
   distinct partial sums.
2. The published search (index page). An exact replica of the zero-sum
   search in the source's code record (util/replica.py) runs to exhaustion
   for n = 5, ..., 13 with the node, terminal, skip and depth counts stated
   on the page; no terminal node closes only by a rational certificate, and
   no node is childless.
3. The omitted branches (index page). The same rules with the omitted
   wrap-around arcs added, for n = 6, 7 and 8, give the counts stated on the
   page, and here too no terminal node closes only by a rational certificate.
   So the rational certificates are a gap in the method, shown by clause 1's
   witness, and are not observed in any measured tree.
4. The complete search (complete_search.md). For k = 4, ..., 10 the search
   of util/complete_search.py refutes every counterexample to the zero-sum
   lifting step with exact integer certificates, and never meets a node
   without a usable ordering. Its node counts depend on the seeded ordering
   heuristic and are printed, not checked.

Arithmetic: exact integers throughout, with int64 batches guarded against
overflow; rational spans by rank modulo 2^61 - 1, exact here by Hadamard's
bound (util/replica.py). Deterministic: the ordering heuristic is seeded.

Quick mode: clause 2 for n <= 9, clause 3 for n <= 7, clause 4 for k <= 8.
Nothing here replays the source's own search at its stated sizes, checks
its Recursive Lemma, or treats the non-zero-sum lifting step.

Run from the repository root:
    uv run --no-sync python wiki/research/graham_small_set_search/evidence/main.py

Dependencies: NumPy and SymPy from the repository environment, and the root
``tools`` package. Runtime: about six minutes; under a minute with --quick.
"""

from __future__ import annotations

import sys
import time
from itertools import accumulate

from sympy import Matrix
from util import replica
from util.complete_search import ZeroSumSearch

from tools import Checker, evidence_parser

PUBLISHED = {
    5: dict(nodes=34, terminal=29, skipped=2, depth=3),
    6: dict(nodes=126, terminal=115, skipped=7, depth=3),
    7: dict(nodes=259, terminal=241, skipped=12, depth=4),
    8: dict(nodes=809, terminal=771, skipped=28, depth=4),
    9: dict(nodes=1491, terminal=1432, skipped=44, depth=5),
    10: dict(nodes=4174, terminal=4052, skipped=97, depth=5),
    11: dict(nodes=7331, terminal=7144, skipped=150, depth=5),
    12: dict(nodes=18462, terminal=18094, skipped=307, depth=6),
    13: dict(nodes=32351, terminal=31775, skipped=482, depth=6),
}

WRAPPED = {
    6: dict(nodes=126, terminal=115, depth=3),
    7: dict(nodes=1605, terminal=1497, depth=5),
    8: dict(nodes=7239, terminal=6906, depth=6),
}


def modular_rank(rows: list[list[int]], prime: int) -> int:
    """Compute rank by exact Gaussian elimination in the indicated field."""
    matrix = [[entry % prime for entry in row] for row in rows]
    pivot = 0
    for column in range(len(matrix[0])):
        selected = next(
            (index for index in range(pivot, len(matrix)) if matrix[index][column]),
            None,
        )
        if selected is None:
            continue
        matrix[pivot], matrix[selected] = matrix[selected], matrix[pivot]
        inverse = pow(matrix[pivot][column], -1, prime)
        matrix[pivot] = [(value * inverse) % prime for value in matrix[pivot]]
        for index, row in enumerate(matrix):
            if index != pivot and row[column]:
                scale = row[column]
                matrix[index] = [
                    (value - scale * basis) % prime
                    for value, basis in zip(row, matrix[pivot], strict=True)
                ]
        pivot += 1
        if pivot == len(matrix):
            break
    return pivot


def check_witness(checker: Checker) -> None:
    """Clause 1: the characteristic-eleven witness."""
    supports = [
        (1, 10),
        (2, 9),
        (3, 8),
        (4, 7),
        (5, 6),
        (1, 2, 8),
        (1, 3, 7),
        (2, 3, 6),
        (1, 4, 6),
        (2, 4, 5),
    ]
    rows = [[int(index in support) for index in range(1, 11)] for support in supports]
    matrix = Matrix(rows)
    elements = Matrix(range(1, 11))
    checker.check(
        'ten proper nonempty binary supports', all(0 < sum(row) < 10 for row in rows)
    )
    checker.check(
        'integer row sums all equal eleven', list(matrix * elements) == [11] * 10
    )
    checker.check(
        'all elements are nonzero and distinct modulo eleven',
        len({a % 11 for a in elements}) == 10 and all(a % 11 for a in elements),
    )
    checker.check('exact determinant is eleven', matrix.det() == 11)
    weights = Matrix([0, 0, -2, -5, -1, 2, 5, -3, 4, 1])
    unit = [1] + [0] * 9
    checker.check(
        'displayed integer certificate gives eleven times e1',
        matrix.T * weights == 11 * Matrix(unit),
    )
    checker.check(
        'rational span contains e1',
        matrix.rank() == matrix.col_join(Matrix([unit])).rank() == 10,
    )
    checker.check(
        'modular span does not contain e1',
        modular_rank(rows, 11) == 9 and modular_rank([*rows, unit], 11) == 10,
    )
    order = [1, 2, 4, 8, 5, 10, 9, 7, 3, 6]
    sums = [value % 11 for value in accumulate(order)]
    checker.check(
        'displayed order uses every nonzero residue once',
        sorted(order) == list(range(1, 11)),
    )
    checker.check(
        'displayed partial sums are distinct',
        sums == [1, 3, 7, 4, 9, 8, 6, 2, 5, 0] and len(set(sums)) == 10,
    )


def check_published(checker: Checker, sizes: list[int]) -> None:
    """Clause 2: the replica of the published search."""
    for n in sizes:
        stats = replica.run(n)
        want = PUBLISHED[n]
        got = {key: stats[key] for key in want}
        checker.check(f'published search at n={n} has the stated counts', got == want,
                      f'{got}')
        checker.check(
            f'published search at n={n}: no rational-only closure, no childless node',
            stats['rational_only'] == 0 and stats['childless'] == 0,
            f'{stats}',
        )


def check_wrapped(checker: Checker, sizes: list[int]) -> None:
    """Clause 3: the published rules with the omitted arcs added."""
    for n in sizes:
        stats = replica.run(n, wrap=True)
        want = WRAPPED[n]
        got = {key: stats[key] for key in want}
        checker.check(f'with wrap-around arcs at n={n}, the stated counts', got == want,
                      f'{got}')
        checker.check(
            f'with wrap-around arcs at n={n}: no rational-only closure',
            stats['rational_only'] == 0,
            f'{stats}',
        )


def check_complete(checker: Checker, sizes: list[int]) -> None:
    """Clause 4: the complete search for the zero-sum lifting step."""
    for k in sizes:
        start = time.time()
        search = ZeroSumSearch(k)
        ok = search.run()
        print(f'    k={k}: {search.nodes} nodes, depth {search.max_depth}, '
              f'{time.time() - start:.1f}s')
        checker.check(f'complete search refutes every counterexample at k={k}',
                      ok and search.stuck == 0)


def main() -> int:
    """Run the four clauses and propagate every failed obligation to the exit."""
    args = evidence_parser(__doc__ or '').parse_args()
    sys.setrecursionlimit(100000)
    checker = Checker()
    check_witness(checker)
    check_published(checker, list(range(5, 10 if args.quick else 14)))
    check_wrapped(checker, [6, 7] if args.quick else [6, 7, 8])
    check_complete(checker, list(range(4, 9 if args.quick else 11)))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
