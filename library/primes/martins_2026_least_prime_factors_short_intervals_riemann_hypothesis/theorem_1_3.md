---
name: primes/martins_2026_least_prime_factors_short_intervals_riemann_hypothesis/theorem_1_3
title: "Theorem 1.3 on the composite sum at every fixed coefficient"
desc: |
  Under the Riemann hypothesis Martins claims a lower bound quadratic
  for small interval coefficients and linear for large ones.
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

***

## Statement

**Theorem 1.3** (p. 3 of
[[primes/martins_2026_least_prime_factors_short_intervals_riemann_hypothesis/_index|Martins's preprint]]).
Write $p(n)$ for the least prime factor and $H=C\sqrt x(\log x)^2$ for
$x\ge3$. Under the Riemann hypothesis the paper claims that an absolute
$K\ge1$ exists such that for every $C>0$ and all $x\ge x_0(C)$,

$$
\sum_{\substack{x\le n\le x+H\\n\ \mathrm{composite}}}
\frac{p(n)}{n}\ge\min\{C/54,C^2/K\}.
$$

## Proof pointer

Section 4 (pp. 10--13) takes primes $p$ in $(P,2P]$ with
$P=\sqrt x/L$, where $L\ge3$ depends on $C$. It counts primes $q$ in
$(x/p,(x+H)/p]$ and smooths the count. A prime-pair sieve bounds a
second moment of the weights for these intervals. A Selberg mean-square
estimate under the Riemann hypothesis then controls the error. The choice
of $L$ converts the bound $C/(18L)$ to the minimum in the statement.

**Read status.** Claims checked on 20 December 2026. The statement,
setup and concluding steps of Section 4 were read. The proof was not
verified.

## Bears on

- [[../wiki/problems/primes/E0462/_index|Problem 462]] with the prime terms
  omitted.
