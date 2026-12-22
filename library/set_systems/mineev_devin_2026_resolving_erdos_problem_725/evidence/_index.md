---
name: set_systems/mineev_devin_2026_resolving_erdos_problem_725/evidence
desc: |
  Lean source, reproduction and review records for Problem 725.
created: 2026-12-22T02:33:45Z
updated: 2026-12-22T02:47:05Z
---

# set_systems/mineev_devin_2026_resolving_erdos_problem_725/evidence

[[set_systems/mineev_devin_2026_resolving_erdos_problem_725/_index|..]]

[[set_systems/mineev_devin_2026_resolving_erdos_problem_725/evidence/verify/_index|verify/]]: Kernel replay and graded statement review for Problem 725.

***

The [archive](assets/erdos_725_formalization.tar.gz) holds the 314 files of
[MrMineev/erdos725](https://github.com/MrMineev/erdos725)
at `0f1d00c1d0d34ea2a5dfd5a6c66296522272620c`. The Lean project is at the archive root.

The complete tree was produced by `git archive` and `gzip -n`. The root
`LICENSE` grants the Apache License 2.0. The license and notices are retained.

## Run the check

Set `WORK` to the absolute path of a new directory outside the repository.
Run the [reproduction script](util/replay.sh) from this folder. The
`fetch` phase requires network access. Run `check` offline. The
[build profile](util/build.sb) is for macOS. The
[receipt](verify/replay_receipt.md) records the Linux environment.

```sh
bash util/replay.sh "$WORK/725" fetch
bash util/replay.sh "$WORK/725" check
```
