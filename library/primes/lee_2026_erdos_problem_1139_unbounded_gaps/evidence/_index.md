---
name: primes/lee_2026_erdos_problem_1139_unbounded_gaps/evidence
desc: |
  Lean source, reproduction and review records for Problem 1139.
created: 2026-12-22T02:48:27Z
updated: 2026-12-22T03:05:59Z
---

# primes/lee_2026_erdos_problem_1139_unbounded_gaps/evidence

[[primes/lee_2026_erdos_problem_1139_unbounded_gaps/_index|..]]

[[primes/lee_2026_erdos_problem_1139_unbounded_gaps/evidence/verify/_index|verify/]]: Kernel replay and graded statement review for Problem 1139.

***

The [archive](assets/erdos_1139_formalization.tar.gz) holds the 36 files of
[BruceLoveLee000/erdos-lean-proofs](https://github.com/BruceLoveLee000/erdos-lean-proofs)
at `f63ced2fab6b2d90dd3cca59f0efad7f7208c702`. The Lean project is in `palomar/erdos1139/`.

The complete tree was produced by `git archive` and `gzip -n`. The root
`LICENSE` grants the Apache License 2.0. The license and notices are retained.

## Run the check

Set `WORK` to the absolute path of a new directory outside the repository.
Run the [reproduction script](util/replay.sh) from this folder. The
`fetch` phase requires network access. Run `check` offline. The
[build profile](util/build.sb) is for macOS. The
[receipt](verify/replay_receipt.md) records the Linux environment.

```sh
bash util/replay.sh "$WORK/1139" fetch
bash util/replay.sh "$WORK/1139" check
```
