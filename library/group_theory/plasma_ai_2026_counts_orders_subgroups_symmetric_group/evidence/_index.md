---
name: group_theory/plasma_ai_2026_counts_orders_subgroups_symmetric_group/evidence
desc: |
  The held Lean formalization of the Problem 1162 count asymptotic and order
  laws, as its repository's tree at the pinned commit, with statement-review
  inputs and this corpus's verification records.
created: 2026-12-05T05:46:45Z
updated: 2026-12-05T10:40:20Z
---

# group_theory/plasma_ai_2026_counts_orders_subgroups_symmetric_group/evidence

[[group_theory/plasma_ai_2026_counts_orders_subgroups_symmetric_group/_index|..]]

[[group_theory/plasma_ai_2026_counts_orders_subgroups_symmetric_group/evidence/verify/_index|verify/]]: Kernel replay and statement-fidelity records for the seven Problem 1162
targets, with the Palomar registry's run, reported and not counted.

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

The
[[group_theory/plasma_ai_2026_counts_orders_subgroups_symmetric_group/evidence/verify/replay_receipt|build and replay receipt]]
of 2026-12-05 is filed under `verify/` as well. The
[[group_theory/plasma_ai_2026_counts_orders_subgroups_symmetric_group/evidence/verify/registry_record|registry record]]
gives the Palomar registry's verification run of the same commit, reported and
not counted, with copies of the registry's entry and run report under
`verify/registry/`.

The reproduction script is [util/replay.sh](util/replay.sh). From the corpus
root, give it a fresh scratch directory:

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
The tree holds about 174,000 lines of Lean in 1,140 files. With Mathlib's
prebuilt cache the whole run, the fetching included, took about an hour on the
machine of the receipt; run one build at a time and allow tens of GB of disk. A
successful run checks the formal proof terms; it does not by itself check that
their statements express the intended mathematics.

These records follow the route of `docs/verification.md` "A separate Lean
formalization".
