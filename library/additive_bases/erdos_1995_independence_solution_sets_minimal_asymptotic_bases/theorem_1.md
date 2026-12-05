---
name: additive_bases/erdos_1995_independence_solution_sets_minimal_asymptotic_bases/theorem_1
title: "Theorem 1 (p. 2): a basis of order k with r_A(n) tending to infinity and independent solution sets contains a minimal basis"
desc: |
  Erdős, Nathanson and Tetali's criterion: if a set A of positive integers has
  r_A(n) tending to infinity, each a in A lies in boundedly many
  representations of each n, and distinct n share boundedly many summands,
  then A contains a minimal and an aleph-zero-minimal asymptotic basis of
  order k.
created: 2026-12-05T02:37:23Z
updated: 2026-12-05T02:37:23Z
---

***

**Source.** Theorem 1, p. 2, proof pp. 2--5, of P. Erdős, M. B. Nathanson
and P. Tetali, *Independence of solution sets and minimal asymptotic bases*,
DIMACS Technical Report 94-3 (January 1994), published in Acta Arith. 69
(1995), 243--258; the version read is named on the
[[additive_bases/erdos_1995_independence_solution_sets_minimal_asymptotic_bases/_index|source card]].

## Statement

Setting (pp. 1--2). $A$ is a strictly increasing sequence of positive integers
and $k\ge2$. $r_A(n)$ is the number of representations
$n=a_1+\cdots+a_k$ with $a_1\le\cdots\le a_k$ in $A$; $r_A(n;a)$ is the number
of those in which some $a_i$ equals $a$; and $S_A(n)=\{a\in A:r_A(n;a)>0\}$ is
the solution set of $n$. An asymptotic basis of order $k$ is minimal when
$A\setminus\{a\}$ is not an asymptotic basis of order $k$ for any $a\in A$, and
$\aleph_0$-minimal when $A\setminus F$ is one for every finite $F\subset A$ and
$A\setminus I$ is not one for any infinite $I\subset A$.

**Theorem 1** (p. 2). Suppose that

1. $r_A(n)\to\infty$ as $n\to\infty$;
2. there is a $c$ with $r_A(n;a)\le c$ for all $n\ge1$ and all $a\in A$; and
3. there is a $d$ with $|S_A(m)\cap S_A(n)|\le d$ for all $m\ne n$.

Then $A$ contains a minimal asymptotic basis of order $k$ and an
$\aleph_0$-minimal asymptotic basis of order $k$.

The paper notes (p. 2) that the second condition holds automatically for
$k=2$, where a summand $a$ of $n$ fixes the other one, and is a real restriction
for $k\ge3$. Theorem 2 (p. 5) states the same for strict representations, with
distinct summands.

## Proof pointer

Pp. 2--5. Removing a finite set $F$ costs each $n$ at most $c|F\cap S_A(n)|$
representations, and if $F$ lies in one solution set $S_A(m)$ then
$|F\cap S_A(n)|\le d$ for every $n\ne m$. The proof builds a decreasing chain
$A=A_0\supseteq A_1\supseteq\cdots$. At step $j$ it picks $n_j$ beyond the
previous steps with $r_A(n)$ large for $n\ge n_j$, an element $a_j\le n_j$
of $A_{j-1}$ and a much larger $b_j$, and sets $m_j=a_j+(k-1)b_j$. It then
deletes the largest summand of every representation of $m_j$ that avoids
$a_j$; these summands lie in $S_A(m_j)$ and above $n_j$, so by the two
bounds every other large $n$ keeps more than $cj$ representations, while every
representation of $m_j$ that survives uses $a_j$. The intersection $A^*$ of
the chain is a basis, and choosing the $a_j$ so that each element of $A^*$
appears infinitely often makes $A^*$ minimal; choosing each exactly once makes
it $\aleph_0$-minimal.

## Read depth

Claims checked: the definitions and the statement were read clause by clause,
and the proof on pp. 2--5 was followed. The report was read as text taken from
its PostScript file, not from page images. Nothing here is independently
reviewed.

## Dependencies

None in the corpus.

## Bears on

- [[../wiki/problems/additive_bases/E0870/_index|Problem 870]]: for bases of
  order $k\ge3$ in the sense of sums of exactly $k$ elements, the theorem gives
  a minimal subbasis under any growth $r_A(n)\to\infty$, provided the two
  independence conditions hold. A general basis need not meet them, so it does
  not decide whether a logarithmic lower bound alone forces a minimal subbasis,
  which the paper's conclusions (p. 15) call open for $k>2$.
