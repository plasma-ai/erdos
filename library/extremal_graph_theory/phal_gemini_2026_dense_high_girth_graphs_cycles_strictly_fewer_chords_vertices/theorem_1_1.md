---
name: extremal_graph_theory/phal_gemini_2026_dense_high_girth_graphs_cycles_strictly_fewer_chords_vertices/theorem_1_1
title: Theorem 1.1
desc: |
  Phal and Gemini claim that $f(n)/n$ tends to infinity, where $f(n)$
  maximizes the number of edges subject to each cycle having fewer
  chords than vertices.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Source.**
[[extremal_graph_theory/phal_gemini_2026_dense_high_girth_graphs_cycles_strictly_fewer_chords_vertices/_index|Phal and Gemini]],
Theorem 1.1, p. 2, equation (2), with $f$ defined by (1) on p. 1.

**Statement.** Let $f(n)$ be the maximum edge count of a simple graph on
$n$ vertices in which every simple cycle has fewer chords than vertices.
A chord belongs to the graph, has both ends on the cycle and is not a
cycle edge. The authors claim $f(n)/n\to+\infty$ as $n\to\infty$. Thus
no constant $C$ bounds $f(n)$ by $Cn$ for all $n\ge0$, or even for all
sufficiently large $n$.

**Proof pointer.** At the end of Section 5 the authors use the induction
behind
[[extremal_graph_theory/phal_gemini_2026_dense_high_girth_graphs_cycles_strictly_fewer_chords_vertices/theorem_1_2|Theorem 1.2]]
for every sufficiently large size of the right side, a stronger size
condition than in that theorem's statement. For fixed integer $k\ge3$
take $M=\lfloor 2n/3\rfloor$ right vertices of degree $2k$ and at most
$M/2$ left vertices. Adding isolated vertices to reach $n$ gives
$2kM\ge kn$ edges for all sufficiently large $n$.

**Formalization.** In `Erdos642.lean`, lines 58–72 define
`CyclesHaveMoreVerticesThanChords` and `maxEdges` on graphs on `Fin n`.
The closing theorems `tendsto_maxEdges_div_atTop`, `not_uniform_edge_bound`
and `not_erdos_642` state the limit and its two consequences without
hypotheses. They use `ih_all` and `chordLight_holds`.

**Read status.** Claims checked on pp. 1–2 and in the Lean source, including
the chord count and the statements at lines 8791–8805. The deduction was
read for structure. No build or replay was made here.

**Bears on.** The last Lean statement negates the proposed big-O bound
in [[../wiki/problems/extremal_graph_theory/E0642/_index|Problem 642]].
