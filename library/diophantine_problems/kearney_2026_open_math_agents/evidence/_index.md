---
name: diophantine_problems/kearney_2026_open_math_agents/evidence
desc: |
  Lean source, reproduction and review records for Problem 935.
created: 2026-12-22T02:35:23Z
updated: 2026-12-22T02:47:05Z
---

# diophantine_problems/kearney_2026_open_math_agents/evidence

[[diophantine_problems/kearney_2026_open_math_agents/_index|..]]

[[diophantine_problems/kearney_2026_open_math_agents/evidence/verify/_index|verify/]]: Kernel replay and graded statement review for Problem 935.

***

The [archive](assets/erdos_935_formalization.tar.gz) holds the 518 files of
[steven-khimba/palomar935](https://github.com/steven-khimba/palomar935)
at `8cfba7dcdb2d3a9d616c43e7e7aaf8e140fbfc25`. The Lean project is at the archive root.

The complete tree was produced by `git archive` and `gzip -n`. The root
`LICENSE` grants the Apache License 2.0. The license and notices are retained.

## Run the check

Set `WORK` to the absolute path of a new directory outside the repository.
Run the [reproduction script](util/replay.sh) from this folder. The
`fetch` phase requires network access. Run `check` offline. The
[build profile](util/build.sb) is for macOS. The
[receipt](verify/replay_receipt.md) records the Linux environment.

```sh
bash util/replay.sh "$WORK/935" fetch
bash util/replay.sh "$WORK/935" check
```
