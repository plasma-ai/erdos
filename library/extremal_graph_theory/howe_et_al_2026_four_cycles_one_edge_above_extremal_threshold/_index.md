---
name: extremal_graph_theory/howe_et_al_2026_four_cycles_one_edge_above_extremal_threshold
title: Four-cycles one edge above the extremal threshold
desc: |
  Howe, Huffman, Kohlmeyer and Kruer claim a sequence of orders on which a
  graph with one edge more than the four-cycle extremal number can have
  $o(\sqrt n)$ four-cycles.
license: CC-BY-4.0
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

# Four-cycles one edge above the extremal threshold

[[extremal_graph_theory/_index|..]]

[[extremal_graph_theory/howe_et_al_2026_four_cycles_one_edge_above_extremal_threshold/disproof|disproof]]: The authors' Lean theorem denies that every graph with more than the
four-cycle extremal number of edges has at least $c\sqrt n$ four-cycles
for some fixed $c>0$ and all sufficiently large orders.

[[extremal_graph_theory/howe_et_al_2026_four_cycles_one_edge_above_extremal_threshold/theorem_1_1|theorem_1_1]]: At orders $q^2+q+2$ along a sequence of powers of four, the authors claim
graphs with one edge above the extremal number and $o(q)$ four-cycles.

***

**Source.** Will Howe, Grant Huffman, Jensen Kohlmeyer and Liam Kruer,
*Four-cycles one edge above the extremal threshold*,
[Hexagon 2611.00751v1](https://hexagonmath.org/2611.00751v1),
21 November 2026. The manuscript is dated 12 November. The
[authors' submission](https://github.com/Ghuffy1/erdos60-jsp-submission/tree/62aa60b23089cbd4729f1fc4cc850620228c9038)
of 14 November includes the paper and Lean development. The authors credit
OpenAI's AI systems with assistance in the argument, formalization and
exposition.

**Terms.** Hexagon lists CC BY 4.0 for v1. The repository's `THIRD_PARTY.md`
identifies Apache-2.0 for the material adapted from Robert Huynh. No general
license was found for the Lean development. Both records were read on
20 December 2026. No file of this source is held.

**Digest.** At orders $q^2+q+2$ with $q$ a power of four, the authors
consider both splitting a vertex of a polarity graph and adding an edge to
a carefully chosen extremal graph. They claim in
[[extremal_graph_theory/howe_et_al_2026_four_cycles_one_edge_above_extremal_threshold/theorem_1_1|Theorem 1.1]]
that one of these constructions gives arbitrarily small ratios of the
cycle count to $\sqrt n$. Their
[[extremal_graph_theory/howe_et_al_2026_four_cycles_one_edge_above_extremal_threshold/disproof|Lean theorem]]
negates the uniform lower bound in
[[../wiki/problems/extremal_graph_theory/E0060/_index|Problem 60]].

**Read status.** Claims checked on 20 December 2026. The printed statement,
the reduction in Section 2 and the conclusion in Section 10 were read,
along with the Lean definitions and final reduction. No proof was verified
or replayed here.
