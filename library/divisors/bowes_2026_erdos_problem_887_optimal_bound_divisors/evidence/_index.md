---
name: divisors/bowes_2026_erdos_problem_887_optimal_bound_divisors/evidence
desc: |
  Lean source, reproduction and review records for Problem 887.
created: 2026-12-22T03:00:33Z
updated: 2026-12-22T03:05:59Z
---

# divisors/bowes_2026_erdos_problem_887_optimal_bound_divisors/evidence

[[divisors/bowes_2026_erdos_problem_887_optimal_bound_divisors/_index|..]]

[[divisors/bowes_2026_erdos_problem_887_optimal_bound_divisors/evidence/verify/_index|verify/]]: Kernel replay and graded statement review for Problem 887.

***

The [archive](assets/erdos_887_formalization.tar.gz) holds the 1,280 files of
[hyperchris8887/887](https://github.com/hyperchris8887/887)
at `689062ee98787b58794919a1f8debb9df083c0ac`. The Lean project is at the archive root.

The complete tree was produced by `git archive` and `gzip -n`. The root
`LICENSE` grants the Apache License 2.0. The license and notices are retained.

## Run the check

Set `WORK` to the absolute path of a new directory outside the repository.
Run the [reproduction script](util/replay.sh) from this folder. The
`fetch` phase requires network access. Run `check` offline. The
[build profile](util/build.sb) is for macOS. The
[receipt](verify/replay_receipt.md) records the Linux environment.

```sh
bash util/replay.sh "$WORK/887" fetch
bash util/replay.sh "$WORK/887" check
```
