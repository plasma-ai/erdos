---
name: arithmetic_functions/leanmeanbean_2026_partial_result_erdos_problem_824/main_theorem
title: "Theorem (p. 1): h(x) > x^gamma for every gamma < 13/8"
desc: |
  Claims that for every fixed gamma < 13/8 the coprime pairs a < b < x with
  sigma(a) = sigma(b) number more than x^gamma for large x, using Pascadi's
  level 5/8 of distribution; unrefereed and not verified here.
created: 2026-12-05T02:37:23Z
updated: 2026-12-05T02:37:23Z
---

***

## Statement

Let $h(x)$ count the pairs $1\le a<b<x$ with $(a,b)=1$ and
$\sigma(a)=\sigma(b)$. **Theorem** (pp. 1--2, unnumbered). For every fixed
$\gamma<13/8$, $h(x)>x^\gamma$ for all sufficiently large $x$, and the pairs
constructed are squarefree.

**Source.** *Partial Result for Erdős Problem #824* (August 2026), as
identified on the
[[arithmetic_functions/leanmeanbean_2026_partial_result_erdos_problem_824/_index|source card]];
statement p. 1 (abstract) and p. 2, proof Sections 1--6, pp. 2--10.

**Read status.** Claims checked: the statement was read on pp. 1--2, and its
input was compared with Pascadi's Theorem 1.3(i) as printed in
arXiv:2505.00653v2, p. 2. The proof was read through step by step once and is
not verified here; nothing here is independently reviewed.

## Proof pointer

Fix $\vartheta=5/8$, $0<\xi<\vartheta/2$ and an integer $r$, and put
$\kappa=(\vartheta-2\xi)/(r+2)$ and $\alpha=r\kappa$. With $B=z^\kappa$,
split $[B/2,B]$ into $r$ equal intervals and let $\lambda_d$ be the indicator
of products $d=q_1\cdots q_r$ with one prime $q_i$ from each; $d\le z^\alpha$.
Lemma 2.1 shows that $\lambda$ is triply-well-factorable of level
$B^{r+2}=z^{\vartheta-2\xi}$, the factor $B^2$ absorbing the losses from
rounding, so Pascadi's theorem with residue $-1$ counts the incidences
$d\mid p+1$, $z<p\le2z$, and the divisor bound gives $z^{1-o(1)}$ primes $p$
with $p+1=m(p)\,d(p)$ for a chosen supported $d(p)$ and a cofactor
$m(p)\ll z^{1-\alpha}$ (Section 2). Lemma 2.2 keeps $z^{1-\alpha-o(1)}$
cofactors $m$, each shared by $z^{\alpha-o(1)}$ primes.

With $z=(\log x)^T$, $1/(1-\alpha)<T<1/\kappa$, and
$k\approx\log x/\log(2z)$, fix a set $R$ of $k$ cofactors and take products
$a$ of one prime from each class: $a<x$ is squarefree and
$\sigma(a)=\bigl(\prod_{m\in R}m\bigr)D(a)$, where $D(a)\le x^\alpha$ has
all prime factors at most $B<\log x$. There are $x^{\alpha-o(1)}$ such $a$
and $x^{o(1)}$ values of $D(a)$, so Cauchy's inequality gives
$x^{2\alpha-o(1)}$ pairs with equal $\sigma$ for each $R$ (Section 3).
Pairs agreeing in more than $\eta k$ classes are negligible; dividing out the
common primes leaves coprime pairs with equal $\sigma$ (Section 4). Summing
over the $x^{1-\alpha-1/T-o(1)}$ choices of $R$ and bounding by $x^{\eta+o(1)}$
the number of histories giving one final pair yields
$h(x)\ge x^{1+\alpha-1/T-\eta-o(1)}$ (Section 5). Taking $T=\sqrt r$ and
letting $r\to\infty$, then $\xi,\eta\to0$, the exponent tends to
$1+5/8=13/8$ (Section 6).

## Dependencies

[[additive_bases/pascadi_2025_exponents_distribution_primes_smooth_numbers/theorem_1_3|Pascadi, Theorem 1.3(i)]]
(arXiv:2505.00653v2), the prime number theorem and the bound
$\tau(n)=n^{o(1)}$.

## Bears on

- [[../wiki/problems/arithmetic_functions/E0824/_index|Problem 824]]: a
  claimed exponent $13/8$, short of the exponent $2$ the problem asks for.
