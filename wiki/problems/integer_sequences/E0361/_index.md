---
name: problems/integer_sequences/E0361
title: Problem 361
desc: |
  Asks for the size of the largest $A\subseteq\{1,\ldots,\lfloor cn\rfloor\}$
  with no subset summing to $n$, and whether this size depends on $n$ in an
  irregular way.
tags:
- Number theory
status: open
claim: none
created: 2026-09-04T09:17:27Z
updated: 2026-11-26T22:33:12Z
---

# Problem 361

[[problems/integer_sequences/_index|..]]

[[problems/integer_sequences/E0361/claims/_index|claims/]]: The 5 claim pages of Problem 361, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Let $c>0$ and $n$ be some large integer. What is the size of the
largest $A\subseteq \{1,\ldots,\lfloor cn\rfloor\}$ such that $n$ is not a sum
of a subset of $A$? Does this depend on $n$ in an irregular way?

**Formulation.** The source, Erdős and Graham (1980, p. 59), asks how many
integers less than $n/k$, for fixed $k$ and large $n$, can be chosen with $n$
not a sum of a subset of them, and whether this depends on $n$ "in an
irregular way". erdosproblems.com's set $\{1,\ldots,\lfloor cn\rfloor\}$ with
real $c>0$ extends $c=1/k$, up to the endpoint $n/k$. Neither source defines
irregular. This page and its claims read the second question as asking whether
$f_c(n)/n$ fails to converge, the reading Beyer de Ryke's note states as its
interpretation.

**Status.** Open. The erdosproblems.com label was OPEN (page last edited 17
October 2025); its thread was accessed 2026-10-07. Write $f_c(n)$ for the
largest size. Alon's refereed Corollary 2.6 of 1987 gives
$f_{1/2}(n)=(1/6+o(1))n$ along even $n$
([[problems/integer_sequences/E0361/claims/1986_09_08_alon|claim page]]). Four
partial claims of 2026 are pending. The first is a proof claim filed as full by
Principia Math on 23 July 2026, using GPT 5.6 and Opus 4.8, as the proof-claims
tab names them. Its theorem says that $f_c(n)/n$ does not converge for $0<c<1$
and that $f_c(n)=\lfloor cn\rfloor-\lceil n/2\rceil$ for $c\ge1$. Its thread
records, with the claimant's agreement, that it answers the second question and
not the first
([[problems/integer_sequences/E0361/claims/2026_07_23_principia_math|claim
page]]). The second is Beyer de Ryke's note of 25 July 2026 in the same thread.
It gives a proof of the same non-convergence with explicit limits along
arithmetic subsequences
([[problems/integer_sequences/E0361/claims/2026_07_25_beyer_de_ryke|claim
page]]). The third is Principia Math's second result, announced in the thread on
8 August 2026. It is an inverse zero-sum theorem. For $0<c\le1/s$, it gives
$f_c(n)=(c/\operatorname{snd}(s)+o(1))n$ along the multiples $n$ of $s$ not
divisible by the least non-divisor $\operatorname{snd}(s)$ of $s$. Its
representation theorem for $s=2$ and $1/3<c<1/2$ is stated in Lean
([[problems/integer_sequences/E0361/claims/2026_08_08_principia_math|claim
page]]). The fourth is Mateo Matijasevick's arXiv preprint of 12 November 2026,
with a Lean development of part of it. It claims $\limsup f_c(n)/n=c/2$ for
$0<c\le1$ and the limits of $f_c(n)/n$ along the $n$ whose least non-divisor is
a prime power $q$ with $2^{q-2}\min\{c,1-c\}\le1$
([[problems/integer_sequences/E0361/claims/2026_11_12_matijasevick|claim
page]]).

**Source.** [erdosproblems.com/361](https://www.erdosproblems.com/361), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #361,
https://www.erdosproblems.com/361.

**Formalization.** Statement in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/361.lean).

## Current assessment

No independent assessment of proof coverage is recorded. The frontmatter
standing is derived from the five claim pages, one accepted and four pending
partial claims, so the problem is open: the first question, the size of the
largest set, is determined exactly by the claims only for $c\ge1$, and
asymptotically along some arithmetic subsequences of $n$ for $0<c<1$ (Alon's
Corollary 2.6 at $c=1/2$, Beyer de Ryke's limits, Principia Math's second claim
and Matijasevick's limits along the classes of the least non-divisor); no claim
determines $f_c(n)$ for every $n$ when $0<c<1$. Search scope: the
erdosproblems.com page, its discussion thread and its proof-claims tab with the
comments under the claim, the claimant's repository, the note linked in the
thread and the papers these cite. Matijasevick's arXiv preprint and the Lean
repository it cites were read outside that search.

## Known Results

Alon's refereed Corollary 2.6 of 1987
([[problems/integer_sequences/E0361/claims/1986_09_08_alon|claim page]]) gives
the largest subset of $\{1,\ldots,n\}$ with no subset summing to $2n$ as
$(1/3+o(1))n$, that is $f_{1/2}(n)=(1/6+o(1))n$ along even $n$, which settles a
problem of Erdős and Graham. Four pending claims of 2026 follow, none adopted
here: two answer the second question, the third bears on the first, and the
fourth on both. Principia Math's manuscript (23 July 2026; the
[[problems/integer_sequences/E0361/claims/2026_07_23_principia_math|claim
page]]) gives a proof that $f_c(n)/n$ does not converge for every $0<c<1$: along
odd $n$ the even integers give $f_c(n)\ge\lfloor\lfloor cn\rfloor/2\rfloor$,
while along even $n$ Alon's bounded zero-sum theorem forces a bound strictly
below $cn/2$; for $c\ge1$ pairing $x$ with $n-x$ gives
$f_c(n)=\lfloor cn\rfloor-\lceil n/2\rceil$, so $f_c(n)/n\to c-1/2$. Its Lean 4
development states both results and reports the standard axioms, with records in
its tree that disagree about whether Alon's theorem is proved or assumed; it was
neither built nor audited here. Beyer de Ryke's note (25 July 2026; the
[[problems/integer_sequences/E0361/claims/2026_07_25_beyer_de_ryke|claim page]])
gives a proof of the same non-convergence with limits along arithmetic
subsequences depending on the small divisors of $n$, for instance
$F_{3/4}(n)/n\to3/8$ along odd $n$ and $\to1/3$ along even $n$ not divisible by
$3$, arbitrarily many subsequential densities in the fixed-parameter
formulation, and the same exact formula for $c\ge1$; it leaves the exact
behavior for general $c$ and $n$ open. Principia Math's second manuscript (8
August 2026; the
[[problems/integer_sequences/E0361/claims/2026_08_08_principia_math|claim
page]]) gives a proof that for $s\ge1$, $q=\operatorname{snd}(s)$ the least
positive integer not dividing $s$, and $0<x\le1$, every
$A\subseteq\{1,\ldots,\lfloor xT\rfloor\}$ with $|A|>(x/q+\varepsilon)T$ has a
subset summing to $sT$ once $T$ is large, so that $f_c(n)=(c/q+o(1))n$ along
$n=sT$ with $q\nmid n$ for $0<c\le1/s$; its Lean theorem
`basile71_unconditional` states the case $s=2$, $1/3<c<1/2$, neither built nor
audited here. Matijasevick's preprint (12 November 2026; the
[[problems/integer_sequences/E0361/claims/2026_11_12_matijasevick|claim page]])
claims to extend that representation theorem to every $E$ with $2^{q-2}E\le sT$
and to derive $\limsup f_c(n)/n=c/2$ for $0<c\le1$ and, for $0<c<1$, the limit
$\max\{c/q,\,c-1/2+(1-c)/q\}$ along the $n$ with $\operatorname{snd}(n)=q$ for
every prime power $q$ with $2^{q-2}\min\{c,1-c\}\le1$; by these claims
$f_c(n)/n$ converges exactly when $c\ge1$, and at $c=1/2$ its limit points are
$1/6$ and $1/4$. Its Lean development, on Lean v4.31.0, which is within the
range whose kernel could accept a forged proof under the bug disclosed on 2
August 2026, covers the cases $q\in\{2,3\}$ and reuses modules of Principia
Math's development; it was neither built nor audited here. The erdosproblems.com
discussion thread (October 2025) records computed values at $c=3/4$ for
$100\le n\le104$ ($34,37,32,38,35$), the trivial value $(c-1/2)n$ for $c\ge1$,
and candidate extremal constructions from the multiples of the least prime power
not dividing $n$ and from intervals $[n/(k+1),n/k]$, which already show that the
extremal set depends on the arithmetic of $n$. None of the four 2026 claims has
a refereed version, erdosproblems.com acceptance or independent review.

## Research

These author-recorded arguments and source-fit limitations are by Plasma AI.
They do not confer independent verification or resolve the remaining
erdosproblems.com question.

Write $m=\lfloor cn\rfloor\ge n$.
The singleton $n$ is forbidden. Each distinct pair $i,n-i$ below
$n$ contributes at most one member; when $n$ is even the midpoint
$n/2$ is allowed once. Thus at most $\lfloor n/2\rfloor$
members lie below $n$, and at most $m-n$ above:
$$
 f_c(n)\le m-\lceil n/2\rceil.
$$
Equality is attained by
$A=\{\lceil n/2\rceil,\ldots,m\}\setminus\{n\}$.
No singleton equals $n$; two distinct elements below $n$ already
sum to more than $n$; larger elements cannot participate.

This reconstructs the formula in the held pending partial claims, without
adjudicating their other statements or promoting standing. The page interprets
“irregular” as nonconvergence of $f_c(n)/n$; the original wording does not
define it. General $0<c<1$ remains outside this argument.

For $0<c<1$, the missing step is to determine how modular obstructions
and interval constructions compete for every n, beyond stated arithmetic
subsequences. A useful test is to check any claimed general formula at both
parities and when the least nondivisor of n changes. Stop if a proof concerns
only c>=1 or selected arithmetic subsequences, or silently permits repeated
summands.
