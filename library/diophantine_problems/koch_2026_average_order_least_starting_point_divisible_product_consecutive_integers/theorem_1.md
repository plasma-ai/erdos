---
name: diophantine_problems/koch_2026_average_order_least_starting_point_divisible_product_consecutive_integers/theorem_1
title: Theorem 1 on the mean of the least starting point
desc: |
  For every fixed $k\ge2$, Koch claims that the sum of the least positive
  starting points through $x$ has order $x^2(\log x)^{1/k-1}$.
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

***

**Theorem 1.** For positive integers $n$ and $k\ge2$, let $t_k(n)$ be the
least positive $m$ for which $n$ divides $\prod_{j=0}^{k-1}(m+j)$. Put
$S_k(x)=\sum_{n\le x}t_k(n)$. On p. 1 of
[[diophantine_problems/koch_2026_average_order_least_starting_point_divisible_product_consecutive_integers/_index|Koch's preprint]],
Theorem 1 claims that for every fixed integer $k\ge2$, as $x\to\infty$,

$$
S_k(x)\asymp_k x^2(\log x)^{1/k-1},
\qquad
\frac{S_{k+1}(x)}{S_k(x)}\asymp_k(\log x)^{-1/(k(k+1))}.
$$

The existence of a leading constant is left open.

**Proof pointer.** Section 4 separates small primes and repeated prime
factors, then uses the fourth moment estimate of Section 2 to bound the
minimum over assignments of the remaining primes. Section 5 takes $n=aP$
with $a$ squarefree and $P$ a large prime. A divisor expansion counts the
residue classes of $P$ permitting small starting points. The sieve of
Section 3 bounds how many primes those classes can contain.

**Read status.** Claims checked. Theorem 1 and its definitions were checked
against p. 1 on 2026-12-20. The proof was not verified.
