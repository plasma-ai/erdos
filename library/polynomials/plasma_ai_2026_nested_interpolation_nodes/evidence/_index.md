---
name: polynomials/plasma_ai_2026_nested_interpolation_nodes/evidence
desc: |
  The held Lean formalization of the Problem 1132 nested-node theorem, as its
  repository's tree at the pinned commit, with statement-review inputs and
  this corpus's verification records.
created: 2026-12-02T23:06:00Z
updated: 2026-12-07T23:34:36Z
---

# polynomials/plasma_ai_2026_nested_interpolation_nodes/evidence

[[polynomials/plasma_ai_2026_nested_interpolation_nodes/_index|..]]

[[polynomials/plasma_ai_2026_nested_interpolation_nodes/evidence/verify/_index|verify/]]: Kernel replay and statement-fidelity records for the two Problem 1132
theorems, with the Palomar registry's run of the first, reported and not
counted.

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
against, and the reviewer's assignment. The tree's `Challenge.lean` does not
state the second-question theorem, and the tree has no Comparator configuration
for it. `assets/comparator/` holds the two files the rebuild adds for it: the
corpus's own statement file `SecondQuestionChallenge.lean`, written from
Mathlib alone, and the `comparator.json` that selects the theorem against it.
`assets/statement_fidelity_2/` holds a copy of that statement file, with the
mathematical subject and the assignment of its review.

The independent review and grade are filed under
[[polynomials/plasma_ai_2026_nested_interpolation_nodes/evidence/verify/statement_fidelity/_index|statement fidelity]],
and those of the second-question theorem under
[[polynomials/plasma_ai_2026_nested_interpolation_nodes/evidence/verify/statement_fidelity_2/_index|statement fidelity 2]].

The reproduction script is [util/replay.sh](util/replay.sh). From the corpus
root, give it a fresh scratch directory:

```sh
bash library/polynomials/plasma_ai_2026_nested_interpolation_nodes/evidence/util/replay.sh WORKDIR
```

The `fetch` phase extracts the archive, compares it with the source repository
when that is reachable, and fetches the pinned toolchain's dependencies. The
`check` phase runs Comparator on the target and replays its full dependency
closure in an empty kernel environment. It then copies the corpus's statement
file into the tree and does the same for the second-question theorem against
that file. Last, it builds the default targets, prints both theorems' axioms
and runs the tree's own `scripts/StatementCheck.lean`. It uses the corpus's
shared
[Replay.lean](../../../number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/Replay.lean).
With Mathlib's prebuilt cache the whole run took thirteen minutes on the
machine of the
[[polynomials/plasma_ai_2026_nested_interpolation_nodes/evidence/verify/replay_receipt_2|receipt of 2026-12-07]];
allow several GB of disk. A successful run checks the formal proof
terms; it does not by itself check that their statements express the intended
mathematics.

The
[[polynomials/plasma_ai_2026_nested_interpolation_nodes/evidence/verify/registry_record|registry record]]
gives the Palomar registry's verification run of the same commit, reported and
not counted, with copies of the registry's entry and run report under
`verify/registry/`.

These records follow the route of `docs/verification.md` "A separate Lean
formalization". The second-question theorem, which the tree does not state,
takes the route's item 7: Comparator runs with the corpus's statement file and
selection from `assets/comparator/`, not with the tree's own, and the receipt
and the review are the card's second records, `replay_receipt_2` and
`statement_fidelity_2/`. The review departs from item 5 in one place: it
compares the statement file with the problem's second question and with Gu's
claim rather than with this card's result page, so its grade does not cover
that page.
