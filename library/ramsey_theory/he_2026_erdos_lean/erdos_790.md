---
name: ramsey_theory/he_2026_erdos_lean/erdos_790
title: Erdos790.erdos_790
desc: |
  HongJin HE's Lean formalization of Korsky's lower bound on the size of
  sum-free subsets and its consequences for the two questions of Problem 790.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

**Source.** HongJin HE,
[[ramsey_theory/he_2026_erdos_lean/_index|erdos-lean]],
[`ErdosLean/Erdos790`](https://github.com/hongjin-he/erdos-lean/tree/afdea20c9e778d75173d8a13cf7e6548157386b6/ErdosLean/Erdos790),
18 September 2026 UTC. The repository's `LICENSE` gives Apache 2.0
(read 20 December 2026).

**Statement.** In `Statement.lean` let $l(n)$ be the largest $k$ such that
each $n$-element set of integers contains a subset $B$ of size at least $k$
in which no $x\in B$ equals the sum of a subset of $B\setminus\{x\}$ of
size at least two. The theorem `erdos_790` of `Main.lean` states
`Erdos790Answer`. For some $c>0$ and all $n\ge2$,

$$
l(n)\ge\frac{cn}{(\log n)^2}.
$$

It also states $l(n)\le n$ for all $n$, $l(n)/\sqrt n\to\infty$ and
$l(n)\ge n^{1-\epsilon}$ eventually for each $\epsilon>0$. Thus there is no
$c>0$ for which $l(n)<n^{1-c}$ infinitely often. These are the answers yes
and no to the two specific questions of
[[../wiki/problems/additive_combinatorics/E0790/_index|Problem 790]].

**Proof pointer.** The file credits Samuel Korsky's Theorem 1. In
`positive_case` it averages over colorings of the dyadic indices and takes
a large color class avoiding the forbidden indices. The sign split in
`general_case` passes to arbitrary integers. The last proof takes
$c=1/1024$.

**Read status.** Claims checked against `Statement.lean` and `Main.lean`
on 20 December 2026. The assembly was read for the argument above. The
imported proofs were not checked and the development was not built here.
