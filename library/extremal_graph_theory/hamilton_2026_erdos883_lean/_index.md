---
name: extremal_graph_theory/hamilton_2026_erdos883_lean
desc: |
  Hamilton gives Lean formalizations of both questions of Problem 883,
  the odd cycles for every order and the complete tripartite graph for
  each fixed part size at sufficiently large orders.
license: Apache-2.0
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

# extremal_graph_theory/hamilton_2026_erdos883_lean

[[extremal_graph_theory/_index|..]]

[[extremal_graph_theory/hamilton_2026_erdos883_lean/erdos_883_parts_i|erdos_883_parts_i]]: Hamilton's Lean development states the odd-cycle assertion at every
order, using four ranges of the parameter.

[[extremal_graph_theory/hamilton_2026_erdos883_lean/erdos_883_parts_ii|erdos_883_parts_ii]]: Hamilton's Lean development states the fixed-size tripartite conclusion
above the coprime graph triangle threshold.

***

Christopher Hamilton,
[erdos883-lean](https://doi.org/10.5281/zenodo.24760129), version 1.0.0,
2 December 2026. The
[authorship statement](https://github.com/hamiltoneyeinc/erdos883-lean/blob/7309ba560c2096927bc793d872201b6924f1f811/AUTHORS.md)
gives the name Chris Hamilton and claims formalization credit only.

The [prize submission](https://github.com/TheJustinSunPrize/awards/pull/5661)
opened on 2 December. On 11 December a prize collaborator explained that
its disputed label concerned priority and attribution across submissions.
The comment distinguishes a statement comparison from a proof replay.

For [[../wiki/problems/extremal_graph_theory/E0883/_index|Problem 883]]
the archive supplies two Lean statements with proofs.
[[extremal_graph_theory/hamilton_2026_erdos883_lean/erdos_883_parts_i|Part (i)]]
adapts the ordered matching method credited to Jentges.
[[extremal_graph_theory/hamilton_2026_erdos883_lean/erdos_883_parts_ii|Part (ii)]]
addresses the fixed-size consequence of Sárközy's theorem by a counting
argument. The author acknowledges AI assistance with the formalization.

**License.** The Zenodo record and archive LICENSE, read 20 December 2026,
give Apache-2.0. No file of this source is held.

**Read status.** Claims checked in `Erdos883/Main.lean` and
`Erdos883/Defs.lean`. The assembly of the first part and the outline
of the second were read. No build or replay was made here.
