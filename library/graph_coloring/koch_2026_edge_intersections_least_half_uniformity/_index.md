---
name: graph_coloring/koch_2026_edge_intersections_least_half_uniformity
title: "Koch: Edge intersections of at least half the uniformity"
desc: |
  Koch claims a pair of edges meeting in at least $\lceil r/2\rceil$
  vertices in every intersecting $r$-uniform family without a proper
  two-coloring, for $r\ge4$, including infinite families.
license: CC-BY-4.0
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

# Koch: Edge intersections of at least half the uniformity

[[graph_coloring/_index|..]]

[[graph_coloring/koch_2026_edge_intersections_least_half_uniformity/theorem_1|theorem_1]]: Koch claims $2|A\cap B|\ge r$ for two distinct edges, with no finiteness
restriction on the family.

***

Bennet Luis Koch, *Edge intersections of at least half the uniformity*,
[Zenodo version 1.0](https://doi.org/10.5281/zenodo.24667051),
30 November 2026. The source archive's `README.txt`, read 20 December
2026, gives CC BY 4.0 for the manuscript and documentation and MIT for
the Lean and style files. No file of this source is held.

[[graph_coloring/koch_2026_edge_intersections_least_half_uniformity/theorem_1|Theorem 1]]
addresses the second question of
[[../wiki/problems/graph_coloring/E0836/_index|Problem 836]].
Koch selects finite witnesses inside an arbitrary family and excludes
equality in Price's count at odd uniformities greater than three.

**Read status.** Claims checked. The statement, witness construction,
count and corresponding Lean theorem were read on 20 December 2026.
The proof was not verified.
