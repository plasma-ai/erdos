---
name: diophantine_problems/stark_2026_polynomial_sidon_sequences_every_degree_least_eight/theorem_1
title: Theorem 1 on prime progression steps
desc: |
  Stark states that $(1+MX)^d$ distinguishes unordered pairs, with
  repetition allowed, for every fixed $d\ge8$ and almost all primes $M$.
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

***

## Statement

**Theorem 1** in
[[diophantine_problems/stark_2026_polynomial_sidon_sequences_every_degree_least_eight/_index|Stark's preprint]]
(`Stark-Polynomial-Sidon.tex`, lines 38–47). For each integer $d\ge8$,
Stark claims there exists a finite set of primes $E_d$ such that for
any prime $M\notin E_d$ and $a,b,c,e\ge0$ integers,

$$
(1+Ma)^d+(1+Mb)^d=(1+Mc)^d+(1+Me)^d
\quad\Longrightarrow\quad
\{a,b\}=\{c,e\}\text{ as multisets}.
$$

## Proof pointer

For a primitive collision of positive bases of maximum $H$, sharp higher
abc gives $(d-6)\log H\le C_0$ off a proper closed set. The two sections
on curves use Wronskians for $d\ge9$ and a meromorphic function theorem
of Ng and Yeung for $d=8$. The section on finiteness applies Faltings's
theorem and excludes the remaining primitive tuples by congruences.

**Read status.** Claims checked on 2026-12-20 against the TeX theorem.
The cited proof steps were read for structure, without verification.

**Bears on.**

- [[../wiki/problems/diophantine_problems/E0324/_index|#324]] would have
  an affirmative answer already for $d=8$.
