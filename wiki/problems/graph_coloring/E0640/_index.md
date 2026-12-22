---
name: problems/graph_coloring/E0640
title: Problem 640
desc: |
  Graphs of arbitrarily large chromatic number can have every odd
  cycle span a $3$-colorable graph. Among $k\ge3$ only $k=3$ admits
  the proposed threshold.
tags:
- Graph theory
- Chromatic number
status: solved
claim: disproved
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T03:14:29Z
---

# Problem 640

[[problems/graph_coloring/_index|..]]

[[problems/graph_coloring/E0640/claims/_index|claims/]]: The 1 claim page of Problem 640, one per claimant's result. The problem's
standing derives from it.

***

**Statement.** Let $k\geq 3$. Does there exist some $f(k)$ such that if a graph
$G$ has chromatic number $\geq f(k)$ then $G$ must contain some odd cycle whose
vertices span a graph of chromatic number $\geq k$?

**Status.** At $k=3$ the least threshold is three.
[[problems/graph_coloring/E0640/claims/2026_12_04_phal_gemini|Shubham Milind Phal and Gemini (Google DeepMind)]]
prove that no such threshold exists for any $k\ge4$.

**Source.** [erdosproblems.com/640](https://www.erdosproblems.com/640), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #640,
https://www.erdosproblems.com/640.

**Formalization.**
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/640.lean)
states the finite problem. Phal and Gemini's `Erdos640.not_erdos_640`
negates it, and `Erdos640.erdos_640_iff_eq_three` treats each $k\ge3$.

## Current assessment

At $k=4$, Phal and Gemini's
[[../library/graph_coloring/phal_gemini_2026_high_chromatic_graphs_large_odd_girth_three_colorable_multi_path_unions/corollary_1_2|Corollary 1.2]]
gives finite graphs of arbitrarily large chromatic number in which the
vertices of every odd cycle induce a $3$-colorable graph, chords included.
The same examples rule out every $k>4$. At $k=3$, every graph needing
at least three colors contains an odd cycle, which itself needs three
colors. The graph $K_2$ has no cycle, so the threshold is sharp.

The authors' stronger
[[../library/graph_coloring/phal_gemini_2026_high_chromatic_graphs_large_odd_girth_three_colorable_multi_path_unions/theorem_1_1|Theorem 1.1]]
claims that for each fixed $t$ one can keep the graph induced by any
union of at most $t$ simple paths $3$-colorable. Deleting one edge
of a cycle leaves a path on the same vertices, so the one-path case
would cover even cycles too.

## Known Results

The [[research/methods/chromatic_threshold_interfaces|path/BFS reduction]]
compares the proposed odd-cycle threshold $f(k)$ with the analogous
threshold $p(k)$ for a path whose vertices span a $k$-chromatic graph:
$p(k)\le f(k)\le2p(k+1)-1$, whenever the corresponding thresholds
exist. It also gives $f(3)=3$ and shows that $K_4$ rules out any
threshold at most four for $k=4$.

[Cameron and Clow](https://arxiv.org/abs/2506.19100) study the gap between
the maximum chromatic number on a path's vertices and that of the host.
[Shuyan Chen](https://arxiv.org/abs/2608.00691) studies the analogous
additive gap for odd cycles at bounded graph order. Chen's
[second paper](https://arxiv.org/abs/2609.26158) concerns packing and
covering odd cycles whose vertex sets require many colors. These abstracts
were read for context. They do not claim a fixed bound on the odd-cycle
spans with unbounded host chromatic number.
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/graph_coloring/phal_gemini_2026_high_chromatic_graphs_large_odd_girth_three_colorable_multi_path_unions/_index|phal_gemini_2026_high_chromatic_graphs_large_odd_girth_three_colorable_multi_path_unions]]
- [[../library/graph_coloring/phal_gemini_2026_high_chromatic_graphs_large_odd_girth_three_colorable_multi_path_unions/corollary_1_2|phal_gemini_2026_high_chromatic_graphs_large_odd_girth_three_colorable_multi_path_unions / corollary_1_2]]
- [[../library/graph_coloring/phal_gemini_2026_high_chromatic_graphs_large_odd_girth_three_colorable_multi_path_unions/theorem_1_1|phal_gemini_2026_high_chromatic_graphs_large_odd_girth_three_colorable_multi_path_unions / theorem_1_1]]

<!-- END problem library links -->
