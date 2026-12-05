---
name: additive_combinatorics/lesaulnier_2011_permutations_avoiding_arithmetic_progressions/theorem_3
title: "Theorem 3: density bounds for sets permutable without short progressions, and the two-set density test"
desc: |
  LeSaulnier and Vijay's bounds alpha(4) = 1, alpha(3) >= 1/2, beta(4) >= 1/3
  and beta(3) >= 1/4, with their remark that alpha(3) + beta(3) < 1 would
  answer the Erdős-Graham two-set question no and their conjecture that the
  length-three bounds are sharp.
created: 2026-12-05T02:37:23Z
updated: 2026-12-05T02:37:23Z
---

***

## Statement

A set $S$ of positive integers is $n$-free when it has a permutation
$s_1,s_2,\ldots$ (each element listed once) with no $n$ terms that form, in
the order they appear, an increasing or decreasing arithmetic progression.
With $\overline d$ and $\underline d$ the upper and lower densities
$\limsup$ and $\liminf$ of $|S\cap[1,m]|/m$, put

$$
\alpha(n)=\sup\{\overline d(S):S\text{ is }n\text{-free}\},\qquad
\beta(n)=\sup\{\underline d(S):S\text{ is }n\text{-free}\}.
$$

**Theorem 3** (p. 3). $\alpha(4)=1$, $\alpha(3)\ge\frac12$,
$\beta(4)\ge\frac13$ and $\beta(3)\ge\frac14$.

**The closing paragraph** (p. 4). If the positive integers split into two
3-free sets $A$ and $B$, then $\overline d(A)+\underline d(B)=1$, so a split
needs $\alpha(3)+\beta(3)\ge1$; the authors remark that the answer to the
Erdős--Graham question is no if $\alpha(3)+\beta(3)<1$, conjecture
$\alpha(3)=\frac12$ and $\beta(3)=\frac14$, and say that they could not show
even $\beta(3)<1$. (The identity $\overline d(A)+\underline d(B)=1$ for
complementary sets is spelled out here; the paper says "Clearly".)

**Source.** T. D. LeSaulnier and S. Vijay, *On permutations avoiding
arithmetic progressions*, arXiv:1004.1740v1 (10 April 2010), Theorem 3 on
p. 3 with its proof on pp. 3--4, and the closing paragraph on p. 4; published
in Discrete Math. **311** (2011), 205--207, whose pages were not read. The
edition is identified on the
[[additive_combinatorics/lesaulnier_2011_permutations_avoiding_arithmetic_progressions/_index|source card]].

**Read status.** Claims checked: Theorem 3, its definitions and the closing
paragraph were read clause by clause in the arXiv v1 text layer. The proof
was read through and its steps followed, and the densities of the set $T$
below were recomputed here; nothing here is independently reviewed.

## Proof pointer

For $\alpha(3)$ and $\beta(3)$: put $p_0=1$, $q_0=2$ and $p_k=2q_{k-1}$,
$q_k=3q_{k-1}-1$, so that $q_k=(3^{k+1}+1)/2$ and $p_k=3^k+1$. Let $T$ be
the union of the intervals $T_k=[p_k,q_k]$, list each $T_k$ without 3-term
progressions, and concatenate the lists in increasing $k$. Later intervals
hold larger numbers, so a decreasing progression lies in one interval. An
increasing progression whose last two terms lie in different intervals has
its third term at least twice its second, forcing a first term at most $0$.
One whose last two terms
lie in $T_k$ and whose first term lies earlier has a first gap of at least
$q_{k-1}$ and a second gap below $q_{k-1}$, which is impossible. Along
$m=q_k$ the counting ratio tends to $\frac12$, and along $m=3^k$ to
$\frac14$. For length four the paper uses the intervals $[a^{2i},a^{2i+1}]$
for an integer $a\ge2$, of upper density $a/(a+1)$ and lower density
$1/(a+1)$.

## Dependencies

Only that every finite interval has a permutation with no 3-term progression,
which the paper takes from Davis, Entringer, Graham and Simmons.

## Bears on

- [[../wiki/problems/additive_combinatorics/E0197/_index|Problem 197]]:
  Problem 197 asks whether the positive integers split into two sets, each of
  which can be permuted to avoid monotone 3-term progressions. The closing
  paragraph gives the density test $\alpha(3)+\beta(3)\ge1$ that a split must
  pass, and the conjectured values $\frac12$ and $\frac14$ would fail it.
  Geneson's 2026 preprint states $\alpha(3)\ge\frac23$
  ([[additive_combinatorics/geneson_2026_density_bounds_permutations_avoiding_monotone_arithmetic_progressions/theorem_1_1|Theorem 1.1]]),
  which refutes the first conjectured value and leaves the test undecided.
