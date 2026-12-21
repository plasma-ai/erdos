---
name: discrepancy/mubayi_2026_large_blow_ups_uniform_hypergraphs/theorem_1
title: "Theorem 1: large blow-ups of cliques"
desc: |
  Mubayi claims that a positive density of $h$-cliques in a $k$-graph
  forces a complete $h$-partite $k$-graph with each class of size at least
  $b(\log n)^{1/(k-1)}$.
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

***

**Statement.** Fix integers $h\ge k\ge2$ and $a>0$. The theorem states
that there are $b>0$ and $n_0$ such that if a $k$-uniform hypergraph on
$n\ge n_0$ vertices has at least $an^h$ copies of $K_h^{(k)}$, it contains
$h$ disjoint classes of a common size $t\ge b(\log n)^{1/(k-1)}$ with
every $k$-set meeting $k$ distinct classes an edge.

**Source.**
[[discrepancy/mubayi_2026_large_blow_ups_uniform_hypergraphs/_index|Mubayi]],
arXiv:2611.33108v1, Theorem 1, p. 2.

**Proof.** Section 3, especially pp. 9--10. After partitioning the vertices,
the proof samples lists of length $2t$ in the classes. Lemma 4 and a count
of possible edge patterns bound below the proportion of choices with all
transversals cliques. For small enough $b$ this exceeds the proportion in
which some list has fewer than $t$ distinct entries.

**Read status.** Claims checked. The statement and the last counting step
were read on 2026-12-20. The proof of Lemma 4 was not checked.

**Bears on.** The partite bound supplies the monochromatic configuration in
[[discrepancy/mubayi_2026_large_blow_ups_uniform_hypergraphs/corollary_3|Corollary 3]]
for [[../wiki/problems/discrepancy/E0161/_index|Problem 161]].
