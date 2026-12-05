---
name: arithmetic_functions/gou_xu_2026_large_fluctuations_extended_rademacher_random_multiplicative/theorem_1_1
title: "Theorem 1.1: two-sided large fluctuations, extended Rademacher model"
desc: |
  Gou and Xu's theorem that the partial sums of a random completely
  multiplicative sign function almost surely exceed
  sqrt(x)(log log x)^(1/4)/V(x) in both directions for arbitrarily large x.
created: 2026-12-05T02:37:23Z
updated: 2026-12-05T02:37:23Z
---

***

## Statement

Let $(f(p))_p$ be independent random signs, each $\pm1$ with probability
$1/2$, and extend $f$ completely multiplicatively to all positive integers;
write $S_f(x)=\sum_{n\le x}f(n)$. **Theorem 1.1** (p. 3). For every fixed
deterministic function $V(x)\to\infty$, almost surely

$$
S_f(x)=\Omega_\pm\!\left(\frac{\sqrt x(\log\log x)^{1/4}}{V(x)}\right),
$$

where $A(x)=\Omega_\pm(B(x))$ means that $\limsup A(x)/B(x)>0$ and
$\liminf A(x)/B(x)<0$ for an eventually positive $B$. In the form of the
abstract: almost surely there are arbitrarily large $x$ with
$S_f(x)\ge\sqrt x(\log\log x)^{1/4}/V(x)$, and the corresponding negative
fluctuation holds as well. Applying it with $V(x)=(\log\log x)^{1/8}$ gives
$\limsup S_f(x)/\sqrt x=+\infty$ almost surely, which the paper states answers
Erdős Problem 1144 affirmatively (p. 3).

**Source.** H. Gou and M. W. Xu, *Large fluctuations of extended Rademacher
random multiplicative functions*, arXiv:2609.12940v2 (14 September 2026),
Theorem 1.1 on p. 3, its deduction from Theorem 1.5 on p. 4; unrefereed.

**Read status.** Claims checked: Theorem 1.1, Theorem 1.5 and the deduction
were read clause by clause (p. 3 also on the page image). The proof of Theorem
1.5 (Sections 2 to 8) was not read; only its outline in Section 1.3 was.
Nothing here is independently reviewed.

## Proof pointer

Theorem 1.5 (p. 4): there is an absolute $W_0$ such that for all large $X$ and
$W_0\le W\le\frac1{30}\log\log\log X$, conditionally on the signs of the primes
up to $X$, the maximum of $S_f(x)/\sqrt x$ over $X^{8/7}\le x\le X^{4/3}$ is at
least $e^{-1.2W}(\log\log X)^{1/4}$ with conditional probability at least
$1/3$, outside an event of probability $O(e^{-W/10})$; the same holds for the
minimum with the sign reversed. Theorem 1.1 follows (p. 4) by choosing a
sparse sequence $X_\ell$ with $V(x)\ge\ell^{24}$ beyond $X_\ell^{8/7}$, taking
$W=20\log\ell$, applying the first Borel–Cantelli lemma to the exceptional
events and then a conditional Borel–Cantelli lemma along the filtration of the
small-prime signs.

The outline (Section 1.3, pp. 6--9) follows Harper's argument for the
squarefree model. For $x<X^2$ the sum splits into its $X$-smooth part, fixed
after conditioning, and a linear form in the signs of the primes above $X$.
Because squares break the orthogonality of the squarefree model, the smooth
part is bounded through a logarithmic mean square estimate and a common random
shift of a logarithmic grid of $x$. The large-prime part is studied through
increments between $x$ and $4x$, whose Mellin transform carries the factor
$4^{s-1/2}-1$; it vanishes at $s=1/2$ and cancels the pole of the finite
analogue of $\zeta(2s)$. A multiplicative chaos lower bound for the conditional
variance, a weighted high mixed moment estimate showing that few conditional
covariances are large, Gaussian approximation and comparison, and the symmetry
$f(p)\mapsto-f(p)$ for the large primes give a large increment of either sign.

## Dependencies

Harper's methods for the squarefree model (A. J. Harper, Almost sure large
fluctuations of random multiplicative functions, IMRN 2023), his multiplicative
chaos and high moment estimates, and standard probabilistic lemmas, as the
paper cites them; none is carded here.

## Bears on

- [[../wiki/problems/arithmetic_functions/E1144/_index|Problem 1144]]: the
  positive half answers the question yes; the paper also notes that it answers
  the weaker absolute-value form of the 1999 booklet's item 1.11.
