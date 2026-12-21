---
name: extremal_graph_theory/howe_et_al_2026_counterexample_erdos_triangle_four_cycle_asymptotic/erdos_573_disproved
title: "Erdos573.erdos_573_disproved"
desc: |
  The authors' Lean theorem states that the extremal number for forbidding
  triangles and four-cycles is not asymptotic to $(n/2)^{3/2}$.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Source.**
[[extremal_graph_theory/howe_et_al_2026_counterexample_erdos_triangle_four_cycle_asymptotic/_index|Howe, Huffman, Kohlmeyer and Kruer]],
`Erdos573.lean`, lines 1037–1099, 13 November 2026.

**Statement.** Let $m(n)$ be the maximum number of edges in a simple graph
on $n$ labeled vertices containing neither $C_3$ nor $C_4$ as an ordinary
subgraph. The theorem asserts without hypotheses that
$m(n)\not\sim(n/2)^{3/2}$ as $n\to\infty$.

**Proof pointer.** `constructed_graph_lower_bound` uses the field with
$659^{h+1}$ elements for $h\ge0$. It bounds `cycleExtremalNumber {3, 4}`
below using the graphs of
[[extremal_graph_theory/howe_et_al_2026_counterexample_erdos_triangle_four_cycle_asymptotic/theorem_1_1|Theorem 1.1]].
`Asymptotic.not_isEquivalent_of_dominates` turns that lower bound into the
negation of asymptotic equivalence.

**Read status.** Claims checked on 20 December 2026. The definition, final
theorem and reduction to the graph construction were read. The proof was
neither checked nor replayed here.

## Bears on

- [[../wiki/problems/extremal_graph_theory/E0573/_index|Problem 573]] asks
  for this equivalence with precisely those forbidden subgraphs.
