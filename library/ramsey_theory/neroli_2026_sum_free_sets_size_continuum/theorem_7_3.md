---
name: ramsey_theory/neroli_2026_sum_free_sets_size_continuum/theorem_7_3
title: Theorem 7.3 on a regular continuum
desc: |
  Regularity of the continuum suffices for avoidance of any sum-free
  subset of the reals.
created: 2026-12-20T02:39:18Z
updated: 2026-12-22T05:02:36Z
---

***

**Statement.**
[[ramsey_theory/neroli_2026_sum_free_sets_size_continuum/_index|Neroli]],
Theorem 7.3 (p. 20). Suppose $\mathfrak c$ is regular and
$S\subseteq\mathbb R$ satisfies $S\cap(S+S)=\varnothing$. Then
there is an $A\subseteq\mathbb R$ of size $\mathfrak c$ with
$S\cap(A\cup(A+A))=\varnothing$. Both sums include doubles.

**Proof pointer.** Neroli credits
[[ramsey_theory/dominik_o22_2026_erdos_949_regular_continuum/erdos_949_of_is_regular|Dominik-O22]]
for the argument. Section 7, pp. 18–20, uses a covering by translates
in place of Lemma 2.7 of [2]. Suppose all avoiding sets are small,
meaning of size below $\mathfrak c$. For a fixed difference $d$, the
midpoints outside $S$ of pairs $b,b+d\in S$ form an avoiding set.
Regularity allows a small rational subspace to be closed under these
exceptions for the differences it contains.

The proof first controls dyadic scales in $[0,1]$, then extends to
larger dyadic scales by comparing three midpoints. Lemmas 7.1 and
7.2 and maximality imply that for each positive integer $q$, the
points $f\in S$ with both $qf$ and $2qf$ outside $S$ form a small
set. The covering implies $|S|=\mathfrak c$. Choose $f$ outside
the exceptions for $q=2,3,5$. Then $2f\notin S$ forces $4f\in S$.
Sum-freeness gives $3f,5f\notin S$, forcing $6f,10f\in S$. This
contradicts $4f+6f=10f$.

**Read status.** Proof verified for the regular case as presented
in §7, including both midpoint arguments and the use of regularity.
The
[[../wiki/problems/ramsey_theory/E0949/claims/evidence/verify/whole_claim/report|review]]
and [[../wiki/problems/ramsey_theory/E0949/claims/evidence/verify/whole_claim/grade|grade]]
check this written argument directly. They do not assess the
separate original proof or the formalizations.

## Bears on

- [[../wiki/problems/ramsey_theory/E0949/_index|Problem 949]]
  for a positive answer at every regular continuum.
