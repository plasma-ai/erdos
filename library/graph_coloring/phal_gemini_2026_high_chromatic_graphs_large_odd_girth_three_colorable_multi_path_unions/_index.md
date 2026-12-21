---
name: graph_coloring/phal_gemini_2026_high_chromatic_graphs_large_odd_girth_three_colorable_multi_path_unions
title: High-Chromatic Graphs of Large Odd Girth with Three-Colorable Multi-Path Unions
desc: |
  Phal and Gemini claim finite graphs of arbitrarily large chromatic number
  in which the vertices of every cycle induce a $3$-colorable graph.
license: Apache-2.0
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

# High-Chromatic Graphs of Large Odd Girth with Three-Colorable Multi-Path Unions

[[graph_coloring/_index|..]]

[[graph_coloring/phal_gemini_2026_high_chromatic_graphs_large_odd_girth_three_colorable_multi_path_unions/corollary_1_2|corollary_1_2]]: The authors claim that among integers $k\ge3$ only $k=3$ admits a
threshold forcing an odd cycle that spans a graph needing $k$ colors.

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
of 4 December 2026. The repository's
[license](https://github.com/shubhamphal/erdos-640/blob/cb98b4011e3d76cce6ede393d3b137763625fe15/LICENSE)
is Apache-2.0 (read 20 December 2026). No file of this source is held.

**Digest.** The authors claim that even the union of any prescribed number
of paths can be kept $3$-colorable as the host's chromatic number grows.
[[graph_coloring/phal_gemini_2026_high_chromatic_graphs_large_odd_girth_three_colorable_multi_path_unions/theorem_1_1|Theorem 1.1]]
gives the construction.
[[graph_coloring/phal_gemini_2026_high_chromatic_graphs_large_odd_girth_three_colorable_multi_path_unions/corollary_1_2|Corollary 1.2]]
applies it to [[../wiki/problems/graph_coloring/E0640/_index|Problem 640]].

**Read status.** Claims checked. The statements on p. 3, the deductions in
section 5 and the Lean conclusions were read on 20 December 2026. The
construction was not verified and the Lean proof was not built.
