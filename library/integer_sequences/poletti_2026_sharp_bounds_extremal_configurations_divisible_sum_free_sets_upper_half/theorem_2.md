---
name: integer_sequences/poletti_2026_sharp_bounds_extremal_configurations_divisible_sum_free_sets_upper_half/theorem_2
title: "Theorem 2: |A| ≤ ⌈M/(r+1)⌉ for upper-half sets with property P_r, with the extremal sets"
desc: |
  States the exact largest size of a set in the upper half of its maximum M
  with property P_r, for M at least 128 r^2 (r+1), the two families of sets
  that attain it, and a bound on the gaps of a set close to it.
created: 2026-12-05T00:03:29Z
updated: 2026-12-05T00:03:29Z
---

***

## Statement

**Theorem 2** (p. 5). Fix an integer $r\ge3$ and put $\delta=1/(2r^2(r+1))$,
$\alpha=1/(r+1)-\delta$ and $T=128r^2(r+1)$. Let $A$ be a nonempty finite set
of positive integers with maximum $M\ge T$ such that $A\subseteq(M/2,M]$ and
$A$ has property $\mathcal P_r$ (no member divides a sum of exactly $r$
strictly larger members, repetitions allowed). Put
$f=\lfloor rM/(r+1)\rfloor$ and $Q=M-f=\lceil M/(r+1)\rceil$. Then:

1. $|A|\le Q$.
2. $|A|=Q$ if and only if $A$ is the interval of integers $[f+1,M]$, or
   $M\equiv r\pmod{r+1}$ and $A=[f,M]\setminus\{M-1\}$.
3. If in addition $|A|\ge\alpha M$, then with $d=Q-|A|$ and $a=\min A$ at most
   $2d+1$ integers of $[a,M]$ are missing from $A$.

**Corollary 3** (p. 5). For an integer $N\ge2T$, every set $A\subseteq(N/2,N]$
with property $\mathcal P_r$ has $|A|\le\lceil N/(r+1)\rceil$, and the interval
$[\lfloor rN/(r+1)\rfloor+1,N]$ attains the bound.

The threshold is stated as sufficient, not as best possible. A remark (p. 6)
shows that some threshold is needed: $\{5,7,8\}$ has property $\mathcal P_3$
and three members, while $\lceil8/4\rceil=2$.

**Source.** P. Poletti, Zenodo DOI 10.5281/zenodo.24760882, version 1.0
(2 December 2026), 7 pp.; Theorem 2, its proof and Corollary 3, p. 5; the
remark, p. 6. An AI-assisted preprint, not peer reviewed (see the
[[integer_sequences/poletti_2026_sharp_bounds_extremal_configurations_divisible_sum_free_sets_upper_half/_index|card]]).

**Read depth.** Claims checked: the statement, the corollary and the remark
were read clause by clause on the print on 2026-12-04, and the example
$\{5,7,8\}$ was checked (the sums of three members above $5$ are $21$, $22$,
$23$, $24$; the only one above $7$ is $24$). The proof was also read that day
step by step, each inequality recomputed, and no error was found; that reading
is not a filed check. A search of small maxima kept under
[evidence/](evidence/_index.md), where the theorem claims nothing, finds a set
with more than $Q$ members only at $M=3,7,8,11$ for $r=3$ and $M\le72$ and at
$M=4,5,10$ for $r=4$ and $M\le80$, and finds the sets with $Q$ members to be
exactly the two families above for every $M\ge32$ ($r=3$) and $M\ge41$ ($r=4$)
in those ranges.

## Proof pointer

Page 5, four steps. A set with fewer than $\alpha M$ members is below the
bound, so assume $|A|\ge\alpha M$; then $a=\min A>(r-1)M/r$ by
[[integer_sequences/poletti_2026_sharp_bounds_extremal_configurations_divisible_sum_free_sets_upper_half/theorem_1|Theorem 1]].
If $a>f$ the set lies in an interval of $Q$ integers. If $a\le f$, put
$k=f-a$ and $D=rM-(r+1)a\ge(r+1)k$. Every integer of $[M-D,M]$ exceeds $a$,
and the reflection $x\mapsto2M-D-x$ pairs these integers so that a pair $x,y$
has $x+y+(r-2)M=(r+1)a$; a pair inside $A$, or a fixed point in $A$ used
twice, would give $r$ larger members whose sum is a multiple of $a$. Each of
the $\lceil(D+1)/2\rceil\ge k+1$ orbits therefore misses a member, which gives
$|A|\le Q$ and the count of missing integers. Equality forces $k=0$ and
$D\le1$; $D=0$ is excluded by $r$ copies of $M$, and $D=1$ is the case
$M\equiv r\pmod{r+1}$ with $M-1$ missing. Both families have the property: at
a pivot $x>f$ a sum of $r$ larger members lies strictly between $rx$ and
$(r+1)x$, and at the pivot $f$ of the second family the only multiple in range
is $rM-1$, which needs the missing $M-1$.

## Dependencies

[[integer_sequences/poletti_2026_sharp_bounds_extremal_configurations_divisible_sum_free_sets_upper_half/theorem_1|Theorem 1]]
of the same paper.

## Bears on

- [[../wiki/problems/integer_sequences/E0013/_index|Problem 13]]: the exact
  bound, in the upper half only, for the version with $r\ge3$ summands, a
  variant of the problem. For all subsets of $\{1,\ldots,N\}$ the paper leaves
  the exact bound outside its scope. It says nothing about two summands, where
  Bedert's
  [[integer_sequences/bedert_2023_problem_erdos_sarkozy_about_sequences_no/theorem_2|Theorem 2]]
  gives $\lceil N/3\rceil$ for all subsets and large $N$.
