---
name: graph_coloring/hong_2026_erdos_problem_738_de_bruijn_erdos_compactness_bridge
title: "Erdős Problem #738 (JSP-000606): de Bruijn–Erdős Compactness Bridge"
desc: |
  Hong's development applies the finite Gyárfás–Sumner theorem and coloring
  compactness to triangle-free graphs of infinite chromatic number.
license: Apache-2.0
created: 2026-12-20T02:39:18Z
updated: 2026-12-22T02:30:42Z
---

# Erdős Problem #738 (JSP-000606): de Bruijn–Erdős Compactness Bridge

[[graph_coloring/_index|..]]

[[graph_coloring/hong_2026_erdos_problem_738_de_bruijn_erdos_compactness_bridge/de_bruijn_erdos|de_bruijn_erdos]]: The development states that a fixed finite color bound for all finite
induced subgraphs suffices to color the entire graph.

[[graph_coloring/hong_2026_erdos_problem_738_de_bruijn_erdos_compactness_bridge/erdos_738|erdos_738]]: The Lean theorem states that each triangle-free graph with no finite
coloring contains every finite tree as an induced subgraph.

***

**Source.** 洪浩淼 (Hong Haomiao),
[Erdős Problem #738](https://github.com/dumbjack/erdos-738-lean/tree/c01d2030ce6c7541d08bf26ab0b5e8411e1a5fff),
revision dated 18 December 2026, registered on 19 December as
[PALOMAR-2026-12-19-000233 v1](https://palomar-registry.org/entry?id=PALOMAR-2026-12-19-000233&version=1).
The registered `formalization.yaml` names Hong Haomiao. The project's
[README](https://github.com/dumbjack/erdos-738-lean)
gives the bilingual name and credits AI agents with the arguments and
proof code and Hong with workflow design. The repository's `LICENSE` gives
Apache-2.0 (read 20 December 2026). No file of this source is held.

**Digest.** The development combines
[[graph_coloring/hodor_et_al_2026_proof_gyarfas_sumner_conjecture/gyarfas_sumner|the finite theorem]]
at clique bound two with
[[graph_coloring/hong_2026_erdos_problem_738_de_bruijn_erdos_compactness_bridge/de_bruijn_erdos|coloring compactness]].
Its
[[graph_coloring/hong_2026_erdos_problem_738_de_bruijn_erdos_compactness_bridge/erdos_738|conclusion]]
matches the finite-tree assertion of
[[../wiki/problems/graph_coloring/E0738/_index|Problem 738]].

**Read status.** Claims checked. The targets and proof steps were read
on 20 December 2026. The development was not built or replayed.
