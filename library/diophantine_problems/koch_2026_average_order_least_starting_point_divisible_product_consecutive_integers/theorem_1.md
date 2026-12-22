---
name: diophantine_problems/koch_2026_average_order_least_starting_point_divisible_product_consecutive_integers/theorem_1
title: Theorem 1 on the mean of the least starting point
desc: |
  For every fixed $k\ge2$, Koch proves that the sum of the least positive
  starting points through $x$ has order $x^2(\log x)^{1/k-1}$.
created: 2026-12-20T02:40:57Z
updated: 2026-12-22T05:33:55Z
---

***

**Theorem 1.** For positive integers $n$ and $k\ge2$, let $t_k(n)$ be the
least positive $m$ for which $n$ divides $\prod_{j=0}^{k-1}(m+j)$. Put
$S_k(x)=\sum_{n\le x}t_k(n)$. On p. 1 of
[[diophantine_problems/koch_2026_average_order_least_starting_point_divisible_product_consecutive_integers/_index|Koch's preprint]],
Theorem 1 gives, for every fixed integer $k\ge2$ as $x\to\infty$,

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

**External estimates.** The
[[../wiki/problems/diophantine_problems/E0394/claims/evidence/verify/whole_claim/report|review]]
checked the statements and applications of two unconditional estimates.
It did not verify their proofs.

- [Villarino v3](https://arxiv.org/abs/math/0504289v3), p. 4, Theorem 3,
  gives $\sum_{p\le y}1/p=\log\log y+O(1)$. Taking logarithms gives
  $\prod_{p\le y}(1+1/(kp))\asymp_k(\log y)^{1/k}$. The review excludes
  the formula for the constant in Theorem 4. Each term of its series
  $\log(1-1/p)+1/p$ is negative, whereas the printed decimal is positive.
- In [Thorner and Zaman v3](https://arxiv.org/abs/1803.02823v3), p. 1,
  (1.1)–(1.2) give the prime number theorem for the trivial extension
  of $\mathbb Q$. For $a\le x^{1/10}$ both endpoints of
  $(x/(2a),x/a]$ are at least $x^{9/10}/2$, so the error is uniformly
  negligible and the interval contains $\gg x/(a\log x)$ primes.
  Koch's sieve bounds the number in the excluded residue classes.

**Read status.** Proof verified. The
[[../wiki/problems/diophantine_problems/E0394/claims/evidence/verify/whole_claim/grade|grade of 22 December 2026]]
upholds the review of Theorem 1 and both applications for fixed lengths.

**Bears on.**

- [[../wiki/problems/diophantine_problems/E0394/_index|Problem 394]]
  has optimal saving $c=1/2$ at length two. Dividing the bounds for
  consecutive lengths gives the stated ratio, which tends to zero.
