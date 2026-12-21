---
name: group_theory/lecomte_2026_eventual_exactness_rigidity_abelian_covers_groups/theorem_1_1
title: Theorem 1.1, exactness and rigidity
desc: |
  For $n\ge63$ Lecomte claims that $h(n)=2^{\lfloor(n-1)/2\rfloor}+1$,
  with equality characterized by the derived subgroup and central quotient.
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

***

**Statement.** In the
[[group_theory/lecomte_2026_eventual_exactness_rigidity_abelian_covers_groups/_index|October preprint]]
(pp. 1–2) let $a(G)$ be the fewest Abelian subgroups covering $G$ and
$\omega(G)$ the largest size of a pairwise noncommuting subset. For each
integer $n\ge63$, put $m=\lfloor(n-1)/2\rfloor$. Lecomte claims

$$
h(n)=\sup_{\omega(G)\le n} a(G)=2^m+1,
$$

over all groups, including infinite ones. Among groups satisfying the
bound, equality is claimed precisely when $G'\cong C_2$ and
$G/Z(G)\cong\mathbb F_2^{2m}$, in which case $\omega(G)=2m+1$.

**Proof pointer.** Lemma 2.1 uses Neumann's and Schur's theorems to
reduce to a finite group with the same four invariants. Section 5
combines Propositions 3.1 and 4.1 at even $n\ge64$. The first reduces
possible equality to a class-two $2$-group and the second isolates the
scalar symplectic form. Lemma 2.2 supplies the matching examples. An odd
bound and its successor give the same $m$.

**Read status.** Claims checked on 20 December 2026 against pp. 1–2 of
version 1. The finite reduction and §5 were read for the proof outline,
without independent verification.

**Bears on.**

- [[../wiki/problems/group_theory/E0117/_index|Problem 117]] for all
  sufficiently large $n$.
