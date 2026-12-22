---
name: distance_problems/snyder_2026_erdos_662_corrected_global_threshold_conjecture/evidence
desc: |
  Lean source, reproduction and review records for Problem 662.
created: 2026-12-22T00:57:28Z
updated: 2026-12-22T02:30:42Z
---

# distance_problems/snyder_2026_erdos_662_corrected_global_threshold_conjecture/evidence

[[distance_problems/snyder_2026_erdos_662_corrected_global_threshold_conjecture/_index|..]]

[[distance_problems/snyder_2026_erdos_662_corrected_global_threshold_conjecture/evidence/verify/_index|verify/]]: Kernel replay and graded statement review for Problem 662.

***

The [archive for Problem 662](assets/erdos_662_formalization.tar.gz)
holds all 18 files from
[AItoBit/erdos-662-proof](https://github.com/AItoBit/erdos-662-proof)
at commit `91f70364bf88c9ae8181aa82a703a7ba2d369901`.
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
bash util/replay.sh "$WORK/662" fetch
bash util/replay.sh "$WORK/662" check
```
