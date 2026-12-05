---
name: group_theory/plasma_ai_2026_law_uniform_subgroup_orders/evidence/verify/replay_receipt
title: "Replay receipt: Plasma AI's Problem 1163 formalization"
desc: |
  Successful pinned build, Comparator, axiom checks and empty-environment
  kernel replay of the seven Problem 1163 targets.
created: 2026-12-05T10:40:20Z
updated: 2026-12-05T14:03:33Z
---

***

**Examination date:** 2026-12-05 UTC. **Subject:** the external
[plasma-ai/erdos-1163](https://github.com/plasma-ai/erdos-1163) repository at
`2ab8c143282e1bd8b0487968a7ecc90e951d66dd`, specifically `Solution.lean`,
`Challenge.lean`, `comparator.json`, and the complete dependency closures of the
seven declarations listed below. This receipt records mechanical checks; the
separate
[[group_theory/plasma_ai_2026_law_uniform_subgroup_orders/evidence/verify/statement_fidelity/grade|graded statement review]]
checks their mathematical meaning.

## Source and environment

The run was [the reproduction script](../util/replay.sh), started from a fresh
scratch folder. It extracted the held
`../assets/erdos_1163_formalization.tar.gz` and compared it with a fresh
`git archive` of the pinned commit from the source repository; the two trees
matched. The tree's `lean-toolchain` specifies `leanprover/lean4:v4.35.0`, and
the running compiler reported Lean 4.35.0. Lake fetched the nine dependencies
at the revisions in `lake-manifest.json`, Mathlib at
`56a005855ea17e0b0958f73ec801ae140b0a1679`, and Mathlib's prebuilt cache
supplied its compiled modules. The formalization was compiled from source, and
so was the one library it vendors, the Problem 1162 formalization under
`vendor/erdos-1162/`: nothing compiled for another tree was reused.

Comparator and lean4export were built from the toolchain-matching `v4.35.0`
tags, respectively at tool revisions
`e3dcf3083fc53d44b27a4431fabf7d43181583f5` and
`5a9a355dc6c5fd82b69058d433e2ae2e8dfbf8fe`. The build, comparison and replay
ran on macOS under the retained [build sandbox](../util/build.sb): network
access was denied, and writes were restricted to scratch, temporary and
tool-cache locations. Comparator used its `fake-landrun.sh` adapter inside that
outer sandbox; no Linux landrun isolation is claimed. The whole run, the
fetching included, took 77 minutes 25 seconds, from 11:23 to 12:40 UTC: about
28 minutes for the build of `Challenge` and `Solution` with Comparator's export
and kernel check, and 49 for the seven replays.

## Executed checks

Comparator ran against the source's `comparator.json`, selecting all seven
targets and permitting only `propext`, `Classical.choice`, and `Quot.sound`.
It ran before anything else built `Solution`: it built `Challenge`, then
`Solution` (5,358 build jobs), and ran its Lean default-kernel check. It exited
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
| `Erdos1163.uniform_subgroup_order` | 90,398 | 1,814 | Pass |
| `Erdos1163.uniform_subgroup_prime_factors` | 97,050 | 1,907 | Pass |
| `Erdos1163.uniform_subgroup_exponent_gaussian` | 96,582 | 4,311 | Pass |
| `Erdos1163.uniform_subgroup_order_total_variation_model` | 89,920 | 2,416 | Pass |
| `Erdos1163.distinct_order_count_lower` | 22,883 | 2,053 | Pass |
| `Erdos1163.distinct_order_count_upper` | 52,873 | 2,046 | Pass |
| `Erdos1163.distinct_order_count_upper_explicit` | 40,744 | 2,053 | Pass |

Every closure had exactly the three permitted axioms above, no unsafe or
partial constants, and no `sorryAx`, compiler-trust axiom, or custom axiom.
Each target type matched its Challenge type, and every declaration in the
reached statement closure was identical between Challenge and Solution.
A separate `#print axioms` check of all seven targets also reported precisely
`propext`, `Classical.choice`, and `Quot.sound`.

The script then built the modules of the tree that lie outside the solution's
closure (5,372 build jobs in all) and compiled the tree's own
`scripts/StatementCheck.lean`, which imports the solution and five further
modules of the development and restates results of the development as nine
theorems of its own. It compiled without error. This is the source's own check, run here; it is not an
independent review of the statements.

One step is not part of the script. At the request of the graded statement
review, [ElabCheck.lean](../util/ElabCheck.lean) was compiled under the same
sandbox with `lake env lean PATH_TO_ELABCHECK`, at 11:19 UTC in the built tree
of the first commit, the tree the review read. The file imports `Challenge`,
prints its six definitions with `pp.all`, prints
`Erdos1163.orderModelProbability` again with `pp.numericTypes`, and states the
review's `rfl` test of the local instance. It exited zero, and
[its output](elaboration_check_output.txt) is retained. The file was compiled
again at 14:00 UTC in the built tree of this run, under the same sandbox; it
exited zero, and its output equals the retained one line for line.
`Challenge.lean` is byte for byte the same in the two commits. The grader of
record's
[[group_theory/plasma_ai_2026_law_uniform_subgroup_orders/evidence/verify/statement_fidelity/grade_addendum_elaboration|addendum]]
reads that output against the points the grade set and finds each confirmed.

## The earlier commit

The graded statement review read the tree of the repository's first commit,
`80c3d80830119affc30399d66dcc2e5b91eec7b9`. The two commits differ in three
files, `README.md`, `blueprint/proof.md` and `formalization.yaml`, and in no
Lean source: a comparison of the two trees path by path on 2026-12-05 found
every other one of their 1,214 paths identical.

The tree of that first commit was replayed earlier the same day, from 08:23 to
09:43 UTC, by the same script as it then stood. Its extracted archive matched
`git archive` of that commit; Comparator accepted the seven targets; all seven
replays ended `RESULT: PASS`, with the closure sizes of the table above, and
the axiom check reported the same three axioms. The script's last step then
failed: the script compiled the tree's statement check without first building
the modules outside the solution's closure, and one of them had no compiled
file. The line that builds them was added to the script, and that step was run
again at 11:19 UTC on the tree that the run had left built, after a check that
no file of the scratch tree was newer than the end of the run: the remaining
modules built and the statement check compiled. The log of that earlier run is
kept outside this repository.

## Scope

These checks establish that the seven proof terms are accepted by the Lean
kernel and prove the statements that `Challenge.lean` writes. They do not
establish that those statements say what the result pages say: the separate
[[group_theory/plasma_ai_2026_law_uniform_subgroup_orders/evidence/verify/statement_fidelity/grade|graded statement review]]
covers that. They give no numerical tier and no acceptance of the paper proofs
in the source's `blueprint/`.

Rerunning [the reproduction script](../util/replay.sh) repeats the extraction
and archive comparison, the build, Comparator, the seven kernel replays, the
axiom check, the build of the remaining modules and the source's statement
check; the elaboration step is rerun by compiling its file in the tree the
script leaves built.
