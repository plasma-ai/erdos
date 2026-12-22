---
name: extremal_graph_theory/phal_gemini_2026_dense_high_girth_graphs_cycles_strictly_fewer_chords_vertices/evidence
desc: |
  Lean source, reproduction and review records for Problem 642.
created: 2026-12-22T03:07:41Z
updated: 2026-12-22T03:14:38Z
---

# extremal_graph_theory/phal_gemini_2026_dense_high_girth_graphs_cycles_strictly_fewer_chords_vertices/evidence

[[extremal_graph_theory/phal_gemini_2026_dense_high_girth_graphs_cycles_strictly_fewer_chords_vertices/_index|..]]

[[extremal_graph_theory/phal_gemini_2026_dense_high_girth_graphs_cycles_strictly_fewer_chords_vertices/evidence/verify/_index|verify/]]: Kernel replay and graded statement review for Problem 642.

***

The [archive](assets/erdos_642_formalization.tar.gz) holds the 26 files of
[shubhamphal/erdos-642](https://github.com/shubhamphal/erdos-642)
at `c5de51e822b34a7128a7620ee8d7655c32449dd3`. The Lean project is at the archive root.

The complete tree was produced by `git archive` and `gzip -n`. The root
`LICENSE` grants the Apache License 2.0. The license and notices are retained.

## Run the check

Set `WORK` to the absolute path of a new directory outside the repository.
Run the [reproduction script](util/replay.sh) from this folder. The
`fetch` phase requires network access. Run `check` offline. The
[build profile](util/build.sb) is for macOS. The
[receipt](verify/replay_receipt.md) records the Linux environment.

```sh
bash util/replay.sh "$WORK/642" fetch
bash util/replay.sh "$WORK/642" check
```
