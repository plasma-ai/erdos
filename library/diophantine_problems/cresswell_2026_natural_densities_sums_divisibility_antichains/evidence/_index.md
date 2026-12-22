---
name: diophantine_problems/cresswell_2026_natural_densities_sums_divisibility_antichains/evidence
desc: |
  Lean source, reproduction and review records for Problem 1110.
created: 2026-12-22T01:01:36Z
updated: 2026-12-22T02:30:42Z
---

# diophantine_problems/cresswell_2026_natural_densities_sums_divisibility_antichains/evidence

[[diophantine_problems/cresswell_2026_natural_densities_sums_divisibility_antichains/_index|..]]

[[diophantine_problems/cresswell_2026_natural_densities_sums_divisibility_antichains/evidence/verify/_index|verify/]]: Kernel replay and graded statement review for Problem 1110.

***

The [archive for Problem 1110](assets/erdos_1110_formalization.tar.gz)
holds all 39 files from
[ben-cresswell4-crypto/erdos-1110](https://github.com/ben-cresswell4-crypto/erdos-1110)
at commit `25c1ef556d896db530e0aec65791ab985abbfff1`.
The Lean project is at the archive root.

The tree is complete, produced by `git archive` and `gzip -n`. The root
`LICENSE` grants the Apache License 2.0. The license and the authors'
notices are retained.

## The registered density target

Set `WORK` to the absolute path of a new directory outside the repository.
Run the [reproduction script](util/replay.sh) from this folder. The
`fetch` phase requires network access. Run `check` offline. The
[build profile](util/build.sb) is for macOS. The
[receipt](verify/replay_receipt.md) records the Linux environment.

```sh
bash util/replay.sh "$WORK/1110" fetch
bash util/replay.sh "$WORK/1110" check
```

## Density and the coprime family

The [statement](assets/comparator/Challenge.lean) and
[configuration](assets/comparator/comparator.json) select
`ErdosLewin.full_problem`. Use a fresh folder for this
[separate check](verify/replay_receipt_2.md). Run `fetch` online
and `check` offline.

```sh
bash util/replay_2.sh "$WORK/1110-full" fetch
bash util/replay_2.sh "$WORK/1110-full" check
```
