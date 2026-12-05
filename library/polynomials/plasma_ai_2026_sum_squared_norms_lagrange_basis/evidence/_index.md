---
name: polynomials/plasma_ai_2026_sum_squared_norms_lagrange_basis/evidence
desc: |
  The held Lean formalization of the Problem 1131 sharp asymptotic, as its
  repository's tree at the pinned commit, with statement-review inputs and
  this corpus's verification records.
created: 2026-12-02T22:56:00Z
updated: 2026-12-05T10:40:20Z
---

# polynomials/plasma_ai_2026_sum_squared_norms_lagrange_basis/evidence

[[polynomials/plasma_ai_2026_sum_squared_norms_lagrange_basis/_index|..]]

[[polynomials/plasma_ai_2026_sum_squared_norms_lagrange_basis/evidence/verify/_index|verify/]]: Kernel replay and statement-fidelity records for the five Problem 1131
targets, with the Palomar registry's run, reported and not counted.

***

The formalization is held as
[assets/erdos_1131_formalization.tar.gz](assets/erdos_1131_formalization.tar.gz):
the tree of [plasma-ai/erdos-1131](https://github.com/plasma-ai/erdos-1131) at
commit 45f16ed, made by `git archive 45f16ed | gzip -n`. The tree vendors no
library and is under Apache-2.0, as its `LICENSE` states.
`assets/statement_fidelity/` holds `Challenge.lean`, which contains the
reviewed definitions and all five target statements,
`mathematical_subject.md`, the mathematical claims they were compared
against, and the reviewer's assignment.

The independent review and grade are filed under
[[polynomials/plasma_ai_2026_sum_squared_norms_lagrange_basis/evidence/verify/statement_fidelity/_index|statement fidelity]].

The reproduction script is [util/replay.sh](util/replay.sh). From the corpus
root, give it a fresh scratch directory:

```sh
bash library/polynomials/plasma_ai_2026_sum_squared_norms_lagrange_basis/evidence/util/replay.sh WORKDIR
```

The `fetch` phase extracts the archive, compares it with the source repository
when that is reachable, and fetches the pinned toolchain's dependencies. The
`check` phase runs Comparator, replays each target's full dependency closure in
an empty kernel environment, prints the axioms and runs the tree's own
`scripts/StatementCheck.lean`. It uses the corpus's shared
[Replay.lean](../../../number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/Replay.lean).
With Mathlib's prebuilt cache the whole run took about seven minutes on the
machine of the receipt; allow several GB of disk. A successful run checks the
formal proof terms; it does not by itself check that their statements express
the intended mathematics.

The
[[polynomials/plasma_ai_2026_sum_squared_norms_lagrange_basis/evidence/verify/registry_record|registry record]]
gives the Palomar registry's verification run of the same commit, reported and
not counted, with copies of the registry's entry and run report under
`verify/registry/`.

These records follow the route of `docs/verification.md` "A separate Lean
formalization".
