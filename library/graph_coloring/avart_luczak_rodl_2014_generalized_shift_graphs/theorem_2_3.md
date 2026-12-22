---
name: graph_coloring/avart_luczak_rodl_2014_generalized_shift_graphs/theorem_2_3
title: Theorem 2.3(i) for triples
desc: |
  The graph of type $112122$ on the triples of an infinite cardinal has
  order and chromatic number equal to that cardinal.
created: 2026-12-20T02:39:18Z
updated: 2026-12-22T04:48:32Z
---

***

**Source.**
[[graph_coloring/avart_luczak_rodl_2014_generalized_shift_graphs/_index|Avart, Łuczak and Rödl]],
Theorem 2.3(i), p. 177, specialized to $k=3$, with $\delta_3$ on p. 174.
The authors credit the infinite chromatic number for this triple graph
to Erdős and Rado on p. 174.

**Statement.** For any infinite cardinal $\kappa$, let $D_3$ have as vertices
the increasing triples of ordinals below $\kappa$. Two are adjacent when,
in one order, their coordinates satisfy
$a_1<a_2<b_1<a_3<b_2<b_3$. Then $|V(D_3)|=\chi(D_3)=\kappa$.

**Proof at $\kappa=\omega_1$.** The authors invoke Theorem 2.1. The
triples number $\aleph_1$, giving the upper bound. Suppose there is
a countable coloring. For each pair of initial entries choose a color
occurring for unboundedly many third entries above the pair. For each
first entry choose a color selected this way for unboundedly many second
entries. Finally choose a color so selected for unboundedly many first
entries. Each choice works because a countable union of bounded subsets
of $\omega_1$ is bounded.

For this color choose successively $a_1,a_2,b_1,a_3,b_2,b_3$, each
above all previous choices. Take $a_1,b_1$ from the first entries,
$a_2,b_2$ from the corresponding sets of second entries and $a_3,b_3$
from the sets for the two pairs. This gives a monochromatic edge.

**Textual note.** Definition 1.1 on p. 173 counts positions with symbols
in $\{1,2\}$ and $\{1,3\}$. This would exclude $112122$ at width three.
In Definition 1.2 the sets of symbols for the two triples are $\{1,3\}$
and $\{2,3\}$. The inequalities on pp. 173 and 177 specify the graph
directly. Lemma 2.2 needs the tail above the fixed first coordinate.
The choice from $S_1$ after $a_2$ on p. 176 must be $b_1$ in place of
the printed $b_2$.

Part (ii) displays $|V(D_k)|$ in a bound on a finite
subgraph $G$. The proof counts the points used by $G$ and bounds their
number by $k|V(G)|$. For triples the explicit finite estimate in
[[graph_coloring/avart_luczak_rodl_2014_generalized_shift_graphs/lemma_3_8|Lemma 3.8]]
suffices without using that display.

**Read status.** Proof verified for $\kappa=\omega_1$ by the
[[../wiki/problems/graph_coloring/E0075/claims/evidence/verify/whole_claim/report|review]]
of 22 December 2026. Claims checked for other infinite cardinals on
20 December 2026.

**Bears on.** Taking $\kappa=\aleph_1$ supplies both cardinal requirements
of [[../wiki/problems/graph_coloring/E0075/_index|Problem 75]].
