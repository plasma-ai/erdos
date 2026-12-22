---
name: extremal_graph_theory/hong_2026_erdos_611_lean/evidence
desc: |
  Lean source, reproduction and review records for Problem 611.
created: 2026-12-22T02:33:45Z
updated: 2026-12-22T02:47:05Z
---

# extremal_graph_theory/hong_2026_erdos_611_lean/evidence

[[extremal_graph_theory/hong_2026_erdos_611_lean/_index|..]]

[[extremal_graph_theory/hong_2026_erdos_611_lean/evidence/verify/_index|verify/]]: Kernel replay and graded statement review for Problem 611.

***

The [archive](assets/erdos_611_formalization.tar.gz) holds the 55 files of
[dumbjack/erdos-611-lean](https://github.com/dumbjack/erdos-611-lean)
at `563c80cd4ec330899ac49ba37cbb9074377b61e9`. The Lean project is at the archive root.

The complete tree was produced by `git archive` and `gzip -n`. The root
`LICENSE` grants the Apache License 2.0. The license and notices are retained.

## Run the check

Set `WORK` to the absolute path of a new directory outside the repository.
Run the [reproduction script](util/replay.sh) from this folder. The
`fetch` phase requires network access. Run `check` offline. The
[build profile](util/build.sb) is for macOS. The
[receipt](verify/replay_receipt.md) records the Linux environment.

```sh
bash util/replay.sh "$WORK/611" fetch
bash util/replay.sh "$WORK/611" check
```
