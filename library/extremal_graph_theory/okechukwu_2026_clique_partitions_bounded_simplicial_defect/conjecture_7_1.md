---
name: extremal_graph_theory/okechukwu_2026_clique_partitions_bounded_simplicial_defect/conjecture_7_1
title: "Conjecture 7.1 (p. 23): the maximum clique partition number is P_s(n) at every order"
desc: |
  Okechukwu's conjecture that at every order n the largest clique partition
  number of a graph of rooted simplicial defect at most s is P_s(n), which for
  chordal graphs is floor(n(n+1)/6).
created: 2026-12-05T02:37:23Z
updated: 2026-12-05T02:37:23Z
---

***

**Source.** Conjecture 7.1, p. 23, with Lemma 6.1, p. 20, of O. Okechukwu,
*Clique partitions and bounded simplicial defect*, arXiv:2609.20871v1,
15 September 2026; the edition read is identified on the
[[extremal_graph_theory/okechukwu_2026_clique_partitions_bounded_simplicial_defect/_index|source card]].

## Statement

Setting (pp. 1--2, 20). $\operatorname{cp}$ and the rooted simplicial defect
$\operatorname{rsd}$ are as on the source card, and
$P_s(n)=\max_{0\le k\le\lfloor n/2\rfloor}\bigl(k(n-k)-\binom{\max\{k-s,1\}}2\bigr)$
(display (6.1)). By Lemma 6.1, $P_s(n)=Q_s(n)=\lfloor(n+s)(n+s+1)/6\rfloor-
\binom{s+1}2$ for $n\ge2s$; in particular $P_0(n)=\lfloor n(n+1)/6\rfloor$ for
every $n$.

**Conjecture 7.1** (p. 23), in the corpus's words. For all integers
$n,s\ge0$, the largest clique partition number of a graph on $n$ vertices with
$\operatorname{rsd}\le s$ is $P_s(n)$.

For $s=0$ this says that every chordal graph on $n$ vertices has
$\operatorname{cp}\le\lfloor n(n+1)/6\rfloor$, at every $n$ and not only at the
large $n$ of
[[extremal_graph_theory/okechukwu_2026_clique_partitions_bounded_simplicial_defect/corollary_1_2|Corollary 1.2]].
The paper notes that the extremal graphs need not be the ones of Theorem 1.1 at
small orders: $\operatorname{cp}(P_4)=3=F_4$ (p. 23).

**Read status.** Claims checked: the conjecture, display (6.1) and Lemma 6.1
were read in the PDF's text layer (pp. 20 and 23). Nothing here is
independently reviewed.

## Proof pointer

None: the conjecture is posed, not proved. The paper proves the bound at all
large orders (Theorem 1.1) and the matching lower bound at every order
(Theorem 6.2 and the remark opening Section 7).

## Dependencies

None.

## Bears on

[[../wiki/problems/extremal_graph_theory/E0081/_index|Problem 81]]: the
problem asks only for $n^2/6+O(n)$, which Corollary 1.2 claims; the conjecture
is the exact bound $\lfloor n(n+1)/6\rfloor$ at every order, which
erdosproblems.com states as known.
