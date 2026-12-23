# evidence: manual
"""Check Le's bound for non-solvable groups through order 40319.

From the repository root, with GAP set to the GAP 4.16.1 executable, run
    uv run --no-sync python wiki/problems/covering_systems/E0274/claims/evidence/verify/le_whole_claim/main.py

The full check needs PerfGrp 1.0.0 and a C++20 compiler named c++. Allow
several minutes. The referee rebuilds the group data and all 2535 bounds
for orders 1440 through 40319. The grader checks the bounds separately,
including the six refined maxima. Both use exact arithmetic. The argument
and its literature and catalogue assumptions are in review.md.
The optional --quick runs just the referee's controls without GAP.
"""

from __future__ import annotations

import pathlib
import subprocess
import sys

import tools

__all__ = ['main']

CHECKS = pathlib.Path(__file__).resolve().parent / 'util'


def main() -> int:
    """Run the recorded checks in dependency order and propagate failures."""
    args = tools.evidence_parser("Check Le's bound for Problem 274.").parse_args()
    checker = tools.Checker()
    python = [sys.executable, '-I', '-B']

    # The grader consumes the two tables that the referee regenerates and checks.
    command = [*python, CHECKS / 'referee' / 'check.py']
    if args.quick:
        command.append('--quick')
    result = subprocess.run(command, check=False)
    checker.check(
        'referee controls only' if args.quick else 'referee census and bounds',
        result.returncode == 0,
        f'exit {result.returncode}',
    )
    if checker.passed and not args.quick:
        result = subprocess.run([*python, CHECKS / 'grading' / 'check.py'], check=False)
        checker.check(
            'independent grading checks',
            result.returncode == 0,
            f'exit {result.returncode}',
        )
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
