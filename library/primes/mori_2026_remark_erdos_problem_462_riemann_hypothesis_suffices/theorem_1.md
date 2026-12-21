---
name: primes/mori_2026_remark_erdos_problem_462_riemann_hypothesis_suffices/theorem_1
title: "Theorem 1 on balanced semiprimes for large interval coefficients"
desc: |
  Under the Riemann hypothesis Mori claims a uniform lower bound for the
  weighted composite sum, linear in each sufficiently large fixed interval
  coefficient.
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

***

## Statement

**Theorem 1** (p. 1 of
[[primes/mori_2026_remark_erdos_problem_462_riemann_hypothesis_suffices/_index|Mori's note]]).
For $x\ge3$ put $L=C\sqrt{x}(\log x)^2$ and let $p(n)$ be the least
prime factor of $n$. Assuming the Riemann hypothesis, the note claims
that there are absolute $C_0,c>0$ such that for every $C\ge C_0$ and
every $x\ge x_0(C)$,

$$
\sum_{\substack{x\le n\le x+L\\n\ \mathrm{composite}}}\frac{p(n)}{n}
\ge cC.
$$

More precisely, at least $cC\sqrt x$ distinct integers in $(x,x+L)$
are products of two primes in $(\sqrt x/2,2\sqrt x)$.

## Proof pointer

On pp. 2--3 Mori smooths the product condition, weights both factors
by the von Mangoldt function and uses Fourier inversion. With the
explicit formula under the Riemann hypothesis, the main term is of
order $L$ and the quadratic error is $O(\sqrt{x}(\log x)^2)$ with an
absolute constant. The last step removes proper prime powers and counts
each product at most twice.

**Read status.** Claims checked on 20 December 2026. The statement and
selected proof steps were read against the preprint. The estimates were
not verified.

## Bears on

- [[../wiki/problems/primes/E0462/_index|Problem 462]] even with primes omitted.
