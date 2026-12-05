---
name: extremal_graph_theory/erdos_1993_clique_partitions_chordal_graphs
desc: |
  Shows that the edges of every chordal graph on n vertices can be partitioned
  into at most (1 - c)n^2/4 cliques for some c > 0, and conjectures that
  n^2/6 plus a term linear in n always suffice, the question of Erdős
  Problem 81.
license: reserved
created: 2026-12-05T02:37:23Z
updated: 2026-12-05T02:37:23Z
---

# extremal_graph_theory/erdos_1993_clique_partitions_chordal_graphs

[[extremal_graph_theory/_index|..]]

[[extremal_graph_theory/erdos_1993_clique_partitions_chordal_graphs/conjecture_1|conjecture_1]]: Erdős, Ordman and Zalcstein's conjecture that the clique partition number of
a chordal, split or threshold graph on n vertices is at most n^2/6 plus a
term linear in n, the question of Erdős Problem 81.

[[extremal_graph_theory/erdos_1993_clique_partitions_chordal_graphs/conjecture_2|conjecture_2]]: Erdős, Ordman and Zalcstein's conjecture that no chordal, split or threshold
graph on n vertices needs more cliques to partition its edges than
K_n - K_{2n/3}, the exact form of their Conjecture 1.

[[extremal_graph_theory/erdos_1993_clique_partitions_chordal_graphs/theorem_4_3|theorem_4_3]]: Erdős, Ordman and Zalcstein's theorem that for some absolute c > 0 the edges
of every chordal graph on n vertices can be partitioned into at most
(1 - c)n^2/4 cliques, a slight improvement on the n^2/4 that holds for all
graphs.

***

P. Erdős, E. T. Ordman and Y. Zalcstein, *Clique partitions of chordal
graphs*, Combinatorics, Probability and Computing 2 (1993), no. 4, 409--415,
DOI 10.1017/S0963548300000808. Reprinted in B. Bollobás and A. Thomason
(eds.), *Combinatorics, Geometry and Probability: A Tribute to Paul Erdős*,
Cambridge University Press, Cambridge, 1997, pp. 291--297 (chapter DOI
10.1017/CBO9780511662034.027, whose Crossref record gives pp. 291--298). Both
identifiers were read from Crossref on 2026-12-05. A footnote (p. 291) says
that the work was done at Memphis State University.

The copy read for this card is the reprint, in the scan of the whole tribute
volume described on the card
[[extremal_graph_theory/erdos_1997_some_unsolved_problems/_index|erdos_1997_some_unsolved_problems]]
(printed pp. 291--297 are PDF pp. 314--320). The journal print was not seen,
so every locator below is a page of the 1997 reprint. The volume's imprint page
prints "© Cambridge University Press 1997" and "This book is in copyright.
Subject to statutory exception and to the provisions of relevant collective
licensing agreements, no reproduction of any part may take place without the
written permission of Cambridge University Press." (PDF p. 5, read
2026-12-05); the term is reserved.

Read status: claims checked for the abstract and definitions (p. 291),
Example 4.1, Conjectures 1 and 2 and the statement of Theorem 4.3 (p. 294) and
the remark on the value of $c$ after its proof (p. 296), read on the page
images of pp. 291, 294 and 296; the rest of the paper, the proof
of Theorem 4.3 (pp. 295--296) included, was read in the scan's OCR text layer,
the proof for its structure only and not checked step by step. Nothing here is
independently reviewed.

## Contents

- Definitions (pp. 291--292): a clique partition of $G$ is a set of cliques of
  $G$, not necessarily maximal, containing each edge exactly once, and
  $\operatorname{cp}(G)$ is its least size; a graph is chordal when no set of
  more than $3$ vertices induces a cycle. Threshold graphs are split and split
  graphs are chordal (p. 292).
- Section 2 (pp. 292--293): Lemma 2.1, $\operatorname{cp}(K_{4t}-K_{2t})\le
  t(2t+1)$ by $2t-1$ matchings of the $K_{2t}$, each joined to its own outside
  vertex; Lemma 2.2, deleting $r$ edges raises the bound by at most $r$.
- Section 3 (pp. 293--294): Lemma 3.1, from Bender, Richmond and Wormald, builds
  every chordal graph from any of its cliques by adjoining one vertex at a time
  to a clique; hence a chordal graph with largest clique of order $r$ has at
  most $(n-r)(r-1)$ edges outside that clique (Corollary 3.3), and one with
  $dn^2$ edges, $0<d<1/4$, has a clique on at least $(1-\sqrt{1-2d})n$ vertices
  (Theorem 3.4).
- Section 4 (pp. 294--296): Example 4.1, credited to Erdős, Faudree and
  Ordman (1988), $K_n-K_{2n/3}$ needs $n^2/6+n/6$ cliques to partition it;
  Conjecture 1, that $n^2/6$ is exceeded by at most a term linear in $n$;
  Conjecture 2, that $K_n-K_{2n/3}$ is the worst case; and Theorem 4.3, the
  bound $(1-c)n^2/4$ for some $c>0$.

**Results.**

- [[extremal_graph_theory/erdos_1993_clique_partitions_chordal_graphs/theorem_4_3|Theorem 4.3, pp. 294--296]]:
  every chordal graph on $n$ vertices has $\operatorname{cp}\le(1-c)n^2/4$ for
  an absolute $c>0$.
- [[extremal_graph_theory/erdos_1993_clique_partitions_chordal_graphs/conjecture_1|Conjecture 1, p. 294]]:
  $\operatorname{cp}\le n^2/6+O(n)$ for every chordal, split or threshold
  graph on $n$ vertices.
- [[extremal_graph_theory/erdos_1993_clique_partitions_chordal_graphs/conjecture_2|Conjecture 2, p. 294]]:
  no chordal, split or threshold graph on $n$ vertices needs more cliques than
  $K_n-K_{2n/3}$.

**Bears on.** [[../wiki/problems/extremal_graph_theory/E0081/_index|#81]],
which is Conjecture 1 as erdosproblems.com words it: the paper is the origin of
the question, supplies the lower-bound example, and proves the upper bound
$(1-c)n^2/4$ that later work improves.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.
