---
name: integer_sequences/howe_2026_three_parts_erdos_problem_12_counting_functions_reciprocal_sums/proposition_7_3
title: "Proposition 7.3 (pp. 12–13): odd primitive sets with property P"
desc: |
  States that every odd primitive set with property P has reciprocal sum
  bounded by one absolute constant.
created: 2026-11-17T17:10:00Z
updated: 2026-11-29T02:49:37Z
---

***

**Source.** Proposition 7.3, p. 12, with its proof on pp. 12–13, of
Will Howe, Grant Huffman, Jensen Kohlmeyer and Liam Kruer, *The three parts
of Erdős Problem 12: counting functions and reciprocal sums*, manuscript dated 5
November 2026 (16 pp.); the edition read is named on the
[[integer_sequences/howe_2026_three_parts_erdos_problem_12_counting_functions_reciprocal_sums/_index|source card]].

## Setting

P. 2. A set is primitive if no two distinct members divide one another. The
fibers, prefixes and scores $W_g=\log(2P^+(g))\,\mathcal H(Q_g)$ are those of
Section 6 (pp. 10–11); by Lemma 6.1 it suffices to bound
$\mathbb E\sum_{g>1\text{ a prefix}}W_g$ (6.3).

## Statement

**Proposition 7.3** (p. 12). Every odd primitive set $A$ with Property P
satisfies $\mathcal H(A)\ll1$, with one absolute constant.

## Proof pointer

Pp. 11–13. Prime coordinates are processed in increasing order; at a scored
prefix the least terminal prime $p_g$ is scheduled as a pending guard, and
activating a guard ends a ready stage and starts a delay up to
$(MP_*)^{A_0}$. With $k$ active guards each scored prefix has
$W_g\ll2^{-k}(1+k)\log r/\log p_g$ by [[integer_sequences/howe_2026_three_parts_erdos_problem_12_counting_functions_reciprocal_sums/lemma_5_2|Lemma 5.2]] (7.1). A
ready stage costs $O(2^{-k}(1+k))$ in expectation (Lemma 7.1, p. 12), by
splitting large changes of the pending minimum from the rest and summing
$\log r/r$ up to the activated prime (7.2), and so does a delay (Lemma 7.2,
p. 12), by Mertens's estimate; summing over $k$ and restoring repeated copies
and small primes bounds (6.3). Section 9 (pp. 13–15) gives the finite form
with explicit budgets (9.4) and (9.5).

## Dependencies

[[integer_sequences/howe_2026_three_parts_erdos_problem_12_counting_functions_reciprocal_sums/lemma_5_1|Lemma 5.1]], [[integer_sequences/howe_2026_three_parts_erdos_problem_12_counting_functions_reciprocal_sums/lemma_5_2|Lemma 5.2]], Lemma 6.1 and [[integer_sequences/howe_2026_three_parts_erdos_problem_12_counting_functions_reciprocal_sums/lemma_6_2|Lemma 6.2]].

Read depth: claims checked. The statement was read clause by clause on the
print; the proofs of Lemmas 7.1 and 7.2 and Section 9 were read but not
checked line by line.

## Bears on

- [[../wiki/problems/integer_sequences/E0012/_index|Problem 12]]: with the reduction of Section 8 it gives [[integer_sequences/howe_2026_three_parts_erdos_problem_12_counting_functions_reciprocal_sums/theorem_1_3|Theorem 1.3]].
