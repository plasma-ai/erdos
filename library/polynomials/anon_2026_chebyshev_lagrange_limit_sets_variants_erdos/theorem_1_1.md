---
name: polynomials/anon_2026_chebyshev_lagrange_limit_sets_variants_erdos/theorem_1_1
title: Theorem 1.1 (p. 1). Cluster sets at a fixed point
desc: |
  Every nonempty closed subset of $[-1,1]$ occurs at any fixed point,
  and the empty set occurs precisely when the angle divided by $\pi$
  is rational with odd reduced denominator.
created: 2026-12-22T04:32:00Z
updated: 2026-12-22T04:32:00Z
---

***

**Source.** Theorem 1.1, p. 1 of the
[[polynomials/anon_2026_chebyshev_lagrange_limit_sets_variants_erdos/_index|unsigned note dated 29 April 2026]].
The proof is on pp. 2–8.

## Statement

Fix $x_0=\cos(\pi\alpha)$ with $0\le\alpha\le1$. For a real continuous
$f$ on $[-1,1]$, let $L_nf$ have degree at most $n-1$ and agree with
$f$ at $\cos((2k-1)\pi/(2n))$ for $1\le k\le n$. Let $C_{x_0}(f)$
consist of the finite real limits of $L_{n_j}f(x_0)$ along strictly
increasing sequences of indices.

- (a) For each nonempty closed $A\subseteq[-1,1]$ there is such an
  $f$ with $C_{x_0}(f)=A$.
- (b) There is such an $f$ with $C_{x_0}(f)=\varnothing$ if and only
  if $\alpha$ is rational with odd reduced denominator. This includes
  $\alpha=0,1$. Emptiness is equivalent to $|L_nf(x_0)|\to\infty$,
  since a bounded subsequence has a convergent subsequence.

## Proof sketch

**Nonempty sets, §§2–5.** Work with $\theta=\arccos x$ and
$\theta_0=\pi\alpha$. A primitive node of order $d$ has
$\theta/\pi=m/(2d)$ in lowest terms. It occurs exactly at odd multiples
of $d$. Fix an odd $R$ and choose arbitrarily large powers of two $n$
with $|\cos(n\theta_0)|\ge\kappa>0$ and $\cos(ns\theta_0)\ne0$ for
odd $s\le R$. For irrational $\alpha$ the double-angle identity gives
the bound on at least one of two successive powers. The interval in
Lemma 2.2 misses the doubled residue zero, which cannot arise here.
For rational $\alpha$, sufficiently many doublings leave only odd
denominators and finitely many possible residues modulo one.

At order $d=ns$, the sum of absolute primitive weights is at least
$c_R|\cos(d\theta_0)|\log n$. Indeed $m\equiv1\bmod 2s$ gives bounded
gaps for fixed $R$. On p. 4 the angular distance has a factor $1/d$,
but the full denominator on p. 3 is
$d|\theta-\theta_0|=\pi|m-2d\alpha|/2$. Summing reciprocal distances in
the numerator variable gives the logarithm. At the two endpoints the
same bound follows from $\cot(\theta/2)$ and reflection.

On each primitive order $ns$ prescribe values proportional to the
weight signs, scaled so that on row $nu$ for odd $u$ the total from
these exact nodes is

$$
\frac{(-1)^{(u-1)/2}\cos(nu\theta_0)}{u\cos(n\theta_0)}
\sum_{\substack{s\mid u\\s\le R}}\mu(s).
$$

Here $\mu$ is the Möbius function. This gives one at $n$ and zero on
the other rows through $Rn$. The later contributions have absolute
value at most $2/(\kappa\sqrt R)$ by pairing divisors. Rows containing
the evaluation point give zero directly. Narrow linear tents extend the
data continuously, vanish near $\theta_0$ and add arbitrarily little
on later grids. The block norm is $O_R(1/\log n)$.

Choose $c\in A$ and concatenate finite $1/r$-nets in $A$. Starting
from the constant $c$, add a block for each term, subtracting the
earlier blocks' contributions when choosing its coefficient. Choose
the later-row errors summably small to keep the coefficients bounded,
then make each block norm small enough for uniform convergence. The
selected rows give the prescribed sequence exactly. On all other rows
each fixed block tends to zero by pairing alternating samples, and
the tail is uniformly small. Hence the remaining rows converge to $c$.

**Forced limits, §6.** If $\alpha=a/(2s)$ in lowest terms, $x_0$ is a
node at all odd multiples of $s$. For irrational $\alpha$, Lemma 6.2
cites Cassels [1] on p. 8. The review instead obtains reduced fractions
$a/q$ with unbounded $q$ and $|\alpha-a/q|\le1/q^2$ by pigeonholing.
Choose $0<n<q$ with $na\equiv\lfloor q/2\rfloor\bmod q$. Then
$\operatorname{dist}(n\alpha,\mathbb Z+1/2)\le3/(2q)\le3/(2n)$.
Irrationality makes these $n$ unbounded. The nearest angle is within
$O(n^{-2})$ of $\theta_0$. The other weights have total absolute value
$O(\log n/n)$, so reproduction of constants makes the nearest weight
tend to one. In both cases $f(x_0)$ is a subsequential limit for every
$f$.

**Absolute divergence, §1.** The note uses the fixed-point consequence of
[[polynomials/erdos_1943_corrections_two_papers/theorem|Erdős's corrected theorem]]
and the identity $L_n(g(-\,\cdot\,))(x)=L_ng(-x)$, since reflection
permutes the nodes. For odd $q$ and even $a$, the other point has angle
ratio $(q-a)/q$, with both numerator and denominator odd.

**Read status.** Proof verified with the estimates and independent
arguments above. The
[[../wiki/problems/polynomials/E1151/claims/evidence/verify/whole_claim/report|review of 22 December 2026 UTC]]
and its
[[../wiki/problems/polynomials/E1151/claims/evidence/verify/whole_claim/grade|grade]]
include both directions of (b). Cassels was unread. The reviewer proved
the approximation and the fixed-point divergence independently, without
certifying the historical proofs.

## Bears on

- [[../wiki/problems/polynomials/E1151/_index|Problem 1151]].
  An odd numerator and odd denominator give an odd reduced denominator,
  so both cases apply at each point of the Formulation.
