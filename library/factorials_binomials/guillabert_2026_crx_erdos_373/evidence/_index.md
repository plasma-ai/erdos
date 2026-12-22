---
name: factorials_binomials/guillabert_2026_crx_erdos_373/evidence
desc: |
  Lean source, reproduction and review records for Problem 373.
created: 2026-12-22T02:33:45Z
updated: 2026-12-22T02:47:05Z
---

# factorials_binomials/guillabert_2026_crx_erdos_373/evidence

[[factorials_binomials/guillabert_2026_crx_erdos_373/_index|..]]

[[factorials_binomials/guillabert_2026_crx_erdos_373/evidence/verify/_index|verify/]]: Kernel replay and graded statement review for Problem 373.

***

The [archive](assets/erdos_373_formalization.tar.gz) holds the 521 files of
[max-otc/crx-erdos-373](https://github.com/max-otc/crx-erdos-373)
at `1116a2d9f6534135f84ab15e071672bff5fffb90`. The Lean project is at the archive root.

The complete tree was produced by `git archive` and `gzip -n`. The root
`LICENSE` grants the Apache License 2.0. The license and notices are retained.

## Run the check

Set `WORK` to the absolute path of a new directory outside the repository.
Run the [reproduction script](util/replay.sh) from this folder. The
`fetch` phase requires network access. Run `check` offline. The
[build profile](util/build.sb) is for macOS. The
[receipt](verify/replay_receipt.md) records the Linux environment.

```sh
bash util/replay.sh "$WORK/373" fetch
bash util/replay.sh "$WORK/373" check
```
