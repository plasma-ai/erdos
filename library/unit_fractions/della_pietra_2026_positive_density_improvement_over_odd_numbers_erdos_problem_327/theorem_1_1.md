---
name: unit_fractions/della_pietra_2026_positive_density_improvement_over_odd_numbers_erdos_problem_327/theorem_1_1
title: "Theorem 1.1 on beating the odd numbers"
desc: |
  A set of integers in $[1,N]$ with no distinct pair whose sum
  divides its product can have at least $(1/2+\varepsilon)N$
  members for some fixed $\varepsilon>0$ and all large $N$.
created: 2026-12-22T05:02:36Z
updated: 2026-12-22T05:02:36Z
---

***

**Source.** [[unit_fractions/della_pietra_2026_positive_density_improvement_over_odd_numbers_erdos_problem_327/_index|Donald Della Pietra]],
[revision of 30 July 2026](https://github.com/donalddellapietra/erdos-327-proof/blob/a7201442f71af90a8e7b930f993c8eec69f685cf/erdos-327-positive-density-della-pietra.pdf),
Theorem 1.1 on p. 1, with the deduction on pp. 2 and 13.

## Statement

There are absolute constants $\varepsilon>0$ and $N_0$ such that
for every integer $N\ge N_0$ some $A\subseteq\{1,\ldots,N\}$
has $|A|\ge(1/2+\varepsilon)N$ and $a+b\nmid ab$ whenever
$a,b\in A$ are distinct. In particular $f_1(N)\ge(1/2+\varepsilon)N$.

## Proof

Apply [[unit_fractions/della_pietra_2026_positive_density_improvement_over_odd_numbers_erdos_problem_327/theorem_1_2|Theorem 1.2]]
at $\lfloor N/2\rfloor$. Its set lies in $[1,N]$ and has size at
least

$$
(1+\eta)\lfloor N/2\rfloor
\ge (1+\eta)(N-1)/2 \ge (1/2+\eta/4)N
$$

once $N\ge2(1+\eta)/\eta$ and the theorem applies. This gives
$\varepsilon=\eta/4$. Since there are $\lceil N/2\rceil$ odds,
the gain is at least $\eta N/4-1/2$, hence at least $\eta N/8$
for every sufficiently large $N$.

**Read status.** Proof verified for Theorem 1.1 in the 30 July
revision. The [[unit_fractions/della_pietra_2026_positive_density_improvement_over_odd_numbers_erdos_problem_327/evidence/verify/whole_claim/review|review]]
and [[unit_fractions/della_pietra_2026_positive_density_improvement_over_odd_numbers_erdos_problem_327/evidence/verify/whole_claim/grade|grade]]
of 22 December 2026 check the deduction for both parities of $N$.

**Bears on.**

- [[../wiki/problems/unit_fractions/E0327/_index|Problem 327]].
  This answers the first question yes. The comparison concerns
  the number of members. The set need not contain all odd integers.
