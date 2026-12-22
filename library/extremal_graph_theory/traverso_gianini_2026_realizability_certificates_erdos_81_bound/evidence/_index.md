---
name: extremal_graph_theory/traverso_gianini_2026_realizability_certificates_erdos_81_bound/evidence
desc: |
  Lean source, reproduction and review records for Problem 81.
created: 2026-12-22T03:16:34Z
updated: 2026-12-22T03:39:11Z
---

# extremal_graph_theory/traverso_gianini_2026_realizability_certificates_erdos_81_bound/evidence

[[extremal_graph_theory/traverso_gianini_2026_realizability_certificates_erdos_81_bound/_index|..]]

[[extremal_graph_theory/traverso_gianini_2026_realizability_certificates_erdos_81_bound/evidence/verify/_index|verify/]]: Kernel replay and graded statement review for Problem 81.

***

The [archive](assets/erdos_81_formalization.tar.gz) holds the 514 files of
[jtraverso/erdos81-chordal-quantitative-stability](https://github.com/jtraverso/erdos81-chordal-quantitative-stability)
at `39104cffdbc26ee96eeb9091d9f75bfecf6d540e`. The Lean project is at the archive root.

The complete tree was produced by `git archive` and `gzip -n`. The root
`LICENSE` grants the Apache License 2.0. The license and notices are retained.

## Run the check

Set `WORK` to the absolute path of a new directory outside the repository.
Run the [reproduction script](util/replay.sh) from this folder. The
`fetch` phase requires network access. Run `check` offline. The
[build profile](util/build.sb) is for macOS. The
[receipt](verify/replay_receipt.md) records the Linux environment.

```sh
bash util/replay.sh "$WORK/81" fetch
bash util/replay.sh "$WORK/81" check
```
