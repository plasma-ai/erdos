---
name: problems/additive_bases/E0881
title: Problem 881
desc: |
  Asks whether every minimal additive basis $A$ of order $k$, one that stops
  being a basis of order $k$ when any infinite subset is removed, has an
  infinite $B\subset A$ with $A\setminus B$ a basis of order $k+1$.
tags:
- Number theory
- Additive bases
status: solved
claim: disproved
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T02:46:57Z
---

# Problem 881

[[problems/additive_bases/_index|..]]

[[problems/additive_bases/E0881/claims/_index|claims/]]: The 3 claim pages of Problem 881, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Let $A\subset\mathbb{N}$ be an additive basis of order $k$ which
is minimal, in the sense that if $B\subset A$ is any infinite set then
$A\backslash B$ is not a basis of order $k$.

Must there exist an infinite $B\subset A$ such that $A\backslash B$ is a basis
of order $k+1$?

**Formulation.** The erdosproblems.com definitions page (read 2026-10-13) calls
a set $A\subseteq\mathbb N$ an additive basis of order $r$ when "all
sufficiently large integers are the sum of at most $r$ integers from $A$". The
page reads the question with that definition, at order $k$ in the hypothesis and
at order $k+1$ in the conclusion.

The formal-conjectures statement `erdos_881` and
[[../library/additive_bases/svyable_2026_infinite_deletions_strongly_minimal_additive_bases/_index|Svyable's manuscript]]
use exactly the indicated number of summands. The two conventions can
differ for a given set. For example, the odd numbers form a basis with
at most two summands, but their exact two-term sums miss every odd
integer. Svyable's proposed set $A=C\cup\{1\}$ with
$C\subset\{2,3,\ldots\}$ (pp. 3–11) does not contain zero, so one
cannot pad shorter sums with zeros in that set.

**Status.** No.
[[problems/additive_bases/E0881/claims/2026_12_01_guillabert_camelo|Guillabert and Camelo]]
give a basis of order 17 for which every infinite deletion leaves
infinitely many integers unrepresentable even with at most 18 summands.
[[problems/additive_bases/E0881/claims/2026_12_07_yan|Yan]]
claims counterexamples for every $k\ge3$.

**Source.** [erdosproblems.com/881](https://www.erdosproblems.com/881), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #881,
https://www.erdosproblems.com/881.

**Formalization.**
[[../library/additive_bases/guillabert_camelo_2026_erdos_problem_881_negative_answer_order_17/_index|Guillabert's Lean development]]
disproves the exact-term statement of
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/881.lean)
and gives an order-17 counterexample containing zero. The passage to
shorter sums uses the argument below.

## Current assessment

The
[[../library/additive_bases/guillabert_camelo_2026_erdos_problem_881_negative_answer_order_17/corollary_1_2|order-17 counterexample]]
is a set $A$ containing zero whose exact 17-term sums cover every
sufficiently large integer. For any infinite $B\subseteq A$, the set
$B'=B\setminus\{0\}$ is still infinite. The exact 18-term sums from
$A\setminus B'$ miss infinitely many integers. Since this remainder
contains zero, every sum of at most 18 elements of $A\setminus B$ can
be padded to such an exact sum. Thus $A\setminus B$ fails at both
orders 18 and 17 under the at-most convention. The failure at order 17
gives the required minimality.

If the natural numbers start at one, use $A\setminus\{0\}$ instead.
Dropping zero terms preserves the representations of positive integers,
and an infinite deletion from this set also gives one from $A$ by
deleting zero as well.

More generally, the
[[../library/additive_bases/guillabert_camelo_2026_erdos_problem_881_negative_answer_order_17/evidence/verify/statement_fidelity/report|translation argument]]
applies to any exact-term counterexample. Subtracting its least element
$m$ preserves infinite deletions and shifts all exact $r$-term sums by
$-rm$, even if $m$ was deleted. This preserves eventual coverage at
each fixed order. The translated set contains zero, so the same padding
argument applies.

## Known Results

The case $k=1$ has an elementary positive answer, without needing the minimality
hypothesis. An asymptotic basis of order at most one is cofinite. Remove an
infinite density-zero subset $B\subset A$, for example all sufficiently large
squares, and put $C=A\setminus B$. Then $C$ has density one. For all large
$n$, both $C\cap[0,n]$ and $n-(C\cap[0,n])$ have more than $(n+1)/2$
elements in $[0,n]$ and therefore intersect. The intersection gives $n=c+c'$
with $c,c'\in C$, so $C$ is a basis of order at most two.

This argument by Plasma AI covers only order one. At order two Yan (p. 2)
attributes the positive result for exact sums to Bruce Lee and explains
the passage to shorter sums via Lemma 2.1. That case was not checked here.

[[../library/additive_bases/guillabert_camelo_2026_erdos_problem_881_negative_answer_order_17/theorem_1_1|Theorem 1.1 of Guillabert and Camelo]]
claims a distinct missed integer for each single nonzero element removed.
The negative answer needs only the obstruction for infinite deletions.
[[../library/additive_bases/yan_2026_infinite_deletions_asymptotic_bases/theorem_1_1|Yan's Theorem 1.1]]
claims a basis at every order $k\ge3$ such that each infinite subset
contains three elements whose removal alone leaves infinitely many
integers outside the sums of at most $k+1$ terms.
[[problems/additive_bases/E0881/claims/2026_05_03_svyable|Svyable's manuscript]]
concerns the exact-term variant. Its claim page records the convention gap
and the objections reported in the forum.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/additive_bases/guillabert_camelo_2026_erdos_problem_881_negative_answer_order_17/_index|guillabert_camelo_2026_erdos_problem_881_negative_answer_order_17]]
- [[../library/additive_bases/guillabert_camelo_2026_erdos_problem_881_negative_answer_order_17/corollary_1_2|guillabert_camelo_2026_erdos_problem_881_negative_answer_order_17 / corollary_1_2]]
- [[../library/additive_bases/guillabert_camelo_2026_erdos_problem_881_negative_answer_order_17/theorem_1_1|guillabert_camelo_2026_erdos_problem_881_negative_answer_order_17 / theorem_1_1]]
- [[../library/additive_bases/svyable_2026_infinite_deletions_strongly_minimal_additive_bases/_index|svyable_2026_infinite_deletions_strongly_minimal_additive_bases]]
- [[../library/additive_bases/svyable_2026_infinite_deletions_strongly_minimal_additive_bases/lemma_8|svyable_2026_infinite_deletions_strongly_minimal_additive_bases / lemma_8]]
- [[../library/additive_bases/svyable_2026_infinite_deletions_strongly_minimal_additive_bases/lemma_9|svyable_2026_infinite_deletions_strongly_minimal_additive_bases / lemma_9]]
- [[../library/additive_bases/svyable_2026_infinite_deletions_strongly_minimal_additive_bases/main_theorem_6|svyable_2026_infinite_deletions_strongly_minimal_additive_bases / main_theorem_6]]
- [[../library/additive_bases/svyable_2026_infinite_deletions_strongly_minimal_additive_bases/proposition_12|svyable_2026_infinite_deletions_strongly_minimal_additive_bases / proposition_12]]
- [[../library/additive_bases/svyable_2026_infinite_deletions_strongly_minimal_additive_bases/proposition_7|svyable_2026_infinite_deletions_strongly_minimal_additive_bases / proposition_7]]
- [[../library/additive_bases/svyable_2026_infinite_deletions_strongly_minimal_additive_bases/theorem_11|svyable_2026_infinite_deletions_strongly_minimal_additive_bases / theorem_11]]
- [[../library/additive_bases/yan_2026_infinite_deletions_asymptotic_bases/_index|yan_2026_infinite_deletions_asymptotic_bases]]
- [[../library/additive_bases/yan_2026_infinite_deletions_asymptotic_bases/theorem_1_1|yan_2026_infinite_deletions_asymptotic_bases / theorem_1_1]]

<!-- END problem library links -->
