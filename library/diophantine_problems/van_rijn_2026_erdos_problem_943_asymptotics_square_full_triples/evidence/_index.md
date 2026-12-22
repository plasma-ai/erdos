---
name: diophantine_problems/van_rijn_2026_erdos_problem_943_asymptotics_square_full_triples/evidence
desc: |
  Lean source, reproduction and review records for Problem 943.
created: 2026-12-22T03:02:16Z
updated: 2026-12-22T03:14:38Z
---

# diophantine_problems/van_rijn_2026_erdos_problem_943_asymptotics_square_full_triples/evidence

[[diophantine_problems/van_rijn_2026_erdos_problem_943_asymptotics_square_full_triples/_index|..]]

[[diophantine_problems/van_rijn_2026_erdos_problem_943_asymptotics_square_full_triples/evidence/verify/_index|verify/]]: Kernel replay and graded statement review for Problem 943.

***

The [archive](assets/erdos_943_formalization.tar.gz) holds the 21 files of
[royvanrijn/jacobian-research](https://github.com/royvanrijn/jacobian-research)
at `6f4b70168ca5613fe06c02062d35f09acc12c220`. The Lean project is at the archive root.

The complete tree was produced by `git archive` and `gzip -n`. The root
`LICENSE` grants the Apache License 2.0. The license and notices are retained.

## Run the check

Set `WORK` to the absolute path of a new directory outside the repository.
Run the [reproduction script](util/replay.sh) from this folder. The
`fetch` phase requires network access. Run `check` offline. The
[build profile](util/build.sb) is for macOS. The
[receipt](verify/replay_receipt.md) records the Linux environment.

```sh
bash util/replay.sh "$WORK/943" fetch
bash util/replay.sh "$WORK/943" check
```
