---
name: graph_coloring/hodor_et_al_2026_proof_gyarfas_sumner_conjecture/gyarfas_sumner
title: GS.gyarfas_sumner
desc: |
  The Lean theorem bounds the chromatic number of every finite graph
  with clique number at most $k$ and no induced copy of a given finite
  tree $T$, uniformly in the order of the graph.
created: 2026-12-20T02:39:18Z
updated: 2026-12-22T02:30:42Z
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

**Read status.** Proof verified by
[[graph_coloring/hodor_et_al_2026_proof_gyarfas_sumner_conjecture/evidence/verify/replay_receipt|kernel replay]]
on 2026-12-22. Plasma AI rebuilt the development on Lean `v4.36.0` and
Comparator accepted the solution against `Challenge.lean`. The
[[graph_coloring/hodor_et_al_2026_proof_gyarfas_sumner_conjecture/evidence/verify/statement_fidelity/grade|graded statement review]]
confirms that the embedding preserves and reflects adjacency and that
$c$ is chosen before the host graph.

**Bears on.** With $k=2$ the bound applies to all finite induced
subgraphs of a triangle-free graph omitting $T$. The
[[graph_coloring/hodor_et_al_2026_proof_gyarfas_sumner_conjecture/evidence/verify/statement_fidelity/report|compactness argument]]
then gives the finite-tree assertion of
[[../wiki/problems/graph_coloring/E0738/_index|Problem 738]].
