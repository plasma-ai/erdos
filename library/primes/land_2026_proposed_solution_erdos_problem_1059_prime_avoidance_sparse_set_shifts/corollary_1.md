---
name: primes/land_2026_proposed_solution_erdos_problem_1059_prime_avoidance_sparse_set_shifts/corollary_1
title: "Corollary 1 on factorial differences"
desc: |
  For every sufficiently large integer $m$, some prime in
  $(2m!,3m!]$ has composite difference from every smaller factorial.
created: 2026-12-22T05:33:55Z
updated: 2026-12-22T05:33:55Z
---

***

**Source.** [[primes/land_2026_proposed_solution_erdos_problem_1059_prime_avoidance_sparse_set_shifts/_index|Johan Land]],
[manuscript of 5 September 2026](https://github.com/beetree/math_erdos_1059/blob/fc55de6105bbfc6108e8e40aa784950d54c7c079/erdos_1059_full_proof.pdf),
Corollary 1 and its deduction on p. 1.

## Statement

For every sufficiently large integer $m$ there exists a prime
$2m!<p\le3m!$ such that $p-k!$ is composite whenever $1\le k!<p$.
Infinitely many primes have this property.

## Proof

Use the single bound $K(X)=\max\{j\ge1:j!\le X\}$ for $X\ge1$.
Writing $j=K(X)$ gives

$$
\log X\ge\log(j!)\ge\lfloor j/2\rfloor\log(j/2)
$$

for $j\ge2$. Hence $K(X)=o(\log X)$. Apply
[[primes/land_2026_proposed_solution_erdos_problem_1059_prime_avoidance_sparse_set_shifts/theorem_1|Theorem 1]]
at $X=m!$ to the $m$ distinct shifts $1!,\ldots,m!$. For $m\ge3$,

$$
m!<2m!<p\le3m!<(m+1)!.
$$

Thus the list contains every factorial value below $p$, even if
$0!=1!$ is allowed. Each difference exceeds $m!$ and is composite
by the theorem. The lower endpoint tends to infinity.

**Read status.** Proof verified for the deduction and infinitude
in the [[primes/land_2026_proposed_solution_erdos_problem_1059_prime_avoidance_sparse_set_shifts/evidence/verify/whole_claim/review|review]]
and [[primes/land_2026_proposed_solution_erdos_problem_1059_prime_avoidance_sparse_set_shifts/evidence/verify/whole_claim/grade|grade]]
of 22 December 2026. The external estimates enter through Theorem 1.

**Bears on.**

- [[../wiki/problems/primes/E1059/_index|Problem 1059]].
  This answers the question affirmatively. No positive proportion
  of primes is asserted.
