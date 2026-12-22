---
name: problems/integer_sequences/E0873
title: Problem 873
desc: |
  For each $\epsilon>0$, one block length $k$ works for every strictly
  increasing sequence of positive integers and every real $X>0$. Fewer
  than $X^\epsilon$ blocks of $k$ consecutive terms have least common
  multiple below $X$.
tags:
- Number theory
status: claimed
claim: proved
erdosproblems_label: open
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

**Formulation.** We take $a_1>0$ and require the bound for every
real $X>0$, as in the formal-conjectures statement below.
Allowing $a_1=0$ would give a first block of least common multiple
zero for every $k\ge1$, violating the strict bound at $X=1$. At $X=0$
even an empty count would fail the strict bound.

**Status.** For positive terms and all real $X>0$,
[[problems/integer_sequences/E0873/claims/2026_12_12_liu|Peilin Liu]]
proves the bound with $k$ depending only on $\epsilon$. Erdős
[Er92c, pp. 47–48] says "integers" and leaves the range of $X$ implicit.
If $\mathbb N$ includes zero, the answer depends on whether the bound
must hold for every positive $X$ or only for sufficiently large $X$.

**Source.** [erdosproblems.com/873](https://www.erdosproblems.com/873), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #873,
https://www.erdosproblems.com/873.

**References.**

- [Er92c] Erdős, P., Some of my forgotten problems in number theory.
  Hardy-Ramanujan J. **15** (1992), 34–50. Library home:
  [[../library/integer_sequences/erdos_1992_my_forgotten_problems_number_theory/_index|erdos_1992_my_forgotten_problems_number_theory]].

**Formalization.** The statement in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/80b5e122847483703fb0590189ef3d101a9f1f76/FormalConjectures/ErdosProblems/873.lean)
allows $k$ to depend on $A$. Liu derives this
[[../library/integer_sequences/liu_2026_jsp_000737_lean/erdos_873|fixed-sequence statement]]
from his uniform theorem in Lean. On Conjectures.io the account
[[problems/integer_sequences/E0873/claims/2026_12_15_kahlio|kahlio]]
also claims the fixed-sequence result.

## Current assessment

Write $L_{i,k}$ for the least common multiple of the $k$ terms starting
at $a_i$. In Liu's
[[../library/integer_sequences/liu_2026_jsp_000737_lean/uniform|uniform bound]],
the key observation is that the terms of a block are distinct divisors
of $L_{i,k}$. Put $\delta=\epsilon/4$. By a short-interval divisor bound
that Liu derives from OpenAI's joint radical bound, some $r$ depending
only on $\delta$ satisfies

$$
a_{i+r}>a_i(1+L_{i,k}^{-\delta})\qquad(k>r).
$$

If $L_{i,k}<X$, both terms are below $X$. Thus the increase of
$\log\min(a_i,X)$ over these $r$ steps is at least $X^{-\delta}/2$.
Summing the increases gives at most $r\log X$ by cancellation, so
$F(A,X,k)\le 2rX^\delta\log X$ when $X>k$. Choose $k>r$ large enough
that this is less than $X^\epsilon$ throughout that range. For
$0<X\le k$ no block qualifies, since $L_{i,k}\ge a_{i+k-1}\ge k$.

In a separate note Liu claims the stronger
[[../library/number_theory/liu_2026_number_theory_notes/erdos_873_theorem_1|moment estimate]]
that for each $s>0$ and all sufficiently large $k$, uniformly in $A$,

$$
\sum_i L_{i,k}^{-s}\le C_s k^{-s/2}.
$$

Taking $s=\epsilon$ and making the right side less than one gives the
strict bound since each counted block contributes more than $X^{-s}$.
The Lean proof of the count does not require this moment estimate.

If $a_1=0$, only the first block contains zero. Apply Liu's bound at
$\epsilon/2$ to the positive tail. For the resulting $k$ we have
$F(A,X,k)<1+X^{\epsilon/2}<X^\epsilon$ for all sufficiently large $X$.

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
- [[../library/integer_sequences/liu_2026_jsp_000737_lean/_index|liu_2026_jsp_000737_lean]]
- [[../library/integer_sequences/liu_2026_jsp_000737_lean/erdos_873|liu_2026_jsp_000737_lean / erdos_873]]
- [[../library/integer_sequences/liu_2026_jsp_000737_lean/uniform|liu_2026_jsp_000737_lean / uniform]]
- [[../library/number_theory/liu_2026_number_theory_notes/_index|liu_2026_number_theory_notes]]
- [[../library/number_theory/liu_2026_number_theory_notes/erdos_873|liu_2026_number_theory_notes / erdos_873]]
- [[../library/number_theory/liu_2026_number_theory_notes/erdos_873_theorem_1|liu_2026_number_theory_notes / erdos_873_theorem_1]]

<!-- END problem library links -->
