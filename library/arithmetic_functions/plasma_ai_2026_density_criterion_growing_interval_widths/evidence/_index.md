---
name: arithmetic_functions/plasma_ai_2026_density_criterion_growing_interval_widths/evidence
desc: |
  The held Lean formalization of the Problem 122 density criterion, as its
  repository's tree at the pinned commit, with statement-review inputs and
  this corpus's verification records.
created: 2026-12-02T23:15:00Z
updated: 2026-12-03T23:47:29Z
---

# arithmetic_functions/plasma_ai_2026_density_criterion_growing_interval_widths/evidence

[[arithmetic_functions/plasma_ai_2026_density_criterion_growing_interval_widths/_index|..]]

[[arithmetic_functions/plasma_ai_2026_density_criterion_growing_interval_widths/evidence/verify/_index|verify/]]: Kernel replay, statement-fidelity and full-scope review records for the eight Problem 122 targets.

***

The formalization is held as
[assets/erdos_122_formalization.tar.gz](assets/erdos_122_formalization.tar.gz):
the tree of [plasma-ai/erdos-122](https://github.com/plasma-ai/erdos-122) at
commit 42262e6, made by `git archive 42262e6 | gzip -n`, with its two vendored
libraries and their licenses. The tree is under Apache-2.0, as its `LICENSE`
states, and so are `vendor/OAI/` and `vendor/PrimeNumberTheoremAnd/`, each by
that directory's own `LICENSE`; the license permits this copy.
`assets/statement_fidelity/` holds `Challenge.lean`, which contains the
reviewed definitions and all eight target statements,
`mathematical_subject.md`, the mathematical claims they were compared
against, and the reviewer's assignment.

The independent review and grade are filed under
[[arithmetic_functions/plasma_ai_2026_density_criterion_growing_interval_widths/evidence/verify/statement_fidelity/_index|statement fidelity]].
A second review and grade, of the claim taken as an answer to the whole
question, are filed under
[[arithmetic_functions/plasma_ai_2026_density_criterion_growing_interval_widths/evidence/verify/full_scope/_index|full scope]],
with their frozen subject and assignment under `assets/full_scope/`.

The reproduction script is [util/replay.sh](util/replay.sh). From the corpus
root, give it a fresh scratch directory:

```sh
bash library/arithmetic_functions/plasma_ai_2026_density_criterion_growing_interval_widths/evidence/util/replay.sh WORKDIR
```

The `fetch` phase extracts the archive, compares it with the source repository
when that is reachable, and fetches the pinned toolchain's dependencies. The
`check` phase runs Comparator, replays each target's full dependency closure in
an empty kernel environment, and prints the axioms. It uses the corpus's shared
[Replay.lean](../../../number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/Replay.lean).
The build compiles 806 vendored Lean files beside the project's own. With
Mathlib's prebuilt cache the whole run took about nineteen minutes on the
machine of the receipt; allow several GB of disk. A successful run checks the
formal proof terms; it does not by itself check that their statements express
the intended mathematics.

These records follow the route of `docs/verification.md` "A separate Lean
formalization".
