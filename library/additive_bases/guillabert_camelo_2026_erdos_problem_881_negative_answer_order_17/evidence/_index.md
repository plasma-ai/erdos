---
name: additive_bases/guillabert_camelo_2026_erdos_problem_881_negative_answer_order_17/evidence
desc: |
  Lean source, reproduction and review records for Problem 881.
created: 2026-12-22T02:33:45Z
updated: 2026-12-22T02:47:05Z
---

# additive_bases/guillabert_camelo_2026_erdos_problem_881_negative_answer_order_17/evidence

[[additive_bases/guillabert_camelo_2026_erdos_problem_881_negative_answer_order_17/_index|..]]

[[additive_bases/guillabert_camelo_2026_erdos_problem_881_negative_answer_order_17/evidence/verify/_index|verify/]]: Kernel replay and graded statement review for Problem 881.

***

The [archive](assets/erdos_881_formalization.tar.gz) holds the 33 files of
[max-otc/crx-erdos-881](https://github.com/max-otc/crx-erdos-881)
at `41353a7b3b1e9faf39b1360da42099d8e0fd251d`. The Lean project is at the archive root.

The complete tree was produced by `git archive` and `gzip -n`. The root
`LICENSE` grants the Apache License 2.0. The license and notices are retained.

## Run the check

Set `WORK` to the absolute path of a new directory outside the repository.
Run the [reproduction script](util/replay.sh) from this folder. The
`fetch` phase requires network access. Run `check` offline. The
[build profile](util/build.sb) is for macOS. The
[receipt](verify/replay_receipt.md) records the Linux environment.

```sh
bash util/replay.sh "$WORK/881" fetch
bash util/replay.sh "$WORK/881" check
```
