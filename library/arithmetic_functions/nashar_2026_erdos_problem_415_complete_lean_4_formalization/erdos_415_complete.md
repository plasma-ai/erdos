---
name: arithmetic_functions/nashar_2026_erdos_problem_415_complete_lean_4_formalization/erdos_415_complete
title: Nashar's theorem Erdos415.erdos_415_complete
desc: |
  States a common asymptotic for the universal and decreasing thresholds,
  distinguishes them at $826$ and compares the three pair densities.
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

***

**Source.**
[[arithmetic_functions/nashar_2026_erdos_problem_415_complete_lean_4_formalization/_index|Nashar]],
`Erdos415.lean`, `Erdos415.erdos_415_complete`, with `Erdos415/Defs.lean`.

**Statement.** In consecutive blocks of $\phi(1),\ldots,\phi(x)$ let $F$
be the largest length for which every strict ranking occurs and $D$ the
largest length of a strictly decreasing block. Write $L_j$ for the $j$-fold
iterated natural logarithm of $x$, $\gamma$ for Euler's constant and
$\alpha=\sum_p p^{-1}\log((1-1/p)^{-1})$ over primes. The file claims that
as the integer $x$ tends to infinity both $F(x)$ and $D(x)$ have expansion

$$
\frac{L_3}{L_6}+(\alpha-\gamma+o(1))\frac{L_3}{L_6^2}.
$$

Both are asymptotic to $L_3/L_6$, so $F(x)/L_3$ tends to zero and has no
positive limit. Each fixed strict ranking occurs infinitely often. At $826$
the theorem states $F=3$ with a decreasing but no increasing block of length
four. Thus decreasing need not be absent at length $F+1$. Among adjacent
pairs the densities of increase, decrease and equality are respectively
$1/2,1/2,0$. Equality is the natural weak order at length two.

**Proof pointer.** The conjunction calls the asymptotic results of
`Asymptotic.lean`, the finite test in `Finite826.lean` and the density limits
in `DensityTwo.lean`.

**Read status.** Claims checked against the main declaration, its assembly and
the definitions on 2026-12-20. The component proofs were not verified here.

**Bears on.**
[[../wiki/problems/arithmetic_functions/E0415/_index|Problem 415]],
all three questions.
