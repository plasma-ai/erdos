---
name: extremal_graph_theory/chen_wang_2026_coloring_complete_pairs_domination_tournaments
desc: |
  Chen and Wang claim arbitrarily high chromatic number and girth in
  graphs where every anticomplete pair has a side colorable with six
  colors. The same construction gives tournaments with no complete pair
  of sides both requiring four transitive classes.
license: reserved
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

# extremal_graph_theory/chen_wang_2026_coloring_complete_pairs_domination_tournaments

[[extremal_graph_theory/_index|..]]

[[extremal_graph_theory/chen_wang_2026_coloring_complete_pairs_domination_tournaments/theorem_3_1|theorem_3_1]]: Chen and Wang claim ordered graphs of arbitrary girth and chromatic
number in which each anticomplete pair has a side of chromatic number
at most six, together with bounds for the associated tournament.

***

Guantao Chen and Shengze Wang, *Coloring, complete pairs, and domination
in tournaments*, [arXiv:2612.23355v1](https://arxiv.org/abs/2612.23355v1),
submitted 14 December 2026.

**Digest.** In an ordered graph $G$, reverse the arcs of the transitive
tournament corresponding to edges of $G$. The authors claim that both
$G$ and the resulting tournament can require arbitrarily many colors,
even with one side of every anticomplete pair in $G$ and every complete
pair in the tournament of bounded chromatic number. The bounds in
[[extremal_graph_theory/chen_wang_2026_coloring_complete_pairs_domination_tournaments/theorem_3_1|Theorem 3.1]]
are six and three respectively. The construction uses independent
layers with edge probabilities depending on the distance between them.

**License.** The [arXiv record](https://arxiv.org/abs/2612.23355), read
on 2026-12-20, links to arXiv's nonexclusive distribution license. No
file of this source is held.

**Read status.** Claims checked for Theorem 3.1 in the PDF. The definitions,
the proof structure in Section 3 and the authors' account of the Lean work
on p. 25 were read. No proof was verified here.

**Bears on.** The graph conclusion would disprove
[[../wiki/problems/extremal_graph_theory/E1111/_index|Problem 1111]]
at $t=3$, $c=7$.
