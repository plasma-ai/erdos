---
name: ramsey_theory/fraser_2026_rainbow_hexagons/not_in_answer_set_k6
title: "not_inAnswerSet_K6. A fifteen-color construction"
desc: |
  Fraser claims a negative answer for the six-clique using the
  Axenovich and Clemen coloring of the complete graph on 16 vertices.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Statement.** [[ramsey_theory/fraser_2026_rainbow_hexagons/_index|Fraser]],
`lean/Erdos811/General/K6.lean`, `not_inAnswerSet_K6`, states that for
arbitrarily large $d$ there is a balanced fifteen-coloring of $K_{15d+1}$
without a rainbow $K_6$.

**Proof pointer.** On $\mathbb Z/15\mathbb Z$ the seed colors each pair
by its sum. The extra vertex joins each $x$ in color $2x$. The file
uses `native_decide` for the absence of a rainbow six-clique in the seed,
then invokes `LexPower.lean`.

**Read status.** Claims checked against the declaration, seed coloring
and final deduction on 2026-12-20. No build or replay.

## Bears on

- [[../wiki/problems/ramsey_theory/E0811/_index|#811]]. This addresses the
  six-clique case announced by Axenovich and Clemen.
