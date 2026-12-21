---
name: ramsey_theory/fraser_2026_rainbow_hexagons/in_answer_set_of_is_acyclic
title: "inAnswerSet_of_isAcyclic. Forests"
desc: |
  Fraser states the rainbow property in Lean for every forest with
  at least one edge.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Statement.** [[ramsey_theory/fraser_2026_rainbow_hexagons/_index|Fraser]],
`lean/Erdos811/General/Forest.lean`, `inAnswerSet_of_isAcyclic`,
states that for a finite forest $G$ with $m\ge1$ edges and all
sufficiently large $d$, every balanced $m$-coloring of $K_{md+1}$ has
a rainbow $G$.

**Proof pointer.** Remove leaf edges until the graph is empty, then
apply the pendant extension argument in `Pendant.lean`.

**Read status.** Claims checked on 2026-12-20 against the declaration,
the final deduction and `Basic.lean`. No build or replay here.

## Bears on

- [[../wiki/problems/ramsey_theory/E0811/_index|#811]]. Covers the forests
  treated by Erdős and Tuza.
