---
name: integer_sequences/plasma_ai_2026_sets_without_equal_pairwise_gcds/evidence/verify/replay_receipt
title: "Replay receipt: Plasma AI's Problem 535 formalization"
desc: |
  Successful pinned build, Comparator, axiom checks and empty-environment
  kernel replay of the five Problem 535 targets.
created: 2026-12-03T07:15:00Z
updated: 2026-12-03T07:15:00Z
---

***

**Examination date:** 2026-12-03 UTC. **Subject:** the external
[plasma-ai/erdos-535](https://github.com/plasma-ai/erdos-535) repository at
`f71f5b894d008b4ddafe13754b350b7fb3417692`, specifically `Solution.lean`,
`Challenge.lean`, `comparator.json`, and the complete dependency closures of the
five declarations listed below. This receipt records mechanical checks; the
separate
[[integer_sequences/plasma_ai_2026_sets_without_equal_pairwise_gcds/evidence/verify/statement_fidelity/grade|graded statement review]]
checks their mathematical meaning.

## Source and environment

The run was [the reproduction script](../util/replay.sh), started from a fresh
scratch folder. It extracted the held
`../assets/erdos_535_formalization.tar.gz` and compared it with a fresh
`git archive` of the pinned commit from the source repository; the two trees
matched. The tree's `lean-toolchain` specifies `leanprover/lean4:v4.35.0`, and
the running compiler reported Lean 4.35.0. Lake fetched the nine dependencies
at the revisions in `lake-manifest.json`, Mathlib at
`56a005855ea17e0b0958f73ec801ae140b0a1679`, and Mathlib's prebuilt cache
supplied its compiled modules. The formalization itself and its three vendored
libraries, 7,314 vendored Lean files and 27 of the project's own, were
compiled from source: Lake completed all 16,387 jobs without error.

Comparator and lean4export were built from the toolchain-matching `v4.35.0`
tags, respectively at tool revisions
`e3dcf3083fc53d44b27a4431fabf7d43181583f5` and
`5a9a355dc6c5fd82b69058d433e2ae2e8dfbf8fe`. The build, comparison and replay
ran on macOS under the retained [build sandbox](../util/build.sb): network
access was denied, and writes were restricted to scratch, temporary and
tool-cache locations. Comparator used its `fake-landrun.sh` adapter inside that
outer sandbox; no Linux landrun isolation is claimed.

## Executed checks

Comparator ran against the source's `comparator.json`, selecting all five
targets and permitting only `propext`, `Classical.choice`, and `Quot.sound`.
It ran before anything else built `Solution`: it built `Challenge`, then
`Solution`, and ran its Lean default-kernel check. It exited zero and
reported `Lean default kernel accepts the solution` and
`Your solution is okay!`. The five intentional proof holes in `Challenge.lean`
serve only as statement placeholders; they are not accepted proofs.

For each target the corpus's shared
[Replay.lean](../../../../number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/Replay.lean)
was then run as follows, in the extracted tree:

```sh
lake env lean --run PATH_TO_REPLAY Solution Challenge TARGET
```

The replay imports the solution, collects the target's transitive dependency
closure, and replays it into an empty Lean environment. It separately
compares the target type and reached statement definitions with the Challenge.
The five replays ran as five separate processes, at the same time, where the
script runs them one after another; each ran the command above. All five
exited zero with `RESULT: PASS`:

| Declaration | Proof-closure constants | Statement-closure constants | Result |
| --- | ---: | ---: | --- |
| `Erdos535.erdos_535` | 178,308 | 1,940 | Pass |
| `Erdos535.erdos_535_sharp` | 178,570 | 2,173 | Pass |
| `Erdos535.erdos_535.variants.sunflower_strong` | 178,437 | 1,174 | Pass |
| `Erdos535.erdos_535_strong_sharp` | 178,698 | 2,186 | Pass |
| `Erdos535.erdos_535_strong_explicit` | 178,442 | 1,957 | Pass |

Every closure had exactly the three permitted axioms above, no unsafe or
partial constants, and no `sorryAx`, compiler-trust axiom, or custom axiom.
Each target type matched its Challenge type, and every declaration in the
reached statement closure was identical between Challenge and Solution. The
closures include the vendored libraries' declarations that the proofs use:
nearly all of each closure is the closure of the vendored fixed-base sunflower
theorem, which the
[[integer_sequences/plasma_ai_2026_sets_without_equal_pairwise_gcds/evidence/verify/sunflower_target|target record]]
describes. A separate `#print axioms` check of all five targets also reported
precisely `propext`, `Classical.choice`, and `Quot.sound`. The tree's own
`scripts/StatementCheck.lean` compiled without error, and its five theorems
depend on the same three axioms: they show that the attainable sunflower bases
are bounded above, so that $b_r$ is a genuine supremum, and that the supremum
defining $H_r(k)$ is attained.

The formalization's own record, its `formalization.yaml`, reports the same
acceptance from Comparator's paranoid mode, with further kernels beside Lean's
default one.

## Scope

These checks establish that the five proof terms are accepted by the Lean
kernel and prove the statements that `Challenge.lean` writes. They do not
establish that those statements say what the result pages say: the separate
[[integer_sequences/plasma_ai_2026_sets_without_equal_pairwise_gcds/evidence/verify/statement_fidelity/grade|graded statement review]]
covers that. They give no numerical tier and no acceptance of the written proofs
in the source's `blueprint/`.

Rerunning [the reproduction script](../util/replay.sh) repeats the extraction
and archive comparison, the build, Comparator, the five kernel replays, the
axiom check and the tree's statement check.
