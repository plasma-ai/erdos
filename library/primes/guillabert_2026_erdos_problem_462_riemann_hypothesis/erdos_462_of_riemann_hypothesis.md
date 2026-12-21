---
name: primes/guillabert_2026_erdos_problem_462_riemann_hypothesis/erdos_462_of_riemann_hypothesis
title: "erdos_462_of_riemannHypothesis for the sum including primes"
desc: |
  States the lower bound for all sufficiently large natural x under the
  Riemann hypothesis, counting primes in the sum.
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

***

## Statement

In
[[primes/guillabert_2026_erdos_problem_462_riemann_hypothesis/_index|Guillabert's development]],
`Solution.lean`, `Erdos462.erdos_462_of_riemannHypothesis`, assumes
Mathlib's `RiemannHypothesis` and claims that some real $C,c>0$ satisfy

$$
\sum_{n=x}^{\lfloor x+C\sqrt x(\log x)^2\rfloor}\frac{p(n)}n\ge c
$$

for every sufficiently large $x\in\mathbb N$, where $p(n)$ is the least
prime factor of $n$.

## Proof pointer

`AbcCond/Erdos462RH.lean` invokes
`RHShortPrimes.exists_prime_short_interval_nat`. The library uses
Tau Ceti's explicit formula to obtain a prime in this interval, and
its summand alone is one. The development takes the Riemann hypothesis
as a premise.

**Read status.** Claims checked on 20 December 2026 against the theorem
and last step. The analytic argument was read only in outline. No build
or replay was made here.

## Bears on

- [[../wiki/problems/primes/E0462/_index|Problem 462]] with primes included.
