---
name: integer_sequences/howe_2026_three_parts_erdos_problem_12_counting_functions_reciprocal_sums/lemma_6_2
title: "Lemma 6.2 (p. 11): guards from earlier prefixes"
desc: |
  States that for prefix products h before g on one path with nonempty
  fibers and P^+(g) above the least prime p_h of the fiber of h, the fiber of
  g meets one class of each opposite pair modulo p_h, and the p_h are
  distinct.
created: 2026-11-17T17:10:00Z
updated: 2026-11-29T02:49:37Z
---

***

**Source.** Lemma 6.2, p. 11, with its proof on p. 11, of
Will Howe, Grant Huffman, Jensen Kohlmeyer and Liam Kruer, *The three parts
of Erdős Problem 12: counting functions and reciprocal sums*, manuscript dated 5
November 2026 (16 pp.); the edition read is named on the
[[integer_sequences/howe_2026_three_parts_erdos_problem_12_counting_functions_reciprocal_sums/_index|source card]].

## Setting

Pp. 10–11. $A$ is an odd primitive set with Property P;
$Q_g=\{p\text{ prime}:p\ge P^+(g),\ gp\in A\}$, so that
$\mathcal H(A)=\sum_g\mathcal H(Q_g)/g$ (6.1). Independent geometric
multiplicities $V_p$ with $\mathbb P(V_p=j)=(1-1/p)p^{-j}$ define a random list
of primes, whose initial products are prefix products; $g>1$ is one with
probability $\mu_g\asymp1/(g\log(2P^+(g)))$ (Lemma 6.1, p. 10). For a
nonempty $Q_g$, $p_g=\min Q_g$.

## Statement

**Lemma 6.2** (p. 11). Suppose $h$ and $g$ are prefix products on one path,
$h$ occurs earlier, $Q_h,Q_g\ne\emptyset$, and $P^+(g)>p_h$. Then the residues
of $Q_g$ occupy at most one class from each opposite pair of nonzero classes
modulo $p_h$. The terminal primes $p_h$ from distinct nonempty prefixes on a
path are distinct.

## Proof pointer

P. 11. Primitivity gives $(g/h,p_h)=1$; then $p+p'\equiv0\pmod{p_h}$ for
distinct $p,p'\in Q_g$ would give $hp_h\mid gp+gp'$ with both summands larger,
against Property P. Equal terminal primes for nested prefixes would
contradict primitivity.

## Dependencies

Property P and primitivity only.

Read depth: claims checked. The statement and proof were read clause by
clause on the print.

## Bears on

- [[../wiki/problems/integer_sequences/E0012/_index|Problem 12]]: supplies the guards of [[integer_sequences/howe_2026_three_parts_erdos_problem_12_counting_functions_reciprocal_sums/lemma_5_2|Lemma 5.2]] in the schedule of
  [[integer_sequences/howe_2026_three_parts_erdos_problem_12_counting_functions_reciprocal_sums/proposition_7_3|Proposition 7.3]].
