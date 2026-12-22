---
name: graph_coloring/phal_gemini_2026_high_chromatic_graphs_large_odd_girth_three_colorable_multi_path_unions/evidence
desc: |
  Lean source, reproduction and review records for Problem 640.
created: 2026-12-22T03:07:41Z
updated: 2026-12-22T03:14:38Z
---

# graph_coloring/phal_gemini_2026_high_chromatic_graphs_large_odd_girth_three_colorable_multi_path_unions/evidence

[[graph_coloring/phal_gemini_2026_high_chromatic_graphs_large_odd_girth_three_colorable_multi_path_unions/_index|..]]

[[graph_coloring/phal_gemini_2026_high_chromatic_graphs_large_odd_girth_three_colorable_multi_path_unions/evidence/verify/_index|verify/]]: Kernel replay and graded statement review for Problem 640.

***

The [archive](assets/erdos_640_formalization.tar.gz) holds the 26 files of
[shubhamphal/erdos-640](https://github.com/shubhamphal/erdos-640)
at `cb98b4011e3d76cce6ede393d3b137763625fe15`. The Lean project is at the archive root.

The complete tree was produced by `git archive` and `gzip -n`. The root
`LICENSE` grants the Apache License 2.0. The license and notices are retained.

## Run the check

Set `WORK` to the absolute path of a new directory outside the repository.
Run the [reproduction script](util/replay.sh) from this folder. The
`fetch` phase requires network access. Run `check` offline. The
[build profile](util/build.sb) is for macOS. The
[receipt](verify/replay_receipt.md) records the Linux environment.

```sh
bash util/replay.sh "$WORK/640" fetch
bash util/replay.sh "$WORK/640" check
```
