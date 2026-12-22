---
name: divisors/guillabert_2026_crx_erdos_886/evidence
desc: |
  Lean source, reproduction and review records for Problem 886.
created: 2026-12-22T03:07:51Z
updated: 2026-12-22T03:14:38Z
---

# divisors/guillabert_2026_crx_erdos_886/evidence

[[divisors/guillabert_2026_crx_erdos_886/_index|..]]

[[divisors/guillabert_2026_crx_erdos_886/evidence/verify/_index|verify/]]: Kernel replay and graded statement review for Problem 886.

***

The [archive](assets/erdos_886_formalization.tar.gz) holds the 660 files of
[max-otc/crx-erdos-886](https://github.com/max-otc/crx-erdos-886)
at `31d5dd97c997752523aa71c154dc4436db5a9fa8`. The Lean project is at the archive root.

The complete tree was produced by `git archive` and `gzip -n`. The root
`LICENSE` grants the Apache License 2.0. The license and notices are retained.

## Run the check

Set `WORK` to the absolute path of a new directory outside the repository.
Run the [reproduction script](util/replay.sh) from this folder. The
`fetch` phase requires network access. Run `check` offline. The
[build profile](util/build.sb) is for macOS. The
[receipt](verify/replay_receipt.md) records the Linux environment.

```sh
bash util/replay.sh "$WORK/886" fetch
bash util/replay.sh "$WORK/886" check
```
