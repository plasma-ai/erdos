---
name: integer_sequences/umaru_2026_elementary_proof_erdos_problem_1101_part_2/evidence
desc: |
  Lean source, reproduction and review records for Problem 1101.
created: 2026-12-22T03:18:45Z
updated: 2026-12-22T03:39:11Z
---

# integer_sequences/umaru_2026_elementary_proof_erdos_problem_1101_part_2/evidence

[[integer_sequences/umaru_2026_elementary_proof_erdos_problem_1101_part_2/_index|..]]

[[integer_sequences/umaru_2026_elementary_proof_erdos_problem_1101_part_2/evidence/verify/_index|verify/]]: Kernel replay and graded statement review for Problem 1101.

***

The [archive](assets/erdos_1101_formalization.tar.gz) holds the 17 files of
[hhmm-umr/erdos-1101-part2](https://github.com/hhmm-umr/erdos-1101-part2)
at `cc6a6826c675424a3ab8912d3ec8eb3bec2aed67`. The Lean project is at the archive root.

The complete tree was produced by `git archive` and `gzip -n`. The root
`LICENSE` grants the Apache License 2.0. The license and notices are retained.

## Run the check

Set `WORK` to the absolute path of a new directory outside the repository.
Run the [reproduction script](util/replay.sh) from this folder. The
`fetch` phase requires network access. Run `check` offline. The
[build profile](util/build.sb) is for macOS. The
[receipt](verify/replay_receipt.md) records the Linux environment.

```sh
bash util/replay.sh "$WORK/1101" fetch
bash util/replay.sh "$WORK/1101" check
```
