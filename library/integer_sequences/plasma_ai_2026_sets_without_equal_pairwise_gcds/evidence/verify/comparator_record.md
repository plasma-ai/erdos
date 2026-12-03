---
name: integer_sequences/plasma_ai_2026_sets_without_equal_pairwise_gcds/evidence/verify/comparator_record
title: "Comparator and build record: Plasma AI's Problem 535 formalization"
desc: |
  Comparator's acceptance of the five Problem 535 targets with the three
  standard axioms, and the build of the pinned tree on the pinned toolchain.
created: 2026-12-03T07:15:00Z
updated: 2026-12-03T07:15:00Z
---

***

**Subject:** the
[plasma-ai/erdos-535](https://github.com/plasma-ai/erdos-535) repository at
`f71f5b894d008b4ddafe13754b350b7fb3417692`, specifically `Solution.lean`,
`Challenge.lean`, `comparator.json` and the five declarations listed below.
This page records mechanical checks; the separate
[[integer_sequences/plasma_ai_2026_sets_without_equal_pairwise_gcds/evidence/verify/statement_fidelity/grade|graded statement review]]
checks their mathematical meaning.

## Comparator

Plasma AI's Comparator run on this tree is recorded in the tree's
`formalization.yaml`. Comparator ran against the tree's `comparator.json`,
which selects the five targets and permits only `propext`,
`Classical.choice` and `Quot.sound`, and it accepted all five against
`Challenge.lean`:

- `Erdos535.erdos_535`
- `Erdos535.erdos_535_sharp`
- `Erdos535.erdos_535.variants.sunflower_strong`
- `Erdos535.erdos_535_strong_sharp`
- `Erdos535.erdos_535_strong_explicit`

The record gives the run as made "in paranoid mode with Lean's default and
paranoid kernels, lean4lean, NanoDa, con-leche and con-ron", and it says that
the five theorems depend only on the three axioms above. The declarations were
exported with Comparator's sandbox disabled, so no landrun isolation is
claimed. The five intentional proof holes in `Challenge.lean` serve only as
statement placeholders; they are not accepted proofs. The same record reports
that the tree's `scripts/StatementCheck.lean` proves, with the same axioms,
that for every $r\ge3$ the attainable sunflower bases are bounded above, so
that $b_r$ is a genuine supremum, and that the supremum defining $H_r(k)$ is
attained.

## Build

The held `../assets/erdos_535_formalization.tar.gz` was extracted and compared
with a fresh `git archive` of the pinned commit from the source repository;
the two trees matched. The tree's `lean-toolchain` specifies
`leanprover/lean4:v4.35.0`. Lake fetched the dependencies at the revisions in
`lake-manifest.json`, and Mathlib's prebuilt cache supplied its compiled
modules. `Challenge` and `Solution` were then built with everything they
import, the three vendored libraries compiled from source: on 2026-12-03 Lake
completed all 16,387 jobs without error.

## Scope

These records establish that Comparator accepted the five proof terms as
proofs of the statements that `Challenge.lean` writes, with the three standard
axioms, and that the pinned tree builds on the pinned toolchain. They do not
establish that those statements say what the result pages say: the separate
[[integer_sequences/plasma_ai_2026_sets_without_equal_pairwise_gcds/evidence/verify/statement_fidelity/grade|graded statement review]]
covers that. They give no numerical tier and no acceptance of the written
proofs in the source's `blueprint/`.
