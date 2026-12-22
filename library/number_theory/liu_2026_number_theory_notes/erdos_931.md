---
name: number_theory/liu_2026_number_theory_notes/erdos_931
title: Liu's theorem on disjoint blocks with the same prime divisors
desc: |
  Assuming OpenAI's stated height inequality, Liu derives finiteness for
  disjoint blocks of fixed lengths $k\ge\ell\ge3$ in that order with
  the same prime divisors.
created: 2026-12-20T02:30:32Z
updated: 2026-12-22T15:17:49Z
---

***

**Theorem.** Peilin Liu,
[Finiteness for disjoint blocks of consecutive integers with the same prime divisors](https://github.com/peilinliu66-dev/number-theory-notes/blob/01cdeec7b31184e94a752efe47924ae7fa5ed405/JSP-000773.md),
version 1, printed 13 December 2026, linked on 12 December UTC in
[submission 5783](https://github.com/TheJustinSunPrize/awards/pull/5783).
The note and
[[number_theory/liu_2026_number_theory_notes/_index|collection]]
show no license for this work as read on 2026-12-20.

Put $F_s(z)=\prod_{i=1}^s(z+i)$ and let $\operatorname{rad}$ denote the
product of distinct prime divisors. The opening theorem states that for
each fixed pair of integers $k\ge\ell\ge3$ only finitely many pairs of
nonnegative integers $(x,y)$ satisfy

$$
x+k\le y,\qquad \operatorname{rad}F_k(x)=\operatorname{rad}F_\ell(y).
$$

This is the ordered question of
[[../wiki/problems/diophantine_problems/E0931/_index|Problem 931]].

**Read status.** Proof verified for the ordered written argument in
version 1, §§1–3 and
[Appendices A–D](https://github.com/peilinliu66-dev/number-theory-notes/tree/01cdeec7b31184e94a752efe47924ae7fa5ed405/Erdos-931),
assuming OpenAI's Theorem A as stated below. The
[[../wiki/problems/diophantine_problems/E0931/claims/evidence/verify/whole_claim/report|review]]
and [[../wiki/problems/diophantine_problems/E0931/claims/evidence/verify/whole_claim/grade|grade]]
of 22 December 2026 include the finite calculations and an independent
finish to the two-pole argument. The seven source programs were read
as text only. There is no reliance on formal verification.

## External height inequality

Section 1 uses Theorem A of OpenAI's unrefereed
[*Vojta's conjecture and strong Bombieri–Lang*](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L223-L287),
11 December 2026, `build/main.tex` lines 223–287. **Claims checked.**
The examination covers the statement, the height and counting
conventions and the specialization. The proof of Theorem A was
outside the review. Only its existence assertion is needed.

Let $K$ be a number field, $X$ smooth, proper and integral over $K$,
$D$ a reduced divisor with geometric normal crossings and $A$ a big
line bundle. Fix a finite set $S$ containing the archimedean places,
a proper model outside a finite $S_0\supseteq S$, a closed subscheme
with generic support $D$ and height presentations as in the source.
For each integer $r\ge1$ and rational $\epsilon>0$, Theorem A states
that one can compute a proper closed $K$-subset $Z$ containing $D$
and a positive integer $C$. For all algebraic points $P$ off $Z$ with
$F=K(P)$ and $[F:K]\le r$ it gives

$$
h_{K_X+D}(P)\le
\frac{\log|\operatorname{Disc}F|}{[F:\mathbb Q]}
+N^{(1)}_S(D,P)+\epsilon h_A(P)+C.
$$

The count sums $\log\#\kappa(w)$ once per finite place $w$ of $F$
outside $S_0$ where $P$ reduces into the marked subscheme, and
divides by $[F:\mathbb Q]$. Liu needs neither an algorithm nor the
provision allowing one to prescribe the constant in positive dimension.

**Specialization.** Take $K=F=\mathbb Q$, $r=1$, $\epsilon=1/4$,
$S=S_0=\{\infty\}$ and the product model of
$X=\mathbb P^1\times\mathbb P^1$ over $\mathbb Z$. Mark the vertical
fibres at $-1,\ldots,-k,\infty$ and the horizontal fibres at
$-1,\ldots,-\ell,\infty$. The surface is smooth, projective and
integral. The fibres meet transversely. The canonical bidegree
$(-2,-2)$ gives $K_X+D$ bidegree $(k-1,\ell-1)$. Take the ample
$A=\mathcal O(1,1)$. For $a,b\ge0$ the monomial basis of
$\mathcal O(a,b)$ gives height $a\log x+b\log y$ on positive integral
pairs. The discriminant term is zero.

A prime contributes once if it divides either product, including at
crossings and collisions of marked values modulo that prime. Thus the
count is $\log\operatorname{rad}(F_k(x)F_\ell(y))$. Equal support
bounds it by $\log F_k(x)\le k\log x+O_k(1)$. Off $Z$ this yields

$$
(\ell-5/4)\log y\le(5/4)\log x+O_{k,\ell}(1),
\qquad
(\ell-5/2)\log y\le O_{k,\ell}(1).
$$

Here $x\le y$ and $\ell-5/2\ge1/2$. For fixed $x$, including zero,
$(y+2)-(y+1)=1$ has only finitely many possibilities by the standard
$S$-unit theorem with the primes of $F_k(x)$ and infinity.

## Exceptional curves

Infinitely many solutions would lie on a single geometrically
irreducible curve in $Z$. A distinct conjugate cannot meet it infinitely
often, so the curve is defined over $\mathbb Q$. Both coordinates vary.
On its smooth projective normalization mark the poles of either
coordinate and the symmetric difference of the two finite grids'
geometric preimages away from the poles.

As in [[diophantine_problems/venkat_2026_equal_prime_divisors_disjoint_blocks_consecutive_integers/_index|Venkat]],
[§§3.1 and 3.5](https://hexagonmath.org/pdf/2611.00599v1#page=6)
(pp. 6 and 8–9), the nonsingular solutions lift to integral points
off these marks outside finitely many places of a splitting field.
Omit bad reduction and coincidences of distinct marked values and
images. At a remaining place, reduction to a pole violates integrality
and reduction to an unmatched point makes just one product divisible
by the prime below. The review checks this deduction and supplies
the height hypothesis of §3.5 from Theorem A.

Siegel's theorem forces genus zero and at most two geometric marks.
A rational lift identifies the normalization with $\mathbb P^1$.
Two rational poles would give a rational parameter $t$ and its inverse
integral over the affine coordinate ring, bounding both denominators
on integral pairs. Nonreal conjugate poles give bounded functions on
the real locus. Thus one gets polynomials with at most one mismatch,
or Laurent polynomials with two real conjugate poles in the original
coordinate and exact matching.

## Orders and finite checks

Let $m,n$ be the orders **per pole** of the two functions. Their
growth on an unbounded branch and Liu's
[[number_theory/liu_2026_number_theory_notes/erdos_931_power_separation|equal-order exclusion]]
give $\rho=n/m>1$. Counting distinct preimages by Riemann–Hurwitz
and applying Appendix A then give

$$
\frac{k-1}{\ell}\le\rho<\frac{k}{\ell-1}.
$$

Appendix A uses total degrees, doubled for two poles. At the upper
boundary the unmatched polynomial case forces all first-grid
preimages simple and shared, leaving an extra second point of
positive weight. For two poles the second trace has positive
quadratic coefficient. These strict inequalities matter when a finite
weight bound has zero slack.

Liu constructs differentials with incompatible local orders and
leading terms. Appendix B treats equal lengths at least four, by a
cubic differential from seven on and higher identities at four,
five and six. Appendix C handles triples on $(1,5/4)$, $[5/4,4/3]$
and $(4/3,3/2)$. For unequal lengths Appendix D separates terms of
the same order by translations. The area bound and the linear
inequalities in §3 leave only $3\le\ell\le107$ and $\ell<k<234$,
with smaller cutoffs for some lengths.

The [[../wiki/problems/diophantine_problems/E0931/claims/evidence/verify/whole_claim/_index|independent computations]]
test all coefficient identities and cover the slope intervals for
410 length pairs, including their required endpoints. For $(6,4)$,
for example, neither adjacent open interval includes $4/3$. The
singleton identity has positive slack $27-20(4/3)=1/3$. All 1,624
matrices have full row rank modulo 100003, so their full-size minors
witness the requisite ranks over $\mathbb Q$. For 13,259 further
length pairs the large-denominator count suffices above its cutoff.
Below it, translation covers 564,107 remaining cases and projection
covers 2,428. The grade checks their total by Möbius inversion.
