---
name: extremal_graph_theory/hamilton_2026_erdos883_lean/erdos_883_parts_ii
title: erdos_883.parts.ii, complete tripartite graphs for fixed part sizes
desc: |
  For every fixed $\ell\ge1$, Hamilton proves that above the triangle
  threshold the coprime graph contains $K(1,\ell,\ell)$ for all large $n$.
created: 2026-12-20T02:39:18Z
updated: 2026-12-22T04:33:25Z
---

***

**Source.**
[[extremal_graph_theory/hamilton_2026_erdos883_lean/_index|Hamilton]],
version 1.0.0,
[`Erdos883.erdos_883.parts.ii`](https://github.com/hamiltoneyeinc/erdos883-lean/blob/7309ba560c2096927bc793d872201b6924f1f811/Erdos883/Main.lean#L54-L60).

**Statement.** For each integer $\ell\ge1$ there is $N(\ell)$ such
that for every $n\ge N(\ell)$, if $A\subseteq\{1,\ldots,n\}$ has
$|A|>\lfloor n/2\rfloor+\lfloor n/3\rfloor-\lfloor n/6\rfloor$, then its
coprime graph contains $K(1,\ell,\ell)$ as a subgraph. All $2\ell+1$
vertices are distinct. Edges between classes are required and edges
within classes are allowed.

**Proof pointer.** The threshold counts the multiples of $2$ or $3$,
so $A$ has a member coprime to $6$. In
[`Part2.lean`](https://github.com/hamiltoneyeinc/erdos883-lean/blob/7309ba560c2096927bc793d872201b6924f1f811/Erdos883/Part2.lean#L1862-L1906)
Hamilton chooses such an $a$ maximizing $\rho(a)=\phi(a)/a$. He splits
at $\rho(a)=3/4$. In each case moment estimates give sets $U,V$ of
neighbors of $a$ such that every $u\in U$ has at least $d$ neighbors
in $V$ and

$$
|U|\binom{d}{\ell}>(\ell-1)\binom{|V|}{\ell}.
$$

The
[Kővári–Sós–Turán counting argument](https://github.com/hamiltoneyeinc/erdos883-lean/blob/7309ba560c2096927bc793d872201b6924f1f811/Erdos883/Part2.lean#L23-L41)
counts pairs of a vertex in $U$ and an $\ell$-subset of its neighbors
in $V$. Some such subset has at least $\ell$ common neighbors in $U$.
The absence of loops makes the two chosen classes disjoint. Adding $a$
gives the singleton class.

**Read status.** Proof verified on 22 December 2026 by
[[extremal_graph_theory/hamilton_2026_erdos883_lean/evidence/verify/replay_receipt|kernel replay]]
and
[[extremal_graph_theory/hamilton_2026_erdos883_lean/evidence/verify/statement_fidelity/grade|graded statement review]].
The
[[extremal_graph_theory/hamilton_2026_erdos883_lean/evidence/verify/statement_fidelity/report|review]]
checks the uniform cutoff for all $A$ and the meaning of `IsContained`.

**Bears on.** The second question in
[[../wiki/problems/extremal_graph_theory/E0883/_index|Problem 883]].
The quantitative growth of $\ell$ in
[[extremal_graph_theory/sarkozy_1999_complete_tripartite_subgraphs_coprime_graph_integers/theorem_1|Sárközy's Theorem 1]]
is outside this statement.
