---
name: problems/ramsey_theory/E0638
title: Problem 638
desc: |
  A family closed under subgraphs can force a monochromatic triangle for
  every finite number of colors yet admit no graph forcing one for any
  infinite cardinal. Saturnino constructs such a family.
tags:
- Graph theory
- Ramsey theory
status: solved
claim: disproved
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T03:39:02Z
---

# Problem 638

[[problems/ramsey_theory/_index|..]]

[[problems/ramsey_theory/E0638/claims/_index|claims/]]: The 2 claim pages of Problem 638, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Let $S$ be a family of finite graphs such that for every $n$
there is some $G_n\in S$ such that if the edges of $G_n$ are coloured with $n$
colours then there is a monochromatic triangle.

Is it true that for every infinite cardinal $\aleph$ there is a graph $G$ of
which every finite subgraph is in $S$ and if the edges of $G$ are coloured with
$\aleph$ many colours then there is a monochromatic triangle.

**Statement (modified).** Let $S$ be a family of finite graphs, closed under
taking subgraphs, such that for every $n$ there is some $G_n\in S$ such that if
the edges of $G_n$ are coloured with $n$ colours then there is a monochromatic
triangle.

Is it true that for every infinite cardinal $\aleph$ there is a graph $G$ of
which every finite subgraph is in $S$ and if the edges of $G$ are coloured with
$\aleph$ many colours then there is a monochromatic triangle.

**Notes.** The erdosproblems.com wording asks the question for every family $S$
that meets the hypothesis, and it fails at families that are not closed under
subgraphs. Let $S$ consist of one complete graph for each $n$, of order large
enough that every $n$-coloring of its edges has a monochromatic triangle. The
hypothesis holds, but every graph on two or more vertices has a subgraph on two
vertices with no edge, which is not complete and so not in $S$, and a graph on
one vertex contains no triangle; so for no infinite cardinal does the graph
asked for exist. The failure uses nothing about triangles or colorings. Kevin
Barreto found it in the erdosproblems.com discussion thread on 5 January 2026
([comment](https://www.erdosproblems.com/forum/thread/638#post-2779), with the
family of complete graphs on the successive triangle Ramsey numbers), and the
erdosproblems.com commentary records it. The change inserts "closed under taking
subgraphs" after "a family of finite graphs", in the words of the
erdosproblems.com commentary, which records Barreto's note that $S$ is
presumably intended to be closed under taking subgraphs, or else a sparse family
of complete graphs is a trivial counterexample; erdosproblems.com kept the label
OPEN, which only the hereditary form fits. That is the only evidence for the
change, and it is weak: it is erdosproblems.com's own, and no text of Erdős or
of the literature independent of a claimant states the hereditary form. Erdős's
item 9 of [Er97d] (pp. 83--84), which the erdosproblems.com wording follows
nearly word for word, says only "a family of finite graphs" and is silent on
closure, so the defect is already in Erdős's text. Barreto's counterexample
answers the erdosproblems.com wording (every family $S$ meeting the hypothesis),
not the modified Statement (families closed under taking subgraphs), so it does
not count toward the problem's standing; it is credited here and on
[[problems/ramsey_theory/E0638/claims/2026_01_05_barreto|Barreto's claim page]],
which is rejected.

**Formulation.** The erdosproblems.com wording (page last edited 10 April 2026).
"Every finite subgraph is in $S$" is read with subgraphs not necessarily
induced, as the wording says. erdosproblems.com cites [Er97d] and quotes Erdős's
own sentence from its item 9, "if the answer is affirmative many extensions and
generalisations will be possible". Erdős's original wording is item 9 of [Er97d]
(pp. 83--84), which the statement above follows nearly word for word. Its
"$G(n)$" and "$G(m)$" are indexed by the number of colors, not by order (the
paper's $G(n)$ elsewhere is a graph of order $n$, but under that reading both
the hypothesis and the conclusion of item 9 would be unsatisfiable: coloring the
edge $uv$ of a graph on $n$ vertices by the highest binary digit in which $u$
and $v$ differ uses at most $n$ colors with every color class bipartite, and a
graph on an infinite number $m$ of vertices has at most $m$ edges, which an
injective $m$-coloring leaves without a monochromatic triangle), so
erdosproblems.com's "a graph $G$" matches Erdős; and the item says nothing about
closure of $S$ under subgraphs. Requiring closure under induced subgraphs
and testing only the finite induced subgraphs of $G$ gives a separate
variant. Saturnino [Sa26] answers it negatively too (Main Theorem 1,
p. 2, Proposition 18, p. 10).

**Status.** The answer is no.
[[problems/ramsey_theory/E0638/claims/2026_04_26_saturnino|Brian Saturnino]]
constructs a family closed under taking subgraphs that contains, for each
positive integer $n$, a graph forcing a monochromatic triangle in every
$n$-coloring of its edges. Yet every graph whose finite subgraphs lie in
this family has an edge coloring with finitely many colors and no
monochromatic triangle.

**Source.** [erdosproblems.com/638](https://www.erdosproblems.com/638), accessed
2026-09-18: the problem page (OPEN, with the erdosproblems.com note that no
finite computation settles it; last edited 10 April 2026; source key [Er97d]),
its eight-comment discussion thread (5 January to 27 April 2026) and its empty
proof-claim tab. Cite as: T. F. Bloom, Erdős Problem #638,
https://www.erdosproblems.com/638, accessed 2026-09-18.

**References.**

- [Er97d] Erdős, Paul, Some recent problems and results in graph theory.
  Discrete Math. 164 (1997), 81--85; item 9, pp. 83--84; erdosproblems.com's
  only source key for this problem. Library home:
  [[../library/ramsey_theory/erdos_1997_some_recent_problems_results_graph_theory/_index|erdos_1997_some_recent_problems_results_graph_theory]]
  (the item is paged on
  [[../library/ramsey_theory/erdos_1997_some_recent_problems_results_graph_theory/problem_9|problem_9]]).
- [Sa26] Saturnino, B., A counterexample to a hereditary triangle Ramsey
  compactness problem. The eleven-page
  [revision](https://www.erdosproblems.com/forum/thread/638#post-5918)
  posted to erdosproblems.com on 26 April 2026, Main Theorem 1 (p. 2),
  Theorem 2 (p. 3), Propositions 14 (pp. 8–9) and 18 (p. 10). Library home:
  [[../library/ramsey_theory/saturnino_2026_counterexample_hereditary_triangle_ramsey_compactness_problem/_index|saturnino_2026_counterexample_hereditary_triangle_ramsey_compactness_problem]].
- [NeRo84] Nešetřil, J. and Rödl, V., Sparse Ramsey graphs. Combinatorica 4
  (1984), 71--78. Saturnino uses the triangle case in the form of
  [Girão and Hancock, Theorem 1.7](https://doi.org/10.1016/j.ejc.2024.103984),
  European J. Combin. 120 (2024), 103984, p. 3.
- [RRS17] Rödl, V., Ruciński, A. and Schacht, M., An exponential-type upper
  bound for Folkman numbers. Combinatorica 37 (2017), 767--784;
  arXiv:1603.00521. Pointed to by a thread comment as related literature.

**Formalization.** The erdosproblems.com indicator read "No" on
18 September 2026. Saturnino describes a partial Lean development in
[post 5940](https://www.erdosproblems.com/forum/thread/638#post-5940)
of 27 April 2026. It leaves two combinatorial inputs unproved.

## Current assessment

Barreto's family of complete graphs answers the literal question.
Saturnino's
[[../library/ramsey_theory/saturnino_2026_counterexample_hereditary_triangle_ramsey_compactness_problem/main_theorem_1|Main Theorem 1]]
answers the question even with closure under subgraphs. Since the members
are finite, closure under finite subgraphs gives the same requirement.

Call a finite graph a core if every two-coloring of its edges has a
monochromatic triangle and no proper subgraph has this property. For each
$n\ge2$, Saturnino chooses a finite graph $W_n$ forcing a monochromatic
triangle in $n$ colors but containing no core from an earlier $W_i$.
This is possible by
[[../library/ramsey_theory/saturnino_2026_counterexample_hereditary_triangle_ramsey_compactness_problem/proposition_9|Proposition 9]].
The triangle hypergraph of a core has the graph edges as vertices and
the triangles as hyperedges. It contains a Berge cycle, since an acyclic
hypergraph of triples is two-colorable. Only finitely many cores occur
in the earlier graphs. Choose one cycle per core. The sparse Ramsey
theorem gives $W_n$ whose triangle hypergraph has girth greater than
the lengths of all these cycles.

Take $S$ to consist of all subgraphs of the $W_n$ up to isomorphism.
It also meets the one-color requirement since $W_2$ contains a triangle.
Suppose every finite subgraph of $G$ belongs to $S$. If $G$ contains a
core $M$, every finite induced subgraph containing $M$ must embed in the
unique $W_j$ containing a copy of $M$. Thus $G$ is finite, and distinct
colors on its edges suffice. If $G$ has no core, every finite subgraph
has a two-coloring avoiding monochromatic triangles. Compactness gives
such a coloring of $G$. Either coloring fits into every infinite palette
[Sa26, Lemmas 12–13 and Proposition 14, pp. 7–9].

For the induced variant take the induced subgraphs of the same $W_n$.
If every finite induced subgraph of $G$ belongs to this class, each
finite ordinary subgraph of $G$ embeds in a block too. Apply the induced
condition on its vertex set and then retain just its edges. The same
coloring conclusion follows [Sa26, §8, pp. 9–10].

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/ramsey_theory/erdos_1997_some_recent_problems_results_graph_theory/_index|erdos_1997_some_recent_problems_results_graph_theory]]
- [[../library/ramsey_theory/erdos_1997_some_recent_problems_results_graph_theory/problem_9|erdos_1997_some_recent_problems_results_graph_theory / problem_9]]
- [[../library/ramsey_theory/saturnino_2026_counterexample_hereditary_triangle_ramsey_compactness_problem/_index|saturnino_2026_counterexample_hereditary_triangle_ramsey_compactness_problem]]
- [[../library/ramsey_theory/saturnino_2026_counterexample_hereditary_triangle_ramsey_compactness_problem/lemma_4|saturnino_2026_counterexample_hereditary_triangle_ramsey_compactness_problem / lemma_4]]
- [[../library/ramsey_theory/saturnino_2026_counterexample_hereditary_triangle_ramsey_compactness_problem/main_theorem_1|saturnino_2026_counterexample_hereditary_triangle_ramsey_compactness_problem / main_theorem_1]]
- [[../library/ramsey_theory/saturnino_2026_counterexample_hereditary_triangle_ramsey_compactness_problem/proposition_9|saturnino_2026_counterexample_hereditary_triangle_ramsey_compactness_problem / proposition_9]]
- [[../library/ramsey_theory/saturnino_2026_counterexample_hereditary_triangle_ramsey_compactness_problem/theorem_2|saturnino_2026_counterexample_hereditary_triangle_ramsey_compactness_problem / theorem_2]]

<!-- END problem library links -->
