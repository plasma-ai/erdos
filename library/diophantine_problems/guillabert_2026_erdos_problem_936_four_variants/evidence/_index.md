---
name: diophantine_problems/guillabert_2026_erdos_problem_936_four_variants/evidence
desc: |
  Lean source, reproduction and review records for Problem 936.
created: 2026-12-22T02:39:24Z
updated: 2026-12-22T02:47:05Z
---

# diophantine_problems/guillabert_2026_erdos_problem_936_four_variants/evidence

[[diophantine_problems/guillabert_2026_erdos_problem_936_four_variants/_index|..]]

[[diophantine_problems/guillabert_2026_erdos_problem_936_four_variants/evidence/verify/_index|verify/]]: Kernel replay and graded statement review for Problem 936.

***

The [archive](assets/erdos_936_formalization.tar.gz) holds the 521 files of
[max-otc/crx-erdos-936](https://github.com/max-otc/crx-erdos-936)
at `bc8f84e5f5aa38826af2c1759cad6a37704e4c2f`. The Lean project is at the archive root.

The complete tree was produced by `git archive` and `gzip -n`. The root
`LICENSE` grants the Apache License 2.0. The license and notices are retained.

## Run the check

Set `WORK` to the absolute path of a new directory outside the repository.
Run the [reproduction script](util/replay.sh) from this folder. The
`fetch` phase requires network access. Run `check` offline. The
[build profile](util/build.sb) is for macOS. The
[receipt](verify/replay_receipt.md) records the Linux environment.

```sh
bash util/replay.sh "$WORK/936" fetch
bash util/replay.sh "$WORK/936" check
```
