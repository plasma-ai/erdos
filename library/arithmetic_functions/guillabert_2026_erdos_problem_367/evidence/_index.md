---
name: arithmetic_functions/guillabert_2026_erdos_problem_367/evidence
desc: |
  Lean source, reproduction and review records for Problem 367.
created: 2026-12-22T03:00:28Z
updated: 2026-12-22T03:14:38Z
---

# arithmetic_functions/guillabert_2026_erdos_problem_367/evidence

[[arithmetic_functions/guillabert_2026_erdos_problem_367/_index|..]]

[[arithmetic_functions/guillabert_2026_erdos_problem_367/evidence/verify/_index|verify/]]: Kernel replay and graded statement review for Problem 367.

***

The [archive](assets/erdos_367_formalization.tar.gz) holds the 521 files of
[max-otc/crx-erdos-367](https://github.com/max-otc/crx-erdos-367)
at `aac0884771179a23cea6d36ba14e283c34ec3229`. The Lean project is at the archive root.

The complete tree was produced by `git archive` and `gzip -n`. The root
`LICENSE` grants the Apache License 2.0. The license and notices are retained.

## Run the check

Set `WORK` to the absolute path of a new directory outside the repository.
Run the [reproduction script](util/replay.sh) from this folder. The
`fetch` phase requires network access. Run `check` offline. The
[build profile](util/build.sb) is for macOS. The
[receipt](verify/replay_receipt.md) records the Linux environment.

```sh
bash util/replay.sh "$WORK/367" fetch
bash util/replay.sh "$WORK/367" check
```
