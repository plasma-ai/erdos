---
name: ramsey_theory/liesegang_2026_erdos_problem_1182_lean/part_ii
title: Erdos1182.erdos_1182.parts.ii
desc: |
  Liesegang claims $F(n)=\Theta(n)$.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Source.**
[[ramsey_theory/liesegang_2026_erdos_problem_1182_lean/_index|Liesegang]],
`Solution.lean`, `erdos_1182.parts.ii`. Definitions are in
`Erdos1182/Defs.lean`.

**Statement.** Let $F(n)$ be the largest $q\le\binom n2$ for which
every connected simple graph on $n$ vertices with at most $q$ edges has
Ramsey number $2n-1$ against the triangle. The claimed order is linear,
with positive lower and upper constants for all sufficiently large $n$.

**Proof pointer.** In `Erdos1182/PartII.lean` the two bounds used are
$n-1\le F(n)$ and $F(n)\le513n$ for $n\ge82$. The README attributes the
first to embedding trees and the second to a sparse graph with edges
between large disjoint sets, made connected by adding a star.

**Read status.** Claims checked. The theorem and definitions were read,
with the final steps. The proof was not rebuilt or replayed.

**Bears on.** Part (ii) concerns the universal threshold of
[[../wiki/problems/ramsey_theory/E1182/_index|Problem 1182]].
