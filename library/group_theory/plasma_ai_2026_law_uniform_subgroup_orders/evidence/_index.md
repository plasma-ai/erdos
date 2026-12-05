---
name: group_theory/plasma_ai_2026_law_uniform_subgroup_orders/evidence
desc: |
  The held Lean formalization of the Problem 1163 order laws, as its
  repository's tree at the pinned commit, with the statement-review inputs,
  the graded statement review and the reproduction script, not yet run.
created: 2026-12-05T05:46:45Z
updated: 2026-12-05T06:41:47Z
---

# group_theory/plasma_ai_2026_law_uniform_subgroup_orders/evidence

[[group_theory/plasma_ai_2026_law_uniform_subgroup_orders/_index|..]]

[[group_theory/plasma_ai_2026_law_uniform_subgroup_orders/evidence/verify/_index|verify/]]: Statement-fidelity review and grading records for the seven Problem 1163 targets.

***

The formalization is held as
[assets/erdos_1163_formalization.tar.gz](assets/erdos_1163_formalization.tar.gz):
the tree of [plasma-ai/erdos-1163](https://github.com/plasma-ai/erdos-1163) at
commit 80c3d80, made by `git archive 80c3d80 | gzip -n`, with its vendored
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
the verdict is refutation-failed, and the claim is partial. No replay has been
run, and this folder holds no replay receipt.

The reproduction script is [util/replay.sh](util/replay.sh), with the macOS
sandbox profile [util/build.sb](util/build.sb). The script has not been run.
From the corpus root, give it a fresh scratch directory:

```sh
bash library/group_theory/plasma_ai_2026_law_uniform_subgroup_orders/evidence/util/replay.sh WORKDIR
```

The `fetch` phase extracts the archive, compares it with the source repository
when that is reachable, and fetches the pinned toolchain's dependencies. The
`check` phase runs Comparator, replays each of the seven targets' full
dependency closure in an empty kernel environment, prints the axioms and runs
the tree's own `scripts/StatementCheck.lean`. It uses the corpus's shared
[Replay.lean](../../../number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/Replay.lean).
The build compiles the 1,114 vendored Lean files beside the project's 82, about
183,000 lines in all, and the vendored files hold 2,263 proofs by
`decide +kernel`, which the kernel checks again on replay. No run time is
known; `docs/verification.md` "A separate Lean formalization" warns that a
fresh build of such a tree can take hours and from 8 to 64 GB of disk. A
successful run checks the formal proof terms; it does not by itself check that
their statements express the intended mathematics.

These records follow the route of `docs/verification.md` "A separate Lean
formalization".
