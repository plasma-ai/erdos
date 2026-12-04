---
name: integer_sequences/howe_2026_three_parts_erdos_problem_12_counting_functions_reciprocal_sums/lemma_4_1
title: "Lemma 4.1 (pp. 6–8): separated rough blocks of a property-P set"
desc: |
  States that if E in [X,2X) and T in [Y,2Y) are D-rough subsets of one
  set with property P, with Y/X = K between 16 and D^{c_0}, then their
  normalized densities u and v satisfy sqrt(u) v << K^{-1/8}.
created: 2026-11-17T17:10:00Z
updated: 2026-12-04T06:39:17Z
---

***

**Source.** Lemma 4.1, p. 6, with its proof on pp. 6–8, of
Will Howe, Grant Huffman, Jensen Kohlmeyer and Liam Kruer, *The three parts
of Erdős Problem 12: counting functions and reciprocal sums*, manuscript dated 5
November 2026 (16 pp.); the edition read is named on the
[[integer_sequences/howe_2026_three_parts_erdos_problem_12_counting_functions_reciprocal_sums/_index|source card]].

## Setting

P. 2. An integer is $D$-rough if it has no prime factor at most $D$. The
constants $D_0$ and $c_0$ are those of Lemma 3.2 (p. 5).

## Statement

**Lemma 4.1** (p. 6). Let $D\ge D_0$, let $X<Y$ be powers of two with
$X\ge D$, and put $K=Y/X$. Assume $16\le K\le D^{c_0}$. Suppose that
$E\subseteq[X,2X)$ and $T\subseteq[Y,2Y)$ are $D$-rough subsets of one set with
Property P. With

$$
U=\log D,\qquad u=\frac{U|E|}X,\qquad v=\frac{U|T|}Y,
$$

one has $\sqrt u\,v\ll K^{-1/8}$ (4.1).

## Proof pointer

Pp. 6–8. On $\mathbb Z/M\mathbb Z$, $M=32Y$, the function $b$ spreading
$U\mathbf 1_E$ over the multiples $2ka$, $k\in[K/4,4K]$, is compared with an
interval-smoothed $b_0$ of the same mean:
$\|B-B_0\|_{\ell^\infty}\ll\alpha u^{-1/2}K^{-2/9}$ by a frequency dichotomy
(4.3), and $\|B-B_0\|_{\ell^9}\ll\alpha u^{-1/2}K^{-1/8}$ after interpolation
with
[[integer_sequences/howe_2026_three_parts_erdos_problem_12_counting_functions_reciprocal_sums/lemma_3_1|Lemma 3.1]]
on a prime band (4.4). The correlation $\mathbb E\,t(x)t(y)b(x+y)$ vanishes,
since $x+y=2ka$ with $x,y>a$ contradicts Property P for $x\ne y$ and roughness
for $x=y$, while its $b_0$ version is at least $c\alpha v^2$.

## Dependencies

[[integer_sequences/howe_2026_three_parts_erdos_problem_12_counting_functions_reciprocal_sums/lemma_3_1|Lemma 3.1]] and Lemma 3.2 (p. 5).

Read depth: claims checked. The statement was read clause by clause on the
print; the proof was read but not checked line by line.

## Bears on

- [[../wiki/problems/integer_sequences/E0012/_index|Problem 12]]: the near-range input to [[integer_sequences/howe_2026_three_parts_erdos_problem_12_counting_functions_reciprocal_sums/lemma_5_2|Lemma 5.2]].
