---
name: divisors/xu_2026_erdos_1054_lean/evidence
desc: |
  Lean source, reproduction and review records for Problem 1054.
created: 2026-12-22T03:06:45Z
updated: 2026-12-22T03:14:38Z
---

# divisors/xu_2026_erdos_1054_lean/evidence

[[divisors/xu_2026_erdos_1054_lean/_index|..]]

[[divisors/xu_2026_erdos_1054_lean/evidence/verify/_index|verify/]]: Kernel replay and graded statement review for Problem 1054.

***

The [archive](assets/erdos_1054_formalization.tar.gz) holds the 749 files of
[linrock/math-proofs](https://github.com/linrock/math-proofs)
at `0917cd01090b52088aa82b09c8c84689047b8171`. The Lean project is in `erdos-1054/`.

The complete tree was produced by `git archive` and `gzip -n`. The root
`LICENSE` grants the MIT License. The license and notices are retained.

## Run the check

Set `WORK` to the absolute path of a new directory outside the repository.
Run the [reproduction script](util/replay.sh) from this folder. The
`fetch` phase requires network access. Run `check` offline. The
[build profile](util/build.sb) is for macOS. The
[receipt](verify/replay_receipt.md) records the Linux environment.

```sh
bash util/replay.sh "$WORK/1054" fetch
bash util/replay.sh "$WORK/1054" check
```
