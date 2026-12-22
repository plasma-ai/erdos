---
name: ramsey_theory/li_2026_resolution_erdos_problem_550_tree_versus/theorem_3_2
title: "Theorem 3.2. Embedding a large tree above the Turán complement density"
desc: |
  With the forbidden multipartite graph absent from the complement,
  a fixed positive density surplus at Li's host order forces the tree.
created: 2026-10-08T15:32:02Z
updated: 2026-12-22T05:43:51Z
---

***

## Statement

**Theorem 3.2** (pp. 4--5; the paper's "Off-Turán embedding"). Fix an
integer $q\ge2$ and integers $1\le m_1\le\dots\le m_{q+1}$, and write
$a=m_1$, $b=m_2$, $H=K_{a,b}$ and $F=K_{m_1,\dots,m_{q+1}}$. Then for every
$\delta>0$ there is $n_0$ with the following property. For every $n$-vertex
tree $T$ with $n\ge n_0$, put $r=R(T,H)$ and $N=q(r-1)+a$. If $G_{\mathrm b}$
is a graph on $N$ vertices whose complement $\overline{G_{\mathrm b}}$ does
not contain $F$ and which satisfies

$$
e(G_{\mathrm b})\ \ge\ \binom N2-t_q(N)+\delta N^2 \qquad\text{(4)},
$$

then $T\subseteq G_{\mathrm b}$. The paper adds that "The threshold is
uniform over all $n$-vertex trees" (p. 5): $n_0$ does not depend on $T$.

Here $t_q(N)$ is the number of edges of the balanced $q$-partite Turán graph
on $N$ vertices, and $R(\cdot,\cdot)$ and $K_{m_1,\dots,m_{q+1}}$ are as on
the [[ramsey_theory/li_2026_resolution_erdos_problem_550_tree_versus/theorem_1_1|Theorem 1.1 page]]
(pp. 1--2). The vertex count $N=q(r-1)+a$ is the right side of Theorem 1.1
with $k=q+1$, so in a red--blue coloring of $K_N$ with blue graph
$G_{\mathrm b}$ and no red $F$, the theorem yields a blue $T$ as soon as the
blue graph has at least $\delta N^2$ more edges than the complement of the
Turán graph.

**Source.** [[ramsey_theory/li_2026_resolution_erdos_problem_550_tree_versus/_index|Eric Li, v1]],
Theorem 3.2 on pp. 4–5. On p. 5 the complement bar over $G_{\mathrm b}$
in the exclusion of $F$ matters. It can disappear in text extraction.

**Read depth.** Proof partially verified in v1, pp. 5–8. The
[[../wiki/problems/ramsey_theory/E0550/claims/evidence/verify/whole_claim/report|source review]]
found a counterexample to
[[ramsey_theory/li_2026_resolution_erdos_problem_550_tree_versus/lemma_3_1|Lemma 3.1]],
which p. 8 calls Theorem 3.1. The
[[../wiki/problems/ramsey_theory/E0550/claims/evidence/verify/whole_claim_3/report|review of the combined proof]]
and its [[../wiki/problems/ramsey_theory/E0550/claims/evidence/verify/whole_claim_3/grade|grade]]
verify this theorem using Plasma AI's
[restricted embedding](../../../wiki/problems/ramsey_theory/E0550/claims/evidence/assets/whole_claim/embedding.md)
in its place.

## Proof sketch

Since $r=n+o(n)$, (4) gives average blue degree exceeding $n$ by
a fixed positive fraction of $N$. Apply regularity with fixed
parameters and keep only regular pairs of density at least $\eta$,
where $\eta$ is small compared with $\delta$ and $1/e(F)$. There are
boundedly many clusters of common size $s=\Theta(n)$.

A large independent set of clusters in the reduced graph would
contain $q+1$ clusters whose pairs are all regular, by Turán's
bound on their regular pairs. Each such pair has blue density
below $\eta$. Choosing the part vertices of $F$ at random in these
clusters gives a red copy with positive probability. This uses the
complement hypothesis. Consequently the many high-degree clusters
include two adjacent ones, $X,Y$. A maximal matching off $X,Y$
leaves few clusters uncovered. Each of $X,Y$ has average retained
degree at least $n+78\eta N$ into the matched clusters.

**Replacement for the last step.** For $\tau=\lfloor\sqrt s\rfloor$,
the restricted argument constructs $O(n/\tau+1)=o(s)$ cut vertices.
It arranges that each remaining subtree has at most $\tau$ vertices
and meets at most two cuts. When there are two, they lie in the
same bipartition class.
Only then does it divide the matched clusters between the two
families of subtrees.

For either family, keep track of the smaller free count in each
matched pair, weighted by the sum of the two densities to its cut
cluster. Small batches are oriented to control imbalance. For large
batches round orientations while controlling both root counts and
vertex loads. There are boundedly many large batches, so cumulative
rounding losses are $o(N)$. Reserving neighbors for roots and using
regularity for descendants realizes the embedding. The surplus
absorbs these losses uniformly over all tree shapes.

## Dependencies

The
[[ramsey_theory/erdos_1985_multipartite_graph_sparse_graph_ramsey_numbers/corollary_p316|uniform Ramsey estimate]]
for $H$ and [Hladký and Piguet v5](https://arxiv.org/abs/0805.4834v5),
Theorem 5.11 on p. 18 with one initial class, were checked at
statement and application depth. The replacement constructs its
own partition of the tree.

## Bears on

- [[../wiki/problems/ramsey_theory/E0550/_index|Problem 550]].
  Taking the contrapositive for every $\delta>0$ gives Corollary 3.3
  (p. 8), the red density bound used in §6 of the proof of
  [[ramsey_theory/li_2026_resolution_erdos_problem_550_tree_versus/theorem_1_1|Theorem 1.1]].
