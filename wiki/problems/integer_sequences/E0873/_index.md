---
name: problems/integer_sequences/E0873
title: Problem 873
desc: |
  Asks whether, for every $\epsilon>0$, there is a $k$ such that fewer than
  $X^\epsilon$ blocks of $k$ consecutive terms of an increasing integer sequence
  have least common multiple below $X$.
tags:
- Number theory
status: claimed
claim: proved
created: 2026-09-04T09:17:27Z
updated: 2026-12-21T04:32:30Z
---

# Problem 873

[[problems/integer_sequences/_index|..]]

[[problems/integer_sequences/E0873/claims/_index|claims/]]: The 6 claim pages of Problem 873, one per claimant's result. The
problem's standing derives from them.

***

**Statement.** Let $A=\{a_1<a_2<\cdots\}\subseteq \mathbb{N}$ and let $F(A,X,k)$
count the number of $i$ such that

$$
[a_i,a_{i+1},\ldots,a_{i+k-1}] < X,
$$

where the left-hand side is the least common multiple. Is it true that, for
every $\epsilon >0$, there exists some $k$ such that

$$
F(A,X,k)<X^\epsilon?
$$

**Status.**
[[problems/integer_sequences/E0873/claims/2026_12_12_liu|Peilin Liu]]
claims that for every $\epsilon>0$ a single $k$ works for all strictly
increasing sequences of positive integers and all real $X>0$. The account
[[problems/integer_sequences/E0873/claims/2026_12_15_kahlio|kahlio]]
also claims an affirmative answer, allowing $k$ to depend on $A$.

**Source.** [erdosproblems.com/873](https://www.erdosproblems.com/873), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #873,
https://www.erdosproblems.com/873.

**References.**

- [Er92c] Erdős, P., Some of my forgotten problems in number theory.
  Hardy-Ramanujan J. **15** (1992), 34–50. Library home:
  [[../library/integer_sequences/erdos_1992_my_forgotten_problems_number_theory/_index|erdos_1992_my_forgotten_problems_number_theory]].

**Formalization.** Statement in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/873.lean).
Liu gives a Lean development of the uniform bound and the corresponding
statement with the sequence fixed. Conjectures.io records a Lean proof
claim by kahlio for the latter statement.

## Current assessment

Write $L_{i,k}$ for the least common multiple of the $k$ terms starting
at $a_i$. Liu's
[[../library/number_theory/liu_2026_number_theory_notes/erdos_873_theorem_1|moment estimate]]
claims that for each $s>0$ and all sufficiently large $k$,
$$
\sum_i L_{i,k}^{-s}\le C_s k^{-s/2}.
$$
Taking $s=\epsilon$ and making the right side less than one gives the
strict bound since each counted block contributes more than $X^{-s}$.
The estimate uses a bound for the number of divisors of an integer
in a short interval. Liu derives that bound from OpenAI's unrefereed
work on Vojta's conjecture.

The assessment covers the cited claims, Liu's note and Lean statements
and the Conjectures.io record through 20 December 2026. Neither new proof
was independently verified here. The source of kahlio's proof was not
available in the record.

## Known Results

For three terms, Erdős reports a joint result with Szemerédi,
[[problems/integer_sequences/E0873/claims/1992_01_01_erdos_szemeredi|an upper bound]]
$F(A,X,3)\ll X^{1/3}\log X$ attained in order for one sequence at
arbitrarily large thresholds. No proof appears in [Er92c].
[[problems/integer_sequences/E0873/claims/2026_04_29_nayak|Ritvik Nayak]]
claims exponents below $1/3$ for $k=6$ and $k=11$. Two notes posted by
[[problems/integer_sequences/E0873/claims/2026_04_30_old_bielefelder|old-bielefelder]]
claim the bound for every exponent above $1/4$ for sufficiently large
$X$.

[[problems/integer_sequences/E0873/claims/2026_09_11_kitamura|Kenta Kitamura]]
claims in Lean that every sequence has
$\liminf_{X\to\infty}F(A,X,3)/X^{1/3}\le6$. This would rule out the
suggestion in [Er92c], p. 48, that a single sequence could attain the
order $X^{1/3}\log X$ at every large $X$. The result concerns a variant
and gives no answer for arbitrary exponents.
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/divisors/letendre_2025_divisors_integer_short_interval/_index|letendre_2025_divisors_integer_short_interval]]
- [[../library/divisors/letendre_2025_divisors_integer_short_interval/proposition_1|letendre_2025_divisors_integer_short_interval / proposition_1]]
- [[../library/integer_sequences/kahlio_2026_erdos_problem_873/_index|kahlio_2026_erdos_problem_873]]
- [[../library/integer_sequences/kahlio_2026_erdos_problem_873/erdos_873|kahlio_2026_erdos_problem_873 / erdos_873]]
- [[../library/number_theory/liu_2026_number_theory_notes/_index|liu_2026_number_theory_notes]]
- [[../library/number_theory/liu_2026_number_theory_notes/erdos_873|liu_2026_number_theory_notes / erdos_873]]
- [[../library/number_theory/liu_2026_number_theory_notes/erdos_873_theorem_1|liu_2026_number_theory_notes / erdos_873_theorem_1]]

<!-- END problem library links -->
