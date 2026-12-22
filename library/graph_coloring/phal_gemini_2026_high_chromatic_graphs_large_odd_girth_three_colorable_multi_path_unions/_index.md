---
name: graph_coloring/phal_gemini_2026_high_chromatic_graphs_large_odd_girth_three_colorable_multi_path_unions
title: High-Chromatic Graphs of Large Odd Girth with Three-Colorable Multi-Path Unions
desc: |
  Phal and Gemini prove that finite graphs can have arbitrarily large
  chromatic number while the vertices of every odd cycle induce a
  $3$-colorable graph.
license: Apache-2.0
created: 2026-12-20T02:39:18Z
updated: 2026-12-22T03:14:38Z
---

# High-Chromatic Graphs of Large Odd Girth with Three-Colorable Multi-Path Unions

[[graph_coloring/_index|..]]

[[graph_coloring/phal_gemini_2026_high_chromatic_graphs_large_odd_girth_three_colorable_multi_path_unions/corollary_1_2|corollary_1_2]]: Among integers $k\ge3$ only $k=3$ admits a threshold forcing an odd
cycle whose vertices span a graph needing at least $k$ colors.

[[graph_coloring/phal_gemini_2026_high_chromatic_graphs_large_odd_girth_three_colorable_multi_path_unions/evidence/_index|evidence/]]: Lean source, reproduction and review records for Problem 640.

[[graph_coloring/phal_gemini_2026_high_chromatic_graphs_large_odd_girth_three_colorable_multi_path_unions/theorem_1_1|theorem_1_1]]: The claimed construction prescribes the chromatic number and a lower
bound on odd girth while keeping every union of up to $t$ paths
$3$-colorable.

***

**Source.** Shubham Milind Phal and Gemini (Google DeepMind),
*High-Chromatic Graphs of Large Odd Girth with Three-Colorable Multi-Path
Unions: A Disproof of Erdős Problem 640 and Gyárfás's Path-Colour
Conjecture*,
[manuscript](https://github.com/shubhamphal/erdos-640/blob/cb98b4011e3d76cce6ede393d3b137763625fe15/paper/erdos_640.pdf)
and
[Lean development](https://github.com/shubhamphal/erdos-640/blob/cb98b4011e3d76cce6ede393d3b137763625fe15/Erdos640.lean)
of 4 December 2026. The manuscript and `formalization.yaml` list both
authors. The latter credits Gemini with finding the proof, formalizing
it in Lean and writing the manuscript.

**License.** The repository's
[license](https://github.com/shubhamphal/erdos-640/blob/cb98b4011e3d76cce6ede393d3b137763625fe15/LICENSE)
is Apache-2.0 (read 20 December 2026). The
[archive](evidence/assets/erdos_640_formalization.tar.gz) holds all of
[shubhamphal/erdos-640](https://github.com/shubhamphal/erdos-640)
at `cb98b4011e3d76cce6ede393d3b137763625fe15`, including the manuscript.
The [replay script](evidence/util/replay.sh) fetches the dependencies
and checks the development offline on Lean `v4.35.0-rc2`.

**Digest.**
[[graph_coloring/phal_gemini_2026_high_chromatic_graphs_large_odd_girth_three_colorable_multi_path_unions/corollary_1_2|Corollary 1.2]]
answers [[../wiki/problems/graph_coloring/E0640/_index|Problem 640]]
in the negative for every $k\ge4$. The paper deduces this from the
one-path case of
[[graph_coloring/phal_gemini_2026_high_chromatic_graphs_large_odd_girth_three_colorable_multi_path_unions/theorem_1_1|Theorem 1.1]],
which claims that for each fixed $t$ the host can have arbitrarily
large chromatic number while every union of at most $t$ paths spans
a $3$-colorable graph.

**Read status.** Proof verified for the threshold classification in
Lean. The
[[graph_coloring/phal_gemini_2026_high_chromatic_graphs_large_odd_girth_three_colorable_multi_path_unions/evidence/verify/replay_receipt|kernel replay]]
and
[[graph_coloring/phal_gemini_2026_high_chromatic_graphs_large_odd_girth_three_colorable_multi_path_unions/evidence/verify/statement_fidelity/grade|graded statement review]]
of 22 December 2026 cover `Erdos640.not_erdos_640` and
`Erdos640.erdos_640_iff_eq_three`. The statements on p. 3, the deductions
in section 5 and the Lean conclusions were read on 20 December 2026.
The least threshold at $k=3$ and the construction in Theorem 1.1 lie
outside the two checked statements.
