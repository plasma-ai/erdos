---
name: extremal_graph_theory/tokengrinder_2026_weaker_case_liu_meng_disproof_erdos_1111/evidence
desc: |
  Lean source, reproduction and review records for Problem 1111.
created: 2026-12-22T00:57:28Z
updated: 2026-12-22T02:30:42Z
---

# extremal_graph_theory/tokengrinder_2026_weaker_case_liu_meng_disproof_erdos_1111/evidence

[[extremal_graph_theory/tokengrinder_2026_weaker_case_liu_meng_disproof_erdos_1111/_index|..]]

[[extremal_graph_theory/tokengrinder_2026_weaker_case_liu_meng_disproof_erdos_1111/evidence/verify/_index|verify/]]: Kernel replay and graded statement review for Problem 1111.

***

The [archive for Problem 1111](assets/erdos_1111_formalization.tar.gz)
holds all 26 files from
[tokengr1nder/Erdos1111](https://github.com/tokengr1nder/Erdos1111)
at commit `326ab9ea0594146bf470437eff01ef0959742175`.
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
bash util/replay.sh "$WORK/1111" fetch
bash util/replay.sh "$WORK/1111" check
```
