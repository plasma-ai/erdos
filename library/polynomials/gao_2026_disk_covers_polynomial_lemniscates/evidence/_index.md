---
name: polynomials/gao_2026_disk_covers_polynomial_lemniscates/evidence
desc: |
  Lean source, reproduction and review records for Problem 509.
created: 2026-12-22T02:33:45Z
updated: 2026-12-22T02:47:05Z
---

# polynomials/gao_2026_disk_covers_polynomial_lemniscates/evidence

[[polynomials/gao_2026_disk_covers_polynomial_lemniscates/_index|..]]

[[polynomials/gao_2026_disk_covers_polynomial_lemniscates/evidence/verify/_index|verify/]]: Kernel replay and graded statement review for Problem 509.

***

The [archive](assets/erdos_509_formalization.tar.gz) holds the 130 files of
[Leo66Gao/erdos509-palomar](https://github.com/Leo66Gao/erdos509-palomar)
at `54ebacfd169df0bb6e1002b40183d8d706f95416`. The Lean project is at the archive root.

The complete tree was produced by `git archive` and `gzip -n`. The root
`LICENSE` grants the Apache License 2.0. The license and notices are retained.

## Run the check

Set `WORK` to the absolute path of a new directory outside the repository.
Run the [reproduction script](util/replay.sh) from this folder. The
`fetch` phase requires network access. Run `check` offline. The
[build profile](util/build.sb) is for macOS. The
[receipt](verify/replay_receipt.md) records the Linux environment.

```sh
bash util/replay.sh "$WORK/509" fetch
bash util/replay.sh "$WORK/509" check
```
