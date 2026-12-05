---
name: group_theory/plasma_ai_2026_counts_orders_subgroups_symmetric_group/evidence
desc: |
  The held Lean formalization of the Problem 1162 count asymptotic and order
  laws, as its repository's tree at the pinned commit, with the inputs and
  records of a graded statement review and the reproduction script for its
  replay, which has not been run.
created: 2026-12-05T05:46:45Z
updated: 2026-12-05T06:41:47Z
---

# group_theory/plasma_ai_2026_counts_orders_subgroups_symmetric_group/evidence

[[group_theory/plasma_ai_2026_counts_orders_subgroups_symmetric_group/_index|..]]

[[group_theory/plasma_ai_2026_counts_orders_subgroups_symmetric_group/evidence/verify/_index|verify/]]: Statement-fidelity record for the seven Problem 1162 targets; no replay receipt yet.

***

The formalization is held as
[assets/erdos_1162_formalization.tar.gz](assets/erdos_1162_formalization.tar.gz):
the tree of [plasma-ai/erdos-1162](https://github.com/plasma-ai/erdos-1162) at
commit `06da04c85f98077d6ae3e5393f5b7a9915169efa`, made by `git archive` of
that commit and `gzip -n`. It holds the commit's 1,156 tracked files and leaves
out only the repository's Git history, which is that single commit. The tree
vendors no library: Mathlib and the other dependencies are fetched at the
revisions of its `lake-manifest.json`. The tree is under Apache-2.0, as its
`LICENSE` states.

`assets/statement_fidelity/` holds the inputs of the statement review:
`Challenge.lean`, with the four definitions and the seven target statements;
`mathematical_subject.md`, the paragraphs of the problem page, the claim page
and the card's result pages that the targets were compared against; and the
reviewer's assignment. The review of 2026-12-05, its grade of record and a
second grade are filed under
[[group_theory/plasma_ai_2026_counts_orders_subgroups_symmetric_group/evidence/verify/statement_fidelity/_index|statement fidelity]]:
verdict refutation-failed, and the claim found full against the problem's
Statement.

No replay of the tree has been run here, and this folder holds no build and
replay receipt; it is to be filed under `verify/` by the route of
`docs/verification.md` "A separate Lean formalization".

The reproduction script is [util/replay.sh](util/replay.sh); it has not been
run. From the corpus root, give it a fresh scratch directory:

```sh
bash library/group_theory/plasma_ai_2026_counts_orders_subgroups_symmetric_group/evidence/util/replay.sh WORKDIR
```

The `fetch` phase extracts the archive, compares it with the source repository
when that is reachable, and fetches the pinned toolchain's dependencies. The
`check` phase, under the sandbox profile [util/build.sb](util/build.sb) on
macOS, runs Comparator on the seven targets that the tree's `comparator.json`
selects, replays each target's full dependency closure in an empty kernel
environment, prints the axioms, builds the library and runs the tree's own
`scripts/StatementCheck.lean`, which imports modules outside the targets'
closures. It uses the corpus's shared
[Replay.lean](../../../number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/Replay.lean).
The tree holds about 174,000 lines of Lean in 1,140 files, about six times the
Problem 1131 formalization, so the run will take much longer than that one;
run one build at a time and allow tens of GB of disk. A successful run checks
the formal proof terms; it does not by itself check that their statements
express the intended mathematics.
