---
name: ramsey_theory/fraser_2026_rainbow_hexagons/not_in_answer_set_k5
title: "not_inAnswerSet_K5. A ten-color construction"
desc: |
  Fraser claims balanced ten-colorings with no rainbow five-clique
  on powers of 21 vertices.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Statement.** [[ramsey_theory/fraser_2026_rainbow_hexagons/_index|Fraser]],
`lean/Erdos811/General/K5.lean`, `not_inAnswerSet_K5`, excludes $K_5$
from the answer set. The claimed examples on $21^k$ vertices for every
$k\ge1$ have degree $(21^k-1)/10$ in each of ten colors and no rainbow
$K_5$.

**Proof pointer.** The seed on three copies of $\mathbb Z/7\mathbb Z$
is invariant under simultaneous translation. The file uses
`decide +kernel` for the finite checks, including all sorted five-tuples,
and `LexPower.lean` for amplification.

**Read status.** Claims checked against the declaration, the seed
description and selected proof steps on 2026-12-20. No build or replay.

## Bears on

- [[../wiki/problems/ramsey_theory/E0811/_index|Problem 811]]. A negative answer
  for the five-clique.
