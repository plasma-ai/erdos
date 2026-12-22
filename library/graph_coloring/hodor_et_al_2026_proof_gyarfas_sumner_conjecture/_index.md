---
name: graph_coloring/hodor_et_al_2026_proof_gyarfas_sumner_conjecture
title: A proof of the Gyárfás-Sumner-conjecture
desc: |
  Hodor, Illingworth, Micek and Steiner prove a uniform chromatic bound
  for finite graphs of bounded clique number excluding a fixed induced tree.
license: Apache-2.0
created: 2026-12-20T02:39:18Z
updated: 2026-12-22T02:30:42Z
---

# A proof of the Gyárfás-Sumner-conjecture

[[graph_coloring/_index|..]]

[[graph_coloring/hodor_et_al_2026_proof_gyarfas_sumner_conjecture/evidence/_index|evidence/]]: Lean source, reproduction and review records for Problem 738.

[[graph_coloring/hodor_et_al_2026_proof_gyarfas_sumner_conjecture/gyarfas_sumner|gyarfas_sumner]]: The Lean theorem bounds the chromatic number of every finite graph
with clique number at most $k$ and no induced copy of a given finite
tree $T$, uniformly in the order of the graph.

***

**Source.** Jedrzej Hodor, Freddie Illingworth, Piotr Micek and Raphael
Steiner,
[A proof of the Gyárfás-Sumner-conjecture](https://github.com/RaphaelSteiner21/gyarfas-sumner).
The
[Lean theorem](https://github.com/RaphaelSteiner21/gyarfas-sumner/blob/403d60e417e1c7c0c7c25b18bb2e7962ab4c2104/Solution.lean)
is in the revision dated 13 December 2026
registered as
[PALOMAR-2026-12-16-000053 v1](https://palomar-registry.org/entry?id=PALOMAR-2026-12-16-000053&version=1)
on 16 December. The authors credit large language models with the new
ideas and GPT-6 in Codex with the Lean proofs.

**Held source.** The
[archive](evidence/assets/erdos_738_formalization.tar.gz) contains the
entire tree at the registered commit, with no omissions. The repository's
`LICENSE` and `formalization.yaml` give Apache-2.0 (read 22 December 2026).
The [replay script](evidence/util/replay.sh) fetches the pinned dependencies
and checks the proof offline.

**Digest.** The conclusion
[[graph_coloring/hodor_et_al_2026_proof_gyarfas_sumner_conjecture/gyarfas_sumner|GS.gyarfas_sumner]]
bounds the number of colors in terms of a tree and a clique bound alone.
For clique bound two, compactness gives the finite-tree reading of
[[../wiki/problems/graph_coloring/E0738/_index|Problem 738]], as formalized in
[[graph_coloring/hong_2026_erdos_problem_738_de_bruijn_erdos_compactness_bridge/erdos_738|Hong's development]].

**Read status.** The
[[graph_coloring/hodor_et_al_2026_proof_gyarfas_sumner_conjecture/evidence/verify/replay_receipt|kernel replay]]
and
[[graph_coloring/hodor_et_al_2026_proof_gyarfas_sumner_conjecture/evidence/verify/statement_fidelity/grade|graded statement review]]
of 22 December 2026 establish the finite theorem. The review also
derives the infinite-host consequence by compactness. The replay covers
only the finite theorem.
