---
name: group_theory/lecomte_2026_exact_central_index_profile_groups_bounded_noncommutativity/theorem_1_1
title: Theorem 1.1, the central-index profile
desc: |
  Lecomte states an attained maximum for the central index of finite groups
  with bounded noncommuting subsets.
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

***

**Statement.** In the
[[group_theory/lecomte_2026_exact_central_index_profile_groups_bounded_noncommutativity/_index|central-index preprint]]
(p. 2), for an integer $k\ge1$ let $\zeta(k)$ be the supremum of
$[G:Z(G)]$ over finite groups whose pairwise noncommuting subsets have
size at most $k$. Lecomte claims the supremum is attained and equals

$$
M(k)=
\begin{cases}
1 & k=1,2,\\
(k-1)^2 & 3\le k\le6,\\
81 & k=7,8,\\
4^{\lfloor(k-1)/2\rfloor} & k\ge9.
\end{cases}
$$

**Proof pointer.** Section 1 gives examples from unitriangular groups and
extraspecial groups. For the upper bound §5.1 uses Proposition 3.4 for
nilpotent groups, Lemma 2.4 for small $k$, and centralizers to deal with
the remaining nonnilpotent groups.

**Read status.** Claims checked against p. 2 of version 1 on 20 December
2026. Only the outline and opening steps of §5.1 were read for the proof.

**Bears on.**

- [[../wiki/problems/group_theory/E0117/_index|Problem 117]] through the
  comparison of
  the two extremal functions.
