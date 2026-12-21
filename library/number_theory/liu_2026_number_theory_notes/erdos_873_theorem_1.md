---
name: number_theory/liu_2026_number_theory_notes/erdos_873_theorem_1
title: Theorem 1 of JSP-000724 on reciprocal moments
desc: |
  Liu claims that every positive reciprocal moment of the lcm of k
  consecutive terms tends to zero uniformly over increasing sequences.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

**Source.** Peilin Liu, *Reciprocal moments of least common multiples of
consecutive terms*,
[version 1](https://github.com/peilinliu66-dev/number-theory-notes/blob/1dde1bf6063fa2469b7d0dcd6ddba22127ff6957/JSP-000724.md),
Theorem 1, dated 13 December 2026, posted 12 December UTC in the
[[number_theory/liu_2026_number_theory_notes/_index|collection]].
No license is stated in the note.

**Statement.** For every $s>0$ there are constants $C_s$ and $k_0(s)$
such that for every integer $k\ge k_0(s)$ and strictly increasing sequence
$A=(a_i)_{i\ge1}$ of positive integers, with
$L_{i,k}=\operatorname{lcm}(a_i,\ldots,a_{i+k-1})$,
$$
\sum_{i\ge1} L_{i,k}^{-s}\le C_s k^{-s/2}.
$$

**Proof pointer.** Put $\delta=s/4$ and take $r$ larger than both one
and the bound in
[[number_theory/liu_2026_number_theory_notes/erdos_886_theorem_1|Theorem 1 of JSP-000737]].
The $r$ divisors of $L_{i,r}$ in the block cannot all lie between $a_i$
and $a_i(1+L_{i,r}^{-\delta})$. Thus the difference of $a_i^{-\delta}$
and $a_{i+r-1}^{-\delta}$ controls $L_{i,r}^{-s/2}$ from above up to a
constant. Summation telescopes. For $k\ge r$ one also has $L_{i,k}\ge k$,
giving the remaining factor. This supplies the estimate for
[[number_theory/liu_2026_number_theory_notes/erdos_873|Corollary 2]] on
[[../wiki/problems/integer_sequences/E0873/_index|Problem 873]].

**Read status.** Claims checked. The statement and proof of the note
were read on 2026-12-20. Its short-interval input was read as a statement,
without verifying the proof.
