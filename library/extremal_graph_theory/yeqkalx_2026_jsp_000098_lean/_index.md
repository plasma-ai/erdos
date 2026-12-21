---
name: extremal_graph_theory/yeqkalx_2026_jsp_000098_lean
title: Unconditional Lean 4 Formalization of JSP-000098 (Erdős Problem 81)
desc: |
  The development by yeqkalx claims the linear-error bound for chordal
  graphs and the eventual exact maximum without hypotheses on external
  packing or edge-coloring theorems.
license: MIT
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

# Unconditional Lean 4 Formalization of JSP-000098 (Erdős Problem 81)

[[extremal_graph_theory/_index|..]]

[[extremal_graph_theory/yeqkalx_2026_jsp_000098_lean/erdos_81_eventual_exact|erdos_81_eventual_exact]]: The formalization claims that the maximum clique partition number
of an $n$-vertex chordal graph equals $\lfloor n(n+1)/6\rfloor$ for
all sufficiently large $n$.

[[extremal_graph_theory/yeqkalx_2026_jsp_000098_lean/erdos_81_lower|erdos_81_lower]]: The Lean theorem claims a chordal graph requiring at least
$\lfloor n(n+1)/6\rfloor$ cliques for each $n$.

[[extremal_graph_theory/yeqkalx_2026_jsp_000098_lean/erdos_81_upper|erdos_81_upper]]: The all-orders Lean theorem claims an edge partition into at most
$n^2/6+Cn$ cliques for an absolute real $C$.

***

**Source.** `yeqkalx`,
[Lean proof of JSP-000098](https://github.com/yeqkalx/jsp-000098-lean/tree/95c2c8767bd04938adb3dbd8855e9e76aa8760e6),
16 December 2026. The
[prize submission](https://github.com/TheJustinSunPrize/awards/pull/5842)
credits the mathematics to Morluto and N0zoM1z0 and the formalization to
`yeqkalx`.

**License.** MIT in the [repository](https://github.com/yeqkalx/jsp-000098-lean)
file `LICENSE` read on 2026-12-20. The license and verification material
were added separately from the proof files. No file of this source is held.

**Results.** The formalization uses simple graphs on $\mathrm{Fin}\,n$.
A partition is a finite set of cliques such that each edge belongs to
exactly one of them. The smallest number of parts is $\operatorname{cp}$.
`Statement.lean`, line 295, identifies chordality with the absence of
an induced cycle of length at least four.

- [[extremal_graph_theory/yeqkalx_2026_jsp_000098_lean/erdos_81_upper|erdos_81_upper]]
  claims $\operatorname{cp}(G)\le n^2/6+Cn$ for every chordal graph.
- [[extremal_graph_theory/yeqkalx_2026_jsp_000098_lean/erdos_81_lower|erdos_81_lower]]
  gives the proposed witnesses at every order.
- [[extremal_graph_theory/yeqkalx_2026_jsp_000098_lean/erdos_81_eventual_exact|erdos_81_eventual_exact]]
  claims the maximum $\lfloor n(n+1)/6\rfloor$ for all large $n$.

**Read status.** Claims checked on 2026-12-20. Read the definitions,
main declarations, final proof steps, verification report and axiom log.
The imported proofs were not verified here. The report describes successful
kernel replays, but the three cited `leanchecker` logs are empty.

**Bears on.**

- [[../wiki/problems/extremal_graph_theory/E0081/_index|Problem 81]]. The upper
  theorem states the requested bound without the three external hypotheses
  of the September formalization.
