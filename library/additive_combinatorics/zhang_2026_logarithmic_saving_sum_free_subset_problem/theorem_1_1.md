---
name: additive_combinatorics/zhang_2026_logarithmic_saving_sum_free_subset_problem/theorem_1_1
title: "Theorem 1.1 on the excess over one third"
desc: |
  Claims an upper bound of order $n/\log n$ for the excess over $n/3$
  in the sum-free subset problem.
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

***

**Source.** Xiaolu Zhang,
[[additive_combinatorics/zhang_2026_logarithmic_saving_sum_free_subset_problem/_index|arXiv:2611.31828v1]],
Theorem 1.1 and definitions, p. 1.

**Statement.** Zhang claims that there are absolute constants $C,n_0$
such that for every integer $n\ge n_0$ there is an $n$-element set
$A\subseteq[1,n^2]\cap\mathbb Z$ such that every $B\subseteq A$ with
$(B+B)\cap B=\varnothing$ satisfies

$$
|B|\le n/3+C n/\log n.
$$

The sum-free condition forbids $x+y=z$ also when $x=y$.

**Proof pointer.** The paper's Section 2 uses Proposition 2.1 to control
small multiples in sets with few Schur triples. Iterating at decreasing
density surpluses and sampling gives an error on the scale $1/\log n$ in
the proportion. Sections 3–7 supply the estimate used in the iteration.

**Read status.** Claims checked against the print. The proof outline and
the reduction in Section 2 were read without a proof audit.

## Bears on

- [[../wiki/problems/additive_combinatorics/E0792/_index|Problem 792]] by giving
  examples that bound the guaranteed size from above.
