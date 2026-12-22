---
name: integer_sequences/plasma_ai_2026_exact_values_for_forbidden_subset_sums/exact_counts
title: Eventual exact counts and a recurrence for forbidden subset sums
desc: |
  For each fixed positive real cutoff, an arithmetic formula gives the
  maximum for all sufficiently large targets and a separate recurrence
  computes $f_c(n)$ for every target, with $f_c(0)=0$ by convention.
created: 2026-12-17T09:35:54Z
updated: 2026-12-21T18:55:27Z
---

***

## Statement

Let $c>0$ be real. For an integer $n\ge0$ let $f_c(n)$ be the maximum
cardinality of a subset of $\{1,\ldots,\lfloor cn\rfloor\}$ with no
subset summing to $n$. The empty sum is zero. Use zero as the maximum
of an empty family of cardinalities, so $f_c(0)=0$.

1. For every fixed $c>0$ there is a positive integer $N$ such that
   $f_c(n)=D(c,n)$ for all integers $n\ge N$. Here $D$ is the arithmetic
   function defined below.
2. If $c\ge1$, then $f_c(n)=\lfloor cn\rfloor-\lceil n/2\rceil$ for
   every positive integer $n$.
3. For every $c>0$, the function $f_c$ on all natural numbers is given
   by the finite recurrence below, with endpoint $\lfloor cn\rfloor$.

For $c\ge1$ use the expression in item 2 for $D$, with subtraction in
the natural numbers. For $0<c<1$ put $s=\min(c,1-c)$. Use the ordered
pair given by the following functions of $(s,n)$ in the held
`Challenge.lean` under `Erdos361`.

- For $s<1/6$ take the two entries of `Counts.outerDirectCounts`.
- For $1/6\le s\le1/2$ take the two entries of `Counts.sixthCounts`.

Take the first entry for $c\le1/2$, the second otherwise. The lower
endpoint parameter is $\lfloor sn\rfloor$. For $n>0$ the reflected
upper endpoint is $H=\lfloor(1-s)n\rfloor$ and its complementary
parameter is $n-H-1=\lceil sn\rceil-1$. A reflected row can use $H$,
the complementary parameter or neither. For integral $sn$ we have
$n-H-1=\lfloor sn\rfloor-1$. The definitions of the
entries, including their order of tests, are part of the definition of
$D$. They use cutoffs, arithmetic and divisibility tests, independently
of the finite search. No value of the general threshold $N$ is supplied.

For item 3 start at $(m,a,S)=(\lfloor cn\rfloor,0,\{0\})$ with target
$n$ fixed. Return zero if $n\in S$. Otherwise return $a$ if $m=0$.
In the remaining case return the larger of the values at
$(m-1,a,S)$ and
$(m-1,a+1,S\cup\{t+m:t\in S,\ t+m\le n\})$.

## Proof and scope

Theorem 1.1 on page 1 of the paper gives the eventual count. Cambie gave the
pairing argument in item 2. Principia Math, Beyer de Ryke and
Matijasevick stated the count with rounding. Henriksson stated a
different finite recurrence for the same maximum.

In the notation of the table guide, let $q$ be the least positive
integer not dividing $n$, $M=\lfloor sn\rfloor$ and $J=n-H-1$.
When $(q-1)s<1$ the two eventual counts are
$$
 \left(\lfloor M/q\rfloor+q-2,\quad
 \lfloor n/2\rfloor-J+\lfloor J/q\rfloor\right).
$$
Both counts follow in this range from the uniform theorem of Cinna
Davis's project. Use $M$ in the first formula and $J$ as the prefix
length in the complementary one. For fixed $s$ the possible integers
$q$ in this row are bounded and $(q-1)s$ stays below one by a fixed
positive margin. If the row does not apply, test first for a reciprocal
$s$. For nonreciprocals below $1/4$ the guide splits at $1/6$ and
$1/5$. Above $1/4$ it separates multiples of $420$ from the other
targets.

The targets are `eventual_exact`, `maximumSizeReal_eq_of_one_le`
and `all_targets` in `Erdos361`. The arithmetic formula is
`Counts.directValue`. The `blueprint/counts.md` tables in the
[[integer_sequences/plasma_ai_2026_exact_values_for_forbidden_subset_sums/evidence/_index|held tree]]
give the rows in mathematical notation. For the upper bound, the proof
restricts the possible shapes of large avoiding sets, then bounds the
integer count for each shape. Constructions give the lower bound. At
$c\ge1$ it suffices to omit $n$ and choose the larger member of each pair
of distinct positive integers summing to $n$, together with $n/2$ for
even $n$ and every available integer above $n$.

In the recurrence, $a$ counts the integers chosen above $m$ and $S$
records their subset sums through $n$. The two branches omit or take $m$
once. This algorithm may have exponentially many branches. It does not
decide when the eventual formula starts to hold.

**Read status.** Claims checked. The statements and definitions were
read against the held source. See the graded
[[integer_sequences/plasma_ai_2026_exact_values_for_forbidden_subset_sums/evidence/verify/statement_fidelity/_index|statement review]].
The [[integer_sequences/plasma_ai_2026_exact_values_for_forbidden_subset_sums/evidence/verify/replay_receipt|replay receipt]]
records the Comparator check and kernel replay of the Lean targets.

**Bears on.**

- [[../wiki/problems/integer_sequences/E0361/_index|Problem 361]]: the eventual formula and the finite recurrence.
