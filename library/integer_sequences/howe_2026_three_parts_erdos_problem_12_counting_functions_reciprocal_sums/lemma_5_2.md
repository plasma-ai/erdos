---
name: integer_sequences/howe_2026_three_parts_erdos_problem_12_counting_functions_reciprocal_sums/lemma_5_2
title: "Lemma 5.2 (pp. 8–10): prime sets with property P under opposite-class guards"
desc: |
  States that a set of primes above Y with property P, avoiding one class of
  each opposite pair of nonzero residues modulo k odd guard primes of product
  M with Y >= M^{A_0}, has reciprocal sum at most C 2^{-k}(1+k)/log(2Y).
created: 2026-11-17T17:10:00Z
updated: 2026-11-29T02:49:37Z
---

***

**Source.** Lemma 5.2, p. 8, with its proof on pp. 9–10, of
Will Howe, Grant Huffman, Jensen Kohlmeyer and Liam Kruer, *The three parts
of Erdős Problem 12: counting functions and reciprocal sums*, manuscript dated 5
November 2026 (16 pp.); the edition read is named on the
[[integer_sequences/howe_2026_three_parts_erdos_problem_12_counting_functions_reciprocal_sums/_index|source card]].

## Setting

P. 1. Property P and $\mathcal H$ as on [[integer_sequences/howe_2026_three_parts_erdos_problem_12_counting_functions_reciprocal_sums/theorem_1_3|Theorem 1.3]].

## Statement

**Lemma 5.2** (p. 8). There are absolute constants $A_0\ge3$ and $C$ with the
following property. Let $Q\subseteq[Y,\infty)$ be a set of primes with
Property P. Let $q_1,\ldots,q_k<Y$ be distinct odd primes, and set
$M=q_1\cdots q_k$, $\delta=2^{-k}$, with $M=1$ if $k=0$. Suppose $Y\ge M^{A_0}$
and, for each $q_i$, the residues of $Q$ occupy at most one member of every
pair of opposite nonzero classes modulo $q_i$. Then

$$
\mathcal H(Q)\le C\frac{\delta(1+k)}{\log(2Y)}.
$$

## Proof pointer

Pp. 9–10. Light dyadic bins contribute $O(\delta/\log Y)$. From the first
heavy bin $[U,2U)$: in the near range $[U,V_0]$, [[integer_sequences/howe_2026_three_parts_erdos_problem_12_counting_functions_reciprocal_sums/lemma_4_1|Lemma 4.1]]
limits how many bins can be dense, giving (5.6); in the middle range
$[V_0,L]$ the selected primes of the heavy bin restrict later bins, and the
analytic large sieve gives (5.7); in the far range the guards together with
selected internal primes, and then the later primes themselves, serve as
moduli for Brun–Titchmarsh (5.1).

## Dependencies

[[integer_sequences/howe_2026_three_parts_erdos_problem_12_counting_functions_reciprocal_sums/lemma_4_1|Lemma 4.1]], [[integer_sequences/howe_2026_three_parts_erdos_problem_12_counting_functions_reciprocal_sums/lemma_5_1|Lemma 5.1]], Brun–Titchmarsh and the analytic large sieve.

Read depth: claims checked. The statement was read clause by clause on the
print; the proof was read but not checked line by line.

## Bears on

- [[../wiki/problems/integer_sequences/E0012/_index|Problem 12]]: the per-fiber bound (7.1) that the guard schedule of
  [[integer_sequences/howe_2026_three_parts_erdos_problem_12_counting_functions_reciprocal_sums/proposition_7_3|Proposition 7.3]] sums.
