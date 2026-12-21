---
name: graph_coloring/hodor_et_al_2026_proof_gyarfas_sumner_conjecture/gyarfas_sumner
title: GS.gyarfas_sumner
desc: |
  The Lean statement bounds the chromatic number of every finite graph
  with clique number at most $k$ and no induced copy of a given finite
  tree $T$, uniformly in the order of the graph.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Source.**
[[graph_coloring/hodor_et_al_2026_proof_gyarfas_sumner_conjecture/_index|Hodor, Illingworth, Micek and Steiner]],
`Solution.lean`, `GS.gyarfas_sumner`, registered version 1.

**Statement.** For every finite tree $T$ and positive integer $k$ there
is a natural number $c$ such that any finite simple graph $G$ with
$\omega(G)\le k$ and no induced copy of $T$ is $c$-colorable.

**Proof pointer.** The proof takes the first component of `GS.fullResult`
in `GSProof/Result.lean`. That theorem applies `fromOrdinary18` with
`ordinary18`, `GS.listBound` and `coverSteps`.

**Read status.** Claims checked. The hypotheses, conclusion and final
assembly were read on 20 December 2026. The component proofs were not
checked and the Lean development was not built.

**Bears on.** With $k=2$ the bound applies to all finite induced
subgraphs of a triangle-free graph omitting $T$. The
[[graph_coloring/hong_2026_erdos_problem_738_de_bruijn_erdos_compactness_bridge/erdos_738|compactness argument]]
then gives [[../wiki/problems/graph_coloring/E0738/_index|Problem 738]].
