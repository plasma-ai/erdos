---
name: analysis/astra_6_2_zhang_2026_prime_square_counterexample_chowla_cosine_conjecture/evidence
desc: |
  Lean source, reproduction and review records for Problem 510.
created: 2026-12-22T02:33:45Z
updated: 2026-12-22T02:47:05Z
---

# analysis/astra_6_2_zhang_2026_prime_square_counterexample_chowla_cosine_conjecture/evidence

[[analysis/astra_6_2_zhang_2026_prime_square_counterexample_chowla_cosine_conjecture/_index|..]]

[[analysis/astra_6_2_zhang_2026_prime_square_counterexample_chowla_cosine_conjecture/evidence/verify/_index|verify/]]: Kernel replay and graded statement review for Problem 510.

***

The [archive](assets/erdos_510_formalization.tar.gz) holds the 42 files of
[shengtongz/chowla-cosine-counterexample](https://github.com/shengtongz/chowla-cosine-counterexample)
at `23b05e1a1668ee82b595de99a9e870db95adb927`. The Lean project is at the archive root.

The complete tree was produced by `git archive` and `gzip -n`. The root
`LICENSE` grants the Apache License 2.0. The license and notices are retained.

## Run the check

Set `WORK` to the absolute path of a new directory outside the repository.
Run the [reproduction script](util/replay.sh) from this folder. The
`fetch` phase requires network access. Run `check` offline. The
[build profile](util/build.sb) is for macOS. The
[receipt](verify/replay_receipt.md) records the Linux environment.

```sh
bash util/replay.sh "$WORK/510" fetch
bash util/replay.sh "$WORK/510" check
```
