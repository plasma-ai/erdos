---
name: problems/integer_sequences/E0361
title: Problem 361
desc: |
  Asks for the size of the largest $A\subseteq\{1,\ldots,\lfloor cn\rfloor\}$
  with no subset summing to $n$, and whether this size depends on $n$ in an
  irregular way.
tags:
- Number theory
status: solved
claim: answered
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T06:16:18Z
---

# Problem 361

[[problems/integer_sequences/_index|..]]

[[problems/integer_sequences/E0361/claims/_index|claims/]]: The 16 claim pages of Problem 361, one per claimant's result; the problem's standing derives from them.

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

**Status.** Solved: an accepted full claim, on
[[problems/integer_sequences/E0361/claims/2026_12_18_plasma_ai|Plasma AI's page]],
proves in Lean an eventual exact count at every fixed real $c>0$, a
square-root correction with bounded remaining error, and that
$f_c(n)/n$ fails to converge precisely for $0<c<1$, where $f_c(n)$ is
the maximum in the Statement. The count supplies no general numerical
threshold below one. It is accepted on this corpus's rebuild,
Comparator check and kernel replay of the formalization and a graded
statement review, as the claim page states. Alon's Corollary 2.6 gives
the leading term at $c=1/2$ along even targets. An accepted partial
claim by Zhuang, Li, Cai and Yang proves in Lean the leading term at
every fixed real $c>0$. It is accepted on this corpus's rebuild,
Comparator check and kernel replay and a graded statement review.
Principia Math, Beyer de Ryke and Matijasevick claim the nonconvergence
precisely for $0<c<1$. Cinna Davis's project claims exact counts at
reciprocal cutoffs. Bloom's catalog listed it as open on 6 October 2026.
Its page, last edited 12 December 2026, records Principia Math's claim.

**Source.** [erdosproblems.com/361](https://www.erdosproblems.com/361), accessed
2026-12-17. Cite as: T. F. Bloom, Erdős Problem #361,
https://www.erdosproblems.com/361.

**Formalization.** Statement in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/361.lean).

## Current assessment

The Statement asks for the size for large $n$. It does not ask how
large $n$ must be. This page therefore counts an exact formula valid
for all sufficiently large $n$ at each fixed $c>0$ as an answer to the
size question. Plasma AI's accepted claim gives such a formula and also
a separate finite search. Its formula applies from $n=1$ for $c\ge1$ and supplies
no general numerical threshold below one.

The sources do not define “irregular”. Beyer de Ryke takes it to mean
failure of convergence after division by $n$. Principia Math's filing
also takes nonconvergence to answer the second question. Cambie's
[post](https://www.erdosproblems.com/forum/thread/361#post-964)
explicitly allows periodic irregularity. These readings agree here.
For $0<c<1$ the claimed leading coefficient takes different values
on different arithmetic progressions. For $c\ge1$ it is constant.
Thus the claimed behavior below one is periodic variation in the
leading term. It does not imply a lack of arithmetic structure.

The search on 17 December 2026 covered this library, the problem's cited
sources, Bloom's page, its discussion and proof claims, the public
erdosproblems.ai discussion, the community database, Formal Conjectures,
arXiv, Zenodo, public GitHub projects and the associated Palomar
records. Searches used the problem number, titles, citations and
announcements. They did not cover subscription databases, unpublished
work or all papers under other names. The search found the earlier
results below and no earlier eventual exact count at every fixed real
cutoff.

## Known Results

Alon's refereed Corollary 2.6 of 1987
([[problems/integer_sequences/E0361/claims/1986_09_08_alon|claim page]]) gives
the largest subset of $\{1,\ldots,n\}$ with no subset summing to $2n$ as
$(1/3+o(1))n$, that is $f_{1/2}(n)=(1/6+o(1))n$ along even $n$, which settles a
problem of Erdős and Graham.

In [the discussion](https://www.erdosproblems.com/forum/thread/361#post-962)
on 9 October 2025, Adenwalla proposed taking multiples of the smallest
prime not dividing $n$, and intervals between reciprocal cutoffs. For the
interval construction one can exclude the upper endpoint $n/k$. Then
$k$ or fewer terms sum to less than $n$, and $k+1$ distinct terms from
$[n/(k+1),n/k)$ already sum to more. On the same day
[[problems/integer_sequences/E0361/claims/2025_10_09_cambie|Stijn Cambie]]
gave the pairing argument for $c\ge1$, proposed using the smallest
prime power not dividing $n$ and gave a construction modulo three.
His post of 17 October gives an example modulo five and reports the
counts $34,37,32,38,35$ at $c=3/4$ for $100\le n\le104$. It also
suggests adding a short initial interval to the large elements for a
gain of order $\sqrt n$.

Principia Math's manuscript (23 July 2026, the
[[problems/integer_sequences/E0361/claims/2026_07_23_principia_math|claim
page]]) claims that $f_c(n)/n$ does not converge for $0<c<1$. Along
odd $n$ the even integers give $f_c(n)\ge\lfloor\lfloor cn\rfloor/2\rfloor$,
while along even $n$ Alon's bounded zero-sum theorem forces a bound strictly
below $cn/2$. For $c\ge1$ pairing $x$ with $n-x$ gives
$f_c(n)=\lfloor cn\rfloor-\lceil n/2\rceil$, so $f_c(n)/n\to c-1/2$. Its Lean 4
development states both results and reports the standard axioms, with records in
its tree that disagree about whether Alon's theorem is proved or assumed; it was
neither built nor audited here. Beyer de Ryke's note (25 July 2026, the
[[problems/integer_sequences/E0361/claims/2026_07_25_beyer_de_ryke|claim page]])
claims the same non-convergence with limits along arithmetic
subsequences depending on the small divisors of $n$, for instance
$F_{3/4}(n)/n\to3/8$ along odd $n$ and $\to1/3$ along even $n$ not divisible by
$3$, arbitrarily many subsequential densities as the fixed integer
parameter varies, and the same exact formula for $c\ge1$; it leaves the exact
behavior for general $c$ and $n$ open. Principia Math's second manuscript (8
August 2026; the
[[problems/integer_sequences/E0361/claims/2026_08_08_principia_math|claim
page]]) claims that for $s\ge1$, $q=\operatorname{snd}(s)$ the least
positive integer not dividing $s$, and $0<x\le1$, every
$A\subseteq\{1,\ldots,\lfloor xT\rfloor\}$ with $|A|>(x/q+\varepsilon)T$ has a
subset summing to $sT$ once $T$ is large, so that $f_c(n)=(c/q+o(1))n$ along
$n=sT$ with $q\nmid n$ for $0<c\le1/s$; its Lean theorem
`basile71_unconditional` states the case $s=2$, $1/3<c<1/2$, neither built nor
audited here.

On 13 August 2026 [Kenta Kitamura](https://github.com/KitaKen1/erdos-361-asymptotic/tree/01376b8a64e4814a006ed1f44cbf270b2a3fbd37)
reported a Lean proof of $f_c(n)=\Theta(n)$ for each fixed $c>0$.
The README credits assistance from Codex using GPT-5.6 sol.
This addresses the [former asymptotic variant](https://github.com/google-deepmind/formal-conjectures/pull/6487)
of Formal Conjectures.

Matijasevick's preprint (12 November 2026; the
[[problems/integer_sequences/E0361/claims/2026_11_12_matijasevick|claim page]])
claims to extend that representation theorem to every $E$ with $2^{q-2}E\le sT$
and to derive $\limsup f_c(n)/n=c/2$ for $0<c\le1$ and, for $0<c<1$, the limit
$\max\{c/q,\,c-1/2+(1-c)/q\}$ along the $n$ with $\operatorname{snd}(n)=q$ for
every prime power $q$ with $2^{q-2}\min\{c,1-c\}\le1$; the preprint also
claims that $f_c(n)/n$ converges exactly when $c\ge1$. At $c=1/2$ the
limit points $1/6$ and $1/4$ follow from Alon's even-target result,
the odd-target construction and the stated upper limit.
Matijasevick's Lean development, on Lean v4.31.0, which is within the
range whose kernel could accept a forged proof under the bug disclosed on 2
August 2026, covers the cases $q\in\{2,3\}$ and reuses modules of Principia
Math's development. It was neither built nor audited here.

[[problems/integer_sequences/E0361/claims/2026_11_18_song_et_al|Song and coauthors]]
claim an inverse theorem for $(q-1)E\le sT$ and the limit $1/4$ at
$c=2/3$ along $n\equiv6\pmod{12}$.
[[problems/integer_sequences/E0361/claims/2026_11_20_omega_institute|The Omega Institute]]
claims class limits for $(q-1)\min(c,1-c)\le1$ and the complete limit
set $\{1/4,5/18,1/3\}$ at $c=2/3$.

[[problems/integer_sequences/E0361/claims/2026_12_08_henriksson|Henriksson]]
claims an exact recurrence and a leading term approximable to any fixed
accuracy by functions of $\gcd(n,Q)$.
[[problems/integer_sequences/E0361/claims/2026_12_09_chantinping|ChanTinPing's project]]
claims an explicit lower limit for all $c>0$ and combines it with
Matijasevick's upper limit.

Cinna Davis's project credits OpenAI Codex for the arguments giving
[[problems/integer_sequences/E0361/claims/2026_12_11_davis_i|exact counts at the least nondivisor]]
and [[problems/integer_sequences/E0361/claims/2026_12_11_davis_ii|exact reciprocal counts]].
It also claims all limit points in
[[problems/integer_sequences/E0361/claims/2026_12_12_davis|the outer thirds]]
and [[problems/integer_sequences/E0361/claims/2026_12_14_davis|around one half]].

Zhuang, Li, Cai and Yang's
[[problems/integer_sequences/E0361/claims/2026_12_16_zhuang_et_al|accepted claim]]
proves in Lean the leading coefficient for every fixed positive real
cutoff. Their preprint also claims a uniform lower bound and the least
period of the coefficient.

Plasma AI's [[problems/integer_sequences/E0361/claims/2026_12_18_plasma_ai|accepted claim]]
combines an eventual exact arithmetic formula at every fixed $c>0$
with a square-root correction and bounded remaining error. The
[[../library/integer_sequences/plasma_ai_2026_exact_values_for_forbidden_subset_sums/_index|source card]]
records the statements, proof sources and credits.

## Research

Plasma AI gives the following count using Cambie's pairing argument.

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

This argument uses $c\ge1$. For $0<c<1$ Plasma AI's
[[../library/integer_sequences/plasma_ai_2026_exact_values_for_forbidden_subset_sums/exact_counts|arithmetic formula]]
instead compares counts from interval and residue constructions.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/integer_sequences/plasma_ai_2026_exact_values_for_forbidden_subset_sums/_index|plasma_ai_2026_exact_values_for_forbidden_subset_sums]]
- [[../library/integer_sequences/plasma_ai_2026_exact_values_for_forbidden_subset_sums/asymptotics|plasma_ai_2026_exact_values_for_forbidden_subset_sums / asymptotics]]
- [[../library/integer_sequences/plasma_ai_2026_exact_values_for_forbidden_subset_sums/exact_counts|plasma_ai_2026_exact_values_for_forbidden_subset_sums / exact_counts]]
- [[../library/integer_sequences/plasma_ai_2026_exact_values_for_forbidden_subset_sums/gcd_tables|plasma_ai_2026_exact_values_for_forbidden_subset_sums / gcd_tables]]
- [[../library/integer_sequences/plasma_ai_2026_exact_values_for_forbidden_subset_sums/reciprocals|plasma_ai_2026_exact_values_for_forbidden_subset_sums / reciprocals]]
- [[../library/integer_sequences/zhuang_et_al_2026_asymptotic_formula_subset_sums_avoiding_prescribed_value/_index|zhuang_et_al_2026_asymptotic_formula_subset_sums_avoiding_prescribed_value]]
- [[../library/integer_sequences/zhuang_et_al_2026_asymptotic_formula_subset_sums_avoiding_prescribed_value/erdos361_unconditional|zhuang_et_al_2026_asymptotic_formula_subset_sums_avoiding_prescribed_value / erdos361_unconditional]]

<!-- END problem library links -->
