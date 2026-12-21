---
name: problems/arithmetic_functions/E0679
title: Problem 679
desc: |
  Asks whether, for fixed $\epsilon>0$, infinitely many $n$ have
  $\omega(n-k)<(1+\epsilon)\log k/\log\log k$ for all large $k<n$, where
  $\omega$ counts distinct prime factors.
tags:
- Number theory
status: open
claim: none
parts: [epsilon_version, stronger_version]
created: 2026-09-04T09:17:27Z
updated: 2026-12-20T02:38:19Z
---

# Problem 679

[[problems/arithmetic_functions/_index|..]]

[[problems/arithmetic_functions/E0679/claims/_index|claims/]]: The 2 claim pages of Problem 679, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Let $\epsilon>0$ and $\omega(n)$ count the number of distinct
prime factors of $n$. Are there infinitely many values of $n$ such that

$$
\omega(n-k) < (1+\epsilon)\frac{\log k}{\log\log k}
$$

for all $k<n$ which are sufficiently large depending on $\epsilon$ only?

Can one show the stronger version with

$$
\omega(n-k) < \frac{\log k}{\log\log k}+O(1)
$$

is false?

**Status.** The first question remains open.
[[problems/arithmetic_functions/E0679/claims/2026_04_16_lau|Lau]]
claims a conditional negative answer for sufficiently small $\epsilon$.
[[problems/arithmetic_functions/E0679/claims/2026_01_11_dottedcalculator|DottedCalculator]]
claims a disproof of the additive strengthening by a primorial argument.

**Source.** [erdosproblems.com/679](https://www.erdosproblems.com/679), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #679,
https://www.erdosproblems.com/679.

**References.**

- [La26] [[../library/arithmetic_functions/lau_2026_number_prime_factors_consecutive_integers/_index|C. F. Lau, On the number of prime factors of consecutive integers]].
  arXiv:2604.15042 (2026).

**Formalization.**
[Formal Conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/679.lean)
states both parts with `sorry` and links
[[../library/arithmetic_functions/aitobit_2026_additive_strengthening_erdos_problem_679/additive_refutation|AItoBit's unconditional Lean theorem]]
for the second (read 2026-12-20). An earlier formalization linked on
DottedCalculator's page assumes the prime number theorem's asymptotic for
the $n$th prime.

## Current assessment

**The questions (erdosproblems.com formulation accessed 2026-09-04; page last
edited 17 April 2026).** The statement above, two questions about the integers
$n$ whose predecessors $n-k$ all have few distinct prime factors. The first asks
whether, for each $\epsilon>0$, infinitely many $n$ have
$\omega(n-k)<(1+\epsilon)\log k/\log\log k$ for all $k<n$ large in terms of
$\epsilon$; the second asks whether the version with $\log k/\log\log k+O(1)$
in place of the factor $1+\epsilon$ is false. The erdosproblems.com label was
OPEN. The remarks add that the analogous questions can be asked for $\Omega$,
with $\log k/\log 2$ in place of $\log k/\log\log k$.

**The second question.** DottedCalculator claims that for every real $C$
and every fixed cutoff $K$, each sufficiently large $n$ admits some
$K<k<n$ with $\omega(n-k)\ge\log k/\log\log k+C$. The erdosproblems.com
remarks give the sharper form with $c\log k/(\log\log k)^2$ in place of $C$.
AItoBit's Lean statement has the constant error term.

**The first question.** Lau [La26], Theorem 1.3, states that for some
constant $C$ infinitely many $n$ have $\omega(n-k)\le\Omega(n-k)\le C\log k$
for all $1<k<n$, within a factor $\log\log k$ of the bound asked for, and
conjectures that the $C\log k$ bound is sharp up to a constant, which would
give the answer no; Theorem 7.3 of [La26] claims the answer no for every
$\epsilon$ below some $\delta>0$ under a conjecture on short intervals
containing integers with many prime factors, the conditional claim on
[[problems/arithmetic_functions/E0679/claims/2026_04_16_lau|Lau's claim page]].
Neither result settles an instance of the question.

**Search scope.** The erdosproblems.com page, forum and proof-claims tab,
the first two arXiv versions of [La26], the Lean statements and the
Palomar listing were consulted. Neither development was built here.
No literature database was searched.

## Prime-factor and interval interface

Let $M_r$ be the product of the first $r$ primes. For any $n>2M_r$, choose
$k\in[M_r,2M_r)$ congruent to $n$ modulo $M_r$. Then $\omega(n-k)\ge r$. The
prime number theorem gives

$$
r-\frac{\log(2M_r)}{\log\log(2M_r)}\sim\frac r{\log r}\longrightarrow\infty.
$$

Thus no fixed additive constant works beyond a fixed offset cutoff: choose $r$
large first, then every $n>2M_r$ has such a violating offset. The relative gain
is only $1+o(1)$, so this does not refute the factor $1+\epsilon$ question.
This reconstructs the recorded primorial obstruction. The fixed multiplicative
gain in
[[../library/arithmetic_functions/lau_2026_number_prime_factors_consecutive_integers/_index|Lau's
Theorem 7.3]] remains conditional on its uniform short-interval hypothesis. The
source's conditional argument was read; its conjecture is not proved by the
primorial construction.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/arithmetic_functions/aitobit_2026_additive_strengthening_erdos_problem_679/_index|aitobit_2026_additive_strengthening_erdos_problem_679]]
- [[../library/arithmetic_functions/aitobit_2026_additive_strengthening_erdos_problem_679/additive_refutation|aitobit_2026_additive_strengthening_erdos_problem_679 / additive_refutation]]
- [[../library/arithmetic_functions/lau_2026_number_prime_factors_consecutive_integers/_index|lau_2026_number_prime_factors_consecutive_integers]]

<!-- END problem library links -->
