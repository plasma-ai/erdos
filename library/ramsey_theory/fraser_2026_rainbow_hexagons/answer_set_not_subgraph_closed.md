---
name: ramsey_theory/fraser_2026_rainbow_hexagons/answer_set_not_subgraph_closed
title: "answerSet_not_subgraph_closed. A four-clique with ten leaves"
desc: |
  Fraser states that adding ten leaves at one vertex of a four-clique
  puts the resulting graph in the answer set.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Statement.** [[ramsey_theory/fraser_2026_rainbow_hexagons/_index|Fraser]],
`lean/Erdos811/General/NotMonotone.lean`, `answerSet_not_subgraph_closed`,
states that $K_4$ embeds in the graph $G$ obtained by adding ten leaves
at one vertex of $K_4$, that $G$ has the balanced rainbow property with
sixteen colors, and that $K_4$ lacks it with six colors.

**Proof pointer.** In `Examples.lean` the
[[ramsey_theory/fraser_2026_rainbow_hexagons/in_answer_set_of_peels_to_of_choose_two_lt|union bound]]
applies since $16>\binom62$. The negative case comes from the Clemen
and Wagner construction in `K4.lean`.

**Read status.** Claims checked on 2026-12-20 against the definition in
`Examples.lean` and the deduction in `NotMonotone.lean`. No build or
replay here.

## Bears on

- [[../wiki/problems/ramsey_theory/E0811/_index|Problem 811]]. Passing to a
  subgraph also changes the number of colors.
