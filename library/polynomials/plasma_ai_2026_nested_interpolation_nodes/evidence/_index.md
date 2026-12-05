---
name: polynomials/plasma_ai_2026_nested_interpolation_nodes/evidence
desc: |
  The held Lean formalization of the Problem 1132 nested-node theorem, as its
  repository's tree at the pinned commit, with statement-review inputs and
  this corpus's verification records.
created: 2026-12-02T23:06:00Z
updated: 2026-12-05T10:40:20Z
---

# polynomials/plasma_ai_2026_nested_interpolation_nodes/evidence

[[polynomials/plasma_ai_2026_nested_interpolation_nodes/_index|..]]

[[polynomials/plasma_ai_2026_nested_interpolation_nodes/evidence/verify/_index|verify/]]: Kernel replay and statement-fidelity records for the Problem 1132 target,
with the Palomar registry's run, reported and not counted.

***

The formalization is held as
[assets/erdos_1132_formalization.tar.gz](assets/erdos_1132_formalization.tar.gz):
the tree of [plasma-ai/erdos-1132](https://github.com/plasma-ai/erdos-1132) at
commit 62bb47d, made by `git archive 62bb47d | gzip -n`, with its vendored
library and that library's license. The tree is under Apache-2.0, as its
`LICENSE` states, except `vendor/Anonymous1132/`, which is under the Creative
Commons Attribution 4.0 International license in that directory's own
`LICENSE`; both permit this copy. `assets/statement_fidelity/` holds
`Challenge.lean`, which contains the reviewed definition and the target
statement, `mathematical_subject.md`, the mathematical claim they were compared
against, and the reviewer's assignment.

The independent review and grade are filed under
[[polynomials/plasma_ai_2026_nested_interpolation_nodes/evidence/verify/statement_fidelity/_index|statement fidelity]].

The reproduction script is [util/replay.sh](util/replay.sh). From the corpus
root, give it a fresh scratch directory:

```sh
bash library/polynomials/plasma_ai_2026_nested_interpolation_nodes/evidence/util/replay.sh WORKDIR
```

The `fetch` phase extracts the archive, compares it with the source repository
when that is reachable, and fetches the pinned toolchain's dependencies. The
`check` phase runs Comparator, replays the target's full dependency closure in
an empty kernel environment, builds the default targets, prints the axioms of
the target and of the second-question theorem, and runs the tree's own
`scripts/StatementCheck.lean`. It uses the corpus's shared
[Replay.lean](../../../number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/Replay.lean).
With Mathlib's prebuilt cache the whole run took six minutes on the machine of
the receipt; allow several GB of disk. A successful run checks the formal proof
terms; it does not by itself check that their statements express the intended
mathematics.

The
[[polynomials/plasma_ai_2026_nested_interpolation_nodes/evidence/verify/registry_record|registry record]]
gives the Palomar registry's verification run of the same commit, reported and
not counted, with copies of the registry's entry and run report under
`verify/registry/`.

These records follow the route of `docs/verification.md` "A separate Lean
formalization".
