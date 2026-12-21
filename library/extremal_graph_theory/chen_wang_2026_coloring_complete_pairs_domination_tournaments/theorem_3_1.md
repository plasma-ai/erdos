---
name: extremal_graph_theory/chen_wang_2026_coloring_complete_pairs_domination_tournaments/theorem_3_1
title: Theorem 3.1
desc: |
  Chen and Wang claim ordered graphs of arbitrary girth and chromatic
  number in which each anticomplete pair has a side of chromatic number
  at most six, together with bounds for the associated tournament.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Source.**
[[extremal_graph_theory/chen_wang_2026_coloring_complete_pairs_domination_tournaments/_index|Chen and Wang]],
arXiv:2612.23355v1, Section 3, Theorem 3.1, p. 4. See pp. 1–2 and 4 for
the definitions.

**Statement.** Given integers $k\ge2$ and $g\ge8$, the authors claim
there is a finite ordered graph $G$ of girth at least $g$ and chromatic
number $k$ such that whenever two disjoint vertex sets have no edges
between them, at least one induces a graph colorable with six colors.

Direct the edges of $G$ backward in the order and all nonedges forward
to obtain a tournament $T$. The same theorem requires that

- $T$ needs exactly $k$ transitive classes to partition its vertices.
  Its largest transitive set has size at most $4|V(T)|/k$.
- Its local chromatic number is at most one. In some ordering, each
  vertex's neighbors in the graph of backward arcs induce a transitive
  tournament.
- $T$ contains no $S_3$, the cyclic join of two directed triangles
  and a singleton.
- For disjoint $A,B$ with every arc between them directed from $A$ to $B$,
  one of $A,B$ admits a partition into at most three transitive classes.

**Proof pointer.** Lemma 3.2 (pp. 4–5) uses random edges between independent
layers and deletes a vertex from each short cycle. In the proof on pp. 5–6,
if two anticomplete sets each need seven colors, take for each the first
layer where its prefix needs four. Its suffix starting at the same layer
also needs four. Apply the sparsity estimate to the earlier prefix and
the later suffix. Both must occupy large subsets of two layers, and the
expansion estimate forces an edge between the two outermost subsets.

**Read status.** Claims checked against the statement on p. 4. The proof
was read for structure. The authors report on p. 25 that their Lean
verification assumes the properties supplied by the random construction.
The Lean source was not read.

**Bears on.** Girth at least eight excludes triangles. Thus $k$ arbitrarily
large would rule out any threshold at $t=3$, $c=7$ in
[[../wiki/problems/extremal_graph_theory/E1111/_index|Problem 1111]].
