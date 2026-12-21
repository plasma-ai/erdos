---
name: discrete_geometry/howe_et_al_2026_minimum_number_convex_subsets_planar_point_set/theorem_1
title: "Theorem 1 on the minimum number of convex subsets"
desc: |
  The authors claim that the normalized logarithm of the minimum convex
  subset count converges to a positive constant, with a one-sided bound
  on the error.
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

***

**Source.**
[[discrete_geometry/howe_et_al_2026_minimum_number_convex_subsets_planar_point_set/_index|Howe, Huffman, Kohlmeyer and Kruer]],
[version 1](https://github.com/Ghuffy1/erdos-838/blob/main/paper/Erdos838.pdf),
p. 1, Theorem 1.

**Statement.** Minimize over $n$ points in the plane with no three collinear.
Write $f(n)$ for the minimum number of subsets in which every member lies
outside the convex hull of the other members. This counts the empty set,
singletons and pairs. The hull may contain points of the ambient set outside
the subset. Write $L=\log_2 n$. The authors claim that for some $c_*>0$,

$$
\lim_{n\to\infty}\frac{\log_2 f(n)}{L^2}=c_*,
\qquad
\log_2 f(n)\le c_*L^2+O(L^{19/10}).
$$

Only the upper error bound has this exponent.

**Proof.** Choose coordinates with distinct abscissae. Section 2 compares
$f(n)-1$ with the minimum product of the counts of cups and caps, chains
with increasing and decreasing successive slopes, respectively. It gives
its own argument for a comparison also credited to Davis. Sections 3–6
use changes of order on a large subset of the points. Sampling these
changes controls both the cost of a chain and the number of choices at
each step. This is how the argument seeks to preserve the normalized
logarithm on passing to a prescribed smaller size. Section 7 gives the
error estimate and Section 8 addresses the constant.

**Read status.** Claims checked against the definition and both conclusions
on p. 1. The outline and parts of the comparison and final estimates were
read. The proof was not verified.

**Bears on.**

- [[../wiki/problems/discrete_geometry/E0838/_index|#838]]
  asks for the limit and an estimate of $f(n)$.
