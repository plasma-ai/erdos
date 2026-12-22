---
name: additive_combinatorics/davis_2026_solved_conjectures/erdos_75
title: Independence of the linear Erdős–Hajnal–Szemerédi problem
desc: |
  The existence of a graph of order and chromatic number
  $\aleph_1$ with a uniform positive independence fraction on finite sets
  is independent of ZFC if ZFC is consistent.
created: 2026-12-20T02:30:32Z
updated: 2026-12-22T04:48:32Z
---

***

**Source.** Cinna Davis,
[[additive_combinatorics/davis_2026_solved_conjectures/_index|Solved Conjectures]],
[the independence-ratio problem](https://github.com/1337isnot1337/solved-conjectures/tree/8ebd7c689eba7df9732e9f3011c379deb9e5b403/results/erdos-hajnal-szemeredi-independence),
`iteration.md`, opening theorem, 12 December 2026. The repository's
`LICENSE` gives MIT (read 20 December 2026).

**Statement.** Let $E$ say that for some simple graph $G$ of order and
chromatic number $\aleph_1$ and some real $c>0$, every nonempty finite
$X\subseteq V(G)$ satisfies $\alpha(G[X])>c|X|$. Assuming the consistency
of ZFC, both $\mathrm{ZFC}+E$ and $\mathrm{ZFC}+\neg E$ are consistent.

**Proof pointer.** The
[[additive_combinatorics/davis_2026_solved_conjectures/erdos_75_continuum_tree|tree construction]]
gives the positive case under the continuum hypothesis. For the negative
case start with the generalized continuum hypothesis (GCH). A countable
support iteration of length $\omega_2$ preserves $\omega_1$ and $\omega_2$
and gives a countable coloring to every graph on $\omega_1$ meeting the
finite bound. Gödel's constructibility theorem gives consistency with
GCH from consistency of ZFC. The ordinary set forcing theorem gives the
second consistency implication. Neither direction assumes a transitive
model from consistency alone.

**Repetitions.** Fix a graph on $\omega_1$ satisfying the finite bound.
For a directed pattern on finitely many labels, a repetition is an
array of pairwise distinct vertices. The entry in column $i$ of any
earlier row must be adjacent to that in column $j$ of any later row if
$i\to j$. Let $U$ forget directions but retain loops. For
nonnegative integer weights $m_i$ of sum $W>0$ and maximum $M$, let
$\alpha_m(U)$ be the maximum weight of an independent set. In each of
$r$ blocks of $M$ rows keep $m_i$ entries of each column. For an
independent set, first appearances of labels cost at most $W$ altogether.
The remaining labels in a block are independent in $U$, by using an
earlier source and a current target, even for loops. Thus

$$
crW\le W+(r-1)\alpha_m(U).
$$

When $\alpha_m(U)<cW$ this gives
$r\le (W-\alpha_m(U))/(cW-\alpha_m(U))$. Arbitrarily long repetitions
give $\alpha_m(U)\ge cW$ for all nonnegative weights by continuity.
Separation of the downward closure of the convex hull of incidence
vectors of independent sets gives a distribution on independent sets
with every marginal at least $c$.

**Local profiles.** Write $N(v)$ for the neighborhood of $v$. Put
$A_p=\{v:N(v)\in p\}$ for a free ultrafilter $p$ on $\omega_1$. Finite
patterns of arcs $q\to p$ given by $A_p\in q$ repeat arbitrarily often.
Compactness supplies simultaneous marginals.
Use labels $(p,\delta)$ for $\delta<\omega_1$ with $\delta\in p$ and
profiles $A_p\cap\delta$. The arcs defined by membership of this smaller
profile in $q$ still project to the preceding arcs. There are at most
continuum many local profiles in ZFC.

The profile corollary uses countable subunions for essential unions,
then conditional expectations and a countable coloring by signs of
finitely many coordinates and prefixes of their basis codes. This gives
countably many ideals of countable sets. For each label some ideal
contains its profile and misses $p$. When adding a vertex, the models
of one height can give different ultrafilters but the same neighborhood
trace. Intersecting their chosen ideals retains that trace and misses
each ultrafilter. Closing the list under nonempty finite intersections
therefore gives a common index. The proof needs no bound on the number
of full profiles.

**Coloring forcing.** Conditions are finite proper partial colorings by
pairs of natural numbers, with finite symmetric systems of countable
elementary submodels of $H_{\omega_2}$. The graph and ideal membership
are coded by a predicate. The first color component selects the ideal
for the lower neighborhood trace. The layer must admit witnesses
avoiding the forbidden sets even when those sets are external to the
model. The review verifies extension to each vertex, concatenation of
layers and compatibility with a dense-set witness by copying the lower
models. This gives properness. For two countable elementary models
containing the forcing and an isomorphism fixing their intersection, the
construction gives a common master with corresponding generic traces.

**Iteration.** Under ground GCH, $(\aleph_2)^{\aleph_1}=\aleph_2$.
Properness preserves $\omega_1$. The $\aleph_2$ chain condition preserves
$\omega_2$. Both properties apply at every prefix. The review obtains
dense sets and lists of graph names of size at most $\aleph_2$ at each
stage, using names for indices in surjections onto the factors. Schedule
each name at a distinct stage at or after its listing. Use trivial
forcing for unused stages and graphs failing the finite test.

At the final regular length the supports of the deciding antichains for
any one graph are bounded. Thus every graph appears on an earlier list.
The finite test with a reciprocal integer constant is absolute between
stages. The generic coloring at the scheduled stage is total by density,
proper by directedness and persists to the end.

**External premises.** The
[[../wiki/problems/graph_coloring/E0075/claims/evidence/verify/whole_claim/_index|review record]]
identifies the editions. The following statements and their uses were
checked. The review also supplies two independent deductions.

- Asperó and Mota, arXiv:1712.07724v7, Definition 2.2 and Lemma 2.3,
  pp. 10–11, give the symmetric systems and amalgamation by copying an
  internal system extending the trace. The reviewer verifies this union
  directly at $\kappa=\omega_2$, without the continuum hypothesis.
- Jech's chapter was unavailable. For 31.7 the review uses Shelah (1981),
  Definition 2.1, p. 7, reversing the order on stronger conditions.
  Extensions of a maximal antichain form a dense set, and elementarity
  gives a witness in the antichain's trace. A master confines the values
  of a proposed enumeration of the old $\omega_1$ to one countable model.
  For 31.15 it uses Kellner and Shelah (2010), §1 p. 51 and [6] p. 75.
  Countable support iterations of forced proper factors are proper.
- Mildenberger and Shelah, Sh:951, Definition 2.12, p. 10, ask for a
  master over both models and an extension equivalence. With stronger
  conditions smaller, every $q'$ below the common master already
  satisfies $q'\le r$ iff $q'\le h(r)$ for $r$ in the first model.
  This gives equality of the generic traces under $h$. Shelah and
  Zapletal, Sh:561, Definition 31, p. 109, switch variables for the
  starting condition and isomorphism. The review uses countable
  elementary submodels, the starting condition in the first model and
  the specified isomorphism fixing the intersection.
- Fact 32 there gives the $\aleph_2$ chain condition under the ground
  continuum hypothesis (CH) for
  the length $\omega_2$ countable support iteration with the isomorphism
  condition forced at each stage. The review independently proves this
  conclusion for these factors. Pressing down and CH yield isomorphic
  models with a common initial part. Symmetric master extensions handle
  the common coordinates by induction. The remaining supports are
  disjoint, contradicting an antichain of size $\aleph_2$.

**Read status.** Proof verified for the stated relative consistency
theorem by the
[[../wiki/problems/graph_coloring/E0075/claims/evidence/verify/whole_claim/report|review]]
and
[[../wiki/problems/graph_coloring/E0075/claims/evidence/verify/whole_claim/grade|grade]]
of 22 December 2026. These cover `iteration.md` through its conclusion,
`repetitions.md` through the profile corollary, `coloring.md` through
properness and `continuum-tree.md` through the finite estimate. The
general preservation proofs, Gödel's theorem and ordinary background
results were not reconstructed. The Proper Forcing Axiom consequence
and priority are outside this coverage.

**Bears on.** This is the second question of
[[../wiki/problems/graph_coloring/E0075/_index|Problem 75]].
