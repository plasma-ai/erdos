---
name: additive_combinatorics/geneson_2026_density_bounds_permutations_avoiding_monotone_arithmetic_progressions/theorem_1_1
title: "Theorem 1.1: sets of upper density 2/3 listable without monotone 3-term progressions"
desc: |
  Geneson's 2026 preprint states that alpha_N(3) >= 2/3 and alpha_Z(3) >= 2/3,
  by unions of separated interval blocks listed block by block, refuting
  LeSaulnier and Vijay's conjectured value alpha_N(3) = 1/2.
created: 2026-12-05T02:37:23Z
updated: 2026-12-05T02:37:23Z
---

***

## Statement

Here $\mathbb N=\{1,2,\ldots\}$. A set $S$ is 3-permutable when some listing
$p_0,p_1,\ldots$ of $S$, each element once, has no indices
$i_0<i_1<i_2$ and $d\ne0$ with $p_{i_j}=x+jd$ for $j=0,1,2$. Let
$\alpha_{\mathbb N}(3)$ be the supremum of the upper densities
$\limsup_n|S\cap[1,n]|/n$ of infinite 3-permutable $S\subseteq\mathbb N$, and
$\alpha_{\mathbb Z}(3)$ the supremum of
$\limsup_n|T\cap[-n,n]|/(2n+1)$ over infinite 3-permutable
$T\subseteq\mathbb Z$ (p. 1).

**Theorem 1.1** (p. 2). $\alpha_{\mathbb N}(3)\ge\frac23$ and
$\alpha_{\mathbb Z}(3)\ge\frac23$.

The paper notes (p. 2) that the first inequality disproves the conjecture of
LeSaulnier and Vijay that $\alpha_{\mathbb N}(3)=\frac12$
([[additive_combinatorics/lesaulnier_2011_permutations_avoiding_arithmetic_progressions/theorem_3|their Theorem 3 and closing paragraph]]),
and that the exact values of $\alpha_{\mathbb N}(3)$, $\beta_{\mathbb N}(3)$,
$\alpha_{\mathbb Z}(3)$ and $\beta_{\mathbb Z}(3)$ remain open.

**Source.** J. Geneson, *Density bounds for permutations avoiding monotone
arithmetic progressions*, arXiv:2608.12604v1 (12 August 2026), Theorem 1.1 on
p. 2, proved for $\mathbb N$ in Section 3 (pp. 4--5) and for $\mathbb Z$ in
Section 4 (pp. 6--7). A preprint with one arXiv version on 2026-12-05. The
edition is identified on the
[[additive_combinatorics/geneson_2026_density_bounds_permutations_avoiding_monotone_arithmetic_progressions/_index|source card]].

**Read status.** Claims checked: the statement and the definitions on p. 1
were read clause by clause in the arXiv v1 text layer. The proof for
$\mathbb N$ (Lemmas 3.1--3.3 and the density count, pp. 4--5) was read
through and its steps followed here; the proof for $\mathbb Z$ (Section 4)
was read for its structure only. Nothing here is independently reviewed.

## Proof pointer

For $\mathbb N$ (Section 3): put $M_0=1$ and, for $k\ge1$, $L_k=4M_{k-1}$,
$M_k=2L_k4^k$ and

$$
B_k=\bigcup_{j=0}^{k}\left[L_k4^j+M_{k-1},\,2L_k4^j\right]\cap\mathbb Z,
$$

a run of $k+1$ intervals, each the upper part of a doubling interval
$[L_k4^j,2L_k4^j]$ with its lowest $M_{k-1}$ values removed, placed at
ratio $4$. Each $B_k$ lies in $(M_{k-1},M_k]$. List each $B_k$ without
3-term progressions and concatenate the lists in increasing $k$. Lemma 3.1
shows that no 3-term progression, monotone or not, has terms both in
$[1,M_{k-1}]$ and in $B_k$: two small terms force a third term below
$2M_{k-1}$, and a small first term $a$ with a middle term $y$ in the $j$-th
interval puts $2y-a$ strictly between the $j$-th and the $(j+1)$-st
intervals, or above the last one. Every 3-term progression in the set
therefore lies in one block, where the block's own listing excludes it
(Lemma 3.3). The block $B_k$ fills a proportion of $[1,M_k]$ that tends to
$\frac23$, since its intervals hold about $L_k(4^{k+1}-1)/3$ integers and
$M_k=2L_k4^k$; this gives the upper density $\frac23$. Section 4 runs the
same scheme with symmetric blocks in $\mathbb Z$, where a progression meeting
two blocks has its middle term in the earlier block and so is not monotone.

## Dependencies

That every finite set of integers has an order with no monotone 3-term
progression (Corollary 2.3, which the paper takes from the order of Ardal,
Brown and Jungić on $\mathbb Z$), and Lemma 3.2, that an infinite order in
which every element has finitely many predecessors has order type $\omega$.

## Bears on

- [[../wiki/problems/additive_combinatorics/E0197/_index|Problem 197]]:
  Problem 197 asks whether the positive integers split into two sets, each of
  which can be permuted to avoid monotone 3-term progressions. A split needs
  $\alpha_{\mathbb N}(3)+\beta_{\mathbb N}(3)\ge1$, and LeSaulnier and Vijay's
  conjectured values $\frac12$ and $\frac14$ would fail that test. Theorem 1.1
  refutes the first of them; with $\beta_{\mathbb N}(3)\ge\frac14$ still the
  best lower bound, the test is undecided. The paper does not mention the
  problem. A preprint.
