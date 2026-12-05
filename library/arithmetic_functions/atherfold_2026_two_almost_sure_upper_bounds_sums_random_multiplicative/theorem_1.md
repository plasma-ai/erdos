---
name: arithmetic_functions/atherfold_2026_two_almost_sure_upper_bounds_sums_random_multiplicative/theorem_1
title: "Theorem 1: almost sure upper bound, extended Rademacher partial sums"
desc: |
  Atherfold's almost sure upper bound sqrt(x)(log log x)^(1/4+epsilon) for
  the partial sums of a random completely multiplicative sign function.
created: 2026-12-05T02:37:23Z
updated: 2026-12-05T02:37:23Z
---

***

## Statement

Let $g$ be an extended Rademacher random multiplicative function: the values
$g(p)$ at the primes are independent random signs, each $\pm1$ with probability
$1/2$, extended completely multiplicatively. **Theorem 1** (p. 2). For every
$\varepsilon>0$, almost surely

$$
\sum_{n\le x}g(n)\ll\sqrt x(\log\log x)^{1/4+\varepsilon}.
$$

**Source.** C. Atherfold, *Two almost sure upper bounds for sums of random
multiplicative functions*, arXiv:2611.24847v1 (18 November 2026), Theorem 1 on
p. 2; unrefereed.

**Read status.** Claims checked: the statement was read clause by clause. Its
proof was not read. Nothing here is independently reviewed.

## Proof pointer

The abstract and Section 1.2 describe the method: as in the work of Caich and
of Durkan and Pearce-Crump on the squarefree model, an Azuma–Hoeffding
inequality for martingale difference sequences, with low moment estimates for
integrals of random Euler products taken from Atherfold, Gerspach and Hamdan
(arXiv:2611.05492).

## Dependencies

The low moment estimates of arXiv:2611.05492 and the martingale method cited
above, as the paper cites them; none is carded here.

## Bears on

- [[../wiki/problems/arithmetic_functions/E1144/_index|Problem 1144]]: the
  almost sure upper bound matching, up to the exponent $\varepsilon$ and the
  factor $V(x)$, the lower bound of Gou and Xu that answers the question; it
  does not answer the question.
