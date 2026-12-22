---
name: unit_fractions/della_pietra_2026_positive_density_improvement_over_odd_numbers_erdos_problem_327/corollary_4_3
title: "Corollary 4.3 on sets with no pair whose sum divides twice its product"
desc: |
  For every sufficiently large $N$, a set of at least $cN$ positive
  integers up to $N$ avoids $b+d\mid2bd$ for all distinct members,
  with absolute $c>0$.
created: 2026-12-22T05:02:36Z
updated: 2026-12-22T05:02:36Z
---

***

**Source.** [[unit_fractions/della_pietra_2026_positive_density_improvement_over_odd_numbers_erdos_problem_327/_index|Donald Della Pietra]],
[revision of 30 July 2026](https://github.com/donalddellapietra/erdos-327-proof/blob/a7201442f71af90a8e7b930f993c8eec69f685cf/erdos-327-positive-density-della-pietra.pdf),
Corollary 4.3, p. 8. The construction is in §4, ending on p. 7.

## Statement

There are an absolute $c>0$ and an integer $N_0$ such that for
every integer $N\ge N_0$ some $B\subseteq\{1,\ldots,N\}$ satisfies
$|B|\ge cN$ and $b+d\nmid 2bd$ for every two distinct $b,d\in B$.
Thus $f_2(N)\ge cN$. The proof places $B$ inside $[N/2,N]$.

## Proof sketch

Let $L>2$ and $\rho=\prod_{p<L}(1-1/p)$ over primes $p$. Keep
integers in $[N/2,N]$ with no prime divisor below $L$. At every
$x\ge L$, require the number of prime factors in $[L,x]$, counted
with multiplicity, to be at most
$A\log(\log x/\log L)+K$, where $1<A<3/(2\log4)$.
Lemma 3.1 and the count by inclusion-exclusion give at least
$N\rho/4$ integers once $K$ is fixed sufficiently large, then
$L$ fixed and $N$ sufficiently large.

Let $\Omega$ count all prime factors with multiplicity. Delete $b$
if some positive $d\le N$ distinct from $b$ satisfies
$b+d\mid2bd$ and $\Omega(d)\le\Omega(b)$. This ordering comes
from Sawin. A forbidden pair among survivors would have lost at
least one member, even in a tie.

For a witness put $b=gu$, $d=gv$, $(u,v)=1$. Then $u+v\mid2g$.
If $u=1$, the ordering gives $v=1$, so $b=d$. Thus $u\ge L$
before enlarging the ranges for the upper bound. Proposition 4.2
sums the resulting weights in blocks $L2^j\le u<L2^{j+1}$.
One term becomes at most $N\rho/16$ by choosing $L$ large.
The other, including the blocks with $2N/(u(u+v))$ close to one,
is at most $N\rho/16$ for large $N$ at fixed $L$.
The survivors number at least $N\rho/8$.

**Dependencies.** The review proves the one-variable estimate of
Proposition 2.1 directly. For the forms $U,V,U+V$ in (11) it checks
the hypotheses of
[[unit_fractions/breteche_tenenbaum_2024_mean_values_arithmetic_functions_application_sums_powers/theorem_3_1|de la Bretèche and Tenenbaum's Theorem 3.1]]
in arXiv:2403.19320v6 and gives a direct sieve proof of the bound.
Claims checked for the external theorem. The result does not require
the proof in Sawin's preprint.

**Read status.** Proof verified for Corollary 4.3 in the 30 July
revision. The
[[unit_fractions/della_pietra_2026_positive_density_improvement_over_odd_numbers_erdos_problem_327/evidence/verify/whole_claim/review|review]]
and [[unit_fractions/della_pietra_2026_positive_density_improvement_over_odd_numbers_erdos_problem_327/evidence/verify/whole_claim/grade|grade]]
of 22 December 2026 include the location of the survivors needed in
[[unit_fractions/della_pietra_2026_positive_density_improvement_over_odd_numbers_erdos_problem_327/theorem_1_2|Theorem 1.2]].

**Bears on.**

- [[../wiki/problems/unit_fractions/E0327/_index|Problem 327]].
  The second answer is no. A separate finite set for each large
  $N$ suffices to disprove the proposed $o(N)$ bound.
