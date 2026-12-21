---
name: primes/yu_2026_upper_tail_bound_large_prime_factors_blocks/proposition_1
title: "Proposition 1 on blocks without a large prime factor"
desc: |
  Yu claims that blocks of length $H$ with no large prime factor have
  upper density bounded by a fixed power of $1/H$.
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

***

## Statement

**Proposition 1** (p. 3 of
[[primes/yu_2026_upper_tail_bound_large_prime_factors_blocks/_index|Yu's note]]).
For a positive integer $H$ and $n\ge2$, let $Q_H(n)$ be the proportion of
$0\le j<H$ for which the largest prime factor of $n+j$ exceeds
$n^{1-\epsilon}$, with $P(1)=1$ (p. 1). For every $\epsilon>0$ the note
claims there exists $c(\epsilon)>0$ such that, as $H\to\infty$,

$$
\overline d\{n:Q_H(n)=0\}\ll_\epsilon H^{-c(\epsilon)}.
$$

Thus the lower density of $\{n:Q_H(n)>0\}$ tends to one.

## Proof pointer

On pp. 3--4, for $0<\epsilon<1/2$, Yu applies
[[primes/matomaki_2016_multiplicative_functions_short_intervals/theorem_1|Matomäki and Radziwiłł's Theorem 1]]
to the indicator of integers with no prime factor above
$(2X)^{1-\epsilon}$. A block starting in $[X,2X]$ with $Q_H(n)=0$ has
indicator one throughout. The long average stays below one by Mertens's
theorem. Yu sums the exceptional counts over dyadic intervals and uses
the case $\epsilon=1/4$ for $\epsilon\ge1/2$.

**Read status.** Claims checked against the PDF on 20 December 2026.
The argument was read without verifying the estimates.

## Bears on

- [[../wiki/problems/primes/E1201/_index|Problem 1201]] takes $k=H-1$.
