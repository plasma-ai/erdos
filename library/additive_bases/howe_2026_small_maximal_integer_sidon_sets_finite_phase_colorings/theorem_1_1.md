---
name: additive_bases/howe_2026_small_maximal_integer_sidon_sets_finite_phase_colorings/theorem_1_1
title: "Theorem 1.1 (p. 1): maximal Sidon sets in {1,...,N} of size O(N^{1/3})"
desc: |
  States that there are absolute constants C > 0 and N_0 such that for every
  N at least N_0 some maximal Sidon set in {1,...,N} has at most C N^{1/3}
  elements.
created: 2026-11-17T16:27:05Z
updated: 2026-11-29T03:40:14Z
---

***

**Source.** Theorem 1.1, p. 1, with its proof in Section 9, pp. 9–10, of
Will Howe, Grant Huffman, Jensen Kohlmeyer and Liam Kruer, *Small maximal
integer Sidon sets by finite phase colorings*, manuscript dated 2 November 2026
(12 pp.); the edition read is named on the
[[additive_bases/howe_2026_small_maximal_integer_sidon_sets_finite_phase_colorings/_index|source card]].

## Setting

P. 1. A set of integers is Sidon when $a+b=c+d$ with $a,b,c,d$ in it forces
$\{a,b\}=\{c,d\}$ as multisets, so diagonal sums $2a$ count. A Sidon subset
of $\{1,\ldots,N\}$ is maximal when adding any other point of that interval
breaks the Sidon property; maximality is under inclusion, not cardinality.

## Statement

**Theorem 1.1** (p. 1). There are absolute constants $C>0$ and
$N_0\in\mathbb N$ such that for every integer $N\ge N_0$ some maximal Sidon
set $A\subseteq\{1,\ldots,N\}$ has $|A|\le CN^{1/3}$. Equivalently, the
least size $s(N)$ of a maximal Sidon set in $\{1,\ldots,N\}$ is
$O(N^{1/3})$.

## Proof pointer

Section 9, pp. 9–10. With the two alphabets and the modulus $K$ of
[[additive_bases/howe_2026_small_maximal_integer_sidon_sets_finite_phase_colorings/proposition_5_1|Proposition 5.1]] and the periods of
[[additive_bases/howe_2026_small_maximal_integer_sidon_sets_finite_phase_colorings/proposition_7_1|Proposition 7.1]] fixed, an absolute $L_*$ and $n_0$ are
set (9.1). For $N\ge n_0^3$ with $n^3\le N<(n+1)^3$, Bertrand's postulate
gives primes $L_*n<p\le2L_*n$ and $n<r\le2n$; these satisfy the conditions
(8.1), and [[additive_bases/howe_2026_small_maximal_integer_sidon_sets_finite_phase_colorings/lemma_8_2|Lemma 8.2]] gives a maximal Sidon set of at most
$14p\le28L_*N^{1/3}$ elements, so $C=28L_*$ and $N_0=n_0^3$. The constants
are existential and not computed (Remark 9.1).

## Dependencies

[[additive_bases/howe_2026_small_maximal_integer_sidon_sets_finite_phase_colorings/proposition_5_1|Proposition 5.1]],
[[additive_bases/howe_2026_small_maximal_integer_sidon_sets_finite_phase_colorings/proposition_7_1|Proposition 7.1]] and
[[additive_bases/howe_2026_small_maximal_integer_sidon_sets_finite_phase_colorings/lemma_8_2|Lemma 8.2]], and Bertrand's postulate.

Read depth: claims checked. The statement and Section 9 were read clause by
clause on the print. The theorem is also what the Lean file recorded on the
[[../wiki/problems/additive_bases/E0156/claims/2026_11_03_howe_huffman_kohlmeyer_kruer|claim page]]
proves, against the formal-conjectures statement of the problem.

## Bears on

- [[../wiki/problems/additive_bases/E0156/_index|Problem 156]]: the theorem
  answers the question yes.
