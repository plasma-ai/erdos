---
name: ramsey_theory/neroli_2026_sum_free_sets_size_continuum/theorem_2_2
title: Theorem 2.2 on the preparatory forcing
desc: |
  Starting from the generalized continuum hypothesis, one forcing
  preserves cardinals and cofinalities and supplies all three selection
  properties for $\kappa=\aleph_{\omega_1}$.
created: 2026-12-22T04:52:23Z
updated: 2026-12-22T04:52:23Z
---

***

**Source.**
[[ramsey_theory/neroli_2026_sum_free_sets_size_continuum/_index|Neroli]],
Definition 2.1 and Theorem 2.2, p. 3.

**Statement.** Let $\kappa=\aleph_{\omega_1}$. Starting from the
generalized continuum hypothesis, a forcing preserving cardinals and
cofinalities gives $\kappa^\omega=\kappa$ and the following data in
one extension. Each coordinate $a<\kappa$ has a height
$0<h(a)<\omega_1$, with $|\{a:h(a)\le i\}|<\kappa$ for every
$i<\omega_1$. Each pair of distinct coordinates has a countable
ordinal and a countable set of coordinates assigned to it. Let
$\rho(a,b)$ be the maximum of the pair ordinal and the two heights.
Let $F(\{a,b\})$ be the assigned set together with the endpoints.

A block is a finite subset of $\kappa$. The data satisfy all three
conditions of Definition 2.1.

- **(D1)** In any uncountable family of disjoint nonempty blocks,
  for each $\delta<\omega_1$ two blocks have $\rho(a,b)\ge\delta$
  for every pair crossing between them.
- **(D2)** Let $E\subseteq\kappa$ have regular size $\lambda>\omega_1$.
  For disjoint blocks $B_i$ and ordinals $\delta_i<\omega_1$ indexed
  by $i<\omega_1$, all but countably many $i$ have $\lambda$ points
  $a\in E\setminus B_i$ with $\rho(a,b)\ge\delta_i$ for every $b\in B_i$.
- **(D3)** For each finite $R\subseteq\kappa$ there are $m<\omega_1$
  and an infinite cardinal $\chi<\kappa$ as follows. Take two families
  of nonempty blocks, all pairwise disjoint across the combined
  collection and all coordinates of height greater than $m$. Suppose
  the first family has at least $\chi^+$ members and the second has
  more than $\chi^+$. For each $\delta<\omega_1$ there is a block from
  each family such that every cross pair satisfies both
  $\rho(a,b)\ge\delta$ and $R\subseteq F(\{a,b\})$.

**Proof pointer.** Section 3, pp. 3–8, combines a product of partial
function orders with an iteration adding a family of countable sets
and then a matrix on pairs. The matrix gives (D1). A dense order for
the iteration has countable codes unchanged by forcing with a tail
of the product. Factoring out the high levels first gives the chain
condition needed to select blocks for (D2) and (D3). The conditions
deciding the blocks leave the required crossing edges unassigned
at a chosen level. Their union there allows the prescribed values,
even for families depending on both generic objects.

**Read status.** Proof verified for the construction and all three
properties in the
[[../wiki/problems/ramsey_theory/E0949/claims/evidence/verify/whole_claim/report|review]]
and [[../wiki/problems/ramsey_theory/E0949/claims/evidence/verify/whole_claim/grade|grade]].
The proof builds the particular family it needs without assuming
$\kappa^{\omega_1}=\kappa$ or the stronger semimorass result cited in
§3.2. The
[[../wiki/problems/ramsey_theory/E0949/claims/evidence/verify/whole_claim/_index|external premises]]
include the forcing theorem and the generic extension theorem at
statement depth. The preservation, $\Delta$-system, closure and
product arguments used here were checked.

## Bears on

- [[../wiki/problems/ramsey_theory/E0949/_index|Problem 949]]
  through the preparation for the singular-continuum counterexample.
