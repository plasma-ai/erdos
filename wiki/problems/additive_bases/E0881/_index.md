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
status: claimed
claim: disproved
created: 2026-09-04T09:17:27Z
updated: 2026-12-20T02:33:13Z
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
at order $k+1$ in the conclusion. Counting sums of exactly $k$ elements gives a
different question, the reading of formal-conjectures (`erdos_881`) and of
Svyable's manuscript, whose set $A=C\cup\{1\}$ with
$C\subset\{2,3,\ldots\}$ does not contain $0$, so shorter sums cannot be
padded to $k$ terms (the
[[../library/additive_bases/svyable_2026_infinite_deletions_strongly_minimal_additive_bases/_index|source card]]
records the definition, p. 2, and the construction, pp. 3--11). The two
readings differ: the odd numbers are a basis of order $2$
with at most two summands but not with exactly two. So neither the
manuscript's minimality hypothesis (no infinite deletion is a basis with
exactly $k$ summands) nor its conclusion (no infinite deletion is a basis with
exactly $k+1$ summands) carries over to the reading with at most $k$ and at
most $k+1$ summands, and its counterexample settles no instance of the
question as this page reads it. The exactly-$k$ reading is a variant, which
this page sets aside.

**Status.**
[[problems/additive_bases/E0881/claims/2026_12_01_guillabert_camelo|Guillabert and Camelo]]
claim a counterexample at order 17.
[[problems/additive_bases/E0881/claims/2026_12_07_yan|Yan]]
claims counterexamples for every $k\ge3$. Both cover sums of at most the
indicated number of terms.

**Source.** [erdosproblems.com/881](https://www.erdosproblems.com/881), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #881,
https://www.erdosproblems.com/881.

**Formalization.** The exact-term statement in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/881.lean)
is the subject of
[Guillabert's Lean development](https://github.com/max-otc/crx-erdos-881).
The passage to shorter sums is given on paper.

## Current assessment

Guillabert and Camelo's proposed basis contains zero. Each nonzero $a$ has
a distinct integer missing from the 18-term sums after removal of $a$. If
infinitely many elements are removed, even restoring zero to pad shorter
sums leaves all those integers missing. Yan works directly with positive
integers. In each infinite deletion just three of the removed elements
already account for infinitely many missed integers.

The assessment covers the two preprints and the order-17 Lean statements.
It includes no independent proof review, Lean replay or comprehensive search.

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

[[../library/additive_bases/guillabert_camelo_2026_erdos_problem_881_negative_answer_order_17/corollary_1_2|Corollary 1.2 of Guillabert and Camelo]]
states the order-17 obstruction in both conventions.
[[../library/additive_bases/yan_2026_infinite_deletions_asymptotic_bases/theorem_1_1|Yan's Theorem 1.1]]
claims the stronger three-element obstruction at every order from three on.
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
