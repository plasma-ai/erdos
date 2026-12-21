---
name: additive_bases/koch_2026_polynomially_many_representations_additive_bases_without_minimal_subbases/theorem_1
title: Koch's Theorem 1 on bases without minimal subbases
desc: |
  Koch claims polynomially many representations together with failure of
  every infinite deletion and a finite liminf for the disjoint count.
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

***

**Source.**
[[additive_bases/koch_2026_polynomially_many_representations_additive_bases_without_minimal_subbases/_index|Koch]],
version 2.0, p. 1, Theorem 1.

**Statement.** Fix integers $k\ge3$, $d\ge1$ and a real number
$0<\gamma<1/(k-1)$. Koch claims a set $A$ of positive integers such that
each sufficiently large $n$ is the sum of at least $n^\gamma$ different
$k$-element subsets of $A$. Consider sums of exactly $k$ distinct terms,
exactly $k$ terms allowing repeats, or one to $k$ terms allowing repeats.
For each convention the same $A$ has the following properties.

- A subset $B$ represents all sufficiently large integers if and only if
  $A\setminus B$ is finite.
- The maximum number of representations of $n$ whose sets of summands are
  pairwise disjoint has lower limit $d$ as $n\to\infty$.

Infinitely many integers require all $k$ terms even with repetition.

**Proof pointer.** Sections 2–4 use a random set, prescribe representations
at selected integers and bound the losses elsewhere. Section 5 (pp. 5–6)
arranges that each $d$-element subset of the final set, apart from finitely
many exceptions, meets all representations at its own integer. An infinite
deletion contains infinitely many such subsets.

**Bears on.** [[../wiki/problems/additive_bases/E0870/_index|Problem 870]]
counts all representations by at most $k$ terms. The distinct-term count
alone eventually exceeds $c\log n$ for every fixed $c>0$.

**Read status.** Claims checked against p. 1 on 2026-12-20. Section 5 and its
inputs were consulted without proof verification.
