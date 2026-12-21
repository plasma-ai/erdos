---
name: extremal_graph_theory/kang_wang_zhao_2026_bipartite_turan_numbers_without_asymptotic_leading_coefficients/theorem_1_2
title: Theorem 1.2 on oscillation of bipartite Turán numbers
desc: |
  For fixed even $\ell\ge58$ the authors claim that the normalized
  extremal number of $H_\ell$ approaches its upper limit precisely along
  orders asymptotic to odd powers of three.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Source.**
[[extremal_graph_theory/kang_wang_zhao_2026_bipartite_turan_numbers_without_asymptotic_leading_coefficients/_index|Kang, Wang and Zhao]],
[arXiv:2612.24129v1](https://arxiv.org/pdf/2612.24129v1), construction on
p. 2 and Theorem 1.2 on p. 3.

**Graph.** For even $\ell\ge4$ take two disjoint cyclic lists of $\ell$
points each. Extend each consecutive pair to a triple. The first $\ell-1$
pairs in each list use the same sequence of new points $b_1,\ldots,b_{\ell-1}$
in order. The two closing pairs use distinct new points. For each triple
add two vertices unique to it, joining both to all three of its points.
These incidences are all the edges of $H_\ell$.

**Theorem 1.2.** The authors claim that for some absolute $\epsilon>0$
and every fixed even $\ell\ge58$, $H_\ell$ is 2-connected and 2-degenerate,
has $7\ell+1$ vertices and $12\ell$ edges, and satisfies, with
$a_n=\operatorname{ex}(n,H_\ell)/n^{3/2}$,

$$
\frac1{\sqrt2}\le\liminf_{n\to\infty}a_n
\le\frac{\sqrt3}{2}-\epsilon,\qquad
\limsup_{n\to\infty}a_n=\frac{\sqrt3}{2}.
$$

In fact $a_{3^{2j}}\le\sqrt3/2-\epsilon$ for all sufficiently large $j$
depending on $\ell$. For integers $n_i\to\infty$, the condition
$a_{n_i}\to\sqrt3/2$ is equivalent to $n_i\sim3^{2j_i-1}$ for some
sequence of positive integers $j_i$.

**Proof pointer.** Pages 3--4 combine the constructions in Section 2
with the upper bound in Proposition 1.3 and the restriction on orders
in Proposition 1.4. The upper bound uses counts of closed walks on
ordered pairs. The restriction uses Lemma 4.7, which the authors derive
from Wang and Zhao [12, Lemmas 4.1 and 4.2].

**Read status.** Claims checked on 2026-12-20 against pp. 2--3. Read
the proof outline and the attribution of Lemma 4.7. The proofs of the
propositions and the cited lemmas were not checked.

**Bears on.**

- [[../wiki/problems/extremal_graph_theory/E0713/_index|Problem 713]]. The
  point and witness classes exhibit bipartiteness. Already $H_{58}$ has
  407 vertices and 696 edges. A positive finite leading coefficient
  would require exponent $3/2$, at which the claimed limits differ.
