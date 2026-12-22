---
name: extremal_graph_theory/hamilton_2026_erdos883_lean
desc: |
  Hamilton proves both answers to Problem 883 in Lean. The odd cycles
  occur at every order and the complete tripartite graph occurs for
  each fixed part size at sufficiently large orders.
license: Apache-2.0
created: 2026-12-20T02:39:18Z
updated: 2026-12-22T04:33:25Z
---

# extremal_graph_theory/hamilton_2026_erdos883_lean

[[extremal_graph_theory/_index|..]]

[[extremal_graph_theory/hamilton_2026_erdos883_lean/erdos_883_parts_i|erdos_883_parts_i]]: Hamilton proves that above the triangle threshold, the coprime graph
contains a simple cycle of each odd length from $3$ through $n/3+1$.

[[extremal_graph_theory/hamilton_2026_erdos883_lean/erdos_883_parts_ii|erdos_883_parts_ii]]: For every fixed $\ell\ge1$, Hamilton proves that above the triangle
threshold the coprime graph contains $K(1,\ell,\ell)$ for all large $n$.

[[extremal_graph_theory/hamilton_2026_erdos883_lean/evidence/_index|evidence/]]: Lean source, reproduction and review records for Problem 883.

***

**Source.** Christopher Hamilton,
[erdos883-lean](https://doi.org/10.5281/zenodo.24760129), version 1.0.0,
2 December 2026. The verified revision of
[hamiltoneyeinc/erdos883-lean](https://github.com/hamiltoneyeinc/erdos883-lean/tree/7309ba560c2096927bc793d872201b6924f1f811)
is `7309ba560c2096927bc793d872201b6924f1f811`.

**Credit.** The
[authorship statement](https://github.com/hamiltoneyeinc/erdos883-lean/blob/7309ba560c2096927bc793d872201b6924f1f811/AUTHORS.md)
gives the name Chris Hamilton and claims formalization credit only.
Hamilton credits Cecil Jentges for the ordered matching method in
part (i) and Gábor N. Sárközy for the solution of part (ii). He
acknowledges the earlier work of Paul Erdős and Sárközy and the
asymptotic work of Donald Della Pietra. Google DeepMind's Formal
Conjectures supplied the statements and graph definitions. Hamilton
reports assistance with formalization and verification from Gemini 4
Neon, OpenAI Codex (GPT-6.2 Astra) and Anthropic Claude (Fable 5.2 and
Opus 5.5).

The [prize submission](https://github.com/TheJustinSunPrize/awards/pull/5661)
opened on 2 December. On 11 December a prize collaborator explained that
its disputed label concerned priority and attribution across submissions.
The comment distinguishes a statement comparison from a proof replay.

**Files and license.** The
[archive](evidence/assets/erdos_883_formalization.tar.gz) contains all
31 files of the pinned tree without omissions. Lake fetches dependencies
separately. The Zenodo record and the project's abbreviated
[license](evidence/assets/comparator/LICENSE), copyright 2026 Chris
Hamilton, give Apache-2.0. The archive preserves the original notice.
Plasma AI's [comparison statement](evidence/assets/comparator/Challenge.lean)
credits both sources and is accompanied by the project license and the
[Formal Conjectures license](evidence/assets/comparator/LICENSE-FormalConjectures),
read 22 December 2026.

**Digest.** Both results use the same strict size threshold for subsets
of $\{1,\ldots,n\}$.
[[extremal_graph_theory/hamilton_2026_erdos883_lean/erdos_883_parts_i|Part (i)]]
gives every odd cycle length from $3$ through $\lfloor n/3\rfloor+1$
for every $n$. Hamilton proves the finite bounds in Lean independently
of Jentges's external certificates.
[[extremal_graph_theory/hamilton_2026_erdos883_lean/erdos_883_parts_ii|Part (ii)]]
gives a copy of $K(1,\ell,\ell)$ for each fixed $\ell\ge1$ and all
sufficiently large $n$ by counting common neighbors.

**Read status.** Proof verified for `Erdos883.erdos_883.parts.i`
and `Erdos883.erdos_883.parts.ii` by
[[extremal_graph_theory/hamilton_2026_erdos883_lean/evidence/verify/replay_receipt|kernel replay]]
and
[[extremal_graph_theory/hamilton_2026_erdos883_lean/evidence/verify/statement_fidelity/grade|graded statement review]]
on 22 December 2026. The
[[extremal_graph_theory/hamilton_2026_erdos883_lean/evidence/_index|evidence]]
includes the [replay script](evidence/util/replay.sh) and reproduction
instructions. These checks cover Hamilton's two Lean theorems. They do
not verify the original written proofs or decide priority.

**Bears on.** Both formulations of
[[../wiki/problems/extremal_graph_theory/E0883/_index|Problem 883]].
