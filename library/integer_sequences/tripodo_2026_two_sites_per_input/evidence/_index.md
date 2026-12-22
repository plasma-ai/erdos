---
name: integer_sequences/tripodo_2026_two_sites_per_input/evidence
desc: |
  Lean source, reproduction and review records for Problem 708.
created: 2026-12-22T02:42:06Z
updated: 2026-12-22T02:47:05Z
---

# integer_sequences/tripodo_2026_two_sites_per_input/evidence

[[integer_sequences/tripodo_2026_two_sites_per_input/_index|..]]

[[integer_sequences/tripodo_2026_two_sites_per_input/evidence/verify/_index|verify/]]: Kernel replay and graded statement review for Problem 708.

***

The [archive](assets/erdos_708_formalization.tar.gz) holds the 344 files of
[jjtripodo-lgtm/erdos-708-unrestricted](https://github.com/jjtripodo-lgtm/erdos-708-unrestricted)
at `4d3cbb35f8f42a0c0bc2720d5f7fafd251a838aa`. The Lean project is at the archive root.

The complete tree was produced by `git archive` and `gzip -n`. The root
`LICENSE` grants the Apache License 2.0. The license and notices are retained.

## Run the check

Set `WORK` to the absolute path of a new directory outside the repository.
Run the [reproduction script](util/replay.sh) from this folder. The
`fetch` phase requires network access. Run `check` offline. The
[build profile](util/build.sb) is for macOS. The
[receipt](verify/replay_receipt.md) records the Linux environment.

```sh
bash util/replay.sh "$WORK/708" fetch
bash util/replay.sh "$WORK/708" check
```
