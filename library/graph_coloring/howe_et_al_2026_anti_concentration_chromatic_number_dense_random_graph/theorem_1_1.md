---
name: graph_coloring/howe_et_al_2026_anti_concentration_chromatic_number_dense_random_graph/theorem_1_1
title: Theorem 1.1 on interval probabilities
desc: |
  For fixed $0<d<1/4$, the authors claim that no interval of radius $n^d$
  captures a positive fraction of the chromatic number distribution along
  any infinite subsequence.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Source.**
[[graph_coloring/howe_et_al_2026_anti_concentration_chromatic_number_dense_random_graph/_index|Howe et al.]],
[version 1](https://hexagonmath.org/pdf/2611.00582v1), Theorem 1.1, p. 1,
and §6, p. 16.

**Statement.** Let $G_n$ have $n$ vertices and independent edges with
probability $1/2$. For every fixed $0<d<1/4$ the authors claim

$$
\lim_{n\to\infty}\sup_{t\in\mathbb R}
\mathbb P\bigl(|\chi(G_n)-t|\le n^d\bigr)=0.
$$

**Proof pointer.** Section 6 takes a subsequence on which the fractional
part of the independent set size parameter $\alpha_0(n)$ converges. The
limit determines which estimate to apply, including a separate comparison
at $1/3$ and endpoint estimates at $0$ and $1$. In the Gaussian comparisons
the interval shrinks after normalization.

**Read status.** Claims checked. The definition, theorem and final
subsequence argument were read. The estimates in §§2–5 were not verified.
