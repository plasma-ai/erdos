---
name: ramsey_theory/6l5uar_2026_erdos_811/theorem_1_7
title: "Theorem 1.7. A cyclic coloring criterion for exclusions"
desc: |
  The preprint claims exclusions for complete tripartite graphs with
  equal parts of size at least seven, cliques of order at least eleven
  and sufficiently dense graphs satisfying a percolation condition.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Statement.** [[ramsey_theory/6l5uar_2026_erdos_811/_index|Version 1.0.0]],
Theorem 1.7 (pp. 6--7), takes a graph $H$ with $v$ vertices and $m\ge1$
edges such that every proper vertex subset of size at least two has
some vertex outside it with at least two neighbors inside it.

The paper claims that one balanced $m$-coloring of $K_{mt+1}$, $t\ge1$,
without rainbow $H$ suffices to give arbitrarily large examples. For an
integer $r\ge1$ a sufficient condition for such a coloring at $t=2r$ is

$$
(2rm)_{v-1}r^m < |\operatorname{Aut}(H)|\binom{rm}{m},
$$

where $(x)_j$ denotes a falling factorial. The stated applications are
$K_{a,a,a}$ for $a\ge7$, $K_q$ for $q\ge11$, and graphs satisfying the
subset condition above a threshold $(1+o(1))v\log v$ edges. The argument
on p. 24 treats $m\ge(1+\varepsilon)v\log v$ for fixed $\varepsilon>0$
and large $v$.

**Proof pointer.** Section 6 uses lexicographic powers and a first
moment bound over translation orbits. It groups the $rm$ undirected
distances modulo $2rm+1$ randomly into $m$ classes of size $r$.

**Read status.** Claims checked on 2026-12-20 against the theorem and
selected proof steps in Section 6. The estimates were not verified.

## Bears on

- [[../wiki/problems/ramsey_theory/E0811/_index|Problem 811]]. The criterion
  excludes families beyond cliques.
