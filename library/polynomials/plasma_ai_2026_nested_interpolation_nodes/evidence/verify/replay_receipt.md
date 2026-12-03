---
name: polynomials/plasma_ai_2026_nested_interpolation_nodes/evidence/verify/replay_receipt
title: "Replay receipt: Plasma AI's Problem 1132 formalization"
desc: |
  Successful pinned build, Comparator, axiom checks and empty-environment
  kernel replay of the Problem 1132 target, and the compile of the
  second-question theorem.
created: 2026-12-02T23:06:00Z
updated: 2026-12-02T23:39:55Z
---

***

**Examination date:** 2026-12-02 UTC. **Subject:** the external
[plasma-ai/erdos-1132](https://github.com/plasma-ai/erdos-1132) repository at
`62bb47d2a37462e6416a67465f900bfda8cbbb60`, specifically `Solution.lean`,
`Challenge.lean`, `comparator.json`, the complete dependency closure of the
declaration replayed below, and `Erdos1132/SecondQuestion.lean`. This receipt
records mechanical checks; the separate
[[polynomials/plasma_ai_2026_nested_interpolation_nodes/evidence/verify/statement_fidelity/grade|graded statement review]]
checks the compared target's mathematical meaning.

## Source and environment

The run was [the reproduction script](../util/replay.sh), started from a fresh
scratch folder. It extracted the held
`../assets/erdos_1132_formalization.tar.gz` and compared it with a fresh
`git archive` of the pinned commit from the source repository; the two trees
matched. The tree's `lean-toolchain` specifies `leanprover/lean4:v4.35.0`, and
the running compiler reported Lean 4.35.0. Lake fetched the nine dependencies
at the revisions in `lake-manifest.json`, Mathlib at
`56a005855ea17e0b0958f73ec801ae140b0a1679`, and Mathlib's prebuilt cache
supplied its compiled modules. The formalization itself and its vendored
library were compiled from source.

Comparator and lean4export were built from the toolchain-matching `v4.35.0`
tags, respectively at tool revisions
`e3dcf3083fc53d44b27a4431fabf7d43181583f5` and
`5a9a355dc6c5fd82b69058d433e2ae2e8dfbf8fe`. The build, comparison and replay
ran on macOS under the retained [build sandbox](../util/build.sb): network
access was denied, and writes were restricted to scratch, temporary and
tool-cache locations. Comparator used its `fake-landrun.sh` adapter inside that
outer sandbox; no Linux landrun isolation is claimed. The whole run, the
fetching included, took six minutes.

## Executed checks

Comparator ran against the source's `comparator.json`, selecting the one
target and permitting only `propext`, `Classical.choice`, and `Quot.sound`.
It ran before anything else built `Solution`: it built `Challenge`, then
`Solution`, and ran its Lean default-kernel check. It exited zero and
reported `Your solution is okay!`. The intentional proof hole in
`Challenge.lean` serves only as a statement placeholder; it is not an accepted
proof.

The corpus's shared
[Replay.lean](../../../../number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/Replay.lean)
was then run as follows, in the extracted tree:

```sh
lake env lean --run PATH_TO_REPLAY Solution Challenge TARGET
```

The replay imports the solution, collects the target's transitive dependency
closure, and replays it into an empty Lean environment. It separately
compares the target type and reached statement definitions with the Challenge.
The invocation exited zero with `RESULT: PASS`:

| Declaration | Proof-closure constants | Statement-closure constants | Result |
| --- | ---: | ---: | --- |
| `Erdos1132.nested_unbounded_excess` | 55,663 | 2,366 | Pass |

The closure had exactly the three permitted axioms above, no unsafe or partial
constants, and no `sorryAx`, compiler-trust axiom, or custom axiom. The target
type matched its Challenge type, and every declaration in the reached statement
closure was identical between Challenge and Solution. The closure includes the
vendored library's declarations that the proof uses.

The script then built the tree's default targets, which add
`Erdos1132/SecondQuestion.lean` and the vendored modules it needs; the build
completed without error. A `#print axioms` check reported precisely `propext`,
`Classical.choice`, and `Quot.sound` for both
`Erdos1132.nested_unbounded_excess` and `Erdos1132.nested_sharp_limsup`. The
second theorem is outside the Comparator selection: it was compiled, and it was
neither compared with a separate statement file nor replayed from an empty
environment.

Last, the script compiled the tree's own `scripts/StatementCheck.lean`, which
derives from the target the two benchmark propositions of the Formal
Conjectures statement file it follows, the first with the constant $0$. It
compiled without error. This is the source's own check, run here; it is not an
independent review of the statement.

## Scope

These checks establish that the target's proof term is accepted by the Lean
kernel and proves the statement that `Challenge.lean` writes. They do not
establish that the statement says what the result page says: the separate
[[polynomials/plasma_ai_2026_nested_interpolation_nodes/evidence/verify/statement_fidelity/grade|graded statement review]]
covers that. They give no numerical tier and no acceptance of the written proofs
in the source's `blueprint/` and `paper/`.

Rerunning [the reproduction script](../util/replay.sh) repeats the extraction
and archive comparison, the build, Comparator, the kernel replay, the default
build, the axiom check and the source's statement check.
