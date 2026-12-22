---
name: divisors/guillabert_2026_crx_erdos_885/evidence
desc: |
  Lean source, reproduction and review records for Problem 885.
created: 2026-12-22T01:01:36Z
updated: 2026-12-22T02:30:42Z
---

# divisors/guillabert_2026_crx_erdos_885/evidence

[[divisors/guillabert_2026_crx_erdos_885/_index|..]]

[[divisors/guillabert_2026_crx_erdos_885/evidence/verify/_index|verify/]]: Kernel replay and graded statement review for Problem 885.

***

The [archive for Problem 885](assets/erdos_885_formalization.tar.gz)
holds all 542 files from
[max-otc/crx-erdos-885](https://github.com/max-otc/crx-erdos-885)
at commit `ca54c7ea50fbadb27f6ada2d808367d736ee0b03`.
The Lean project is at the archive root.

The tree is complete, produced by `git archive` and `gzip -n`. The root
`LICENSE` grants the Apache License 2.0. The license and the authors'
notices are retained.

## Run the check

Set `WORK` to the absolute path of a new directory outside the repository.
Run the [reproduction script](util/replay.sh) from this folder. The
`fetch` phase requires network access. Run `check` offline. The
[build profile](util/build.sb) is for macOS. The
[receipt](verify/replay_receipt.md) records the Linux environment.

```sh
bash util/replay.sh "$WORK/885" fetch
bash util/replay.sh "$WORK/885" check
```
