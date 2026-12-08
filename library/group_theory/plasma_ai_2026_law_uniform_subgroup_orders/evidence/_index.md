---
name: group_theory/plasma_ai_2026_law_uniform_subgroup_orders/evidence
desc: |
  The held Lean formalization of the Problem 1163 order laws, as its
  repository's tree at the pinned commit, with statement-review inputs and
  this corpus's verification records.
created: 2026-12-05T05:46:45Z
updated: 2026-12-07T22:30:40Z
---

# group_theory/plasma_ai_2026_law_uniform_subgroup_orders/evidence

[[group_theory/plasma_ai_2026_law_uniform_subgroup_orders/_index|..]]

[[group_theory/plasma_ai_2026_law_uniform_subgroup_orders/evidence/verify/_index|verify/]]: Kernel replay, statement-fidelity and full-scope records for the seven
Problem 1163 targets, with the Palomar registry's run, reported and not
counted.

***

The formalization is held as
[assets/erdos_1163_formalization.tar.gz](assets/erdos_1163_formalization.tar.gz):
the tree of [plasma-ai/erdos-1163](https://github.com/plasma-ai/erdos-1163) at
commit 2ab8c14, made by `git archive 2ab8c14 | gzip -n`, with its vendored
library and its license. The archive holds the commit's whole tree, its 1,214
files, and leaves nothing out. The tree is under Apache-2.0, as its `LICENSE`
states, and so is `vendor/erdos-1162/`, by that directory's own `LICENSE`; the
license permits this copy. The vendored directory holds 1,114 modules of
[plasma-ai/erdos-1162](https://github.com/plasma-ai/erdos-1162/tree/06da04c85f98077d6ae3e5393f5b7a9915169efa)
at commit 06da04c, the same bytes as that repository's files at those paths.

`assets/statement_fidelity/` holds `Challenge.lean`, which contains the
reviewed definitions and all seven target statements,
`mathematical_subject.md`, the statements they were compared against, cut from
the problem page, this card, its result pages and the claim page, and the
reviewer's assignment. The independent review and its two grades are filed
under
[[group_theory/plasma_ai_2026_law_uniform_subgroup_orders/evidence/verify/statement_fidelity/_index|statement fidelity]]:
the verdict is refutation-failed, and the claim was found partial against a
Statement of which the problem page then adopted no reading.
`assets/full_scope/` holds the inputs of a second-cycle review of the claim as
a full answer: `Challenge.lean`, `mathematical_subject.md`, cut from the
problem page and the claim page as they stood once the problem page read the
question by its Formulation, and the reviewer's assignment. That review and
its grade are filed under
[[group_theory/plasma_ai_2026_law_uniform_subgroup_orders/evidence/verify/full_scope/_index|full scope]]:
the verdict is refutation-failed, and the four order laws are found to answer
the question as the Formulation reads it. The
[[group_theory/plasma_ai_2026_law_uniform_subgroup_orders/evidence/verify/replay_receipt|build and replay receipt]]
of 2026-12-05 is filed under `verify/` as well. The
[[group_theory/plasma_ai_2026_law_uniform_subgroup_orders/evidence/verify/registry_record|registry record]]
gives the Palomar registry's verification run of the same commit, reported and
not counted, with copies of the registry's entry and run report under
`verify/registry/`.

The reproduction script is [util/replay.sh](util/replay.sh), with the macOS
sandbox profile [util/build.sb](util/build.sb). From the corpus root, give it a
fresh scratch directory:

```sh
bash library/group_theory/plasma_ai_2026_law_uniform_subgroup_orders/evidence/util/replay.sh WORKDIR
```

The `fetch` phase extracts the archive, compares it with the source repository
when that is reachable, and fetches the pinned toolchain's dependencies. The
`check` phase runs Comparator, replays each of the seven targets' full
dependency closure in an empty kernel environment, prints the axioms, builds
the tree's modules outside the solution's closure and compiles the tree's own
`scripts/StatementCheck.lean`. It uses the corpus's shared
[Replay.lean](../../../number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/Replay.lean).
The build compiles the 1,114 vendored Lean files beside the project's 82, about
183,000 lines in all, and the vendored files hold 2,263 proofs by
`decide +kernel`, which the kernel checks again on replay.
With Mathlib's prebuilt cache the whole run, the fetching included, took about
80 minutes on the machine of the receipt and about 10 GB of disk; run one build
at a time. A successful run checks the formal proof terms; it does not by itself
check that their statements express the intended mathematics.

These records follow the route of `docs/verification.md` "A separate Lean
formalization".
