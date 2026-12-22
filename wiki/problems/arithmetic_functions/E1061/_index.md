---
name: problems/arithmetic_functions/E1061
title: Problem 1061
desc: |
  Li proves that the number of solutions of $\sigma(a)+\sigma(b)=\sigma(a+b)$
  with $a+b\le x$ grows faster than $x(\log x)^R$ for every fixed $R>0$.
  This rules out a linear asymptotic.
tags:
- Number theory
status: solved
claim: disproved
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T04:46:47Z
---

# Problem 1061

[[problems/arithmetic_functions/_index|..]]

[[problems/arithmetic_functions/E1061/claims/_index|claims/]]: The 1 claim page of Problem 1061, one per claimant's result; the problem's standing derives from them.

***

**Statement.** How many solutions are there to

$$
\sigma(a)+\sigma(b)=\sigma(a+b)
$$

with $a+b\leq x$, where $\sigma$ is the sum of divisors function? Is it $\sim
cx$ for some constant $c>0$?

**Statement (modified).** How many solutions are there to

$$
\sigma(a)+\sigma(b)=\sigma(a+b)
$$

with $a+b\leq x$, where $\sigma$ is the sum of divisors function? Is it
$\sim cx$ for some constant $c>0$, or of higher order?

**Notes.** The first question could ask for the exact order of growth.
Guy [Gu04], B15, p. 105, records Erdős's question as the dichotomy in
the modified Statement. He includes nonprimitive solutions and uses
$a+b<x$. If $S(x)$ counts ordered positive pairs with $a+b\le x$, the
strict count lies between $S(x/2)$ and $S(x)$ for $x>0$. Thus Li's lower
bound gives the same answer for both cutoffs. The formal-conjectures
statement `erdos_1061` asks whether $S(x)\sim cx$ for some $c>0$.

**Status.** No. [[problems/arithmetic_functions/E1061/claims/2026_06_24_li|Eric Li]]
proves that $S(x)/(x(\log x)^R)$ tends to infinity for every fixed $R>0$.
This answers Guy's question in the higher-order direction. The exact
order of growth remains open.

**Source.** [erdosproblems.com/1061](https://www.erdosproblems.com/1061),
accessed 2026-09-04. Cite as: T. F. Bloom, Erdős Problem #1061,
https://www.erdosproblems.com/1061.

**References.**

- [Gu04] Guy, Richard K., Unsolved problems in number theory. Third edition,
  Problem Books in Mathematics, Springer, New York (2004), xviii+437 pp.;
  doi:10.1007/978-0-387-26677-0. Section B15 "Solutions of
  $\sigma(q)+\sigma(r)=\sigma(q+r)$", p. 105, asks how many solutions there
  are with $q+r<x$, whether $cx+o(x)$ or of higher order. Library home:
  [[../library/number_theory/guy_2004_unsolved_problems_number_theory/_index|guy_2004_unsolved_problems_number_theory]].

**Formalization.** Statement in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9d259649abe0b02d7a25f7589b872db679b35e21/FormalConjectures/ErdosProblems/1061.lean)
(`erdos_1061`, tagged `research open` and proved by `sorry` at the pinned
commit; no formal proof is filed there).

## Current assessment

Li starts with $3600(15,31,508)$, three integers with the same value
of $\sigma(n)/n$. His
[[../library/arithmetic_functions/li_2026_resolution_erdos_problem_1061_sum_divisors/theorem_1_3|two-height core theorem]]
produces many coprime pairs $u=15p_1p_2$, $v=31p_3p_4$ with
$u+v=508p_5p_6$ for six distinct primes above 127. The pair $(u,v)$
fails the equation, but $(3600u,3600v)$ satisfies it. A rational family
of planes and a sieve supply the systems of six affine forms whose
simultaneous prime values give these pairs. For this step the proof
uses the two-variable case of Bienvenu's Proposition 2.1 with six forms,
[[problems/arithmetic_functions/E1061/claims/evidence/verify/six_forms/_index|reconstructed separately by Plasma AI]].

Every $g$ coprime to $3600uv(u+v)$ gives a solution $(3600gu,3600gv)$.
The greatest common divisor recovers $3600g$ and hence the ordered pair
$(u,v)$. Counting these multiples over disjoint ranges of $u+v$ gives
[[../library/arithmetic_functions/li_2026_resolution_erdos_problem_1061_sum_divisors/theorem_1_1|Li's bound (9.3)]]
$S(x)\gg_\kappa x(\log x)^{3\kappa-5}$ for every fixed $\kappa>0$.
Choosing $\kappa>(R+5)/3$ proves the limit.

For $m=2^v m_0$ with $m_0$ odd,
$\sigma(2m)-2\sigma(m)=\sigma(m_0)>0$. Thus the
[[../library/arithmetic_functions/li_2026_resolution_erdos_problem_1061_sum_divisors/remark_1_2|unordered count]]
is exactly $S(x)/2$. The bound leaves the number of primitive solutions
and the density of represented sums undetermined.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/arithmetic_functions/li_2026_resolution_erdos_problem_1061_sum_divisors/_index|li_2026_resolution_erdos_problem_1061_sum_divisors]]
- [[../library/arithmetic_functions/li_2026_resolution_erdos_problem_1061_sum_divisors/remark_1_2|li_2026_resolution_erdos_problem_1061_sum_divisors / remark_1_2]]
- [[../library/arithmetic_functions/li_2026_resolution_erdos_problem_1061_sum_divisors/theorem_1_1|li_2026_resolution_erdos_problem_1061_sum_divisors / theorem_1_1]]
- [[../library/arithmetic_functions/li_2026_resolution_erdos_problem_1061_sum_divisors/theorem_1_3|li_2026_resolution_erdos_problem_1061_sum_divisors / theorem_1_3]]
- [[../library/number_theory/guy_2004_unsolved_problems_number_theory/_index|guy_2004_unsolved_problems_number_theory]]

<!-- END problem library links -->
