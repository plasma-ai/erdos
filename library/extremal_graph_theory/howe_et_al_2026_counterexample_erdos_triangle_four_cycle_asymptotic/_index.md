---
name: extremal_graph_theory/howe_et_al_2026_counterexample_erdos_triangle_four_cycle_asymptotic
title: A counterexample to the Erdős triangle–four-cycle asymptotic
desc: |
  Howe, Huffman, Kohlmeyer and Kruer claim a family of graphs of girth at
  least five with a fixed proportional gain over the bipartite asymptotic
  along an unbounded sequence of orders.
license: unstated
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

# A counterexample to the Erdős triangle–four-cycle asymptotic

[[extremal_graph_theory/_index|..]]

[[extremal_graph_theory/howe_et_al_2026_counterexample_erdos_triangle_four_cycle_asymptotic/erdos_573_disproved|erdos_573_disproved]]: The authors' Lean theorem states that the extremal number for forbidding
triangles and four-cycles is not asymptotic to $(n/2)^{3/2}$.

[[extremal_graph_theory/howe_et_al_2026_counterexample_erdos_triangle_four_cycle_asymptotic/theorem_1_1|theorem_1_1]]: For each $q=659^h$ with $h\ge1$, the authors claim a graph with no triangle
or four-cycle whose edge count divided by $(n/2)^{3/2}$ tends to a constant
greater than one.

***

**Source.** Will Howe, Grant Huffman, Jensen Kohlmeyer and Liam Kruer,
*A counterexample to the Erdős triangle–four-cycle asymptotic*.
The
[authors' repository](https://github.com/Ghuffy1/erdos-573/tree/75b87c642d5800f5ce45564236ecf065820c9eb1)
holds the manuscript (`manuscript/erdos573.md`) and Lean file named in the
[prize submission](https://github.com/TheJustinSunPrize/awards/pull/5575)
of 13 November 2026. The authors credit OpenAI Codex with assistance in
finding the construction, developing and formalizing the proof, checking
computations and writing the paper.

**Terms.** No license was listed for the repository at that revision. The
[Hexagon edition](https://hexagonmath.org/2611.00749v1) of 20 November
2026 lists CC BY 4.0 (both records read 20 December 2026). No file of this
source is held.

**Digest.** The authors use the affine incidence equations of Lv, Lu and
Fang in 47 triples of parts with a common part. They partition slopes by
the traces of their reciprocals to prevent short cycles between triples.
The resulting
[[extremal_graph_theory/howe_et_al_2026_counterexample_erdos_triangle_four_cycle_asymptotic/theorem_1_1|edge count in Theorem 1.1]]
would disprove the conjectured leading term in
[[../wiki/problems/extremal_graph_theory/E0573/_index|Problem 573]].
Their
[[extremal_graph_theory/howe_et_al_2026_counterexample_erdos_triangle_four_cycle_asymptotic/erdos_573_disproved|Lean theorem]]
states the negation directly.

**Read status.** Claims checked on 20 December 2026 in the authors'
Markdown manuscript and Lean source. The construction, parts of the
short-cycle argument and the final comparison were read for structure,
the Hexagon record for the abstract and metadata. No proof was verified
or replayed here.
