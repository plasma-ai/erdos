---
name: unit_fractions/della_pietra_2026_positive_density_improvement_over_odd_numbers_erdos_problem_327/theorem_1_2
title: "Theorem 1.2 on the even endpoint"
desc: |
  For some absolute $\eta>0$ and every sufficiently large $N$ there
  are at least $(1+\eta)N$ integers in $[1,2N]$ with no distinct
  pair whose sum divides its product.
created: 2026-12-22T05:02:36Z
updated: 2026-12-22T05:02:36Z
---

***

**Source.** [[unit_fractions/della_pietra_2026_positive_density_improvement_over_odd_numbers_erdos_problem_327/_index|Donald Della Pietra]],
[revision of 30 July 2026](https://github.com/donalddellapietra/erdos-327-proof/blob/a7201442f71af90a8e7b930f993c8eec69f685cf/erdos-327-positive-density-della-pietra.pdf),
Theorem 1.2, p. 2, proved in §7, pp. 11–13.

## Statement

There exists an absolute $\eta>0$ such that for every sufficiently
large integer $N$ there is a set $A\subseteq\{1,\ldots,2N\}$ of
size at least $(1+\eta)N$ with $a+b\nmid ab$ for all distinct
members $a,b$.

## Proof sketch

Use the construction of
[[unit_fractions/della_pietra_2026_positive_density_improvement_over_odd_numbers_erdos_problem_327/corollary_4_3|Corollary 4.3]]
with a sufficiently large fixed $L>6$ and
$\rho=\prod_{p<L}(1-1/p)$. The set $B\subseteq[N/2,N]$ has at
least $N\rho/8$ members and no distinct $b,d$ with $b+d\mid2bd$.
Thus no two members of $2B$ violate the condition. No two odds
violate it either, by parity.

For odd $a\le2N$ and $b\in B$, the conflict $a+2b\mid2ab$ is
equivalent to $a+2b\mid ab$. Put $g=\gcd(a,b)$, $w=a/g$,
$u=b/g$ and $x=2u+w$. Since $x$ is coprime to $uw$, this is
equivalent to $x\mid g$. Hence $a=twx$, $b=tux$ for a unique
positive integer $t$. The case $u=1$ would give $3\le x\le6$
by $a/b\le4$, impossible since $x$ divides $b$ and no prime
below $L$ divides $b$. Thus $u\ge L$. Also $w<x$, so no prime
divisor of $w$ can exceed $x$. Equality suffices in (14) on p. 9,
despite the second erratum on p. 14. The weaker inequality there
only costs a fixed factor.

Bound the number of prime factors separately for $a$ and $b$,
with the same lower cutoff $L$. Proposition 5.2 counts mixed
pairs even against the larger set before the deletions in §4.
With the parameters of (21), choose the offset for $b$ first,
then $L$ large with the odd offset $\lceil c\log\log L\rceil$,
then $N$ large. At most $N\rho/32$ of the $N$ odds exceed their
prime-factor bound. Removing every remaining odd member of a
mixed conflict costs at most another $N\rho/32$. Together with
$2B$ this leaves at least $(1+\rho/16)N$ members.

**Dependencies.** The proof needs the location and prime factors
of $B$ in addition to its size. For $U,V,2U+V$ in (19), the
review checks the box and weight hypotheses of
[[unit_fractions/breteche_tenenbaum_2024_mean_values_arithmetic_functions_application_sums_powers/theorem_3_1|de la Bretèche and Tenenbaum's Theorem 3.1]]
in arXiv:2403.19320v6. Claims checked for that theorem. A separate
sieve argument gives the required estimate directly. The
[exact calculation](evidence/verify/whole_claim/util/check_parameters.py)
checks all five strict margins in Table 1.

**Read status.** Proof verified for Theorem 1.2 of the 30 July
revision. The [[unit_fractions/della_pietra_2026_positive_density_improvement_over_odd_numbers_erdos_problem_327/evidence/verify/whole_claim/review|review]]
and [[unit_fractions/della_pietra_2026_positive_density_improvement_over_odd_numbers_erdos_problem_327/evidence/verify/whole_claim/grade|grade]]
of 22 December 2026 check the order of the limits, both errata
and the strict parameter inequalities.

**Bears on.**

- [[../wiki/problems/unit_fractions/E0327/_index|Problem 327]].
  The even endpoints give the first answer for all large endpoints
  by [[unit_fractions/della_pietra_2026_positive_density_improvement_over_odd_numbers_erdos_problem_327/theorem_1_1|Theorem 1.1]].
