---
name: integer_sequences/dumbjack_2026_erdos_145_lean/evidence
desc: |
  Lean source, reproduction and review records for Problem 145.
created: 2026-12-22T01:01:36Z
updated: 2026-12-22T02:30:42Z
---

# integer_sequences/dumbjack_2026_erdos_145_lean/evidence

[[integer_sequences/dumbjack_2026_erdos_145_lean/_index|..]]

[[integer_sequences/dumbjack_2026_erdos_145_lean/evidence/verify/_index|verify/]]: Kernel replay and graded statement review for Problem 145.

***

The [archive for Problem 145](assets/erdos_145_formalization.tar.gz)
holds all 582 files from
[dumbjack/erdos-145-lean](https://github.com/dumbjack/erdos-145-lean)
at commit `65ad828feba8a608a4b52246bbf9522f1d7b827f`.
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
bash util/replay.sh "$WORK/145" fetch
bash util/replay.sh "$WORK/145" check
```
