---
name: extremal_graph_theory/leung_2026_formal_conjectures_proofs/erdos_569
title: Leung's Erdos569.erdos_569
desc: |
  Mira Leung proves that for each $k\ge1$ the least coefficient in the
  odd-cycle Ramsey inequality is $2k+1$.
created: 2026-12-20T02:30:32Z
updated: 2026-12-22T00:51:15Z
---

***

**Source.** Mira Leung,
[[extremal_graph_theory/leung_2026_formal_conjectures_proofs/_index|Formal Conjectures Proofs]],
[erdos-569](https://github.com/miraleung/formal-conjectures-proofs/tree/7cf6c8a74b007417e4252bd9a7b4db1e8b0da5ee/erdos-569),
`Solution.lean`, `Erdos569.erdos_569`. Palomar registered
[PALOMAR-2026-12-08-000002 v1](https://palomar-registry.org/entry?id=PALOMAR-2026-12-08-000002&version=1)
on 8 December 2026. The record and the Lean headers give Apache-2.0.

**Statement.** For each integer $k\ge1$, take the positive reals $c$
such that for every natural $m$ and every finite simple graph $H$ with
$m$ edges and all degrees positive one has $R(C_{2k+1},H)\le cm$. The
infimum is $2k+1$, the answer sought in
[[../wiki/problems/ramsey_theory/E0569/_index|Problem 569]].

**Proof pointer.** The solution applies `erdos_569_proof`. In
`Erdos569/Proof.lean`, `erdos_569_upper_bound` treats positive edge
counts, including a separate second-neighborhood argument for the
five-cycle. The lower bound uses $K_2$. The registry abstract mentions
stars and blowups, but `lower_bound_C` invokes `lower_bound_graphRamsey_K2`.

**Read status.** Proof verified for `Erdos569.erdos_569` by
[[extremal_graph_theory/leung_2026_formal_conjectures_proofs/evidence/verify/replay_receipt_2|kernel replay]]
and a
[[extremal_graph_theory/leung_2026_formal_conjectures_proofs/evidence/verify/statement_fidelity/erdos_569/report|statement review]]
[[extremal_graph_theory/leung_2026_formal_conjectures_proofs/evidence/verify/statement_fidelity/erdos_569/grade|graded independently]]
on 2026-12-22. The definitions, final deduction and parts of both bounds
were also read. The positive infimum excludes the empty set, whose
infimum in Lean is zero. For $m>0$ each ratio
$R(C_{2k+1},H)/m$ is a lower bound for the set of admissible coefficients,
so it is at most the infimum. For $m=0$ the only eligible graph is empty
and the Ramsey number is zero. The reviewed theorem gives neither the
sharper additive bound of
[[ramsey_theory/cambie_2026_general_bound_r_c_k_h/theorem_3|Cambie and Freschi]]
nor an even-cycle result.
