---
name: additive_bases/nathanson_2010_cassels_bases/theorem_8
title: "Theorem 8 (p. 14, Cassels): a basis of order 2 with c_n = lambda n^2 + O(n)"
desc: |
  Cassels's theorem, in Nathanson's presentation, that some basis C of order 2
  has nth element equal to lambda n^2 + O(n) for a constant lambda > 0.
created: 2026-12-05T02:37:23Z
updated: 2026-12-05T02:37:23Z
---

***

**Source.** Theorem 8, p. 14, of Melvyn B. Nathanson, *Cassels bases*,
arXiv:0905.3144v1, as identified on the
[[additive_bases/nathanson_2010_cassels_bases/_index|source card]]. Nathanson
attributes the theorem and its construction to J. W. S. Cassels, *Über Basen
der natürlichen Zahlenreihe*, Abh. Math. Sem. Univ. Hamburg 21 (1957),
247--257 (p. 20), which is not read here.

## Statement

Setting (p. 1). A basis of order $2$ is a set $C$ of nonnegative integers
such that every nonnegative integer is a sum of two elements of $C$,
repetitions allowed.

**Theorem 8** (Cassels; p. 14). There are a basis $C=\{c_n\}_{n\ge0}$ of
order $2$ and a real number $\lambda>0$ such that $c_n=\lambda n^2+O(n)$.

In particular $c_n/n^2\to\lambda\ne0$, which answers yes the question
Erdős first asked, for a basis of order $2$ that need not be minimal.

## Proof pointer

P. 14, from three earlier results of the paper. Theorem 7 (p. 13), Cassels's
construction for $h=2$, gives a basis $A=\{a_n\}_{n\ge0}$ of order $2$ with
$\liminf_n(a_{n+1}-a_n)/n>0$. By
[[additive_bases/nathanson_2010_cassels_bases/theorem_1|Theorem 1]],
$a_n\ll n^2$, so $\liminf_n(a_{n+1}-a_n)/a_n^{1/2}>0$. Theorem 5 (p. 8), the
embedding theorem, then gives a sequence $C\supseteq A$ with
$c_n=(\gamma n/2)^2+O(n)$ for a chosen $\gamma>0$; since $C$ contains a
basis, it is a basis. The terms of $C$ outside $A$ are redundant for the
basis property, so $C$, which contains the proper sub-basis $A$, is not a
minimal basis (an observation of this page, which the paper does not state):
this is the "cheating" that Erdős and Graham point out
([[number_theory/erdos_1980_old_new_problems_results_combinatorial_number_theory/_index|Old and new problems and results in combinatorial number theory]],
1980, p. 47).

**Read status.** Claims checked: the statement and its deduction from
Theorems 1, 5 and 7 were read on p. 14; the statements of Theorems 5 and 7
were read on pp. 8 and 13, and their proofs were not checked. Nothing here is
independently reviewed.

## Dependencies

[[additive_bases/nathanson_2010_cassels_bases/theorem_1|Theorem 1]] (p. 2);
Theorems 5 (p. 8) and 7 (p. 13) of the same paper, which have no pages here.

## Bears on

- [[../wiki/problems/additive_bases/E0326/_index|Problem 326]]: the theorem
  answers Erdős's original question, for any basis of order $2$, yes. It does
  not bear on the problem's minimal-basis question, since the basis it gives
  is not minimal.
