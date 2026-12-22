---
name: set_theory/toktatop_2026_candidate_solution_erdos_problem_595/theorem_1
title: Theorem 1 on countable triangle-free covers
desc: |
  There is an infinite graph with no four-clique for which every countable
  family of triangle-free subgraphs misses an edge.
created: 2026-12-20T02:33:19Z
updated: 2026-12-22T05:43:51Z
---

***

**Source.**
[[set_theory/toktatop_2026_candidate_solution_erdos_problem_595/_index|toktatop]],
`Paper/Erdos595-toktatop.md`, §1, Theorem 1 in both drafts.

**Statement.** In ZFC there exists an infinite simple $K_4$-free
graph $G$ has no edge cover by countably many triangle-free subgraphs.
Equivalently, every coloring of $E(G)$ by natural numbers gives a
monochromatic triangle. A cover would give a coloring by the first covering
index, and the color classes of a coloring avoiding such triangles would
give a cover. This is [[../wiki/problems/set_theory/E0595/_index|Problem 595]].

**Read status.** Proof verified for Theorem 1 in
[draft 2](https://github.com/Toktatop/erdos-595/blob/349a97792b26a78e7a50122398dea03cb79250ec/Paper/Erdos595-toktatop.md).
The [[../wiki/problems/set_theory/E0595/claims/evidence/verify/whole_claim/report|review]]
and [[../wiki/problems/set_theory/E0595/claims/evidence/verify/whole_claim/grade|grade]]
cover lines 9–10 and 25–285 through the cover argument. Only the
mathematical conventions in the foundations paragraph enter. The
additional local assertion in §1 is outside scope. The statements in
both drafts and the closing Lean theorems were read on 20 December 2026.

**Dependencies.** The proof uses choice, recursion over set well-orders,
Cantor's inequality and arithmetic of infinite cardinals. Section 2
proves the partition result needed for quadruples. Its citation [3]
is unread background. The argument assumes no regularity of the
power-set cardinals used below.

## A shift graph with a common neighbor

**Partition theorem (§2).** For a target well-order $J$ and a set $A$
of test values, take a well-order $I$ too large to inject into
$\mathcal P(J)\times A^J$. For each bound $u\in I$ choose at each
stage of $J$ the least point passing the same test as $u$ on the
current prefix and exceeding all earlier choices below $u$. The bound
itself qualifies. The test values and the bits saying which choices
are below the bound recover the entire run. A first false bit reveals
$u$. Thus one run has every bit true and rises strictly below $u$.

For a coloring, take the test to be the vector of colors obtained by
appending the candidate to all earlier tuples of a given length.
The run allows the single point $u$ to replace the last coordinate.
Induction from singletons through quadruples therefore produces a
homogeneous copy of any prescribed well-order in a sufficiently large
one.

**Lemma 2 (§§3–5).** Write $\mathfrak c=2^{\aleph_0}$,
$a=2^{\mathfrak c}$ and $b=2^a$. The auxiliary graph $H$ has layers
indexed by an order supplying homogeneous copies of successive blocks
of size $b$ for quadruple colorings with $\mathfrak c$ colors.
Given an edge coloring of $H$ with this palette, each vertex in a
layer has a mask, a subset of a product of possible incoming color
profiles and the index order. Each profile records colors for every
earlier mask. A later vertex tests membership in the earlier mask.

At each layer one can fix a profile while prescribing its entire row
of the mask arbitrarily. Otherwise a mask with one forbidden row for
each profile contradicts the prohibition at its own profile. Use
this row for the later queries. A retained vertex can thus prescribe
its trace of neighboring later layers, with a single color to all
retained vertices in each of those layers.

In a trace of size $a$ two later layers receive the same color. Fix
one witness with trace size at most $a$ for every triple admitting
one. Color quadruples by the first triple's color or a failure symbol
and three bits testing membership of the extra point in the trace of
the other three, for each insertion position after the first point.
A homogeneous copy contains a successful triple. Every triple extends
there, so all have the same genuine color. Fixing a triple from blocks
0, 2 and 4 and inserting any point of block 1, 3 or 5 shows each bit
is zero. A one would put a whole block of size $b>a$ into one trace.

Fix a later layer $t$ in block 2 and a retained vertex $z$ there.
For indices $i<j<t$ in the copy, let $v_{ij}$ witness $(i,j,t)$.
Its trace on the copy is exactly $\{j,t\}$. The vertices induce a
shift graph on a set $S$, with edges between $v_{ij}$ and $v_{jk}$,
and all are adjacent to $z$. These edges and spokes have the same
color. Later neighbors of each vertex in the shift graph lie in one
layer, so the graph is triangle-free. A proper countable vertex
coloring would distinguish every starting index $i$ by the set of
colors used on its $v_{ij}$. There are more than $\mathfrak c$ indices
and at most $\mathfrak c$ such sets.

## First differences and the final triangle

**The graph (§7).** Put $P=V(H)$, $\eta=|P|$, $\tau=2^\eta$,
$\kappa=\tau^+$ and $X=\{0,1\}^\kappa$. Assign a star of $H$ with
triangle-free leaf set to each coordinate below $\kappa$, repeating
every such star unboundedly often. There are at most $\tau$ stars.
The graph on $P\times X$ is fixed before coloring. Equal sequences
give no edge. At the first differing bit join precisely the leaves
over the zero side to the center over the one side. Orient each edge
in this direction for recording purposes.

Every clique projects injectively to $H$. At the earliest split of
four mutually adjacent sequences the one side projects to the center,
so it contains at most one vertex. Three vertices on the zero side
would project to a triangle among the leaves.

**Preserving records (Lemma 3, §6).** Given a countable edge coloring,
record for $A\subseteq X$ all triples $(i,j,d)$ realized by an oriented
edge of color $d$ with projections $i,j$ and both sequences in $A$.
There are at most $\eta$ records and they are monotone in $A$.
There exist a prefix cylinder $B$ and $W\subseteq B$ such that any
partition of $W$ in any subcylinder of $B$ into at most $\tau$ parts
has a nonempty cell retaining every record of $W$.

Otherwise run $\eta^+$ rounds. For each possible history of earlier
part indices, shrink the entire current cylinder so the points with
that history in the smaller cylinder admit a partition losing a record
in every nonempty cell. At most $\tau^\eta=\tau$ histories occur per
round, hence at most $\tau$ visits in all. Nested prefixes have union
of length below $\kappa$, so there is a final point. At its matching
visit in each round the point acquires an index. Every later visit
matching its history lies inside that chosen cell. By monotonicity the
lost records are distinct over $\eta^+$ rounds, a contradiction. Only
the cylinders need survive intersection.

**Recovery (§§7–8).** Color each edge $i<j$ in layer order of $H$
by the set $D(i,j)$ of colors recorded on that ordered pair in $W$.
There are at most $\mathfrak c$ subsets of the countable palette.
Lemma 2 gives $S,z$ with all these sets equal on shift edges and
spokes, with $z$ later than $S$. Split $B$ at an occurrence of that
star beyond the prefix. Fix one sequence in $W$ on the right and
its vertex over $z$. Partition the sequences in $W$ on the left by
the full vector of spoke colors to this vertex. There are at most
$\aleph_0^{|S|}\le\tau$ vectors.

Take a cell retaining every record. On some adjacent $i<j$ of $S$
the vector gives equal spoke colors $d$ since the shift graph is
uncountably chromatic. Now $d\in D(i,z)=D(i,j)$. The record $(i,j,d)$
has a witnessing edge in that same cell, so its endpoints and the
fixed right vertex give a monochromatic triangle. Equality of the
color sets alone would allow incompatible witnesses.

**Formalization.** `Standalone/Erdos595.lean`, §17, `erdos_595`, states
the obstruction for an uncountable type and a symmetric irreflexive
relation. It even allows the covering relations to have extra edges.
`Mathlib/Official595.lean`, `fromRelation` and `Erdos595.erdos_595`,
lift the type and apply this to a proposed union of simple graphs.

The translation was read. No Lean proof was built or verified here.

**Bears on.**

- [[../wiki/problems/set_theory/E0595/_index|Problem 595]] by the
  equivalence with countable covers.
