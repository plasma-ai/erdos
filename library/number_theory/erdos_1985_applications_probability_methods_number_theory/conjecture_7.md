---
name: number_theory/erdos_1985_applications_probability_methods_number_theory/conjecture_7
title: "Conjecture (7): random multiplicative sums are not O(sqrt(x))"
desc: |
  Erdős's 1985 conjecture that the partial sums of a random completely
  multiplicative sign function almost surely have infinite limit superior
  after division by sqrt(x), with the results he reports beside it.
created: 2026-12-05T02:37:23Z
updated: 2026-12-05T02:37:23Z
---

***

## Statement

Printed p. 6. Choose $f(p)=+1$ or $f(p)=-1$ with probability $\frac12$ each,
independently over the primes, and for $n=\prod p_i^{\alpha_i}$ put
$f(n)=\prod f(p_i)^{\alpha_i}$. Erdős reports:

- (6), Wintner's theorem: for almost all $f$,
  $\sum_{n\le x}f(n)<x^{1/2+\varepsilon}$;
- his own improvement, without proof: for almost all $f$,
  $c_1(x/\log x)^{1/2}<\sum_{n\le x}f(n)<x^{1/2}(\log x)^{c_2}$ (the print does
  not say for which $x$ the lower inequality holds);
- conjecture (7): for almost all $f$,
  $\limsup_{x\to\infty}x^{-1/2}\sum_{n\le x}f(n)=\infty$;
- conjecture (8): for almost all $f$,
  $\lim_{x\to\infty}\sum_{n\le x}f(n)/(x^{1/2}(\log x)^\varepsilon)=0$.

He adds that he "could not even guess the analog of the law of the iterated
logarithm", that "Halász proved (8), but only proved a slightly weaker result
than (7)", and that he knows of no plausible guess for the true order of
magnitude of $|\sum_{n\le x}f(n)|$.

**Source.** P. Erdős, *Some applications of probability methods to number
theory*, Mathematical Statistics and Applications, Vol. B (Bad Tatzmannsdorf,
1983), Reidel (1985), 1--18; displays (6) to (8) on printed p. 6, read on the
page image of the scan described on the source card.

**Read status.** Claims checked: displays (6) to (8) and the sentences quoted
above were read on the page image of p. 6. The conjectures carry no proof;
Wintner's and Halász's results are reported, not proved, here.

## Proof pointer

None: (7) and (8) are stated as conjectures, and Erdős's own bounds as
unpublished. For Wintner's bound the paper gives no reference on this page; for
Halász it cites *On random multiplicative functions*, Publ. Math. Orsay (1983),
on p. 7.

## Dependencies

None.

## Bears on

- [[../wiki/problems/arithmetic_functions/E1144/_index|Problem 1144]]:
  conjecture (7) is the problem's question, one-sided as erdosproblems.com
  states it; Erdős had asked it in 1961 as (V.1.4) of *Some unsolved
  problems*.
