---
name: analysis/plby_2026_lean_proofs/erdos_569_cycle_bound
title: Erdos569.cycle_bound for cycles of all lengths
desc: |
  States $R(C_\ell,H)\le(\ell-1)e(H)+1$ for all $\ell\ge3$ and all
  finite simple graphs $H$ without isolated vertices.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

**Source.** Boris Alexeev's
[[analysis/plby_2026_lean_proofs/_index|lean-proofs]],
[src/latest/ErdosProblems/Erdos569.lean](https://github.com/plby/lean-proofs/blob/8822f7ddef30fadbd92e1c6ab4ed897af356af5e/src/latest/ErdosProblems/Erdos569.lean),
`Erdos569.cycle_bound`, Lean 4.33.0. The file credits Cambie and
Freschi's June 2026 paper and names no formal author. Its header gives
Apache-2.0. The file dates from 26 August 2026 UTC and was public by
[23 September](https://github.com/TheJustinSunPrize/awards/pull/4268).

**Statement.** For every integer $\ell\ge3$ and finite simple graph $H$
without isolated vertices, the file claims
$R(C_\ell,H)\le(\ell-1)e(H)+1$. Copies need not be induced. This is the
additive bound of
[[ramsey_theory/cambie_2026_general_bound_r_c_k_h/theorem_3|Cambie and Freschi's Theorem 3]]
used for [[../wiki/problems/ramsey_theory/E0569/_index|Problem 569]].

**Proof pointer.** The proof splits into the triangle, the four-cycle
and lengths at least five, applying `ramseyAt_triangle`, `ramseyAt_c4`
and `ramseyAt_cycle_ge_five`, respectively.

**Read status.** Claims checked. The statement and top-level deductions
were read on 2026-12-20. No Lean code was built or replayed.
