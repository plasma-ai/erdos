---
name: factorials_binomials/tresmontant_2026_independent_proof_part_b_problem_700/theorem
title: Tresmontant's theorem for increasing prime gaps
desc: |
  Tresmontant claims $f(pqr)>\sqrt{pqr}$ for primes with increasing gaps
  and $2(r-p)^2<p$, and infinitely many such triples.
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

***

**Source.**
[[factorials_binomials/tresmontant_2026_independent_proof_part_b_problem_700/_index|Tresmontant]],
“The submission”, unnumbered theorem and Steps 1–2.

**Statement.** Let $p<q<r$ be primes, $d=q-p$, $h=r-q$ and $e=r-p$.
If $d<h$ and $2e^2<p$, then for $n=pqr$ the minimum of
$\gcd(n,\binom nk)$ over $1<k\le n/2$ exceeds $\sqrt n$. The theorem
also asserts the existence of infinitely many such triples.

**Proof pointer.** Step 1 uses Lucas's theorem in pairs of bases. Two
primes failing to divide the same coefficient would both divide $k$,
and the higher digits are then incompatible. Step 2 partitions $[x,2x)$
into intervals of length $L=x^{1/3}$. Chebyshev's bound supplies one with
more than $2+\log_2 L$ primes. If no suitable triple ended at the last
prime, the distances back from it would at least double at each step.

**Read status.** Claims checked against the statement and proof steps on
2026-12-20. The digit calculations were not independently verified.

**Bears on.**
[[../wiki/problems/factorials_binomials/E0700/_index|Problem 700]],
the second question.
