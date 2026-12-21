---
name: extremal_graph_theory/leung_2026_formal_conjectures_proofs/erdos_569
title: Leung's Erdos569.erdos_569
desc: |
  Claims that for each $k\ge1$ the infimum of the positive real
  coefficients in the odd-cycle Ramsey inequality is $2k+1$.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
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
claimed infimum is $2k+1$, the answer sought in
[[../wiki/problems/ramsey_theory/E0569/_index|Problem 569]].

**Proof pointer.** The solution applies `erdos_569_proof`. In
`Erdos569/Proof.lean`, `erdos_569_upper_bound` treats positive edge
counts, including a separate second-neighborhood argument for the
five-cycle. The lower bound uses $K_2$. The registry abstract mentions
stars and blowups, but `lower_bound_C` invokes `lower_bound_graphRamsey_K2`.

**Read status.** Claims checked. The statement, definitions, final
deduction and parts of the upper and lower bounds were read on
2026-12-20. The proof was not verified or built.
