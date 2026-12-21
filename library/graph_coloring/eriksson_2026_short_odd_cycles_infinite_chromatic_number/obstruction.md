---
name: graph_coloring/eriksson_2026_short_odd_cycles_infinite_chromatic_number/obstruction
title: Erdos740.obstruction
desc: |
  Eriksson states that some graph of chromatic number above $\aleph_0$
  has no triangle-free subgraph of chromatic number above $\aleph_0$.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Source.**
[[graph_coloring/eriksson_2026_short_odd_cycles_infinite_chromatic_number/_index|Lluis Eriksson]],
`JSP000608.lean`, `Erdos740.obstruction` and the concluding
`Erdos740.erdos_740`.

**Statement.** The development claims a simple graph $G$ with
$\chi(G)>\aleph_0$ such that every subgraph $H$ having no odd cycle of
length at most three satisfies $\chi(H)\le\aleph_0$. Edges as well as
vertices may be deleted. No exact value for $\chi(G)$ is required.

**Proof pointer.** Take $L$ countably infinite. Vertices are relations
$A\subseteq L\times\mathcal P(L)$, with domain $D(A)$. Draw an arrow
$A\to B$ labeled $i$ when $B$ is a partial function extending $A$,
$i\notin D(A)$ and $B(i)=D(A)$. Forget orientation to form the graph.
In `no_labeling` a coloring by $L$ would extend a maximal partial function
obtained by Zorn's lemma. In `subgraph_upper` color by a retained incoming
label, with one spare color for sources. Equal labels at adjacent vertices
would identify a common predecessor and hence a triangle.

**Read status.** Claims checked. The Lean file was read on 20 December
2026 without a build or independent proof verification.

**Bears on.** Taking $r=3$ and $\mathfrak m=\chi(G)$ would refute
[[../wiki/problems/graph_coloring/E0740/_index|Problem 740]].
