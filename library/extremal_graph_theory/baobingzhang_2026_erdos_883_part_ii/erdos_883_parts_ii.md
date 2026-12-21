---
name: extremal_graph_theory/baobingzhang_2026_erdos_883_part_ii/erdos_883_parts_ii
title: erdos_883.parts.ii, the fixed-size tripartite statement
desc: |
  The Lean submission states that every fixed complete tripartite graph
  with class sizes $1,\ell,\ell$ occurs above the threshold for all
  sufficiently large orders.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Source.**
[[extremal_graph_theory/baobingzhang_2026_erdos_883_part_ii/_index|The baobingzhang submission]],
`Erdos883.lean`, final declarations `erdos_883_parts_ii_direct` and
`erdos_883.parts.ii`.

**Statement.** The file states that for each positive integer $\ell$ and
all sufficiently large $n$, every subset $A$ of $\{1,\ldots,n\}$ with
$|A|>\lfloor n/2\rfloor+\lfloor n/3\rfloor-\lfloor n/6\rfloor$
has a coprime graph containing $K(1,\ell,\ell)$, with extra edges
allowed.

**Proof pointer.** The direct theorem distinguishes whether the number of
elements of $A$ coprime to six exceeds $n/2^{2\ell+22}$. The argument
uses an elementary sieve and a fourth moment bound. In each case
`isContained_of_good` converts the construction to a graph embedding.

**Read status.** Claims checked against the submitted file. The two cases
were read in outline. No verification was made here.

**Bears on.** The second question of
[[../wiki/problems/extremal_graph_theory/E0883/_index|Problem 883]]
for fixed $\ell$. This statement does not give Sárközy's growing bound.
