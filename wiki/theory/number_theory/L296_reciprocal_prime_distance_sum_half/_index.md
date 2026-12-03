---
name: theory/number_theory/L296_reciprocal_prime_distance_sum_half
title: The sum of 1/(n - p) over primes p < n is at least 1/2 - o(1)
desc: |
  For every large n, the sum of 1/(n - p) over the primes p < n is at least
  1/2 - O(log log n / log n), so its limit inferior is at least 1/2, from
  the prime number theorem in intervals of length sqrt(n) (log n)^3, which
  the Riemann hypothesis, a theorem, gives.
tags: []
sources:
- problems/primes/E0950
id: L296
statement: |
  For an integer n >= 2 let f(n) be the sum of 1/(n - p) over the primes
  p < n. There are absolute constants C and n_0 such that
  f(n) >= 1/2 - C log log n / log n for every integer n >= n_0, with natural
  logarithms. Consequently liminf_{n -> infinity} f(n) >= 1/2.
status: proved
tier: 1
depends_on: []
created: 2026-11-25T12:00:41Z
updated: 2026-11-26T22:04:14Z
---

# The sum of 1/(n - p) over primes p < n is at least 1/2 - o(1)

[[theory/number_theory/_index|..]]

[[theory/number_theory/L296_reciprocal_prime_distance_sum_half/_proof|_proof]]: Schoenfeld's bound, with the Riemann hypothesis a theorem, counts the primes
below n at distances from sqrt(n) (log n)^3 to n/2; partial summation turns
the counts into f(n) > 1/2 - 4 log log n / log n for every n >= e^20.

[[theory/number_theory/L296_reciprocal_prime_distance_sum_half/evidence/_index|evidence/]]: The whole-claim review record of L296, with the assignment and the frozen
extraction the review read; the proof is analytic and has no executable
checker.

***

## Statement

For an integer $n\ge2$ let $f(n)=\sum_{p<n}\frac1{n-p}$, the sum over primes.
There are absolute constants $C$ and $n_0$ such that

$$
f(n)\ge\frac12-C\,\frac{\log\log n}{\log n}\qquad(n\ge n_0),
$$

with natural logarithms. Consequently $\liminf_{n\to\infty}f(n)\ge1/2$, a
lower bound for the quantity that the first question of
[[problems/primes/E0950/_index|Problem 950]] asks to equal $1$; the claim does
not decide that question, the question on $\limsup f(n)$, or whether
$f(n)=o(\log\log n)$.

## Significance

Problem 950 asks whether $\liminf f(n)=1$, whether $\limsup f(n)=\infty$,
and whether $f(n)=o(\log\log n)$. The
[[research/covering_prime_interfaces/prime_pattern_uniformity|summation-by-parts identity]]
linked from the problem page writes $f(n)$ through the numbers of primes
$p<n$ with $n-p\le t$, with weight $1/(t(t+1))$ on the count for $t$, so the
primes nearest to $n$ carry the largest weights. Erdős
([[../library/integer_sequences/erdos_1977_problems_results_combinatorial_number_theory_iii/_index|Er77c]],
p. 63) notes that Hoheisel's theorem
$\pi(n+n^\alpha)-\pi(n)>cn^\alpha/\log n$ gives $\liminf f(n)>0$
(erdosproblems.com repeats the remark), so the limit inferior is positive
without any hypothesis. This claim makes the same deduction, by partial
summation, with von Koch's bound in Schoenfeld's explicit form in place of
Hoheisel's theorem.

The same partial summation, (3.1) of the [proof](_proof.md) taken from
$n^{\theta+\varepsilon}$ to $n/2$, run with the unconditional prime number
theorem in the intervals of length $x^{\theta+\varepsilon}$, already gives
$\liminf f(n)\ge1-\theta$: $5/12$ from Huxley's $\theta=7/12$ (Invent. Math.
15 (1972), 164--170), and $13/30$ from Guth and Maynard's $\theta=17/30$
(arXiv:2405.20552v2, Corollary 1.3, which credits the earlier exponent $7/12$
to Huxley). This baseline is the page's own observation, not a statement
found in print, and it was not reviewed. What this claim adds is the constant
$1/2$ in place of $13/30$.

The constant comes from
[[../library/primes/schoenfeld_1976_sharper_bounds_chebyshev_functions_ii/corollary_1|Schoenfeld's Corollary 1, the claim's one literature input]]:
von Koch's bound $\pi(x)=\operatorname{li}(x)+O(\sqrt x\log x)$ in explicit
form, which Schoenfeld proved under the Riemann hypothesis (p. 339). The
Riemann hypothesis is a theorem
([[../library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/riemann_hypothesis|the
Lean proof of the Riemann hypothesis]]). The bound gives the prime number
theorem in the intervals below $n$ of length at least $\sqrt n(\log n)^3$, and
the primes at distances from $\sqrt n(\log n)^3$ to $n/2$ contribute at least
$1/2-O(\log\log n/\log n)$ to $f(n)$.

The constant $1/2$ is the limit of this route. The bound's error term is of
order $\sqrt n\log n$, so it counts primes only in intervals somewhat longer
than $\sqrt n$, and at the density $1/\log n$ that it gives, the distances
from $\sqrt n$ to $n$ contribute about $\log(n/\sqrt n)/\log n=1/2$. Raising the
constant to $1$, and the questions on $\limsup f(n)$ and on
$f(n)=o(\log\log n)$, depend on the primes nearer to $n$, which the bound
does not count.

A search of 2026-11-25 for the statement covered the corpus's own library and
the problem's source, the cached erdosproblems.com page and thread of the
problem, arXiv, the formal-conjectures files, the community database and
public repositories of AI-assisted work; it did not cover MathSciNet, zbMATH,
books or the survey literature. It found Erdős's remark above, and it found
no explicit constant below $\liminf f(n)$, under the Riemann hypothesis or
without. This page makes no claim of priority.

## Proof outline

The [proof](_proof.md) by Plasma AI counts, by Schoenfeld's Corollary 1, the
primes $p<n$ with $n-p\le h$ for $\sqrt n(\log n)^3\le h\le n/2$: the count
is $h/\log n$ up to a factor $1+O(1/\log n)$ and an error below
$\sqrt n\log n/(4\pi)$. The corollary's hypothesis, the Riemann hypothesis,
is the Lean theorem `riemannHypothesis`. Partial summation over the primes
with $\sqrt n(\log n)^3<n-p\le n/2$ turns these counts into the lower bound
$\log\bigl(n/(2\sqrt n(\log n)^3)\bigr)/\log n-O(1/\log n)
=1/2-O(\log\log n/\log n)$ for their part of $f(n)$, and every other term
of $f(n)$ is positive. The proof takes $C=4$ and every $n\ge e^{20}$.

## How to verify

Read the [proof](_proof.md): the input, its locator and the discharge of its
hypothesis (Section 1), the prime counts in backward intervals (Section 2),
the partial summation (Section 3), and the bound with its explicit constants
(Section 4). No computation is involved: every numerical inequality is
checked by hand on the page.

## Current standing

Tier 1: a whole-claim review of 2026-11-25 by a fresh-context reviewer charged
to refute it examined the card's statement and Statement section and the
[proof](_proof.md), as they stood at 2026-11-25T13:23:02Z and read through a
frozen extraction, and reported **refutation-failed**; a distinct
fresh-context grader graded the report PASS on 2026-11-25
([grade](evidence/verify/whole_statement/grade.md);
[record](evidence/verify/whole_statement/_index.md)). Reviewer and grader are
each a fresh-context instance of Claude Opus 5.5, and the preparer of the
review's assignment is a third, distinct one; the grade rules the reviewer's
disclosed sightings immaterial and upholds its independence. The current
statement, its `statement:` field and the proof are the reviewed text; the
description differs from the reviewed text in naming the Riemann hypothesis.
The review found no error in the proof, which gives the explicit form $C=4$
and $n_0=\lceil e^{20}\rceil$, and one wording nit, which needs no
correction: the Statement section counts three questions of Problem 950 where
the problem page writes two sentences, the first a conjunction. The explicit
bound $\frac12-4\log\log n/\log n$ is negative, and so says nothing, until
$\log n>26.09$, that is $n>2.15\cdot10^{11}$; the threshold $e^{20}$ only
makes the proof's steps valid. The claim has no Lean proof.

The proof's one literature premise is Schoenfeld's Corollary 1, which
Schoenfeld proved under the Riemann hypothesis; its library page records it
as claims checked on the page image of p. 339, its proof not checked. The
reviewed proof takes the corollary from the restatements of Axler's refereed
paper and of Chahal et al., as the proof page says, and the review read the
premise page when it took the statement from them; the grade also checked the
consumed inequality at statement level in Büthe's Theorem 2 and in Axler's
journal copy. The corollary as printed, read on p. 339, agrees with the
restatements in everything the proof uses: the strict inequality with the
constant $1/(8\pi)$ for every real $x\ge2657$, under the Riemann hypothesis.
The proof uses only differences of $\operatorname{li}$ and values of $\pi$ at
half-integers, so the definitions that the print leaves to its first part do
not enter. The corollary's hypothesis, the Riemann hypothesis, is discharged
by the Lean theorem linked above, which the library accepts on public
verification records under the named exception of `docs/anatomy.md` "Tiers";
its statement was checked and its proof was not. Neither premise's proof was
checked. The proof also uses classical partial summation. Nothing remains
open inside the statement.

**Dependency roles.** None: the claim declares no dependency, and its proof
cites no other native claim.
