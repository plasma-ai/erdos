---
name: graph_coloring/chen_2026_formalized_disproof_erdos_problem_740_lean_4/erdos_740
title: Erdos740Challenge.erdos_740
desc: |
  For some graph of infinite chromatic number, every subgraph of the same
  chromatic number has an odd cycle of length at most a fixed $r$.
created: 2026-12-20T02:39:18Z
updated: 2026-12-21T22:27:08Z
---

***

**Source.**
[[graph_coloring/chen_2026_formalized_disproof_erdos_problem_740_lean_4/_index|Ying Chen]],
`Solution.lean`, `Erdos740Challenge.erdos_740`, and
`Erdos740/Disproof.lean`, `Erdos740.not_erdos_740`, registered version 1.

**Statement.** The final declaration denies that every simple graph of
infinite chromatic number has, for every natural $r$, a subgraph with
the same chromatic number and no odd cycle of length at most $r$.

**Construction.** Chen states that `hostGraph` has chromatic number
$\aleph_1$ and that every triangle-free subgraph has chromatic number
at most $\aleph_0$. These are the claims of `hostGraph_chromaticCardinal`
and `subgraph_chromaticCardinal_le_aleph0`. Together they would give
the desired counterexample at $r=3$.

**Proof pointer.** In `hostGraph`, vertices are injections from countable
ordinals into $\mathbb N$. Adjacency means one is a strict prefix of the
other. The proof colors by length and uses diagonalization against a
countable coloring. For a triangle-free subgraph, `subColor` chooses an
adjacent proper prefix when available and takes the next entry of the
sequence as color. Otherwise it uses a spare color. Equal colors on an
edge would identify a common neighbor in that subgraph.

**Read status.** Claims checked. The definitions, chromatic bounds and
final argument were read on 20 December 2026.

**Standing.** Accepted as formalized for the negative answer. On
2026-12-21 Plasma AI rebuilt Chen's Lean `v4.36.0` development.
Comparator accepted the solution and the
[[graph_coloring/chen_2026_formalized_disproof_erdos_problem_740_lean_4/evidence/verify/replay_receipt|kernel replay]]
checked its entire dependency closure. The
[[graph_coloring/chen_2026_formalized_disproof_erdos_problem_740_lean_4/evidence/verify/statement_fidelity/grade|graded statement review]]
of that day covers the first sentence of the reviewed Statement. The
second sentence's witness is listed separately under Construction. The
review refutes its attribution to the registered type and leaves the
witness itself unassessed.

**Bears on.** Chen formalizes the negative answer to
[[../wiki/problems/graph_coloring/E0740/_index|Problem 740]] claimed by Land.
