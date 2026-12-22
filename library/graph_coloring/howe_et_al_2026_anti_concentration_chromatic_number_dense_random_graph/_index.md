---
name: graph_coloring/howe_et_al_2026_anti_concentration_chromatic_number_dense_random_graph
title: "Howe et al.: Anti-concentration of the chromatic number of a dense random graph"
desc: |
  Howe, Huffman, Kohlmeyer and Kruer claim vanishing interval probabilities
  for the chromatic number of $G(n,1/2)$ on every scale $n^d$ with
  $0<d<1/4$, but the conditional mean on p. 9 is incorrect.
license: CC-BY-4.0
created: 2026-12-20T02:39:18Z
updated: 2026-12-22T09:29:22Z
---

# Howe et al.: Anti-concentration of the chromatic number of a dense random graph

[[graph_coloring/_index|..]]

[[graph_coloring/howe_et_al_2026_anti_concentration_chromatic_number_dense_random_graph/theorem_1_1|theorem_1_1]]: For fixed $0<d<1/4$, the authors claim that the maximum mass of an
interval of radius $n^d$ tends to zero, but the proof fails at the
transition on p. 9.

***

Will Howe, Grant Huffman, Jensen Kohlmeyer and Liam Kruer,
*Anti-concentration of the chromatic number of a dense random graph*,
[Hexagon 2611.00582v1](https://hexagonmath.org/abs/2611.00582v1),
18 November 2026, 16 pages. The Hexagon record gives CC BY 4.0, read
20 December 2026. No file of this source is held.

The authors claim a
[[graph_coloring/howe_et_al_2026_anti_concentration_chromatic_number_dense_random_graph/theorem_1_1|uniform bound over interval centers]]
for all sufficiently large graph orders. Section 6 applies it to both
questions of [[../wiki/problems/graph_coloring/E1156/_index|Problem 1156]].
The argument uses the coloring profile estimates of
[Heckel and Panagiotou](https://arxiv.org/abs/2306.07253v3), §§3–7.

**Read status.** Claims checked. The
[[../wiki/problems/graph_coloring/E1156/claims/evidence/verify/whole_claim/report|review]]
and [[../wiki/problems/graph_coloring/E1156/claims/evidence/verify/whole_claim/grade|independent grade]]
of 22 December 2026 UTC confirm an error in the proof of Theorem 1.1.
On p. 9 the authors omit the cost of excluding new independent sets
when conditioning on the entire family of a given size. The bound
for all orders follows separately from
[[graph_coloring/chan_2026_zigzag_conjecture_chromatic_number/theorem_1|Chan's Theorem 1 (B)]].
