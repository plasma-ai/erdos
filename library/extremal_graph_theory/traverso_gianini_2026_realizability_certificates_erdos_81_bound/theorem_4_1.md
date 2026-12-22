---
name: extremal_graph_theory/traverso_gianini_2026_realizability_certificates_erdos_81_bound/theorem_4_1
title: Theorem 4.1 of Note I and Theorem B of Paper IV
desc: |
  For all sufficiently large $n$, $\lfloor n(n+1)/6\rfloor$ cliques
  of order at most four suffice for every chordal graph on $n$ vertices.
  Some graphs need that many even without the order restriction.
created: 2026-12-20T02:39:18Z
updated: 2026-12-22T03:39:11Z
---

***

**Source.**
[[extremal_graph_theory/traverso_gianini_2026_realizability_certificates_erdos_81_bound/_index|Traverso Gianini]],
Note I, v1.0, Theorem 4.1 (p. 4), proof on pp. 4--5, and Paper IV,
Theorem B, `ErdosPaperIV.theorem_B` in `PaperIVChallenge.lean`,
lines 446--453.

**Statement.** Assume Inputs 3.1 and 3.2 of the note. Then there is an
$N$ such that every chordal graph on $n\ge N$ vertices admits an edge
partition into at most $\lfloor n(n+1)/6\rfloor$ cliques, each of order
at most four.

**Paper IV, Theorem B.** The same eventual bound holds without assuming
either input. For each sufficiently large $n$ some chordal graph on $n$
vertices has a partition into exactly $\lfloor n(n+1)/6\rfloor$ cliques
of order at most four that minimizes the number of parts among all
clique partitions.

**Proof pointer.** In Note I write $W^*$ for the optimal fractional gain
from triangles and four-cliques. When $e(G)-W^*$ falls below $n^2/6$
by more than $\eta n^2$, Input 3.1 allows rounding with loss at most
$\eta n^2/2$. Otherwise Input 3.2 supplies a packing whose completion
costs at most $p(n-p)-\binom p2$ parts for an integer $0\le p\le n$.
Equation (4.2) bounds this integer by $\lfloor n(n+1)/6\rfloor$.
The Lean declaration `ErdosSeriesNotes.note_I_erdos81_eventual` in
`ErdosNotesSolution.lean`, lines 474--480, invokes the imported assembly
without taking the inputs as hypotheses.

The proof in `PaperIVSolution.lean`, lines 585--598, applies
`PaperIV.PaperTheorems.erdos81_max_eq`. It compares the witness with an
arbitrary partition, with no bound on its clique orders.

**Read status.** Proof verified for the eventual bound and sharpness
through Paper IV. The
[[extremal_graph_theory/traverso_gianini_2026_realizability_certificates_erdos_81_bound/evidence/verify/replay_receipt|kernel replay]]
and
[[extremal_graph_theory/traverso_gianini_2026_realizability_certificates_erdos_81_bound/evidence/verify/statement_fidelity/grade|graded statement review]]
of 2026-12-22 cover Theorem B. For Note I the two cases and the final
Lean declaration were read on 2026-12-20. The checks do not verify
Inputs 3.1 and 3.2 of the note or its separate formalization.

**Bears on.**

- [[../wiki/problems/extremal_graph_theory/E0081/_index|Problem 81]]. This
  supplies the large orders for
  [[extremal_graph_theory/traverso_gianini_2026_realizability_certificates_erdos_81_bound/corollary_4_2|Corollary 4.2]].
