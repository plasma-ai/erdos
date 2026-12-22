---
name: problems/factorials_binomials/E0392
title: Problem 392
desc: |
  Asks whether $A(n)=n/2-n/(2\log n)+o(n/\log n)$, where $A(n)$ is the least $t$
  such that $n!=a_1\cdots a_t$ with $a_1\le\cdots\le a_t\le n^2$.
tags:
- Number theory
- Factorials
status: solved
claim: proved
erdosproblems_label: proved (Lean)
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T02:19:32Z
---

# Problem 392

[[problems/factorials_binomials/_index|..]]

[[problems/factorials_binomials/E0392/claims/_index|claims/]]: The 1 claim page of Problem 392, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Let $A(n)$ denote the least value of $t$ such that

$$
n!=a_1\cdots a_t
$$

with $a_1\leq \cdots \leq a_t\leq n^2$. Is it true that

$$
A(n)=\frac{n}{2}-\frac{n}{2\log n}+o\left(\frac{n}{\log n}\right)?
$$

**Formulation.** The factors are positive integers, with repetitions allowed,
as in the erdosproblems.com remarks on successive divisors.

**Status.** Yes.
[[problems/factorials_binomials/E0392/claims/2026_01_03_tao|Terence Tao]]
proved the asymptotic for factors at most $n$. Stijn Cambie's pairing
gives the required upper bound for factors at most $n^2$, and Stirling's
formula gives the matching lower bound.

**Source.** [erdosproblems.com/392](https://www.erdosproblems.com/392), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #392,
https://www.erdosproblems.com/392.

**References.**

- [ErGr80] Erdős, P. and Graham, R. L., Old and new problems and results in
  combinatorial number theory. Monogr. Enseign. Math. 28 (1980), p. 75.

**Formalization.** The formal-conjectures file
[`FormalConjectures/ErdosProblems/392.lean`](https://github.com/google-deepmind/formal-conjectures/blob/9d259649abe0b02d7a25f7589b872db679b35e21/FormalConjectures/ErdosProblems/392.lean)
states the asymptotic with `sorry` and points to `Erdos392.lean` in the
Prime Number Theorem And (PNT+) project. The latter file formalizes both
upper bounds. The claim page links the revision and describes its scope.

## Current assessment

With the upper bound $n$ on each factor, the least number of factors is
$n-n/\log n+o(n/\log n)$. Tao adapts the approximate factorization method of
[[../library/factorials_binomials/alexeev_2025_decomposing_factorial_into_large_factors/_index|Alexeev and others]].
Starting with repeated copies of integers near $n$, he corrects the
multiplicity of each prime to match $n!$. The key is to make the total
waste $\sum_i\log(n/a_i)=t\log n-\log(n!)$ equal to $o(n)$. The
[[problems/factorials_binomials/E0392/claims/2026_01_03_tao|quantitative argument]]
does this by grouping the small cofactors left when large primes are removed.

Pair the factors and keep the last one if $t$ is odd. This gives
$\lceil t/2\rceil$ factors at most $n^2$. Conversely, the product bound
gives $A(n)\ge\log(n!)/(2\log n)$, which agrees with the upper bound
to within $o(n/\log n)$.

The erdosproblems.com remarks suggest taking the largest possible divisor
at most $n$ of the remaining product at each step. The
[discussion](https://www.erdosproblems.com/forum/thread/392) questions
whether that greedy decomposition gives the asymptotic. Tao's proof
does not require it.
