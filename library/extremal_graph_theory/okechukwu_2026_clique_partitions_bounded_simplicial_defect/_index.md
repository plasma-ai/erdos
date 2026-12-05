---
name: extremal_graph_theory/okechukwu_2026_clique_partitions_bounded_simplicial_defect
desc: |
  An unrefereed 2026 preprint asserting the eventual maximum clique partition
  number of graphs of bounded rooted simplicial defect, which for chordal
  graphs is floor(n(n+1)/6) at all large n and n^2/6 + n/6 + O(1) at every n.
license: reserved
created: 2026-12-05T02:37:23Z
updated: 2026-12-05T02:37:23Z
---

# extremal_graph_theory/okechukwu_2026_clique_partitions_bounded_simplicial_defect

[[extremal_graph_theory/_index|..]]

[[extremal_graph_theory/okechukwu_2026_clique_partitions_bounded_simplicial_defect/conjecture_7_1|conjecture_7_1]]: Okechukwu's conjecture that at every order n the largest clique partition
number of a graph of rooted simplicial defect at most s is P_s(n), which for
chordal graphs is floor(n(n+1)/6).

[[extremal_graph_theory/okechukwu_2026_clique_partitions_bounded_simplicial_defect/corollary_1_2|corollary_1_2]]: Okechukwu's claimed corollary that every chordal graph on n vertices has
clique partition number at most floor(n(n+1)/6) + O(1), with maximum exactly
floor(n(n+1)/6) at all large n, attained only by complete-split graphs.

***

O. Okechukwu, *Clique partitions and bounded simplicial defect*,
arXiv:2609.20871v1 [math.CO], 15 September 2026, 24 pages. The arXiv record,
read on 2026-12-05, lists only this version and no journal reference, and its
abstract page names the arXiv non-exclusive distribution license
(http://arxiv.org/licenses/nonexclusive-distrib/1.0/); the term is reserved.
The copy read for this card is the v1 PDF from https://arxiv.org/pdf/2609.20871v1.

Read status: claims checked for Theorem 1.1, Corollary 1.2 and the
definitions before them (pp. 1--2, p. 2 also on its page image), Lemma 6.1
(p. 20) and Conjecture 7.1 (p. 23), read clause by clause in the PDF's text
layer; no proof was read.
The paper is a preprint that is not refereed, and nothing here is checked or
independently reviewed: its results are what the paper claims.

## Contents

- Definitions (pp. 1--2): $\operatorname{cp}(G)$ is the least number of
  cliques of order at least two whose edge sets partition $E(G)$. A vertex $v$
  of $H$ is $s$-simplicial if $d_H(v)-\omega(H[N_H(v)])\le s$, and the rooted
  simplicial defect $\operatorname{rsd}(G)$ is the least $s\ge0$ such that every
  induced subgraph has an $s$-simplicial vertex outside each of its proper
  cliques, the empty clique included. By Dirac's theorem,
  $\operatorname{rsd}(G)=0$ exactly for chordal graphs. With
  $F_n=\lfloor n(n+1)/6\rfloor$, put $Q_s(n)=F_{n+s}-\binom{s+1}2$ (display
  (1.1)).
- Theorem 1.1 (p. 2): for each $s\ge0$ there are $K_s$ and $N_s$ with
  $\operatorname{cp}(G)\le Q_s(n)+K_s$ for every $G$ of order $n$ with
  $\operatorname{rsd}(G)\le s$; for $n\ge N_s$ the maximum is exactly $Q_s(n)$,
  attained only by the graphs of display (1.3).
- Corollary 1.2 (p. 2): the case $s=0$, for chordal graphs.
- Theorem 1.3 (p. 2): stability when the defect is $o(n)$, and
  $\operatorname{cp}(G)\le(2n+1)^2/24+n\operatorname{rsd}(G)+\epsilon(n)n^2$
  for every graph of order $n\ge8$.
- Section 6 (pp. 20--22): a finite signed bound, with $P_s(n)$ of display
  (6.1) equal to $Q_s(n)$ for $n\ge2s$ (Lemma 6.1).
- Section 7 (p. 23): Conjecture 7.1, the exact maximum at every order.

The introduction (p. 2) says that the proof localizes a signed fractional
optimum at a clique, using the Haxell--Rödl approximation theorem in Yuster's
form for a family of graphs, and then builds an exact partition near the
extremal graphs with Galvin's list edge-coloring theorem.

**Results.**

- [[extremal_graph_theory/okechukwu_2026_clique_partitions_bounded_simplicial_defect/corollary_1_2|Corollary 1.2, p. 2]]:
  every chordal graph has $\operatorname{cp}\le\lfloor n(n+1)/6\rfloor+O(1)$,
  with equality at all large $n$ exactly for $K_k\vee\overline{K}_{n-k}$,
  $k$ nearest to $(2n+1)/6$.
- [[extremal_graph_theory/okechukwu_2026_clique_partitions_bounded_simplicial_defect/conjecture_7_1|Conjecture 7.1, p. 23]]:
  the maximum is exactly $P_s(n)$ at every order, which for chordal graphs is
  $\lfloor n(n+1)/6\rfloor$.

**Bears on.** [[../wiki/problems/extremal_graph_theory/E0081/_index|#81]]:
Corollary 1.2 claims the answer yes, with the sharp linear term $n/6$;
Conjecture 7.1 leaves open the exact maximum at small orders.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.
