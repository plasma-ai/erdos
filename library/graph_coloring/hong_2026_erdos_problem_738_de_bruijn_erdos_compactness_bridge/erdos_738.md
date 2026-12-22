---
name: graph_coloring/hong_2026_erdos_problem_738_de_bruijn_erdos_compactness_bridge/erdos_738
title: Erdos738.erdos_738
desc: |
  The Lean theorem states that each triangle-free graph with no finite
  coloring contains every finite tree as an induced subgraph.
created: 2026-12-20T02:39:18Z
updated: 2026-12-22T02:30:42Z
---

***

**Source.**
[[graph_coloring/hong_2026_erdos_problem_738_de_bruijn_erdos_compactness_bridge/_index|Hong's development]],
`Targets.lean`, `Erdos738.Target`, and `Erdos738Bridge.lean`,
`Erdos738.erdos_738`, registered version 1.

**Statement.** If a simple graph $G$ has infinite chromatic number
and no three-vertex clique, every finite tree $T$ embeds into $G$ by
an injection that preserves both adjacency and nonadjacency.

**Proof pointer.** If $G$ omits $T$, so does each of its finite induced
subgraphs. Each has clique number at most two. The imported
[[graph_coloring/hodor_et_al_2026_proof_gyarfas_sumner_conjecture/gyarfas_sumner|GS.gyarfas_sumner]]
gives one finite bound for the chromatic numbers of all those
subgraphs. By
[[graph_coloring/hong_2026_erdos_problem_738_de_bruijn_erdos_compactness_bridge/de_bruijn_erdos|Erdos738.deBruijnErdos]]
this would give a finite coloring of $G$.

**Read status.** Claims checked. The declaration, target and argument were
read on 20 December 2026. The
[[graph_coloring/hodor_et_al_2026_proof_gyarfas_sumner_conjecture/evidence/verify/replay_receipt|replay of the imported theorem]]
covers the finite bound alone. Hong's development was not built here.

**Bears on.** This is the finite-tree reading of
[[../wiki/problems/graph_coloring/E0738/_index|Problem 738]].
