---
name: integer_sequences/plasma_ai_2026_sets_without_equal_pairwise_gcds/evidence
desc: |
  The held Lean formalization of the Problem 535 growth-rate results, as its
  repository's tree at the pinned commit, with statement-review inputs, the
  review record and the script that rebuilds and replays the tree.
created: 2026-12-02T23:16:00Z
updated: 2026-12-03T07:25:49Z
---

# integer_sequences/plasma_ai_2026_sets_without_equal_pairwise_gcds/evidence

[[integer_sequences/plasma_ai_2026_sets_without_equal_pairwise_gcds/_index|..]]

[[integer_sequences/plasma_ai_2026_sets_without_equal_pairwise_gcds/evidence/verify/_index|verify/]]: Comparator and build record and statement-fidelity record for the five Problem 535 targets.

***

The formalization is held as
[assets/erdos_535_formalization.tar.gz](assets/erdos_535_formalization.tar.gz):
the tree of [plasma-ai/erdos-535](https://github.com/plasma-ai/erdos-535) at
commit f71f5b8, made by `git archive f71f5b8 | gzip -n`, with its three
vendored libraries and their licenses. The tree is under Apache-2.0, as its
`LICENSE` states. `vendor/OAI/` is under the Apache License 2.0,
`vendor/Lemmata/` under the Creative Commons Attribution 4.0 International
license, and `vendor/FixedPointTheorems/` under the MIT license, each in that
directory's own `LICENSE`; all three permit this copy.
`assets/statement_fidelity/` holds `Challenge.lean`, which contains the
reviewed definitions and all five target statements,
`mathematical_subject.md`, the mathematical claims they were compared
against, and the reviewer's assignment.

Comparator's result and the build are recorded in the
[[integer_sequences/plasma_ai_2026_sets_without_equal_pairwise_gcds/evidence/verify/comparator_record|Comparator and build record]].
The independent review and grade are filed under
[[integer_sequences/plasma_ai_2026_sets_without_equal_pairwise_gcds/evidence/verify/statement_fidelity/_index|statement fidelity]].

The reproduction script is [util/replay.sh](util/replay.sh). From the corpus
root, give it a fresh scratch directory:

```sh
bash library/integer_sequences/plasma_ai_2026_sets_without_equal_pairwise_gcds/evidence/util/replay.sh WORKDIR
```

The `fetch` phase extracts the archive, compares it with the source repository
when that is reachable, and fetches the pinned toolchain's dependencies. The
`check` phase runs Comparator, replays each target's full dependency closure in
an empty kernel environment, prints the axioms and runs the tree's own
`scripts/StatementCheck.lean`. It uses the corpus's shared
[Replay.lean](../../../number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/Replay.lean).
The build compiles 7,314 vendored Lean files beside the project's own; allow
several GB of disk and tens of GB of memory, and many hours. A successful run
checks the formal proof terms; it does not by itself check that their
statements express the intended mathematics.
