---
name: additive_bases/iqbal_2026_uniform_bounds_restricted_order_asymptotic_additive_bases/theorem_2
title: "Theorem 2 on bounded gaps with exactly a fixed number of summands"
desc: |
  Iqbal claims that for each ordinary order bound there is a fixed number
  of distinct summands whose sums have bounded gaps for every such basis.
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

***

**Source.** Rahim Iqbal,
[[additive_bases/iqbal_2026_uniform_bounds_restricted_order_asymptotic_additive_bases/_index|Uniform Bounds on the Restricted Order of Asymptotic Additive Bases]],
`paper.tex`, Theorem 2 in Section 1, proof in Section 4.
`Erdos338/Main.lean`, lines 40–44, `hhp_2007_conjecture_1`.

**Statement.** For each integer $h\ge2$, Iqbal claims that some integer
$K_0\ge1$ works for every $A\subseteq\mathbb Z_{\ge0}$ of ordinary
asymptotic order at most $h$. There exist integers $G,N_0\ge0$, allowed
to depend on $A$, such that for every integer $n\ge N_0$, the interval
$[n,n+G]$ contains a sum of exactly $K_0$ distinct elements of $A$.

**Proof.** Use the progression in Section 4, Lemma 5, with no deletions
and set $K_0=K(h,0)$. Add unused elements of a fixed set of $2K_0$ members
of $A$ to each representation until its size is exactly $K_0$. This shifts
the sum by at most the sum of that fixed set.

**Read status.** Claims checked. Read the manuscript statement and proof
and the corresponding Lean declaration without verification or replay.

## Bears on

- [[../wiki/problems/additive_bases/E0338/_index|Problem 338]] concerns
  coverage of all large integers. The gap bound also concerns bases with
  infinite restricted order.
