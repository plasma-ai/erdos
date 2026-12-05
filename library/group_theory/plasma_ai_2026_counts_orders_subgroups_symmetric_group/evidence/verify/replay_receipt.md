---
name: group_theory/plasma_ai_2026_counts_orders_subgroups_symmetric_group/evidence/verify/replay_receipt
title: "Replay receipt: Plasma AI's Problem 1162 formalization"
desc: |
  Successful pinned build, Comparator, axiom checks and empty-environment
  kernel replay of the seven Problem 1162 targets.
created: 2026-12-05T07:53:40Z
updated: 2026-12-05T07:53:40Z
---

***

**Examination date:** 2026-12-05 UTC. **Subject:** the external
[plasma-ai/erdos-1162](https://github.com/plasma-ai/erdos-1162) repository at
`06da04c85f98077d6ae3e5393f5b7a9915169efa`, specifically `Solution.lean`,
`Challenge.lean`, `comparator.json`, and the complete dependency closures of the
seven declarations listed below. This receipt records mechanical checks; the
separate
[[group_theory/plasma_ai_2026_counts_orders_subgroups_symmetric_group/evidence/verify/statement_fidelity/grade|graded statement review]]
checks their mathematical meaning.

## Source and environment

The run was [the reproduction script](../util/replay.sh), started from a fresh
scratch folder. It extracted the held
`../assets/erdos_1162_formalization.tar.gz` and compared it with a fresh
`git archive` of the pinned commit from the source repository; the two trees
matched. The tree's `lean-toolchain` specifies `leanprover/lean4:v4.35.0`, and
the running compiler reported Lean 4.35.0. Lake fetched the nine dependencies
at the revisions in `lake-manifest.json`, Mathlib at
`56a005855ea17e0b0958f73ec801ae140b0a1679`, and Mathlib's prebuilt cache
supplied its compiled modules. The formalization itself was compiled from
source; it vendors no library.

Comparator and lean4export were built from the toolchain-matching `v4.35.0`
tags, respectively at tool revisions
`e3dcf3083fc53d44b27a4431fabf7d43181583f5` and
`5a9a355dc6c5fd82b69058d433e2ae2e8dfbf8fe`. The build, comparison and replay
ran on macOS under the retained [build sandbox](../util/build.sb): network
access was denied, and writes were restricted to scratch, temporary and
tool-cache locations. Comparator used its `fake-landrun.sh` adapter inside that
outer sandbox; no Linux landrun isolation is claimed. The whole run, the
fetching included, took 59 minutes 29 seconds: about 13 minutes for the build
of `Challenge` and `Solution`, 18 for Comparator's export and kernel check,
and 27 for the seven replays.

## Executed checks

Comparator ran against the source's `comparator.json`, selecting all seven
targets and permitting only `propext`, `Classical.choice`, and `Quot.sound`.
It ran before anything else built `Solution`: it built `Challenge`, then
`Solution` (5,270 build jobs), and ran its Lean default-kernel check. It exited
zero and reported `Your solution is okay!`. The seven intentional proof holes
in `Challenge.lean` serve only as statement placeholders; they are not accepted
proofs, and the run's log shows no other use of `sorry`.

For each target the corpus's shared
[Replay.lean](../../../../number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/Replay.lean)
was then run as follows, in the extracted tree:

```sh
lake env lean --run PATH_TO_REPLAY Solution Challenge TARGET
```

The replay imports the solution, collects the target's transitive dependency
closure, and replays it into an empty Lean environment. It separately
compares the target type and reached statement definitions with the Challenge.
All seven invocations exited zero with `RESULT: PASS`:

| Declaration | Proof-closure constants | Statement-closure constants | Result |
| --- | ---: | ---: | --- |
| `Erdos1162.subgroup_count_asymptotic` | 89,868 | 2,808 | Pass |
| `Erdos1162.subgroup_order_gaussian` | 96,508 | 4,234 | Pass |
| `Erdos1162.subgroup_count_benchmark_lower` | 31,411 | 2,699 | Pass |
| `Erdos1162.subgroup_order_count_lower` | 59,563 | 4,637 | Pass |
| `Erdos1162.subgroup_order_gaussian_of_counting_asymptotic` | 59,573 | 4,639 | Pass |
| `Erdos1162.subgroup_order_concentration_count_lower` | 60,074 | 3,108 | Pass |
| `Erdos1162.subgroup_order_concentration_of_counting_asymptotic` | 60,086 | 3,169 | Pass |

Every closure had exactly the three permitted axioms above, no unsafe or
partial constants, and no `sorryAx`, compiler-trust axiom, or custom axiom.
Each target type matched its Challenge type, and every declaration in the
reached statement closure was identical between Challenge and Solution.
A separate `#print axioms` check of all seven targets also reported precisely
`propext`, `Classical.choice`, and `Quot.sound`.

The script then built the modules of the tree that lie outside the solution's
closure (5,302 build jobs in all) and compiled the tree's own
`scripts/StatementCheck.lean`, which imports the solution and every module of
the development and states its checks as `example` declarations, among them
`subgroupCountBenchmark 3 = 8`. It compiled without error. This is the source's
own check, run here; it is not an independent review of the statements.

One step is not part of the script. After it ended, at the request of the
graded statement review, [ElabCheck.lean](../util/ElabCheck.lean) was compiled
in the extracted tree under the same sandbox, with
`lake env lean PATH_TO_ELABCHECK`. The file imports `Challenge` and prints,
with `pp.explicit`, the definition `Erdos1162.subgroupCountBenchmark` and the
type of `Erdos1162.subgroup_order_concentration_count_lower`. It exited zero,
and [its output](elaboration_check_output.txt) is retained. The grader of
record's
[[group_theory/plasma_ai_2026_counts_orders_subgroups_symmetric_group/evidence/verify/statement_fidelity/grade_addendum_elaboration|addendum]]
reads that output against the criteria the grade set and finds each confirmed.

## Scope

These checks establish that the seven proof terms are accepted by the Lean
kernel and prove the statements that `Challenge.lean` writes. They do not
establish that those statements say what the result pages say: the separate
[[group_theory/plasma_ai_2026_counts_orders_subgroups_symmetric_group/evidence/verify/statement_fidelity/grade|graded statement review]]
covers that. They give no numerical tier and no acceptance of the paper proofs
in the source's `blueprint/`.

Rerunning [the reproduction script](../util/replay.sh) repeats the extraction
and archive comparison, the build, Comparator, the seven kernel replays, the
axiom check and the source's statement check; the elaboration step is rerun
by compiling its file in the tree the script leaves built.
