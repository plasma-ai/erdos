---
name: graph_coloring/chen_2026_formalized_disproof_erdos_problem_740_lean_4/evidence
desc: |
  Lean source, reproduction and review records for Problem 740.
created: 2026-12-21T22:17:29Z
updated: 2026-12-21T22:27:08Z
---

# graph_coloring/chen_2026_formalized_disproof_erdos_problem_740_lean_4/evidence

[[graph_coloring/chen_2026_formalized_disproof_erdos_problem_740_lean_4/_index|..]]

[[graph_coloring/chen_2026_formalized_disproof_erdos_problem_740_lean_4/evidence/verify/_index|verify/]]: Kernel replay and graded statement review for Problem 740.

***

The [archive for Problem 740](assets/erdos_740_formalization.tar.gz)
holds all 15 files from
[yingchen066/erdos-740-lean](https://github.com/yingchen066/erdos-740-lean)
at commit `843503a0d9eb86bb1b83af284923c784a47f56bf`.
The Lean project is at the archive root.

The tree is complete, produced by `git archive` and `gzip -n`. The root
`LICENSE` grants the Apache License 2.0. The license and the authors'
notices are retained.

## Run the check

Set `WORK` to the absolute path of a new directory outside the repository.
Run the [reproduction script](util/replay.sh) from this folder. The
`fetch` phase requires network access. Run `check` offline. The
[build profile](util/build.sb) is for macOS. The
[receipt](verify/replay_receipt.md) records the Linux environment.

```sh
bash util/replay.sh "$WORK/740" fetch
bash util/replay.sh "$WORK/740" check
```
