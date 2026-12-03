---
name: integer_sequences/howe_2026_three_parts_erdos_problem_12_counting_functions_reciprocal_sums/theorem_1_3
title: "Theorem 1.3 (p. 1): one constant bounds the reciprocal sum of every set with property P"
desc: |
  States that there is an absolute constant C such that every set A of
  positive integers with property P has sum of 1/a over A at most C, for
  finite and infinite sets alike.
created: 2026-11-17T17:10:00Z
updated: 2026-11-29T02:49:37Z
---

***

**Source.** Theorem 1.3, p. 1, with its proof in Section 8, p. 13, of
Will Howe, Grant Huffman, Jensen Kohlmeyer and Liam Kruer, *The three parts
of Erdős Problem 12: counting functions and reciprocal sums*, manuscript dated 5
November 2026 (16 pp.); the edition read is named on the
[[integer_sequences/howe_2026_three_parts_erdos_problem_12_counting_functions_reciprocal_sums/_index|source card]].

## Setting

P. 1. A set $A\subseteq\mathbb N=\{1,2,\ldots\}$ has Property P if there are
no pairwise distinct $a,b,c\in A$ with $a<b$, $a<c$ and $a\mid b+c$; equal
larger summands are not a forbidden triple. $\mathcal H(A)=\sum_{a\in A}1/a$.

## Statement

**Theorem 1.3** (p. 1, Part (iii), with a uniform bound). There is an absolute
constant $C$ such that every set $A\subseteq\mathbb N$ with Property P satisfies

$$
\mathcal H(A)=\sum_{a\in A}\frac1a\le C.
$$

The same constant applies to finite and infinite sets.

## Proof pointer

Section 8, p. 13. It suffices to bound $\mathcal H(B)$ for finite $B$ with
Property P. Each non-minimal element under divisibility is assigned to a
minimal proper divisor $c$; no $c$ receives two elements, since it would
divide their sum and both exceed it, and each assigned element is at least
$2c$, so $\mathcal H(B)\le\frac32\mathcal H(C)$ for the primitive set $C$ of
minimal elements (8.1). Splitting $C$ by the $2$-adic valuation into the odd
primitive sets $C_v=\{c/2^v:v_2(c)=v\}$ and applying [[integer_sequences/howe_2026_three_parts_erdos_problem_12_counting_functions_reciprocal_sums/proposition_7_3|Proposition 7.3]]
gives $\mathcal H(B)\le3C_{\mathrm{odd}}$; monotone convergence extends the
bound to infinite sets.

## Dependencies

[[integer_sequences/howe_2026_three_parts_erdos_problem_12_counting_functions_reciprocal_sums/proposition_7_3|Proposition 7.3]].

Read depth: claims checked. The statement and Section 8 were read clause by
clause on the print. The theorem is also what the Lean file recorded on the
[[../wiki/problems/integer_sequences/E0012/claims/2026_11_11_howe_huffman_kohlmeyer_kruer|claim page]]
proves, the third part against the formal-conjectures statement and the uniform
form in the same closure.

## Bears on

- [[../wiki/problems/integer_sequences/E0012/_index|Problem 12]]: the theorem answers the third question yes, in the uniform form
  Erdős and Sárközy conjectured in 1970.
