---
name: distance_problems/guillabert_2026_erdos_problem_212_no_dense_rational_distance_set/evidence
desc: |
  Lean source, reproduction and review records for Problem 212.
created: 2026-12-22T01:02:49Z
updated: 2026-12-22T02:30:42Z
---

# distance_problems/guillabert_2026_erdos_problem_212_no_dense_rational_distance_set/evidence

[[distance_problems/guillabert_2026_erdos_problem_212_no_dense_rational_distance_set/_index|..]]

[[distance_problems/guillabert_2026_erdos_problem_212_no_dense_rational_distance_set/evidence/verify/_index|verify/]]: Kernel replay and graded statement review for Problem 212.

***

The [archive for Problem 212](assets/erdos_212_formalization.tar.gz)
holds all 666 files from
[max-otc/crx-erdos-212](https://github.com/max-otc/crx-erdos-212)
at commit `730fd86d540a676e68fb07e9af8e95a85a53518d`.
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
bash util/replay.sh "$WORK/212" fetch
bash util/replay.sh "$WORK/212" check
```
