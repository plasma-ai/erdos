---
name: group_theory/lecomte_2026_abelian_covers_index_centre_group/theorem_1_1
title: Theorem 1.1, the covering profile
desc: |
  Lecomte claims the exact covering number under any bound on pairwise
  noncommuting sets and classifies the maximizers for $n\ge9$.
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

***

**Statement.** In the
[[group_theory/lecomte_2026_abelian_covers_index_centre_group/_index|November preprint]]
(p. 2), consider all groups, finite or infinite, with no more than $n$
pairwise noncommuting elements. Write $h(n)$ for the largest minimum
number of Abelian subgroups needed to cover such a group and $\zeta(n)$
for the largest index of the center under the same restriction. For
positive integers $n$ Lecomte claims

$$
h(n)=
\begin{cases}
1 & n=1,2,\\
n & 3\le n\le6,\\
10 & n=7,8,\\
1+2^{\lfloor(n-1)/2\rfloor} & n\ge9.
\end{cases}
$$

For $n\ge3$ he claims $h(n)=1+\sqrt{\zeta(n)}$. For $n\ge9$ he states
that the maximizers of either quantity are exactly the groups isoclinic
to an extraspecial $2$-group of order $2^{1+2\lfloor(n-1)/2\rfloor}$.

**Proof pointer.** The reduction on p. 3 uses Zarrin's finite
representatives up to isoclinism. Section 3 supplies examples. Section 7
combines the bounds of Propositions 4.1 and 6.1. They use alternating
commutator forms and centralizers, with the small nonsolvable cases
depending on the classification result of Abdollahi and coauthors [2].
Only the comparison with $\zeta$ uses the companion paper's
[[group_theory/lecomte_2026_exact_central_index_profile_groups_bounded_noncommutativity/theorem_1_1|Theorem 1.1]]
and
[[group_theory/lecomte_2026_exact_central_index_profile_groups_bounded_noncommutativity/theorem_1_2_v|Theorem 1.2(v)]],
extended by
[[group_theory/lecomte_2026_exact_central_index_profile_groups_bounded_noncommutativity/corollary_1_4|Corollary 1.4]].

**Read status.** Claims checked against pp. 1–3 of version 1 on 20 December
2026. The proof outline and concluding deductions were read, without
independent verification.

**Bears on.**

- [[../wiki/problems/group_theory/E0117/_index|Problem 117]] for all $n\ge1$.
