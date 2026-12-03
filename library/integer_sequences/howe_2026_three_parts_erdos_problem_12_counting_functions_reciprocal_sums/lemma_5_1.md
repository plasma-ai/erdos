---
name: integer_sequences/howe_2026_three_parts_erdos_problem_12_counting_functions_reciprocal_sums/lemma_5_1
title: "Lemma 5.1 (p. 8): prime sets with property P"
desc: |
  States that every set of primes with property P has reciprocal sum
  bounded by one absolute constant.
created: 2026-11-17T17:10:00Z
updated: 2026-11-29T02:49:37Z
---

***

**Source.** Lemma 5.1, p. 8, with its proof on p. 8, of
Will Howe, Grant Huffman, Jensen Kohlmeyer and Liam Kruer, *The three parts
of Erdős Problem 12: counting functions and reciprocal sums*, manuscript dated 5
November 2026 (16 pp.); the edition read is named on the
[[integer_sequences/howe_2026_three_parts_erdos_problem_12_counting_functions_reciprocal_sums/_index|source card]].

## Setting

P. 1. Property P and $\mathcal H$ as on [[integer_sequences/howe_2026_three_parts_erdos_problem_12_counting_functions_reciprocal_sums/theorem_1_3|Theorem 1.3]].

## Statement

**Lemma 5.1** (p. 8). Every set $Q$ of primes with Property P satisfies
$\mathcal H(Q)\ll1$, with one absolute constant.

## Proof pointer

P. 8. After the prime $2$ and the range $[q,q^2]$ above the least odd prime
$q$, each element $r$ of $Q$ forces the later primes into one class of each
pair $\{a,-a\}$ of nonzero residues modulo $r$, since otherwise two later
primes have sum divisible by $r$. With $L_i=qp_1\cdots p_i$ the later primes
occupy at most a fraction $2^{-i-1}$ of the reduced classes modulo $L_i$, and
Brun–Titchmarsh in the form (5.1) bounds the mass in $[x_i,y_i)$ by $O(2^{-i})$;
the geometric series proves the claim.

## Dependencies

Brun–Titchmarsh in the form (5.1), p. 8.

Read depth: claims checked. The statement and proof were read clause by
clause on the print.

## Bears on

- [[../wiki/problems/integer_sequences/E0012/_index|Problem 12]]: bounds the prime fibers of the reduction, and the $k=0$ case of
  [[integer_sequences/howe_2026_three_parts_erdos_problem_12_counting_functions_reciprocal_sums/lemma_5_2|Lemma 5.2]].
