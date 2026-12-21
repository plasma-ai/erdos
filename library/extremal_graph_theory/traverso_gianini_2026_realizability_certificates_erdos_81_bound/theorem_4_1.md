---
name: extremal_graph_theory/traverso_gianini_2026_realizability_certificates_erdos_81_bound/theorem_4_1
title: Theorem 4.1 of Note I
desc: |
  Traverso Gianini claims the eventual bound $\lfloor n(n+1)/6\rfloor$
  with cliques of order at most four from two packing inputs.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Source.**
[[extremal_graph_theory/traverso_gianini_2026_realizability_certificates_erdos_81_bound/_index|Traverso Gianini]],
Note I, v1.0, Theorem 4.1 (p. 4), proof on pp. 4--5.

**Statement.** Assume Inputs 3.1 and 3.2 of the note. Then there is an
$N$ such that every chordal graph on $n\ge N$ vertices admits an edge
partition into at most $\lfloor n(n+1)/6\rfloor$ cliques, each of order
at most four.

**Proof pointer.** Write $W^*$ for the optimal fractional packing gain
from triangles and four-cliques. When $e(G)-W^*$ falls below $n^2/6$
by more than $\eta n^2$, Input 3.1 allows rounding with loss at most
$\eta n^2/2$. Otherwise Input 3.2 supplies a packing whose completion
costs at most $p(n-p)-\binom p2$ parts for an integer $0\le p\le n$.
Equation (4.2) bounds this integer by $\lfloor n(n+1)/6\rfloor$.
The Lean declaration `ErdosSeriesNotes.note_I_erdos81_eventual` in
`ErdosNotesSolution.lean`, lines 474--480, invokes the imported assembly
without taking the inputs as hypotheses.

**Read status.** Claims checked on 2026-12-20 against the print and
the final Lean declaration. Read the two cases, without checking the
inputs or replaying the proof.

**Bears on.**

- [[../wiki/problems/extremal_graph_theory/E0081/_index|Problem 81]]. This
  supplies the large orders for
  [[extremal_graph_theory/traverso_gianini_2026_realizability_certificates_erdos_81_bound/corollary_4_2|Corollary 4.2]].
