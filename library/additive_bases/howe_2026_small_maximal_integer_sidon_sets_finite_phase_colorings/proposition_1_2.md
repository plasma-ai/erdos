---
name: additive_bases/howe_2026_small_maximal_integer_sidon_sets_finite_phase_colorings/proposition_1_2
title: "Proposition 1.2 (p. 1): every maximal Sidon set in {1,...,N} has at least (N/3)^{1/3} elements"
desc: |
  States that every maximal Sidon set in {1,...,N} has at least (N/3)^{1/3}
  elements.
created: 2026-11-17T16:27:05Z
updated: 2026-11-29T02:13:51Z
---

***

**Source.** Proposition 1.2, p. 1, with its proof on p. 2, of
Will Howe, Grant Huffman, Jensen Kohlmeyer and Liam Kruer, *Small maximal
integer Sidon sets by finite phase colorings*, manuscript dated 2 November 2026
(12 pp.); the edition read is named on the
[[additive_bases/howe_2026_small_maximal_integer_sidon_sets_finite_phase_colorings/_index|source card]].

## Statement

**Proposition 1.2** (p. 1). Every maximal Sidon set
$A\subseteq\{1,\ldots,N\}$ has $|A|\ge(N/3)^{1/3}$.

## Proof pointer

P. 2. A point $x\notin A$ of the interval is blocked only through
$x+a=b+c$ or $2x=a+b$ with $a,b,c\in A$, so $\{1,\ldots,N\}$ lies in
$A\cup(A+A-A)$ together with the integral midpoints of pairs from $A$. With
$m=|A|\ge1$ this gives $N\le m+m^3+m^2\le3m^3$. The paper recalls the
argument as the standard counting bound.

## Dependencies

None.

Read depth: claims checked. The statement and its proof were read clause by
clause on the print.

## Bears on

- [[../wiki/problems/additive_bases/E0156/_index|Problem 156]]: with
  [[additive_bases/howe_2026_small_maximal_integer_sidon_sets_finite_phase_colorings/theorem_1_1|Theorem 1.1]], the least maximal Sidon set in
  $\{1,\ldots,N\}$ has size of order $N^{1/3}$, up to constant factors.
