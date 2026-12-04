---
name: integer_sequences/plasma_ai_2026_sets_without_equal_pairwise_gcds/evidence
desc: |
  The held Lean formalization of the Problem 535 growth-rate results, as its
  repository's tree at the pinned commit, with statement-review inputs, the
  review record and the script that rebuilds and replays the tree.
created: 2026-12-02T23:16:00Z
updated: 2026-12-03T23:47:29Z
---

# integer_sequences/plasma_ai_2026_sets_without_equal_pairwise_gcds/evidence

[[integer_sequences/plasma_ai_2026_sets_without_equal_pairwise_gcds/_index|..]]

[[integer_sequences/plasma_ai_2026_sets_without_equal_pairwise_gcds/evidence/verify/_index|verify/]]: Kernel replay and statement-fidelity records for the five Problem 535 targets, and the records for the sunflower theorem they rest on.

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

The build, Comparator and the kernel replays are recorded in the
[[integer_sequences/plasma_ai_2026_sets_without_equal_pairwise_gcds/evidence/verify/replay_receipt|build and replay receipt]].
The independent review and grade are filed under
[[integer_sequences/plasma_ai_2026_sets_without_equal_pairwise_gcds/evidence/verify/statement_fidelity/_index|statement fidelity]].

The development rests on the fixed-base sunflower theorem of the OpenAI
release, `OAI.Combinatorics.Sunflower.erdosRadoSunflower`, in the ported copy
under `vendor/OAI/`. That theorem has records of its own, since it is the
claim on Problem 20. The
[[integer_sequences/plasma_ai_2026_sets_without_equal_pairwise_gcds/evidence/verify/sunflower_target|target record]]
shows that its statement is the release's and that its closure lies inside
the closures Comparator checked; [util/target_check.sh](util/target_check.sh)
reruns it on the built tree. `assets/sunflower_fidelity/` holds the
release's own challenge file for the theorem, as `Challenge.lean`, under the
release's Apache License 2.0, with the mathematical subject and the
reviewer's assignment, and the independent review and grade are filed under
[[integer_sequences/plasma_ai_2026_sets_without_equal_pairwise_gcds/evidence/verify/sunflower_fidelity/_index|sunflower fidelity]].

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

These records follow the route of `docs/verification.md` "A separate Lean
formalization".
