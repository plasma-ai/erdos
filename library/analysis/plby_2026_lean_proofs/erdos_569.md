---
name: analysis/plby_2026_lean_proofs/erdos_569
title: Erdos569.erdos_569 on the sharp odd-cycle coefficient
desc: |
  States that the least real coefficient of $e(H)$ in the uniform upper
  bound for $R(C_{2k+1},H)$ is $2k+1$ for every $k\ge1$.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

**Source.** Boris Alexeev's
[[analysis/plby_2026_lean_proofs/_index|lean-proofs]],
[src/latest/ErdosProblems/Erdos569.lean](https://github.com/plby/lean-proofs/blob/8822f7ddef30fadbd92e1c6ab4ed897af356af5e/src/latest/ErdosProblems/Erdos569.lean),
`Erdos569.erdos_569`, Lean 4.33.0. The file credits Cambie and
Freschi's June 2026 paper and names no formal author. Its header gives
Apache-2.0. The file dates from 26 August 2026 UTC and was public by
[23 September](https://github.com/TheJustinSunPrize/awards/pull/4268).

**Statement.** For every integer $k\ge1$, the file claims that $2k+1$
is the least real $c$ such that $R(C_{2k+1},H)\le c\,e(H)$ for every
finite simple graph $H$ without isolated vertices. Copies need not be
induced. This gives the coefficient in
[[../wiki/problems/ramsey_theory/E0569/_index|Problem 569]].

**Proof pointer.** The alias `erdos569` combines `odd_cycle_bound` with
the one-edge lower bound. The upper bound uses the
[[analysis/plby_2026_lean_proofs/erdos_569_cycle_bound|additive estimate]]
for $e(H)\ge1$ and treats the empty graph separately.

**Read status.** Claims checked. The statement and top-level deductions
were read on 2026-12-20. No Lean code was built or replayed.
