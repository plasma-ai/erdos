---
name: additive_bases/chojecki_2026_counterexample_literal_formulation_erdos_problem_326/theorem_1
title: "Theorem 1 (p. 2): a basis of order 2 all of whose sub-bases have b_k/k^2 tending to 0"
desc: |
  The note's theorem that the positive integers whose ternary digits are all 0
  or 1 form a basis of order 2 such that every sub-basis B has b_k/k^2 tending
  to 0, so no sub-basis lacks a limit of b_k/k^2.
created: 2026-12-05T02:37:23Z
updated: 2026-12-05T02:37:23Z
---

***

**Source.** Theorem 1, p. 2 (proof pp. 2--3), of *A counterexample to the
literal formulation of Erdős Problem #326*, preprint note of 16 April 2026,
as identified on the
[[additive_bases/chojecki_2026_counterexample_literal_formulation_erdos_problem_326/_index|source card]].
The print carries no byline.

## Statement

Setting (p. 1). An additive basis of order $2$ is a set $A\subseteq\mathbb N$
such that every sufficiently large integer is a sum of at most two elements of
$A$. The note takes for $A$ the set of positive integers whose ternary digits
all lie in $\{0,1\}$.

**Theorem 1** (p. 2). There is an additive basis $A\subseteq\mathbb N$ of
order $2$ such that, for every additive basis $B=\{b_1<b_2<\cdots\}\subseteq A$
of order $2$, the limit $\lim_{k\to\infty}b_k/k^2$ exists and equals $0$.

## Proof pointer

Pp. 1--3, through four lemmas. Every $n\ge1$ is $x+y$ with $x$ the number
whose ternary digits are $\min(\delta_j,1)$ and $y$ the number whose digits
mark the $\delta_j=2$, so $A$ is a basis (Lemma 1, p. 1). If $x+y=2c$ with
$x$, $y$, $c$ having digits in $\{0,1\}$, comparing last digits and inducting
gives $x=y=c$ (Lemma 2, p. 2). For $c\in A$ the number $2c$ has a digit $2$, so
it is not in $A$, and its only representation from $A$ is $c+c$; hence a
sub-basis omits only finitely many $c$ (Lemma 3, p. 2). Since
$|A\cap[1,3^m)|=2^m-1$, $a_k/k^2\to0$ (Lemma 4, p. 2), and a sub-basis
missing $r$ elements has $a_k\le b_k\le a_{k+r}$ (pp. 2--3).

**Read status.** Claims checked: the statement and the four lemmas were read
clause by clause on the print, and each proof step was read through. Nothing
here is independently reviewed.

## Dependencies

None.

## Bears on

- [[../wiki/problems/additive_bases/E0326/_index|Problem 326]]: answers no
  the erdosproblems.com wording in force until April 2026, whether every
  basis of order $2$ has a sub-basis with no limit of $b_k/k^2$, since here
  every sub-basis has limit $0$. The present Statement asks for a minimal
  basis with a nonzero limit, and the theorem does not address it.
