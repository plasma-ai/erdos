---
name: problems/additive_bases/E0348
title: Problem 348
desc: |
  Asks for which $0\le m<n$ a complete sequence can stay complete after removing
  any $m$ elements yet fail to be complete after removing any $n$ elements.
tags:
- Number theory
- Complete sequences
status: solved
claim: answered
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T02:19:32Z
---

# Problem 348

[[problems/additive_bases/_index|..]]

[[problems/additive_bases/E0348/claims/_index|claims/]]: The 2 claim pages of Problem 348, one per claimant's result; the problem's standing derives from them.

***

**Statement.** For what values of $0\leq m<n$ is there a complete sequence
$A=\{a_1\leq a_2\leq \cdots\}$ of integers such that  $A$ remains complete after
removing any $m$ elements, but   $A$ is not complete after removing any $n$
elements?

**Formulation.** erdosproblems.com defines a set as complete when its finite
subset sums contain all sufficiently large integers (its definitions page), and
the statement lists $A$ as $a_1\le a_2\le\cdots$, so equal values are separate
terms, as the remarks' Fibonacci example $1,1,2,\ldots$ needs. The remarks
contrast the strong sense, in which every positive integer must be a subset sum
and van Doorn excluded every $m\ge2$, and say that Erdős and Graham most likely
meant the eventual sense. The page reads the problem in the eventual sense with
repeated values, the reading of Geneson's claim. Van Doorn's strong-sense
result, posted in the erdosproblems.com discussion thread, settles no instance
of it;
[[problems/additive_bases/E0348/claims/2025_09_06_van_doorn|its claim page]]
records it as rejected, answering a variant.

**Status.** Exactly the pairs $(0,n)$ with $n\ge1$ and $(1,n)$ with
$n\ge2$.
[[problems/additive_bases/E0348/claims/2026_09_09_geneson|Jesse Geneson]]
proves that if every two-term deletion preserves completeness, then some
deletion of each prescribed finite size preserves it. This rules out
every $m\ge2$, including the case $(2,3)$ listed as unknown in the
erdosproblems.com remarks (accessed 2026-10-06).

**Source.** [erdosproblems.com/348](https://www.erdosproblems.com/348), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #348,
https://www.erdosproblems.com/348.

**Formalization.** Statement in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/348.lean).

## Current assessment

The powers of $2$ give $m=0$. Deleting $2^j$ loses the residue class
$2^j$ modulo $2^{j+1}$. The Fibonacci sequence $1,1,2,3,\ldots$ gives
$m=1$. After any one deletion, each remaining term is at most one plus
the total of the preceding terms, so every nonnegative integer is still
represented. Deleting $F_i,F_j$ with $i<j$ leaves $F_{j+2t+1}-1$ missing
for every integer $t\ge0$. Further deletions cannot restore any of
these sums.

Suppose every deletion of $m\ge2$ terms preserves completeness. Extend
any pair of occurrences to a deletion of size $m$ and then restore the
extra terms. Every pair deletion thus preserves completeness. The key
step in
[[../library/additive_bases/geneson_2026_deletion_thresholds_exponential_examples_complete_sequences/theorem_1|Geneson's Theorem 1]]
is that for positive terms, any finite deletion preserving completeness
can then be enlarged by one occurrence while keeping completeness.
Iterating gives a deletion of size $n$ that preserves completeness,
contrary to the requirement on every such deletion.

A bounded nondecreasing complete sequence has a positive constant tail
from which any finite number of terms can be discarded. In the unbounded
case there are only finitely many nonpositive terms. Dropping zeros and
replacing negative terms by their magnitudes translates the sum set by
a constant for each fixed deletion of nonzero terms. Thus the positive
case suffices even when the original sequence contains negative terms.

## Progress

The Problem 354 research folder's
[[research/erdos_354/connections|connections page]] records that nothing in the
reconstructed Problem 354 proofs bears on this problem. Geneson's Theorem 1 is
recorded on its library card, linked below.

## Known Results

Geneson's Theorem 2 in
[[../library/additive_bases/geneson_2026_deletion_thresholds_exponential_examples_complete_sequences/_index|arXiv:2609.25107v1]]
gives the interval of sums used in the extension step. Let $S_j$ be the
sum of the first $j$ terms of a nondecreasing sequence of positive
integers $(b_i)$. Suppose its finite sums contain every integer from
some integer $T\ge1$ onward and $S_j-b_{j+1}\to\infty$. Then for every
sufficiently large $N$ the first $N$ terms alone represent all integers
in $[T,S_N-T]$. The same $T$ works for all these prefixes, even when
values repeat.
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/additive_bases/geneson_2026_deletion_thresholds_exponential_examples_complete_sequences/_index|geneson_2026_deletion_thresholds_exponential_examples_complete_sequences]]
- [[../library/additive_bases/geneson_2026_deletion_thresholds_exponential_examples_complete_sequences/theorem_1|geneson_2026_deletion_thresholds_exponential_examples_complete_sequences / theorem_1]]

<!-- END problem library links -->
