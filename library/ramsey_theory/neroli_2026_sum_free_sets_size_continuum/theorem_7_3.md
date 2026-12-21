---
name: ramsey_theory/neroli_2026_sum_free_sets_size_continuum/theorem_7_3
title: Theorem 7.3 on a regular continuum
desc: |
  States that regularity of the continuum suffices for avoidance of any
  sum-free set of reals.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Statement.**
[[ramsey_theory/neroli_2026_sum_free_sets_size_continuum/_index|Neroli]],
Theorem 7.3 (p. 20). Suppose $\mathfrak c$ is regular and
$S\subseteq\mathbb R$ satisfies $S\cap(S+S)=\varnothing$. The paper
claims that there is an $A\subseteq\mathbb R$ of size $\mathfrak c$ with
$S\cap(A\cup(A+A))=\varnothing$. Both sums include doubles.

**Proof pointer.** Section 7 credits
[[ramsey_theory/dominik_o22_2026_erdos_949_regular_continuum/erdos_949_of_is_regular|Dominik-O22's argument]].
Assuming every avoiding set is small, the proof removes small exceptional
sets for the multipliers $2,3,5$ to find $f\in S$ with $4f,6f,10f\in S$.
This contradicts $4f+6f=10f$.

**Read status.** Claims checked. The statement and its deduction from
the preceding lemmas were read on 2026-12-20. Those lemmas were not
verified.
