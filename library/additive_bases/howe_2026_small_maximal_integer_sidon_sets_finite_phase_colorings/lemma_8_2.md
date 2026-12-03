---
name: additive_bases/howe_2026_small_maximal_integer_sidon_sets_finite_phase_colorings/lemma_8_2
title: "Lemma 8.2 (p. 9): a maximal completion of the seed and anchors has at most 14p elements"
desc: |
  States that under the parameter conditions (8.1) some maximal Sidon subset
  of [0,N) containing the seed and anchors has at most 14p elements.
created: 2026-11-17T16:27:05Z
updated: 2026-11-17T16:27:05Z
---

***

**Source.** Lemma 8.2, p. 9, with Lemma 8.1 (p. 9), of
Will Howe, Grant Huffman, Jensen Kohlmeyer and Liam Kruer, *Small maximal
integer Sidon sets by finite phase colorings*, manuscript dated 2 November 2026
(12 pp.); the edition read is named on the
[[additive_bases/howe_2026_small_maximal_integer_sidon_sets_finite_phase_colorings/_index|source card]].

## Setting

Pp. 8–9. Fix an alphabet with its periodic word of period $R$
([[additive_bases/howe_2026_small_maximal_integer_sidon_sets_finite_phase_colorings/proposition_7_1|Proposition 7.1]]), odd primes $r\le p$ and
$0\le T<K$ satisfying (8.1): $4(M+K+4)\le p$, $6KRr\le p$, $R\le r$,
$10p^2\le N$, $N<B_{r-1}$ and $\lfloor N/p\rfloor\le p^2$. Let $H$ be the
largest integer in $[0,r-1]$ with $B_H+Q_p+pM+1\le N$ (8.4), and
$S=C_p\cup\{A_h:0\le h\le H\}$, a Sidon set in $[0,N)$ of at most $2p$
elements. With $J=2p(M+2)$, Lemma 8.1 shows that every $x\notin S$ with
$p\nmid x$ and $B_{R-1}+J\le x<B_H+J$ is blocked: $S\cup\{x\}$ is not
Sidon.

## Statement

**Lemma 8.2** (p. 9). Under (8.1), some maximal Sidon subset of $[0,N)$
containing $S$ has at most $14p$ elements.

## Proof pointer

P. 9. By Lemma 8.1 every point a maximal extension adds lies in
$[0,B_{R-1}+J]\cup[B_H+J,N]\cup p\mathbb Z$. Each interval has diameter at
most $10p^2$, and a Sidon set of $m$ elements in an interval of diameter
$L$ has $m(m-1)\le2L+1$, so at most $5p$ points each; the multiples of
$p$, divided by $p$, form a Sidon set of diameter at most $p^2$, so at most
$2p$. Hence at most $2p+5p+5p+2p=14p$; translating by 1 moves the set into
$\{1,\ldots,N\}$.

## Dependencies

[[additive_bases/howe_2026_small_maximal_integer_sidon_sets_finite_phase_colorings/lemma_6_1|Lemma 6.1]] and [[additive_bases/howe_2026_small_maximal_integer_sidon_sets_finite_phase_colorings/proposition_7_1|Proposition 7.1]], through
Lemma 8.1 of the same source.

Read depth: claims checked. The statements of Lemmas 8.1 and 8.2 were read
clause by clause on the print, and the proofs were read but not checked line by
line.

## Bears on

- [[../wiki/problems/additive_bases/E0156/_index|Problem 156]]: a step of the
  construction behind [[additive_bases/howe_2026_small_maximal_integer_sidon_sets_finite_phase_colorings/theorem_1_1|Theorem 1.1]].
