---
name: problems/arithmetic_functions/E1052
title: Problem 1052
desc: |
  Asks whether there are only finitely many unitary perfect numbers, the
  integers $n$ equal to the sum of their proper divisors $d$ with $(d,n/d)=1$.
tags:
- Number theory
status: open
claim: none
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T05:21:07Z
---

# Problem 1052

[[problems/arithmetic_functions/_index|..]]

[[problems/arithmetic_functions/E1052/claims/_index|claims/]]: The 1 claim page of Problem 1052, one per claimant's result; the problem's
standing derives from them.

***

**Statement.** A unitary divisor of $n$ is $d\mid n$ such that $(d,n/d)=1$. A
number $n\geq 1$ is a unitary perfect number if it is the sum of its unitary
divisors (aside from $n$ itself).

Are there only finitely many unitary perfect numbers?

**Status.** Open. The
[[problems/arithmetic_functions/E1052/claims/2026_01_27_zhou|proposed proof by Ziko Zhou]]
was rejected because the valuation bound in Remark 6.2 of the
[27 January 2026 manuscript](https://doi.org/10.5281/zenodo.18385521)
is false. The [[problems/arithmetic_functions/E1052/claims/evidence/verify/whole_claim/report|written review]]
and [[problems/arithmetic_functions/E1052/claims/evidence/verify/whole_claim/grade|independent confirmation]]
of 22 December 2026 verify the five known examples. Whether those
examples exhaust the solutions, or even whether the set is finite,
remains unresolved.

**Source.** [erdosproblems.com/1052](https://www.erdosproblems.com/1052),
accessed 2026-09-04. Cite as: T. F. Bloom, Erdős Problem #1052,
https://www.erdosproblems.com/1052.

**References.**

- [Gu04] Guy, Richard K., Unsolved problems in number theory. Third edition,
  Problem Books in Mathematics, Springer, New York (2004), xviii+437 pp.;
  doi:10.1007/978-0-387-26677-0. Section B3 "Unitary perfect numbers", p. 84,
  records Subbarao's conjecture of finitely many even unitary perfect numbers,
  the prize offers of Subbarao, Carlitz and Erdős, and the four small examples.
  Library home:
  [[../library/number_theory/guy_2004_unsolved_problems_number_theory/_index|guy_2004_unsolved_problems_number_theory]].

**Formalization.** Statement in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1052.lean).

## Current assessment

Every unitary perfect positive integer is even. For odd $n>1$, the equation
$\sigma^*(n)=\prod_{p^e\parallel n}(p^e+1)=2n$ forces at most one prime-power
factor by its $2$-adic valuation. But one factor would give $p^e+1=2p^e$,
impossible for $p^e>1$; $n=1$ also fails. For

$$
n=2^a\prod_i p_i^{e_i},\qquad p_i\text{ odd},
$$

comparison of $2$-adic valuations yields $\sum_i v_2(p_i^{e_i}+1)=a+1$. The
number of distinct odd prime factors is therefore at most $a+1$.
This estimate alone gives no upper bound on $a$.

For fixed $a$, there are only finitely many possibilities. Fix
the number of odd prime powers and list them in increasing order.
If $\ell>0$ powers remain and their factors $1+1/p_i^{e_i}$ must
have product $T$, then $T>1$. The smallest remaining power $u$
satisfies $T\le(1+1/u)^\ell$. Hence
$u\le1/(T^{1/\ell}-1)$, leaving finitely many choices at each
of finitely many steps. A bound on the possible values of $a$
would therefore suffice for finiteness.

Zhou claims to exclude every $a\ge19$ and to classify the smaller
cases. At $a=19$, the
[[../library/arithmetic_functions/zhou_2026_finiteness_unitary_perfect_numbers/theorem_1|counterexample to the valuation bound]]
gives 15 in place of the asserted maximum of 6. A second test
attains the required 20 but fails the odd part of the equation.
It supplies no new solution. Step H of Section 3 also fails to
justify reducing shared prime factors to the coprime case.
The [[problems/arithmetic_functions/E1052/claims/evidence/verify/whole_claim/report|review]]
checks each proposed range and finds no uniform bound on $a$.
It concerns Zhou's English manuscript only. The separate reading
of Maciejewski's work covered Proposition 1 in version 2 and the
abstract of version 3.

## Known Results

The finite box in
[[../library/arithmetic_functions/maciejewski_2026_bounded_box_reductions_subbarao_warren_problem/_index|Maciejewski's preprint]]
does not cover all parameters. The argument in Proposition 1 of version 2
uses a divisibility that fails for $p=7$ and $e=1$, since $3\mid7-1$
but $3\nmid7^1+1$.
Maciejewski's [version 3 abstract](https://doi.org/10.5281/zenodo.24543262)
acknowledges the gap and treats the 3-Higgs hypothesis as open.
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/arithmetic_functions/maciejewski_2026_bounded_box_reductions_subbarao_warren_problem/_index|maciejewski_2026_bounded_box_reductions_subbarao_warren_problem]]
- [[../library/arithmetic_functions/zhou_2026_finiteness_unitary_perfect_numbers/_index|zhou_2026_finiteness_unitary_perfect_numbers]]
- [[../library/arithmetic_functions/zhou_2026_finiteness_unitary_perfect_numbers/theorem_1|zhou_2026_finiteness_unitary_perfect_numbers / theorem_1]]
- [[../library/number_theory/guy_2004_unsolved_problems_number_theory/_index|guy_2004_unsolved_problems_number_theory]]

<!-- END problem library links -->
