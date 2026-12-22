---
name: set_systems/chen_2026_formalized_disproof_erdos_problem_624_lean_4/evidence
desc: |
  Lean source, reproduction and review records for Problem 624.
created: 2026-12-21T22:17:29Z
updated: 2026-12-21T22:27:08Z
---

# set_systems/chen_2026_formalized_disproof_erdos_problem_624_lean_4/evidence

[[set_systems/chen_2026_formalized_disproof_erdos_problem_624_lean_4/_index|..]]

[[set_systems/chen_2026_formalized_disproof_erdos_problem_624_lean_4/evidence/verify/_index|verify/]]: Kernel replay and graded statement review for Problem 624.

***

The [archive for Problem 624](assets/erdos_624_formalization.tar.gz)
holds all 19 files from
[yingchen066/erdos-624-lean](https://github.com/yingchen066/erdos-624-lean)
at commit `01b50e4fd89b72f59d0fbd5755a04b02a225f564`.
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
bash util/replay.sh "$WORK/624" fetch
bash util/replay.sh "$WORK/624" check
```
