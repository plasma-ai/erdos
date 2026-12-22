---
name: distance_problems/solymosi_2010_question_erdos_ulam/genus_p7
title: "Genus of the double cover with six distinct roots (p. 7)"
desc: |
  For a monic sextic $f$ with six distinct roots, the smooth projective
  model of $y^2=f(t)$ has genus two.
created: 2026-12-22T03:06:32Z
updated: 2026-12-22T03:06:32Z
---

***

**Source.** Section 4, p. 7, and the Riemann–Hurwitz formula in §3.5,
pp. 3–4, of Jozsef Solymosi and Frank de Zeeuw, *On a question of
Erdős and Ulam*, arXiv:0806.3095v2, the version named on the
[[distance_problems/solymosi_2010_question_erdos_ulam/_index|source card]].

**Read depth.** Claims checked. Pages 3–4 give the genus inequality
and specify equality for smooth curves. Page 7 states the criterion
for the sextic. The calculation below uses the smooth case.

## Statement

Over an algebraically closed field of characteristic zero, let
$f(t)=\prod_{j=1}^6(t-\alpha_j)$. If $f$ is not a square, the smooth
projective model of $y^2=f(t)$ has genus two precisely when the six
roots are distinct. A square $f$ gives a reducible curve with rational
components.

## Proof pointer

For a nonconstant degree-$b$ map $X\to Y$ of smooth projective
integral curves, Riemann–Hurwitz gives

$$
2g_X-2=b(2g_Y-2)+\sum_{P\in X}(e_P-1),
$$

where $e_P$ is the ramification index. When $f$ is not a square, the
projection to the $t$-line has degree two. Each root of odd
multiplicity contributes one to the sum. A root
of even multiplicity contributes nothing, since a square factor can be
removed from $f$ by rescaling $y$ in the function field. Infinity is
unramified since the degree is even. Thus six simple roots give
$2g_X-2=-4+6=2$, while a repeated root leaves at most four roots of
odd multiplicity.

## Bears on

- [[../wiki/problems/diophantine_problems/E0782/_index|Problem 782]].
  Six distinct offsets in a block of squares give six simple roots,
  so [[distance_problems/solymosi_2010_question_erdos_ulam/theorem_faltings|Faltings's theorem]]
  applies over $\mathbb Q$.
