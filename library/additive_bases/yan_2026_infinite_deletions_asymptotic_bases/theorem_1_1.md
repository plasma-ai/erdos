---
name: additive_bases/yan_2026_infinite_deletions_asymptotic_bases/theorem_1_1
title: Yan's Theorem 1.1 on three-element deletions
desc: |
  Yan claims that at every order from three on, some basis loses coverage
  even at the next order after a suitable triple in any infinite subset is
  removed.
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

***

**Source.**
[[additive_bases/yan_2026_infinite_deletions_asymptotic_bases/_index|Yan]],
arXiv:2612.11282v1, p. 2, Theorem 1.1, (1.1)–(1.2).

**Statement.** Let $\mathbb N$ start at one and let $\Sigma_{\le h}(X)$
consist of sums of one to $h$ elements of $X$, with repetition. For each
integer $k\ge3$ Yan claims a set $A_k\subseteq\mathbb N$ satisfying
$\Sigma_{\le k}(A_k)=\mathbb N$ with infinitely many positive integers
outside $\Sigma_{\le k-1}(A_k)$. Each infinite $B\subseteq A_k$ contains
a three-element set $D$ such that infinitely many positive integers lie
outside $\Sigma_{\le k+1}(A_k\setminus D)$.

**Proof pointer.** Sections 3–4 construct the set used at order three.
Section 5 (pp. 13–14) shifts the construction and for $k\ge4$ takes
$\{1\}\cup\{(k-2)a:a\in A_3\}$. The residue class $-1$ modulo $k-2$
forces at least $k-3$ ones, transferring the missed integers by (5.1).

**Bears on.** [[../wiki/problems/additive_bases/E0881/_index|Problem 881]]
asks for a deletion of all of $B$. Since $A_k\setminus B$ is contained in
$A_k\setminus D$, the missed integers give both the minimality required and
the failure of coverage at the next order.

**Read status.** Claims checked on 2026-12-20. The definitions and theorem
on pp. 1–2 and the reduction in Section 5 were read. The construction in
Sections 3–4 was not checked.
