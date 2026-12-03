---
name: additive_bases/howe_2026_small_maximal_integer_sidon_sets_finite_phase_colorings/proposition_5_1
title: "Proposition 5.1 (p. 5): two covering alphabets give Sidon, sum-free tags modulo K for every p"
desc: |
  States that there are two covering alphabets and a modulus K such that for
  every integer p one of them, suitably shifted, has label residues modulo K
  whose pair sums determine the pair and which are sum-free.
created: 2026-11-17T16:27:05Z
updated: 2026-11-17T16:27:05Z
---

***

**Source.** Proposition 5.1, p. 5, of
Will Howe, Grant Huffman, Jensen Kohlmeyer and Liam Kruer, *Small maximal
integer Sidon sets by finite phase colorings*, manuscript dated 2 November 2026
(12 pp.); the edition read is named on the
[[additive_bases/howe_2026_small_maximal_integer_sidon_sets_finite_phase_colorings/_index|source card]].

## Statement

**Proposition 5.1** (p. 5). There are covering alphabets $L_1,L_2$ (in the
sense of [[additive_bases/howe_2026_small_maximal_integer_sidon_sets_finite_phase_colorings/proposition_4_2|Proposition 4.2]]) and an integer $K\ge1$ such
that for every integer $p\ge0$ one of them admits a shift
$T\in\{0,\ldots,K-1\}$ for which the residues
$v_\ell\equiv4p+T+\delta_\ell+2p\varepsilon_\ell\pmod K$ satisfy:
$v_i+v_j=v_k+v_l$ implies $\{i,j\}=\{k,l\}$, and $v_i+v_j\ne v_k$.

## Proof pointer

P. 5. Take $L_2$ with separation greater than $4M_1$ and
$K=4(M_1+M_2)+b_1^3+b_2^3+1$. A collision of label-pair sums in both
alphabets would give, after eliminating $p$, a difference in $L_2$ of size at
most $4M_1$, against its separation; so one alphabet has unique pair sums
modulo $K$. At most $b^3<K$ shifts break sum-freeness, so an allowed shift
exists. No theorem on primes in progressions is used.

## Dependencies

[[additive_bases/howe_2026_small_maximal_integer_sidon_sets_finite_phase_colorings/proposition_4_2|Proposition 4.2]].

Read depth: claims checked. The statement was read clause by clause on the
print, and the proof was read but not checked line by line.

## Bears on

- [[../wiki/problems/additive_bases/E0156/_index|Problem 156]]: a step of the
  construction behind [[additive_bases/howe_2026_small_maximal_integer_sidon_sets_finite_phase_colorings/theorem_1_1|Theorem 1.1]].
