---
name: distance_problems/shi_2026_rare_distances_finite_planar_point_sets_erdos_problem_132/evidence
desc: |
  Lean source, reproduction and review records for Problem 132.
created: 2026-12-22T02:35:23Z
updated: 2026-12-22T02:47:05Z
---

# distance_problems/shi_2026_rare_distances_finite_planar_point_sets_erdos_problem_132/evidence

[[distance_problems/shi_2026_rare_distances_finite_planar_point_sets_erdos_problem_132/_index|..]]

[[distance_problems/shi_2026_rare_distances_finite_planar_point_sets_erdos_problem_132/evidence/verify/_index|verify/]]: Kernel replay and graded statement review for Problem 132.

***

The [archive](assets/erdos_132_formalization.tar.gz) holds the 34 files of
[shijc25/erdos-132](https://github.com/shijc25/erdos-132)
at `519fddb2469c379ae39587757c440c29cdd1ee7a`. The Lean project is at the archive root.

The complete tree was produced by `git archive` and `gzip -n`. The root
`LICENSE` grants the Apache License 2.0. The license and notices are retained.

## Run the check

Set `WORK` to the absolute path of a new directory outside the repository.
Run the [reproduction script](util/replay.sh) from this folder. The
`fetch` phase requires network access. Run `check` offline. The
[build profile](util/build.sb) is for macOS. The
[receipt](verify/replay_receipt.md) records the Linux environment.

```sh
bash util/replay.sh "$WORK/132" fetch
bash util/replay.sh "$WORK/132" check
```
