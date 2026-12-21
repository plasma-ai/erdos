---
name: extremal_graph_theory/tokengrinder_2026_weaker_case_liu_meng_disproof_erdos_1111/erdos_1111
title: Erdos1111.erdos_1111
desc: |
  A Lean statement negating Problem 1111 by taking $t=4$ and $c=7$.
  The counterexamples need not be triangle-free.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Source.**
[[extremal_graph_theory/tokengrinder_2026_weaker_case_liu_meng_disproof_erdos_1111/_index|Tokengrinder]],
`Submission/Official.lean`, theorem `Erdos1111.erdos_1111`, at the revision
registered as PALOMAR-2026-12-19-000086 v1.

**Statement.** The theorem negates the following assertion. For every
pair of positive integers $t,c$ some integer $d\ge1$ works for all
finite simple graphs $G$ with $\chi(G)\ge d$ and no $t$-clique. Such
a graph must have disjoint sets $A,B$ with no edge between them and
with $\chi(G[A]),\chi(G[B])\ge c$. Interchanging the two sets if needed
gives the order of the inequalities in
[[../wiki/problems/extremal_graph_theory/E1111/_index|Problem 1111]].

**Proof pointer.** The proof applies `not_conjecture` from
`Submission/Disproof.lean`. There `LiuMeng.counterexample` states that for
each $d\ge1$ a finite graph of chromatic number at least $d$ with no
four-clique has no such pair for $c=7$. Its proof combines expansion
and sparsity conditions on blocks with an estimate excluding four-cliques.
The instance $t=4$, $c=7$ suffices to contradict the universal quantifier.

**Read status.** Claims checked in the two Lean files, including the
definition of `Anticomplete` and the reduction to the fixed instance.
Neither the proof nor the registry's checks were replayed here.
