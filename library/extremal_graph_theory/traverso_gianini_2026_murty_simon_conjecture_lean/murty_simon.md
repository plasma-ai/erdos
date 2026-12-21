---
name: extremal_graph_theory/traverso_gianini_2026_murty_simon_conjecture_lean/murty_simon
title: MurtySimonConjecture.murty_simon
desc: |
  The Lean statement bounds the edge count by $\lfloor n^2/4\rfloor$
  for a diameter-$2$-critical graph on a finite type of size $n$.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Source.**
[[extremal_graph_theory/traverso_gianini_2026_murty_simon_conjecture_lean/_index|Traverso Gianini]],
`Solution.lean`, `MurtySimonConjecture.murty_simon`, at the version
registered as PALOMAR-2026-11-01-000011 v1.

**Statement.** Let $G$ be a simple graph on a finite type $V$ with
decidable equality and decidable adjacency. The hypothesis
`IsDiameterTwoCritical G` says that $G$ has extended diameter two and
deleting any one edge gives extended diameter strictly greater than two.
The conclusion bounds the number of edges by $\lfloor |V|^2/4\rfloor$.
There is no restriction on $|V|$. Disconnection on deletion gives
infinite diameter, as required in
[[../wiki/problems/extremal_graph_theory/E0742/_index|Problem 742]].

**Proof pointer.** The proof calls `MurtySimon.card_edgeFinset_le` in
`MurtySimon/Main.lean`. It combines a bound on edges outside a maximal
matching with the count of unordered pairs and the fact that the
matching uses two distinct vertices per edge.

**Read status.** Claims checked against `Solution.lean` and the definition
of criticality there. The proof was not audited or replayed here.
