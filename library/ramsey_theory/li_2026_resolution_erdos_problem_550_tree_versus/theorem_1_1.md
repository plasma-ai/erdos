---
name: ramsey_theory/li_2026_resolution_erdos_problem_550_tree_versus/theorem_1_1
title: "Theorem 1.1. Trees against fixed complete multipartite graphs"
desc: |
  For every sufficiently large tree, Li's Ramsey bound in terms of the
  two smallest parts holds with a separate proof of the embedding step.
created: 2026-09-17T16:30:00Z
updated: 2026-12-22T05:43:51Z
---

***

## Statement

Fix $k\ge2$ and integers $1\le m_1\le\dots\le m_k$. Put
$F=K_{m_1,\dots,m_k}$, $a=m_1$, $H=K_{a,m_2}$ and $q=k-1$.
There is a threshold $n_0$ depending only on these part sizes such
that every tree $T$ of order $n\ge n_0$ satisfies

$$
R(T,F)\le q(r-1)+a,\qquad r=R(T,H).
$$

Here $R(J,L)$ is the least order of a complete graph in which every
red–blue edge coloring gives a blue $J$ or a red $L$. Swapping colors
gives Li's convention. Copies are ordinary subgraphs.

For $n\ge a$, take $q$ disjoint blue cliques of order $n-1$ and one
of order $a-1$, with red edges between them. Each blue component
is too small for $T$. A red $F$ needs a different clique for each
part, and none of its parts fits in the last clique. Thus in the
large-tree range, (1) and Theorem 1.1 give (3),

$$
0\le R(T,F)-\bigl(q(n-1)+a\bigr)\le q(r-n).
$$

**Source.** [[ramsey_theory/li_2026_resolution_erdos_problem_550_tree_versus/_index|Eric Li, v1]],
Theorem 1.1 on p. 2 and equations (1) and (3) on pp. 1–2.

**Read depth.** Proof partially verified in v1, with the proof of
the combined result verified by
[[../wiki/problems/ramsey_theory/E0550/claims/evidence/verify/whole_claim_3/report|independent review]]
and a
[[../wiki/problems/ramsey_theory/E0550/claims/evidence/verify/whole_claim_3/grade|separate grade]].
The [[../wiki/problems/ramsey_theory/E0550/claims/evidence/verify/whole_claim/report|v1 review]]
refutes the general Lemma 3.1. Only the combined proof establishes
the result here.

## Proof sketch

For $k=2$ use $a\ge1$. Otherwise, suppose there are counterexamples
with $n$ tending to infinity. Take a coloring of $K_N$, $N=q(r-1)+a$,
with no blue $T$ and no red $F$. By
[[ramsey_theory/li_2026_resolution_erdos_problem_550_tree_versus/theorem_3_2|Theorem 3.2 with the restricted embedding]],
the red graph has at least $t_q(N)-o(N^2)$ edges, where $t_q(N)$
counts the edges of the balanced complete $q$-partite graph.

Stability and Lemma 6.1 give $q$ disjoint sets of size $n+o(n)$
covering all but $o(n)$ vertices. Each set has high internal blue
minimum degree and contains no red $H$. For each set, forbid the
minimal groups of exceptional vertices whose addition creates a red
$H$. These groups have size at most $a+m_2$. The profile bound
(Lemma 4.3) and the intersection tests of §7 allow
[[ramsey_theory/li_2026_resolution_erdos_problem_550_tree_versus/theorem_5_2|Theorem 5.2]]
to distribute the exceptional vertices, leaving out at most $a-1$
and avoiding all forbidden groups.

Each enlarged set still has no red $H$ or blue $T$, hence has at
most $r-1$ vertices. The sets cover at least $N-(a-1)=q(r-1)+1$,
contradicting this bound (§8, p. 19).

## Dependencies

The external inputs were checked at statement and application depth.

- The [[ramsey_theory/erdos_1985_multipartite_graph_sparse_graph_ramsey_numbers/corollary_p316|1985 corollary of Erdős, Faudree, Rousseau and Schelp]]
  gives $r=n+o(n)$ uniformly in $T$ for fixed $H$ without isolates.
- [Füredi v1](https://arxiv.org/abs/1501.03129v1), p. 2, (1) with
  forbidden family $\{H\}$ and $p=1$ gives $o(M^2)$ edges in an
  $H$-free graph on $M$ vertices. For $\{F\}$ and $p=q$, (2)
  supplies stability as needed in Proposition 2.2.
- [Hladký and Piguet v5](https://arxiv.org/abs/0805.4834v5), p. 18,
  Theorem 5.11 supplies the regular partition. The separate argument
  by Plasma AI replaces the application of Lemma 5.13.

## Bears on

- [[../wiki/problems/ramsey_theory/E0550/_index|Problem 550]].
  Since $\chi(F)=k$, this is the full inequality. Its
  [[../wiki/problems/ramsey_theory/E0550/claims/2026_06_22_li|acceptance]]
  covers the combined written proof only.
