---
name: polynomials/plasma_ai_2026_nested_interpolation_nodes/evidence/verify/replay_receipt_2
title: "Replay receipt: the second-question theorem of Plasma AI's Problem 1132 formalization"
desc: |
  Successful pinned build, Comparator check against the corpus's own statement
  file, axiom check and empty-environment kernel replay of the second-question
  theorem, with a repeat of the first theorem's checks.
created: 2026-12-07T20:30:59Z
updated: 2026-12-07T22:41:48Z
---

***

**Examination date:** 2026-12-07 UTC. **Subject:** the external
[plasma-ai/erdos-1132](https://github.com/plasma-ai/erdos-1132) repository at
`62bb47d2a37462e6416a67465f900bfda8cbbb60`, specifically
`Erdos1132/SecondQuestion.lean` and the complete dependency closure of the
declaration `Erdos1132.nested_sharp_limsup`, checked against the corpus's own
statement file
[SecondQuestionChallenge.lean](../assets/comparator/SecondQuestionChallenge.lean)
with the selection in
[comparator.json](../assets/comparator/comparator.json). The tree's own
`Challenge.lean` does not state this theorem. This receipt records mechanical
checks; the separate
[[polynomials/plasma_ai_2026_nested_interpolation_nodes/evidence/verify/statement_fidelity_2/grade|graded statement review]]
checks the statement file's mathematical meaning.

## Source and environment

The run was [the reproduction script](../util/replay.sh), started from a
fresh scratch folder. It extracted the held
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
`5a9a355dc6c5fd82b69058d433e2ae2e8dfbf8fe`, in 16 and 6 jobs. The build,
comparisons and replays ran on macOS under the retained
[build sandbox](../util/build.sb): network access was denied, and writes were
restricted to scratch, temporary and tool-cache locations. Comparator used its
`fake-landrun.sh` adapter inside that outer sandbox; no Linux landrun isolation
is claimed. The script sets no limit on Lake's parallel jobs, so Lake used its
default. The whole run, the fetching included, took thirteen minutes on a
machine with ten cores.

The run read the statement file and its selection from the card's
`evidence/assets/second_question/`, where they were then held. They are now in
`evidence/assets/comparator/`, and the script's two paths to them moved with
them; no other line of the script differs from the one that ran. A second run
of the script as it now stands, later the same day from another fresh scratch
folder, matched the archive again and gave the same Comparator verdicts,
closure sizes, axioms and job counts.

## Executed checks

The script first repeated the checks of the
[[polynomials/plasma_ai_2026_nested_interpolation_nodes/evidence/verify/replay_receipt|receipt of 2026-12-02]]
for `Erdos1132.nested_unbounded_excess`, with the same results: Comparator
built `Challenge` (2,253 jobs) and `Solution` (3,775 jobs) and reported
`Your solution is okay!`, and the kernel replay passed with 55,663
proof-closure and 2,366 statement-closure constants.

It then copied the corpus's statement file into the extracted tree as
`Erdos1132/SecondQuestionChallenge.lean`; the copy is byte for byte the held
file. Comparator ran with the held `comparator.json`, selecting
`Erdos1132.nested_sharp_limsup` from the solution module
`Erdos1132.SecondQuestion` against the challenge module
`Erdos1132.SecondQuestionChallenge` and permitting only `propext`,
`Classical.choice` and `Quot.sound`. Nothing had built
`Erdos1132.SecondQuestion` before it: the first theorem's build does not
import that module. Comparator built the challenge module (2,611 jobs), then
the solution module (3,650 jobs), and ran its Lean default-kernel check. It
exited zero and reported
`Lean default kernel accepts the solution` and `Your solution is okay!`. The
intentional proof hole in the statement file serves only as a statement
placeholder; it is not an accepted proof.

The corpus's shared
[Replay.lean](../../../../number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/Replay.lean)
was then run in the extracted tree as follows:

```sh
lake env lean --run PATH_TO_REPLAY Erdos1132.SecondQuestion Erdos1132.SecondQuestionChallenge Erdos1132.nested_sharp_limsup
```

The replay imports the solution module, collects the target's transitive
dependency closure, and replays it into an empty Lean environment. It
separately compares the target type and reached statement definitions with the
statement file. The invocation exited zero with `RESULT: PASS`:

| Declaration | Proof-closure constants | Statement-closure constants | Result |
| --- | ---: | ---: | --- |
| `Erdos1132.nested_sharp_limsup` | 54,154 | 4,504 | Pass |

The closure had exactly the three permitted axioms above, no unsafe or partial
constants, and no `sorryAx`, compiler-trust axiom, or custom axiom. The target
type matched the statement file's type, and every declaration in the reached
statement closure was identical between the statement file and the solution
module, the `lebesgue` definition included. Since the replay covers the whole
closure, it covers every declaration of the vendored library that the proof
uses; the proof in `Erdos1132/SecondQuestion.lean` applies the library's array
theorem `Anonymous1132.ae_lebesgue_limsup`.

The script then built the tree's default targets; the build completed without
error (3,796 jobs). A `#print axioms` check reported precisely `propext`,
`Classical.choice`, and `Quot.sound` for both
`Erdos1132.nested_unbounded_excess` and `Erdos1132.nested_sharp_limsup`. Last,
it compiled the tree's own `scripts/StatementCheck.lean` without error, as on
2026-12-02.

## Scope

These checks establish that the proof term of `Erdos1132.nested_sharp_limsup`
is accepted by the Lean kernel and proves the statement that the corpus's
`SecondQuestionChallenge.lean` writes. They do not establish that this
statement says what the second question of Problem 1132 or Gu's claim says:
the separate
[[polynomials/plasma_ai_2026_nested_interpolation_nodes/evidence/verify/statement_fidelity_2/grade|graded statement review]]
covers that. They give no numerical tier and no acceptance of the written
proofs of Gu's write-up or of the source's `blueprint/` and `paper/`.

Rerunning [the reproduction script](../util/replay.sh) repeats the
extraction and archive comparison, the build, both Comparator runs, both kernel
replays, the default build, the axiom check and the source's statement check.
