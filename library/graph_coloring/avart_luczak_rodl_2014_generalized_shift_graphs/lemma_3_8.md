---
name: graph_coloring/avart_luczak_rodl_2014_generalized_shift_graphs/lemma_3_8
title: Lemma 3.8 on finite triple graphs
desc: |
  The graph of type $112122$ on triples of an ordered set of $m\ge6$ points
  has chromatic number at most $2\log_2 m$.
created: 2026-12-20T02:39:18Z
updated: 2026-12-22T04:48:32Z
---

***

**Source.**
[[graph_coloring/avart_luczak_rodl_2014_generalized_shift_graphs/_index|Avart, Łuczak and Rödl]],
Lemma 3.8, p. 180.

**Statement.** For an integer $m\ge6$, put an edge between increasing
triples of $[m]$ when, after interchanging them if necessary, their entries
satisfy $a_1<a_2<b_1<a_3<b_2<b_3$. This graph $G(m,\delta_3)$ satisfies
$\chi(G(m,\delta_3))\le2\log_2 m$.

**Proof.** Write $g(m)$ for the chromatic number. On six ground points
there is just one edge, so $g(6)=2$. Split $[2m]$ into consecutive
halves $A,B$. The triples wholly in one half can reuse the palette of
the other, since separated triples cannot interleave. Give two fresh
colors to triples of forms $AAB$ and $ABB$, respectively. Two of form
$AAB$ would violate $a_3<b_2$, and two of form $ABB$ would violate
$a_2<b_1$. Hence $g(2m)\le g(m)+2$.

For $m\ge6$ let $k$ be least with $k\ge0$ and $m\le6\cdot2^k$.
Restriction gives $g(m)\le2+2k$. For $k>0$ we have $m>3\cdot2^k$,
so $2+2k<2\log_2 m$. The case $k=0$ is the base case.

**Textual note.** The extra equality at the end of the printed proof
would give $g(25)=8$ by taking $k=3$ and $24<25\le48$. A split into
3 and 4 allows one color on all pure triples and two on the mixed
triples. Thus $g(7)\le3$ and $g(25)\le g(28)\le7$.

**Read status.** Proof verified for the upper bound by the
[[../wiki/problems/graph_coloring/E0075/claims/evidence/verify/whole_claim/report|review]]
of 22 December 2026, including the rounding and the counterexample above.

**Bears on.** The $n$ vertices in a finite subgraph of the graph in
[[graph_coloring/avart_luczak_rodl_2014_generalized_shift_graphs/theorem_2_3|Theorem 2.3(i)]]
use at most $3n$ points. Embed their union in order into $[3n]$,
preserving overlaps and all edges. For $n\ge2$ the ambient size $3n$
is at least six even when the union has fewer points. A largest color
class has size at least $n/(2\log_2(3n))$, giving the first part of
[[../wiki/problems/graph_coloring/E0075/_index|Problem 75]].
