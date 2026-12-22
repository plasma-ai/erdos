---
name: unit_fractions/della_pietra_2026_positive_density_improvement_over_odd_numbers_erdos_problem_327
title: "Della Pietra: A positive-density improvement over the odd numbers in Erdős Problem 327"
desc: |
  Donald Della Pietra constructs sets larger than the odd numbers by
  a positive proportion of the interval with no distinct pair for
  which the sum divides the product. He also recovers Sawin's linear
  bound when the sum must not divide twice the product.
license: unstated
created: 2026-12-22T05:02:36Z
updated: 2026-12-22T05:02:36Z
---

# Della Pietra: A positive-density improvement over the odd numbers in Erdős Problem 327

[[unit_fractions/_index|..]]

[[unit_fractions/della_pietra_2026_positive_density_improvement_over_odd_numbers_erdos_problem_327/corollary_4_3|corollary_4_3]]: For every sufficiently large $N$, a set of at least $cN$ positive
integers up to $N$ avoids $b+d\mid2bd$ for all distinct members,
with absolute $c>0$.

[[unit_fractions/della_pietra_2026_positive_density_improvement_over_odd_numbers_erdos_problem_327/evidence/_index|evidence/]]: The review of the written proof of both density bounds for Problem
327 and the independent check of its five strict parameter inequalities.

[[unit_fractions/della_pietra_2026_positive_density_improvement_over_odd_numbers_erdos_problem_327/theorem_1_1|theorem_1_1]]: A set of integers in $[1,N]$ with no distinct pair whose sum
divides its product can have at least $(1/2+\varepsilon)N$
members for some fixed $\varepsilon>0$ and all large $N$.

[[unit_fractions/della_pietra_2026_positive_density_improvement_over_odd_numbers_erdos_problem_327/theorem_1_2|theorem_1_2]]: For some absolute $\eta>0$ and every sufficiently large $N$ there
are at least $(1+\eta)N$ integers in $[1,2N]$ with no distinct
pair whose sum divides its product.

***

Donald Della Pietra, *A positive-density improvement over the odd
numbers in Erdős Problem 327*. The
[revision of 30 July 2026](https://github.com/donalddellapietra/erdos-327-proof/blob/a7201442f71af90a8e7b930f993c8eec69f685cf/erdos-327-positive-density-della-pietra.pdf)
has 15 pages. The
[first release](https://github.com/donalddellapietra/erdos-327-proof/releases/download/proof-claim-v1/erdos-327-positive-density-della-pietra-v1.pdf)
of 29 July 2026 has 14 pages. Theorem 1.1 is on p. 1 of both.
The revision addresses the lower cutoff in two sums over dyadic
intervals and weakens an estimate on prime factors.

**Digest.** For a fixed $k$ call a finite set of positive integers
$k$-admissible if $a+b\nmid kab$ whenever $a,b$ are distinct members.
Write $f_k(N)$ for the maximum size of such a set in $\{1,\ldots,N\}$.
Della Pietra follows
[[../wiki/problems/unit_fractions/E0327/claims/2026_07_16_sawin|Will Sawin]]
in ordering pairs by the number of prime factors counted with
multiplicity. He imposes separate bounds on that count for the
two members of a pair of opposite parity.

- [[unit_fractions/della_pietra_2026_positive_density_improvement_over_odd_numbers_erdos_problem_327/corollary_4_3|Corollary 4.3]]
  gives a 2-admissible set of size at least $cN$ inside $[N/2,N]$.
- [[unit_fractions/della_pietra_2026_positive_density_improvement_over_odd_numbers_erdos_problem_327/theorem_1_2|Theorem 1.2]]
  doubles its members and keeps enough odd integers to give at least
  $(1+\eta)N$ members of a 1-admissible set up to $2N$.
- [[unit_fractions/della_pietra_2026_positive_density_improvement_over_odd_numbers_erdos_problem_327/theorem_1_1|Theorem 1.1]]
  gives $f_1(N)\ge(1/2+\varepsilon)N$ for every sufficiently large
  integer $N$. All three constants are absolute and positive.

**Sources and credit.** Section 2 uses a mean-value estimate of
de la Bretèche and Tenenbaum. The
[[unit_fractions/della_pietra_2026_positive_density_improvement_over_odd_numbers_erdos_problem_327/evidence/verify/whole_claim/review|review]]
checks its specialization and gives another proof of the estimates
used. Della Pietra credits AI assistance with analysis of data,
searches, proof checks, formalization and proofreading on p. 14.
He takes responsibility for the argument and text.

**License.** No terms were found in the revised manuscript, either
supplemental program or the file list of the
[repository](https://github.com/donalddellapietra/erdos-327-proof/tree/a7201442f71af90a8e7b930f993c8eec69f685cf)
examined on 22 December 2026. No file of this source is held.
The [review record](evidence/verify/whole_claim/_index.md) identifies
the exact sources and the independent calculation.

**Read status.** Proof verified for Corollary 4.3 and Theorems 1.2
and 1.1 in the 30 July revision. The
[[unit_fractions/della_pietra_2026_positive_density_improvement_over_odd_numbers_erdos_problem_327/evidence/verify/whole_claim/grade|independent grade]]
of 22 December 2026 passes both written arguments. In the second
erratum on p. 14 the asserted need to drop a prime factor is
mistaken. The weaker inequality used in the proof remains valid.
The review excludes the first release, the companion on other
multipliers, the Lean proof and any claim about a single infinite set.

**Bears on.**

- [[../wiki/problems/unit_fractions/E0327/_index|Problem 327]].
  The first answer is yes and the second is no.
