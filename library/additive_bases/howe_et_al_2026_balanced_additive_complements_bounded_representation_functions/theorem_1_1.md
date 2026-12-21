---
name: additive_bases/howe_et_al_2026_balanced_additive_complements_bounded_representation_functions/theorem_1_1
title: Theorem 1.1 of Howe, Huffman, Kohlmeyer and Kruer
desc: |
  A claimed pair of positive sequences has corresponding terms within five
  square roots of the second term and represents each integer from 16384
  onward between one and 47005 times.
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

***

**Source.**
[[additive_bases/howe_et_al_2026_balanced_additive_complements_bounded_representation_functions/_index|Howe, Huffman, Kohlmeyer and Kruer]],
Hexagon 2611.00758v1, p. 1, Theorem 1.1, (1.2)–(1.4).

**Statement.** The authors claim that there exist infinite sets of positive
integers $A=\{a_1<a_2<\cdots\}$ and $B=\{b_1<b_2<\cdots\}$ such that
$|a_i-b_i|\le5\sqrt{b_i}$ for each $i\ge1$, every integer $n\ge16384$ belongs
to $A+B$, and for every integer $n$ at most $47005$ pairs in $A\times B$
sum to $n$.

**Proof pointer.** Sections 2–4 construct matched blocks using powers of two
and three and prove coverage on each scale. Proposition 5.2 counts pairs by
the later of their two block indices. Section 6 compares the enumerations.
In `Erdos1145.lean`, lines 1925–1996, `convolution_eq_card` identifies
the count and `full_counterexample` states positivity, convergence of the
ratio, coverage from $16384$ and the bound on the convolution.

**Bears on.** [[../wiki/problems/additive_bases/E1145/_index|Problem 1145]]
asks whether that convolution has infinite limsup. Dividing the first
inequality by $b_i$ gives the required convergence $a_i/b_i\to1$.

**Read status.** Claims checked against p. 1 and the Lean statements on
2026-12-20. The proof outline and the count in Section 5 were read without
verification. The Lean proof was not built or replayed.
