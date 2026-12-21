---
name: group_theory/plasma_ai_2026_group_counts_below_powers_of_two/evidence
desc: |
  The complete source tree for Problem 1160, including the paper, the
  computations and the separate Lean formalization with 41 targets.
created: 2026-12-17T08:50:21Z
updated: 2026-12-20T02:20:52Z
---

# group_theory/plasma_ai_2026_group_counts_below_powers_of_two/evidence

[[group_theory/plasma_ai_2026_group_counts_below_powers_of_two/_index|..]]

[[group_theory/plasma_ai_2026_group_counts_below_powers_of_two/evidence/verify/_index|verify/]]: Statement review and Plasma AI's reported checks of the 41 Problem 1160
targets by Lean's kernel and con-ron. No independent replay receipt is
filed.

***

The [archive](assets/erdos_1160_formalization.tar.gz) holds all 6,882
files of the tree identified on the [[group_theory/plasma_ai_2026_group_counts_below_powers_of_two/_index|source card]], at
commit `9227238a3b0f33dab835ff61abf13090d9863b58` of
[plasma-ai/erdos-1160](https://github.com/plasma-ai/erdos-1160).
It was made with `git archive` and `gzip -n`. It omits only Git history.
The tree includes the vendored OddOrder modules with their license and
the adapted modules with their notices. The project license is Apache-2.0.
Lake fetches the nine dependencies at the revisions of `lake-manifest.json`.

The graded
[[group_theory/plasma_ai_2026_group_counts_below_powers_of_two/evidence/verify/statement_fidelity/_index|statement review]]
checks the mathematical readings of the targets and the scope of the
separate reduction. The
[[group_theory/plasma_ai_2026_group_counts_below_powers_of_two/evidence/verify/_index|verification record]]
also gives Plasma AI's reported checks and their limits.

## Written proof

The paper is `paper/group_counts_below_powers_of_two.pdf`. The README
lists the prerequisites. To prepare for offline verification, run this
command from the extracted source root while connected to the network.

```sh
python3 -B blueprint/assets/horn_counts.py
```

This downloads Max Horn's group counts, checks the source and extract
digests and writes `.lake/horn_group_data.json`. Keep that file in place.
From the same root, run `bash blueprint/verify.sh` offline to compare the
pointwise calculations with the bundled reference outputs. If the file
is missing, the script tries to download the data.

`python3 -B blueprint/simple_census.py --check-upstream` separately
compares the simple-group list with Breuer's GAP catalogue online.
These checks do not audit the mathematical estimates used in the programs.

## Lean proof terms

From the corpus root, obtain the archive with Git LFS if it is still a
pointer. Give [util/replay.sh](util/replay.sh) a new or empty folder
outside the repository. Run one build at a time.

```sh
bash library/group_theory/plasma_ai_2026_group_counts_below_powers_of_two/evidence/util/replay.sh WORKDIR
```

The `fetch` phase extracts the archive and fetches the pinned tools and
dependencies. When the source is reachable, it compares the files and
their executable bits with a fresh Git archive. A difference produces
a warning and the run continues.

The `check` phase requires a completed fetch for this revision and refuses a
prebuilt `Solution.olean`. Comparator needs `landrun` on Linux. On macOS
the check uses [the sandbox profile](util/build.sb) to deny network access.

The script runs Comparator on the 41 targets, uses the shared
[Replay.lean](../../../number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/Replay.lean)
on each, prints their axioms and runs `scripts/StatementCheck.lean` after
building the library. The statement check includes the separate four-input
theorem. The replay does not cover the four premises or the written proof.
For each target the script requires a complete replay record with no
unsafe or partial constants and exactly the axioms `propext`,
`Classical.choice` and `Quot.sound`. It checks that the kernel replay
succeeded, the target types and statement closures match and the
verdict is `RESULT: PASS`. It stops on a missing or repeated check.
