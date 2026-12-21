---
name: additive_bases/yu_2026_completeness_finite_deletions_consecutive_summand_counts/theorem_1
title: Consecutive summand counts after finite deletions
desc: |
  Yu claims representations by distinct values of one floor sequence with
  at least h plus one consecutive summand counts above a threshold doubly
  exponential in h.
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

***

**Source.** Yi Yu,
[[additive_bases/yu_2026_completeness_finite_deletions_consecutive_summand_counts/_index|Zenodo 24721003]],
Theorem 1, p. 1, proof pp. 1–3.

**Statement.** Let $\varphi=(1+\sqrt5)/2$ and $\gamma=\sqrt\varphi$. For
every $a>0$ and finite $F\subset\mathbb Z$, Yu claims there exists $C>0$
such that for every integer $h\ge0$ and every integer $N\ge\exp(C2^h)$,
the sizes of finite subsets of

$$
\{\lfloor a\gamma^j\rfloor:j\ge0\}\setminus F
$$

with sum $N$ include $h+1$ consecutive integers. The TeX theorem starts at
$j=0$. Omitting that first value is allowed by the finite deletion clause.

**Proof.** Work in a strictly increasing tail beyond the deleted values.
Odd indices leave a bounded remainder to be supplied by triples of terms
at even indices. Writing $A_n=\lfloor a\varphi^n\rfloor$, the proof uses
triples with $A_{n+2}-A_{n+1}-A_n=1$ to adjust the sum and $h$ disjoint
triples with difference zero to vary the number of summands at fixed sum.

**Read status.** Claims checked. The PDF statement and selected proof
steps in the TeX source were read. The proof has not been verified here.

## Bears on

- [[../wiki/problems/additive_bases/E0354/_index|Problem 354]] at
  $\gamma=\sqrt\varphi$ follows by taking $h=0$ and using one sequence.
