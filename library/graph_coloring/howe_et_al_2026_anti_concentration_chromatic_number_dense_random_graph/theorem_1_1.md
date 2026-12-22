---
name: graph_coloring/howe_et_al_2026_anti_concentration_chromatic_number_dense_random_graph/theorem_1_1
title: Theorem 1.1 on interval probabilities
desc: |
  For fixed $0<d<1/4$, the authors claim that the maximum mass of an
  interval of radius $n^d$ tends to zero, but the proof fails at the
  transition on p. 9.
created: 2026-12-20T02:39:18Z
updated: 2026-12-22T09:29:22Z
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

**Read status.** Claims checked. The
[[../wiki/problems/graph_coloring/E1156/claims/evidence/verify/whole_claim/report|review]]
and [[../wiki/problems/graph_coloring/E1156/claims/evidence/verify/whole_claim/grade|independent grade]]
of 22 December 2026 UTC identify a false conditional mean in §3.2, p. 9.
Given the entire family of independent $b$-sets, no further independent
$b$-set can arise by adding one vertex to a color class of size $b-1$.
The cost of excluding these extensions makes the mean smaller than the
printed expression by a factor tending to infinity. This invalidates the
normalization of the second moment on pp. 9–10 at the $1/3$ transition.
The statement follows separately from
[[graph_coloring/chan_2026_zigzag_conjecture_chromatic_number/theorem_1|Chan's Theorem 1 (B)]],
since $2n^d\le n^{\lambda(n)-\varepsilon}$ eventually for any fixed
$0<\varepsilon<1/4-d$.

**Bears on.** The
[[../wiki/problems/graph_coloring/E1156/claims/2026_11_18_howe_huffman_kohlmeyer_kruer|claim page]]
gives the calculation and explains how the bound would answer both
questions of [[../wiki/problems/graph_coloring/E1156/_index|Problem 1156]].
