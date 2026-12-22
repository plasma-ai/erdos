---
name: distance_problems/tripodo_2026_erdos_670_r29/evidence
desc: |
  Lean source, reproduction and review records for Problem 670.
created: 2026-12-22T02:33:45Z
updated: 2026-12-22T02:47:05Z
---

# distance_problems/tripodo_2026_erdos_670_r29/evidence

[[distance_problems/tripodo_2026_erdos_670_r29/_index|..]]

[[distance_problems/tripodo_2026_erdos_670_r29/evidence/verify/_index|verify/]]: Kernel replay and graded statement review for Problem 670.

***

The [archive](assets/erdos_670_formalization.tar.gz) holds the 70 files of
[jjtripodo-lgtm/erdos-670-r29](https://github.com/jjtripodo-lgtm/erdos-670-r29)
at `6d629227b1e8d21ab9f09d8a3a667015e78e468a`. The Lean project is at the archive root.

The complete tree was produced by `git archive` and `gzip -n`. The root
`LICENSE` grants the MIT License. The license and notices are retained.

## Run the check

Set `WORK` to the absolute path of a new directory outside the repository.
Run the [reproduction script](util/replay.sh) from this folder. The
`fetch` phase requires network access. Run `check` offline. The
[build profile](util/build.sb) is for macOS. The
[receipt](verify/replay_receipt.md) records the Linux environment.

```sh
bash util/replay.sh "$WORK/670" fetch
bash util/replay.sh "$WORK/670" check
```
