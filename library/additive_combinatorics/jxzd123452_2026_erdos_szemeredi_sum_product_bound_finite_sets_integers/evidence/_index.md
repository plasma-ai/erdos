---
name: additive_combinatorics/jxzd123452_2026_erdos_szemeredi_sum_product_bound_finite_sets_integers/evidence
desc: |
  Lean source, reproduction and review records for Problem 52.
created: 2026-12-22T02:49:17Z
updated: 2026-12-22T03:05:59Z
---

# additive_combinatorics/jxzd123452_2026_erdos_szemeredi_sum_product_bound_finite_sets_integers/evidence

[[additive_combinatorics/jxzd123452_2026_erdos_szemeredi_sum_product_bound_finite_sets_integers/_index|..]]

[[additive_combinatorics/jxzd123452_2026_erdos_szemeredi_sum_product_bound_finite_sets_integers/evidence/verify/_index|verify/]]: Kernel replay and graded statement review for Problem 52.

***

The [archive](assets/erdos_52_formalization.tar.gz) holds the 642 files of
[jxzd123452/erdos-52-lean](https://github.com/jxzd123452/erdos-52-lean)
at `82bf06a5a58cb4b6a9390ceec41bb42fb70d13ef`. The Lean project is at the archive root.

The complete tree was produced by `git archive` and `gzip -n`. The root
`LICENSE` grants the Apache License 2.0. The license and notices are retained.

## Run the check

Set `WORK` to the absolute path of a new directory outside the repository.
Run the [reproduction script](util/replay.sh) from this folder. The
`fetch` phase requires network access. Run `check` offline. The
[build profile](util/build.sb) is for macOS. The
[receipt](verify/replay_receipt.md) records the Linux environment.

```sh
bash util/replay.sh "$WORK/52" fetch
bash util/replay.sh "$WORK/52" check
```
