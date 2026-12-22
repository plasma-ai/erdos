---
name: set_theory/petkov_2026_classification_obligatory_triple_systems/evidence/verify/statement_fidelity/report
title: "Problem 593 statement fidelity"
desc: |
  Review for Problem 593. The two statements settle the non-induced
  classification. The comparison includes the explicit deletion of isolated
  vertices.
created: 2026-12-22T02:48:27Z
updated: 2026-12-22T02:48:27Z
---

# Problem 593 statement fidelity

***

## Subject and independence

I examined the statements on 2026-12-22 at 02:44 UTC as an independent
mathematical reviewer (GPT-6). I had a fresh context, no role in constructing
the statements, and no prior work on this result. The allowed and actual read
sets were identical. I read `verification.md` for the review rules,
`subject.md` for the frozen excerpts and provenance, and the supplied
`Challenge.lean` and `comparator.json` for the statements and their selection.
The inputs stayed unchanged during review. I received no other mathematical
material or review findings and made no outside searches.

The excerpts were frozen on 2026-12-22 at 02:38:58 UTC. They cover the
following passages.

- `wiki/problems/set_theory/E0593/_index.md`, lines 26–27, asks which finite
  3-uniform hypergraphs appear in every host of uncountable chromatic number.
- `wiki/problems/set_theory/E0593/claims/2026_07_15_petkov.md`, lines 39–42,
  gives the proposed characterization.
- `library/set_theory/petkov_2026_classification_obligatory_triple_systems/is_obligatory_iff_isolated_reduction_intrinsic.md`,
  lines 18–32, specifies the domains, coloring and non-induced embedding
  conventions, and the three tests.

The comparison files were frozen at 02:42:50 UTC the same day. The supplied
`Challenge.lean` is the adaptation identified in the extraction for
PALOMAR-2026-11-16-000018-v1. It incorporates the concrete reduction from
`Erdos593/TripleSystem/Isolated.lean`, lines 45–69, in place of the archived
placeholder. I examined the definition as supplied. The configuration lists
`Erdos593.TripleSystem.isolatedReduction` as a definition and selects both
theorems below.

**Verdict on statement fidelity — refutation-failed.** The main equivalence
gives the full characterization under the stated conventions. The auxiliary
statement describes the actual restriction of incidence. This verdict concerns
the meanings of the declarations only.

## Restatement

- `Erdos593.TripleSystem.isolatedReduction_inc` (lines 141–143) applies to
  every triple system, even with infinite point and edge types in different
  universes. For each non-isolated point and each original edge index, incidence
  after restriction holds exactly when the underlying point belonged to the
  original edge.
- `Erdos593.TripleSystem.isObligatory_iff_isolatedReduction_intrinsic`
  (lines 172–175) takes any finite point and edge types in one arbitrary
  universe and any simple system of triples on them. For every choice of host
  point and edge types in that universe, decidable equality on host points,
  and simple host system with least proper coloring cardinal strictly above
  $\aleph_0$, the original finite system must admit a point injection taking
  each triple onto a host triple. This universal occurrence property is
  equivalent to the conjunction of three properties after deleting isolated
  source points. Distinct triples intersect in at most one point, each triple
  node has an incident bridge in the incidence graph, and every simple cycle
  in that graph has length divisible by four.

## Checks on the formulation

### Point and edge domains, reduction and occurrence

`TripleSystem` (lines 46–52) counts the set of incident points. An infinite
set has natural cardinal zero under `Set.ncard`, so it cannot satisfy the
equation with three. Injectivity excludes repeated triples. Conversely, an
ordinary family of distinct triples can use the triples themselves as edge
indices. A finite point set admits only finitely many such triples, so the
two finite enumerations required of the source exclude no finite system.

The auxiliary equivalence alone would leave room for a bad choice of retained
points or edge indices. Lines 59–60 and 109–115 close both gaps. Classically,
negating isolation means that some edge contains the point. The subtype keeps
one copy of each such point, independent of how many incidences witness this.
The edge type stays exactly $E$. Each edge already lies wholly in the retained
set, so projection gives a bijection on its points. Equal restricted edges
would have equal original point sets. Thus restriction neither shortens nor
merges triples, and its incidence field reads the original relation directly.

`Appears` requires existence of an `Embedding` (lines 73–80 and 93–95).
The edge map need not be separately declared injective. Equal chosen host
edges give equal images, and injectivity on points then gives equal source
triples. Conversely, each image that is a host triple determines a unique
host index. Extra host edges among image points are allowed.

I tested a single triple with one isolated point against the complete triple
system on an uncountable set. Every color class there has size at most two,
so this host qualifies. An induced copy is impossible, yet any injection of
the four points works here. The left side retains the isolated point and
does not demand isolation in the host. In general, any qualifying host has
uncountably many points since distinct point colors always work. After a
finite image is chosen, enough unused points remain to add all isolated
points. This also covers an edgeless source, whose reduction is empty and
whose three tests are vacuous, including when the original source is empty.

### Host quantification and chromatic cardinal

Lines 84–90 require two differently colored points on each edge. A triple
colored red, red, blue qualifies. The identity coloring witnesses a nonempty
set of possible palette cardinals, which is bounded below by zero and has
a least member by well-ordering. Its infimum is therefore attained. Unused
colors do not lower this minimum, and any coloring can be restricted to its
range, of size at most the point cardinal. A palette in the point universe
suffices, for example by labeling each used color by a representative point.
The complete system on countably infinitely many points needs infinitely many
colors by the same two-points-per-color bound and admits a countable palette.
The strict inequality in line 101 excludes it.

I tried to lose hosts through the universe and equality binders. Classical
logic provides decidable equality for any host point type. The predicates
make no further demand on that choice. There is no finiteness, linearity,
connectivity or lack-of-isolates hypothesis on the host. The theorem is
polymorphic in the common universe. For sufficiency, take an arbitrary host
and represent source and host in a common universe by relabeling their types.
Relabeling transports incidences, countable colorings, embeddings and the
three tests in both directions. For necessity, occurrence in every host
already includes every host in the source universe. No single fixed universe
has to contain all hosts simultaneously.

### Strongest attempted refutation — a spurious bridge

A disconnected graph could supply a false bridge at a triple node if a
nonincident point in another component counted merely because the endpoints
remain disconnected after deleting their pair. To isolate this defect, take
disjoint triples $A=\{a_1,a_2,a_3\}$ and $B=\{b_1,b_2,b_3\}$, add
$\{a_i,b_i,c_i\}$ for each $i=1,2,3$ with fresh distinct $c_i$, and add
one further disjoint triple. The system is linear. Apart from leaves and the
separate component, its incidence graph consists of three internally disjoint
paths of length four from $A$ to $B$. Every simple cycle has length eight.
Every incidence at $A$ or $B$ lies on a cycle, so neither node meets a bridge.
The disjoint triple supplies the misleading point for both.

The attack fails. Lines 39–40 and 156–158 require actual graph edge
membership as well as endpoint disconnection on deletion. Lines 147–153
symmetrize just point-to-edge incidences on a tagged disjoint union, so the
misleading pair fails membership. The quantifiers require at least one
bridge per edge node, with no requirement that its point have degree one.

### Cycle convention and composition

A simple Levi cycle alternates distinct points and distinct edge indices
until closure. Reading alternate nodes yields a Berge cycle of half the
length, and inserting the edge nodes of a Berge cycle reverses the
construction. Chords do not invalidate either description. A possible
length-two Berge cycle needs two common points and is already excluded by
`Linear` (lines 64–66). A loose triangle with three different intersection
points gives a six-step Levi cycle. It has a pendant bridge at each edge
node but fails the divisibility test. Thus mere bipartiteness would be
insufficient. Lines 162–168 test simple cycles at every base node and conjoin
all three conditions. Line 174 puts the equivalence outside the universal
host assertion. Failure of a test entails a counterexample host, without
claiming absence from every qualifying host.

## Audit checklist and limits

- **Quantifiers and scope.** Matched for both targets. Neither an exceptional
  family nor an eventual size restriction occurs.
- **Circularity.** The concrete restriction and all three tests are defined
  independently of obligation. No induction or termination premise enters
  their meanings.
- **Model and conventions.** Matched under simple triples, weak point
  coloring and non-induced occurrence. The examples above distinguish these
  choices and test the graph translation.
- **Finite and statistical overreach.** Inapplicable. The examples test
  alternative readings. No sampling, averaging, density or finite enumeration
  supports the universal assertion.
- **Uniformity.** The relabeling and coloring arguments work for arbitrary
  host cardinalities. No bounds or limit exchanges are needed.
- **Extremal conclusions.** The palette minimum exists in the stated cardinal
  units, including for an empty point type where zero colors suffice.
- **Consequences and composition.** Both implications concern the entire
  finite source. Only the structural side uses the reduction. The incidence
  equivalence alone would not answer the problem.
- **Computation and reproduction.** Inapplicable to this mathematical
  comparison. There are no numerical certificates, test runs, cached results
  or rerun claims on which the verdict relies.
- **Source and verdict fidelity.** I compared the selected declarations with
  all three supplied passages. The question alone leaves the embedding
  convention implicit. The result passage makes it explicit. The verdict
  does not extend to induced occurrence.

I used the usual classical meanings of the imported cardinal, set and simple
graph operations. No local claim or external classification theorem served
as a premise. I did not inspect imported sources, the original archive,
solution proofs, toolchain files or build records. Both target bodies in the
comparison file are placeholders. This review establishes no proof,
compilation, replay or identity of the solution declarations with the
comparison file.
