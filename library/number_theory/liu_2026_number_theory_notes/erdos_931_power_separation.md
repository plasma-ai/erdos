---
name: number_theory/liu_2026_number_theory_notes/erdos_931_power_separation
title: Liu's power separation theorem
desc: |
  Assuming OpenAI's stated height inequality, Liu shows that for fixed
  ordered lengths the second index eventually exceeds a fixed power
  greater than one of the first.
created: 2026-12-20T02:30:32Z
updated: 2026-12-22T15:17:49Z
---

***

**Theorem.** Peilin Liu,
[Power separation for disjoint blocks with equal prime divisors](https://github.com/peilinliu66-dev/number-theory-notes/blob/91db66fdde17e974c5cecf371941b7efee8b918a/Erdos-931-power-separation.md),
version 1, dated 13 December 2026 and linked in the
[[number_theory/liu_2026_number_theory_notes/erdos_931|finiteness note]]
posted on 12 December UTC. The note and
[[number_theory/liu_2026_number_theory_notes/_index|collection]]
show no license for this work as read on 2026-12-20.

Fix $k\ge\ell\ge3$. Consider nonnegative integers $x,y$ with $x+k\le y$
such that the products of $x+1,\ldots,x+k$ and $y+1,\ldots,y+\ell$ have
the same prime factors. Liu claims there exists $\delta(k,\ell)>0$ with
$y>x^{1+\delta}$ for all but finitely many such pairs. The stated
consequences are finiteness when $y\le C(x+k)$ for any fixed $C>0$ and
a prime strictly between $x$ and $y$ outside finitely many exceptions.
The separate finiteness argument for
[[../wiki/problems/diophantine_problems/E0931/_index|Problem 931]]
also excludes faster growth in an infinite family under the same height
inequality.

**Proof.** Section 1 uses the same
[[number_theory/liu_2026_number_theory_notes/erdos_931|height and curve reduction]]
as the finiteness note with any rational $0<\eta<1/2$. The coefficient
of $\log y$ after using $x\le y$ is at least $\ell-2-2\eta>0$.
OpenAI's unrefereed Theorem A is an external premise checked at
statement and application depth only. Siegel's theorem restricts the
possible poles and unmatched points. In the one-pole case the
[[number_theory/liu_2026_number_theory_notes/erdos_931_proposition|polynomial proposition]]
forces an affine relation at equal degrees. Matching the original
grids then gives $g-f=0$ or $1$, contrary to $y-x\ge k$.

For two real conjugate poles only the equal-order case of
[Venkat §4.8](https://hexagonmath.org/pdf/2611.00599v1#page=13)
(2611.00599v1, 18 November 2026, pp. 13–14) is needed. The order
ratio has reduced denominator one and $\ell\ge3$. The finite marked
preimages agree. The review follows the traces through a common
quadratic and supplies its own conclusion.

Let $d$ be the common order at each pole and $r_1,r_2$ the two limits
of $g/f$. The two-step averaging operator on quadratic leading terms
has eigenvalue $(r_1^2+r_2^2)(r_1^{-2}+r_2^{-2})/4\ge1$. Its stochastic
matrix on the grid is a contraction, so $r_1^2=r_2^2=r^2$. The ordered
branch gives $r^2\ge1$. Averaging the iterates of the square yields a
fixed monic quadratic along a subsequence. It and its reverse trace
agree across all marked pairs. Substituting the functions, the leading
terms cancel at both poles. At least $2d(k-1)$ distinct zeros exceed
the remaining pole degree $4d-2$, proving an identity.

Completing squares gives $(g-b)^2=r^2(f-a)^2+C$. A zero constant
gives the excluded affine relation. Otherwise the irreducible conic
forces reflection symmetry of each grid about its own centre, as the
image covers both points over every marked level. The ordered squared
distances then correspond. Equal lengths force $C=0$ from two distinct
distances. Unequal lengths require $k=\ell+1$ even, and the first two
distances squared are $1/4,9/4$ against $0,1$. This forces $r^2=1/2$.

On each surviving curve $y\asymp x^\rho$ with $\rho>1$. Take a
positive $\delta$ less than every $\rho-1$ in this finite list.
The linear bound then fails eventually, and Bertrand's postulate at
$x+k$ gives the prime between $x$ and $y$.

**Read status.** Proof verified in §§1–3 for the ordered application
and these consequences assuming Theorem A. The
[[../wiki/problems/diophantine_problems/E0931/claims/evidence/verify/whole_claim/report|review]]
and [[../wiki/problems/diophantine_problems/E0931/claims/evidence/verify/whole_claim/grade|grade]]
of 22 December 2026 exclude the general two-pole criterion and the two
results invoked at the end of Venkat §4.8.
