---
name: problems/integer_sequences/E0675
title: Problem 675
desc: |
  Asks which sets of integers, such as the sums of two squares, have the
  translation property: for every $n$, some shift $t_n\ge1$ leaves membership of
  each $a\le n$ unchanged.
tags:
- Number theory
status: open
claim: none
created: 2026-09-04T09:17:27Z
updated: 2026-12-21T04:32:30Z
---

# Problem 675

[[problems/integer_sequences/_index|..]]

[[problems/integer_sequences/E0675/claims/_index|claims/]]: The 3 claim pages of Problem 675, one per claimant's result. The
problem's standing derives from them.

***

**Statement.** We say that $A\subset \mathbb{N}$ has the translation property
if, for every $n$, there exists some integer $t_n\geq 1$ such that, for all
$1\leq a\leq n$,

$$
a\in A\quad\textrm{ if and only if }\quad a+t_n\in A.
$$

Does the set of the sums of two squares have the translation property? If we
partition all primes into $P\sqcup Q$, such that each set contains $\gg x/\log
x$ many primes $\leq x$ for all large $x$, then can the set of integers only
divisible by primes from $P$ have the translation property? If $A$ is the set of
squarefree numbers then how fast does the minimal such $t_n$ grow? Is it true
that $t_n>\exp(n^c)$ for some constant $c>0$?

**Status.** The sums of two squares question remains open.
[[problems/integer_sequences/E0675/claims/2026_07_27_price|Price]]
claims an affirmative answer to the prime partition question for any
prescribed proportions, and
[[problems/integer_sequences/E0675/claims/2026_12_02_yu|Yu]]
claims another proof for equal proportions. For squarefree numbers,
[[problems/integer_sequences/E0675/claims/2026_04_18_ho|Ho]]
claims $t_n>\exp(n^c)$ for every $0<c<25/72$ and all large $n$. The
order of growth remains undetermined.

**Source.** [erdosproblems.com/675](https://www.erdosproblems.com/675), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #675,
https://www.erdosproblems.com/675.

**References.**

- [Er79] Erdős, P., Some unconventional problems in number theory. Math.
  Mag. 52 (1979), no. 2, 67--70; item 5, on translation properties, printed
  p. 69, poses the three questions of the statement and states that the
  squarefree numbers, and the integers
  avoiding multiples of pairwise coprime $b_i$ with $\sum1/b_i<\infty$, have
  the property, and that by Brun's method the weaker condition
  $\sum_{b_i<x}1/b_i=o(\log\log x)$ suffices. Library home:
  [[../library/number_theory/erdos_1979_unconventional_problems_number_theory_math_mag/_index|erdos_1979_unconventional_problems_number_theory_math_mag]].

**Formalization.** The
[formal-conjectures file](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/675.lean)
states the three definite questions. Yu's note makes no claim of Lean
verification.

## Current assessment

The prime partition question permits choosing the primes. Price claims
any proportions $\alpha,1-\alpha$ with $0<\alpha<1$. Yu's different
argument for equal proportions adds a set of relative density zero to
the even-indexed primes to include the prime factors of the cofactors
$1+t_n/a$. This preserves membership because $a+t_n=a(1+t_n/a)$.
It gives no construction for the prescribed set of sums of two squares.

The assessment covers the cited claims and Yu's preprint through
20 December 2026. The latter's statement and proof outline were read
without independent verification.

## Known Results

**Sums of two squares.** Yu Leon Liu's note of 9 May 2026, found with
OpenAI's Codex, claims that any such shifts must exceed $\exp(n^c)$
for $c<1/10$ and all large $n$.

**Squarefree numbers.** Erdős [Er79] notes that a sieve gives the
translation property, more generally for integers divisible by no member
of a pairwise coprime set $B$ with $\sum_{b<x}1/b=o(\log\log x)$. Ho's
April note claims that every squarefree shift must be divisible by
$\prod_{p\le n^c}p^2$ for every $0<c<25/72$ and all sufficiently large
$n$. A proposed exponent $3/8$ in the thread on 29 April 2026 was
questioned and lacks a write-up.
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/integer_sequences/yu_2026_translation_property_erdos_problem_675_ii/_index|yu_2026_translation_property_erdos_problem_675_ii]]
- [[../library/number_theory/erdos_1979_unconventional_problems_number_theory_math_mag/_index|erdos_1979_unconventional_problems_number_theory_math_mag]]

<!-- END problem library links -->
