"""Grader's probe of the review's harness note on the bad-step legs.

The review's checklist says that a coloring of U missing a color fails the
bad-step legs of `scripted_runs.py`. This probe tests that note. It loads
`scripted_runs.py` from the same folder as a module (its main() is guarded, so
nothing else runs), applies first steps at b in which X gets all q colors and
U misses k of them, and records the flaw the algorithm takes next. When that
flaw is B_v it runs the review's own bad-step checks on the second step.

Expected, at the review's parameter point (Delta = 100, eps = 1/2, so
L = 100**(1/4), about 3.16, and q = 32):

  k = 1, 2  the next flaw is still B_v (|L_v| = k + 1 < L) and every bad-step
            leg passes, so missing a color does not fail those legs;
  k = 3, 5  the next flaw is B_b (|L_v| = k + 1 > L), so it is the "next flaw
            is B_v" leg that a coloring missing colors fails.

It prints one line per case and exits 1 if any expectation fails.

Run from the repository root:
nice -n 19 python3 -I library/extremal_graph_theory/joret_2021_tight_bounds_clique_chromatic_number/evidence/verify/proof_gap/util/grader_probe_legs.py
"""

import importlib.util
import pathlib
import sys

PROGRAM = pathlib.Path(__file__).resolve().parent / "scripted_runs.py"


def load_program():
    """Load scripted_runs.py as a module without running its main()."""
    spec = importlib.util.spec_from_file_location("scripted_runs", PROGRAM)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def outcome_missing(sr, k):
    """X gets colors 1..q bijectively; U gets colors 1..q-k cyclically."""
    outcome = {}
    for i, x in enumerate(sr.X):
        outcome[x] = i + 1
    for j, u in enumerate(sr.U):
        outcome[u] = j % (sr.Q - k) + 1
    return outcome


def main():
    sr = load_program()
    rank = list(range(sr.N_VERTICES))
    blank = [sr.BLANK] * sr.N_VERTICES
    expected = {1: ("B", sr.V), 2: ("B", sr.V), 3: ("B", sr.B), 5: ("B", sr.B)}
    bad = []
    for k, want in expected.items():
        col1, rec1 = sr.run_step(sr.B, blank, outcome_missing(sr, k))
        nxt = sr.least_flaw(sr.B, col1, rank)
        leg_failures = None
        if nxt == ("B", sr.V):
            before = len(sr.failures)
            sr.check_bad_step(sr.V, col1, f"probe k={k}")
            leg_failures = len(sr.failures) - before
        good = rec1["allowed"] and nxt == want
        if want == ("B", sr.V):
            good = good and leg_failures == 0
        print(("as expected  " if good else "UNEXPECTED   ")
              + f"U misses {k} colors: next flaw {nxt},"
              f" bad-step leg failures {leg_failures}")
        if not good:
            bad.append(k)
    if bad:
        print(f"{len(bad)} case(s) not as expected")
        return 1
    print("all cases as expected")
    return 0


if __name__ == "__main__":
    sys.exit(main())
