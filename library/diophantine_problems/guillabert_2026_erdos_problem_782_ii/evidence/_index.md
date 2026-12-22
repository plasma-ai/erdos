---
name: diophantine_problems/guillabert_2026_erdos_problem_782_ii/evidence
desc: |
  Lean source, reproduction and review records for Problem 782.
created: 2026-12-22T03:00:28Z
updated: 2026-12-22T03:14:38Z
---

# diophantine_problems/guillabert_2026_erdos_problem_782_ii/evidence

[[diophantine_problems/guillabert_2026_erdos_problem_782_ii/_index|..]]

[[diophantine_problems/guillabert_2026_erdos_problem_782_ii/evidence/verify/_index|verify/]]: Kernel replay and graded statement review for Problem 782.

***

The [archive](assets/erdos_782_formalization.tar.gz) holds the 542 files of
[max-otc/crx-erdos-782](https://github.com/max-otc/crx-erdos-782)
at `79c61ae5e8ebd8569e16489f0112ef675d856b59`. The Lean project is at the archive root.

The complete tree was produced by `git archive` and `gzip -n`. The root
`LICENSE` grants the Apache License 2.0. The license and notices are retained.

## Run the check

Set `WORK` to the absolute path of a new directory outside the repository.
Run the [reproduction script](util/replay.sh) from this folder. The
`fetch` phase requires network access. Run `check` offline. The
[build profile](util/build.sb) is for macOS. The
[receipt](verify/replay_receipt.md) records the Linux environment.

```sh
bash util/replay.sh "$WORK/782" fetch
bash util/replay.sh "$WORK/782" check
```
