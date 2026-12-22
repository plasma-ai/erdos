---
name: set_theory/howe_et_al_2026_finite_color_partition_relation_omega_1_squared/theorem_1_1
title: Theorem 1.1
desc: |
  Every finite coloring of pairs from $\omega_1^2$ gives a
  color-zero copy of $\omega_1\cdot\omega$ or a triangle of a single
  nonzero color.
created: 2026-12-20T02:33:19Z
updated: 2026-12-22T05:02:36Z
---

***

**Statement.** In
[[set_theory/howe_et_al_2026_finite_color_partition_relation_omega_1_squared/_index|version 1]]
(p. 1) the authors prove in ZFC that for every $k<\omega$ and
$c:[\omega_1^2]^2\to\{0,\ldots,k\}$, either some subset has inherited
order type $\omega_1\cdot\omega$ and all its pairs colored $0$, or three
distinct points have their three pairs colored alike in some color
$i\in\{1,\ldots,k\}$.

**Read status.** Proof verified for Theorem 1.1 of
[Hexagon 2611.00584v1](https://hexagonmath.org/pdf/2611.00584v1).
The [[../wiki/problems/set_theory/E1171/claims/evidence/verify/whole_claim/report|review]]
and [[../wiki/problems/set_theory/E1171/claims/evidence/verify/whole_claim/grade|grade]]
cover the argument from p. 1 through the conclusion on p. 6, including
the application of the standard forcing facts below. Earlier results
on small palettes and on Martin's axiom are background.

## Reduction to nested edges

Write $B=\omega_1\cdot\omega$ and identify $(a,\alpha)$ with
$\omega_1a+\alpha$. A thick slice is an uncountable subset of a row,
hence has type $\omega_1$. A $B$-stock consists of thick slices in
strictly increasing rows indexed by $\omega$. It has type $B$.
Conversely, if only $m<\omega$ rows are thick, the countable stretches
before the thick rows are absorbed by the next thick slice. The tail
has type at most $\omega_1$ since its proper partial sums are countable.
The total is at most $\omega_1(m+1)<B$. Thus every copy contains a
stock. The first $\omega$ rows suffice for $k=0$.

Suppose there is no monochromatic triangle in any positive color.
Lemmas 2.1–2.3 reduce to positive edges of the form
$a<b<\beta<\alpha$ between $(a,\alpha)$ and $(b,\beta)$. Recolor
all other edges zero. Given a zero stock in the new coloring, remove
columns $\le a$ from row $a$. Every original positive edge into a
later vertex $(b,\beta)$ now has earlier column at most $\beta$.
This leaves countably many earlier neighbors per row. Apply the
triangle-free thinning argument separately to each positive color,
including its within-row edges. The stock remains thick in infinitely
many rows. In the reduced coloring each vertex has only countably many
positive neighbors in any later row.

A full set has uncountably many thick rows. The other sets form a
$\sigma$-ideal. In a nested counterexample Lemma 3.1 gives a full
$X$ such that each thick slice in $X$ has a positive edge to every
full subset of $X$ in later rows. Otherwise successive failures give
a zero stock. For a fixed slice, the later vertices in $X$ with only
countably many positive neighbors in it form a nonfull set. If they
formed a full set, simultaneous thinning would remove all incident
positive edges to a thick subslice. This contradicts the choice of $X$.

## The category argument

Proposition 4.1 assumes that every family of at most $\aleph_1$ dense
open sets in Baire space has nonempty intersection. The induction
works in every full $Y\subseteq X$. It chooses a stock there, a cutoff
above its rows, a proper ideal on those rows containing all finite
sets, and a set $L$ of at least $r$ positive colors. For each later
$y\in X$ above the cutoff and each color in $L$, the rows in which
$y$ has uncountably many neighbors of that color must belong to the
ideal. These are the marked rows. The bound applies even to points
outside $Y$.

Start with the finite ideal and $L=\varnothing$. At rank $r$ build a
countable tree of full sets. For each row of the current stock take as
a child the later points above the cutoff having only countably many
neighbors there in each color of $L$, provided that child is full.
Choose one point $h\in Y$ above all cutoffs, avoiding the nonfull classes
and the incidence exceptions of all node slices. This is possible by
countability. At each node containing $h$, a set of rows outside the
ideal simultaneously avoids the old marks at $h$ and has a common
color $i\notin L$ with uncountably many neighbors of $h$. Keep these
successors. The resulting branch space is homeomorphic to Baire space.

For every finite set of later point parameters, every type $(L,i)$
and every depth threshold, require either a prefix ruling out the type
beyond the threshold or a visit there choosing a row outside all the
specified old marks. The ideal is closed under finite unions, so every
prefix extends to one of these two alternatives. The conditions are
open, and there are at most $\aleph_1$ of them. On a branch meeting
all of them one type recurs infinitely often. For this type every
finite parameter set gets arbitrarily late rows avoiding its marks.

Keep the thick $i$-neighborhoods of $h$ there. Triangle exclusion
removes color $i$ internally. Nesting and the child restrictions give
countable bounds in both directions for the old colors even across
skipped levels. Thin simultaneously to remove them. The old marks
and the finite sets generate a proper ideal because every finite union
misses infinitely many rows. Minimize the number of internal positive
colors among substocks on row sets outside this ideal. The minimizing
palette is nonempty in a counterexample. If any of its colors marked
a positive set of rows at some later point, the corresponding thick
neighborhoods would give a substock omitting that color, contradicting
minimality. The palette therefore enlarges $L$ at the next rank.
At rank $k$ a point outside all the stock's incidence exceptions would
have its finitely many mark sets cover all rows, contradicting
properness.

## Forcing and reflection

**Category in the extension (Lemma 5.2).** Force with finite partial
functions from $\omega_2\times\omega$ to $\omega$, with extension
stronger. An uncountable family thins to a $\Delta$-system with common
values on its finite root. This gives the countable chain condition
and preserves $\omega_1$ and $\omega_2$. Code each dense open set by
the finite strings whose cylinders it contains. For an indexed family
of size at most $\aleph_1$ in the extension, choose in the ground
model a countable deciding antichain for each bit below the indexing
condition. Their domains, including that condition's, use a ground
set of at most $\aleph_1$ coordinates. The projected generic recovers
all codes there. A fresh coordinate is Cohen-generic over that
intermediate extension. The density test on the codes concerns only
finite strings and is absolute. Filling any gaps in a finite partial
function before extending the string into a code gives the required
dense set. Thus the fresh real meets all the original open sets.

**Return to the ground (Lemma 5.1).** A positive triangle for a ground
coloring already consists of three ground vertices with fixed colors.
For the other alternative, start with a condition forcing a zero stock.
At each finite stage strengthen the previous root to decide the next
row. Uncountably many ground vertices in that row must have possible
membership witnesses, since a ground countable set cannot contain a
forced thick slice. Thin the witnesses to a $\Delta$-system with a
common root extending the row decision. Its petals are the parts of
the domains outside the root.

The union of all root domains is countable. In each row discard the
petals meeting this union, losing only countably many candidates.
Schedule $\omega_1$ choices per row in order type $\omega_1$, avoiding
previously used vertices and petals. At each stage there are only
countably many exclusions. Each pair of witnesses has a finite common
extension, forcing that edge to be zero. The selected vertices form
a ground stock. There is no need for one generic realizing all the
choices. This uses the countably many rows of the target. It gives
no preservation theorem for a full-square target.

**Why this proves the ZFC statement.** For the single sentence
quantifying over $k$ and colorings, fix the finite fragments needed
for the forcing argument and the intermediate and full extensions.
The review and grade check the localization to the required formulas.
Under the contrary assumption reflect the ground fragment together
with the negation of the sentence and collapse a countable elementary
substructure. The witness recursions run inside this transitive ground
and contradict its own counterexample. Its $\omega_1$ is preserved
in the extension. This argument assumes no countable transitive model
of all of ZFC and draws no inference of truth from relative consistency.

## External foundations

The readers used Itay Neeman,
[Forcing, Math 223S, Spring 2011](https://www.math.ucla.edu/~ineeman/223s.1.11s/223s-spring11-lecture-notes-6-5.pdf),
printed pp. 4 and 9–18.

- Theorem 1.16 on definability and truth, Corollary 1.29 on generic
  extensions and Facts 2.3–2.4 on reflection and collapse were checked
  at statement depth. The review partially verified §2.1 and applied
  the fixed-fragment method separately. Omitted foundational proofs
  were outside scope.
- The reviewer derived the needed cases of Lemmas 2.13 and 2.19
  and the product direction of Lemma 3.3. For Claim 1.19 the condition
  must be in the generic. Adjoin all incompatible conditions to a set
  dense below it. In Claim 2.14 the cardinality of a union of possible
  values needs only an upper bound since values may repeat. In
  Lemma 3.3, (3) to (1), the original filter is generic for $P\times Q$
  and the dense subset of $Q$ is taken in $M[G]$ for the first
  projection $G$. The review gives a direct proof by dense pairs.
- Lemma 2.25 does not apply because the forcing fails countable
  closure. The consistency of GCH after Lemma 2.29 was background.

**Bears on.**

- [[../wiki/problems/set_theory/E1171/_index|Problem 1171]] for every finite
  $k$.
