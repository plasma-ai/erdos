---
name: distance_problems/ukniusanqian_alt_2026_erdos654_lean/evidence
desc: |
  Lean source, reproduction and review records for Problem 654.
created: 2026-12-22T03:10:26Z
updated: 2026-12-22T03:14:38Z
---

# distance_problems/ukniusanqian_alt_2026_erdos654_lean/evidence

[[distance_problems/ukniusanqian_alt_2026_erdos654_lean/_index|..]]

[[distance_problems/ukniusanqian_alt_2026_erdos654_lean/evidence/verify/_index|verify/]]: Kernel replay and graded statement review for Problem 654.

***

The [archive](assets/erdos_654_formalization.tar.gz) holds the 19 files of
[ukniusanqian-alt/erdos654-lean](https://github.com/ukniusanqian-alt/erdos654-lean)
at `3146ec1b4c120e366c10bbb92dec8de596cd7aa1`. The Lean project is at the archive root.

The complete tree was produced by `git archive` and `gzip -n`. The root
`LICENSE` grants the Apache License 2.0. The license and notices are retained.

## Run the check

Set `WORK` to the absolute path of a new directory outside the repository.
Run the [reproduction script](util/replay.sh) from this folder. The
`fetch` phase requires network access. Run `check` offline. The
[build profile](util/build.sb) is for macOS. The
[receipt](verify/replay_receipt.md) records the Linux environment.

```sh
bash util/replay.sh "$WORK/654" fetch
bash util/replay.sh "$WORK/654" check
```
