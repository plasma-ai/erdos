---
name: extremal_graph_theory/nagy_2026_dense_graphs_girth_five/theorem_1_3
title: "Theorem 1.3: a lower limit strictly above one"
desc: |
  Nagy claims a ratio of at least $\rho-o(1)$ to the bipartite benchmark at
  all sufficiently large orders, with $\rho>1.000784$.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Source.**
[[extremal_graph_theory/nagy_2026_dense_graphs_girth_five/_index|Nagy, Dense graphs of girth five]],
[arXiv v1, Section 1, Theorem 1.3](https://arxiv.org/html/2612.27630v1#S1.Thmtheorem3).

**Statement.** For every sufficiently large integer $n$, Nagy claims a graph
on $n$ vertices of girth at least five with at least
$(\rho-o(1))(n/2)^{3/2}$ edges, where

$$
\rho=\frac{164}{175}\left(\frac{70}{67}\right)^{3/2}>1.000784.
$$

Writing $z(n,C_4)$ for the greatest number of edges in a bipartite
$C_4$-free graph on $n$ vertices, the claimed consequence is
$\liminf_{n\to\infty}\mathrm{ex}(n;\{C_3,C_4\})/z(n,C_4)\ge\rho$.

**Proof pointer.** At the end of Section 3, Nagy takes $t=7$ in
[[extremal_graph_theory/nagy_2026_dense_graphs_girth_five/theorem_1_4|Theorem 1.4]]
and chooses the largest prime $q\equiv1\pmod{35}$ at most
$\sqrt{35n/67}$. By the prime number theorem in arithmetic progressions
the resulting graph has $(1-o(1))n$ vertices. Adding isolated vertices
brings the order to $n$. The last comparison uses
$z(n,C_4)\le(1+o(1))(n/2)^{3/2}$.

**Read status.** Claims checked on 20 December 2026. The statement and
deduction from the finite construction were read in the HTML edition
without checking the proof.

## Bears on

- [[../wiki/problems/extremal_graph_theory/E0573/_index|Problem 573]] would
  have a negative answer even with the proposed limit replaced by a lower
  limit of one.
