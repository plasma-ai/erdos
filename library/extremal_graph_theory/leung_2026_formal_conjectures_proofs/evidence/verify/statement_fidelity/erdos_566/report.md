---
name: extremal_graph_theory/leung_2026_formal_conjectures_proofs/evidence/verify/statement_fidelity/erdos_566/report
title: "Statement fidelity for Problem 566"
desc: |
  Review for Problem 566. The negative answer is for the sparsity condition on
  sets of at least two vertices. The review does not certify a quantitative
  improvement.
created: 2026-12-22T00:48:30Z
updated: 2026-12-22T00:48:30Z
---

# Statement fidelity for Problem 566

***

## Subject and independence

I am the independent mathematical reviewer (GPT-6). I tried to refute the
agreement of `Erdos566.erdos_566` in `Challenge.lean` (lines 84–87) with
the library statement in `subject.md`. I also checked both versions of
Problem 566, the Notes and Formulation, and the stronger quantitative claim
in that file. The registry entry is `PALOMAR-2026-12-08-000004-v1`. The
freeze and my examination of these files were on 2026-12-22 at 00:32 UTC.

I had a fresh context and no role in constructing the statements or proofs.
I read only the supplied `subject.md`, `Challenge.lean` and `verification.md`
for this problem and the separate Problem 101 assignment. The two reviews
share no mathematical premises. I used the frozen text unchanged. I received
no private argument or prior verdict and made no outside search. I used the
declarations themselves as evidence. The independent reasoning is below.
There was no proof inspection, build or computation.

## Restatement

In classical mathematics there exists a natural $p$ and one simple graph
$G$ on $p$ vertices satisfying both conditions below.

1. For every subset of $k\ge2$ vertices, at most $2k-3$ unordered edges
   of $G$ have both endpoints there.
2. For every real $c>0$ there are a natural $n$ and a simple graph $H$ on
   $n$ vertices, every vertex of positive degree, with
   $R(G,H)>c\,e(H)$. Here $e(H)$ counts edges. The Ramsey number is the
   least nonnegative order for which every red-blue coloring of the complete
   graph contains a red copy of $G$ or a blue copy of $H$. Copies preserve
   edges and may have extra edges among their images.

This is a negative answer to the modified Statement. I checked separately
whether the omitted small sizes, an empty graph, or the choice of copy
could change that answer.

## Weakest steps

### 1. Range of the density condition

At lines 85–87, every finite graph admits a labeling by `Fin p`. Every
vertex subset is a `Finset` here. The induced graph contains all edges
available on the subset, and its `edgeSet.ncard` counts each once. Every
subgraph with those vertices has at most that many edges. Conversely the
induced graph itself is one of the subgraphs tested in the prose. The
guard `2 ≤ S.card` makes natural subtraction exact. The bounds at sizes
two and three are one and three. At size four the bound five excludes
exactly a complete graph on those vertices. Larger sizes still matter,
as $K_{3,4}$ has no four-clique but has $12>11$ edges on seven vertices.

The unrestricted Statement fails as a description of this class. In
ordinary integer arithmetic even a singleton would require $0\le-1$.
If the empty set is tested it would require $0\le-3$, even for a graph
with no vertices. The unrestricted implication is therefore vacuous under
the conventions in the Notes. If only positive sizes are tested, a possible
vertexless $G$ has Ramsey number zero and cannot disprove it either. The
guard implements precisely the correction in the modified Statement.

### 2. Which Ramsey number the infimum counts

In `graphRamsey` (lines 53–55) choose exactly the red edges as `C`. On
distinct vertices its complement gives exactly the blue edges. This works
both ways and neither color includes loops. I read Mathlib's `IsContained`
as existence of an injective edge-preserving map, including an image for
each isolated vertex of the graph being copied. In particular a three-point
path fits inside a red triangle. Requiring an induced copy would fail this
test. The variable minimized is the order of the host complete graph.

The defining set for `sInf` is nonempty. For positive $a,b$ a finite order
forcing a red $a$-clique or blue $b$-clique is given by
$r(1,b)=r(a,1)=1$ and, for $a,b\ge2$,

$$
r(a,b)=r(a-1,b)+r(a,b-1).
$$

At this order, a vertex has at least $r(a-1,b)$ red neighbors or at least
$r(a,b-1)$ blue neighbors, since otherwise their sum is at most $r(a,b)-2$.
Apply induction on $a+b$ in that neighborhood, extending the clique of
the matching color by the vertex if necessary. With $a=p,b=n$, either
clique contains the required graph. If either order is zero, the empty
copy already exists on zero vertices. Thus in all cases the natural
infimum is the least forcing order.

### 3. Fixed graph and unbounded ratio

The outer negation at lines 84–87 yields a single $p,G$ satisfying the
density condition and failing `IsRamseySizeLinear`. At lines 65–68 the
positive real constant comes before every choice of $n,H$. Negating the
bound gives strict excess for some eligible $H$ for each $c>0$. A
`DecidableRel` for adjacency exists classically for every graph, and its
choice cannot change degrees. The degree test excludes exactly isolated
vertices. Labeling $H$ by `Fin n` preserves degrees, the edge count and
copies. Both natural counts are compared in the reals. Thus $m$ in the
question is $e(H)$, which can differ from the quantified vertex count.

When $H$ is nonempty and eligible, $1\le e(H)$ and $n\le 2e(H)$ by summing
degrees. For bounded edge counts there are only finitely many labeled
possibilities and their Ramsey numbers are finite. Hence the violations
also require arbitrarily large edge counts. They contradict even a bound
required only for all sufficiently large $m$.

## Strongest attack

I tried to obtain the entire negation from $H$ on zero vertices. Its degree
test is vacuous and the proposed upper bound is zero for every $c$. A least
**positive** host order would make this a spurious disproof. But `sInf`
ranges over naturals including zero, and the empty blue copy forces
$R(G,H)=0$. No nonempty edgeless $H$ qualifies. Thus restricting to nonempty
$H$ leaves the negative answer unchanged. A vertexless $G$ likewise gives
zero, and a one-vertex $G$ has $R(G,H)\le1$ for nonempty $H$, so neither
can witness the negation.

## Comparison with the quantitative claim

Write $t$ for the positive integer indexing the cliques in `subject.md`,
to distinguish it from the edge count in the question. With $u=2^{570t}$,
the clique has positive degrees and $u(u-1)/2<2^{1140t-1}$ edges. The
asserted lower bound $R(G,K_u)>2^{1144t-1}$ would therefore give a ratio
exceeding $2^{4t}$ for all sufficiently large $t$. This implies the target
by choosing $t$ large enough for each $c$.

The target supplies neither that sequence and rate nor a specification
that its witness is bipartite or $2$-degenerate. Even the density condition
alone does not give those properties. The triangular prism has triangles,
minimum degree three and nine edges on six vertices. Removing one vertex
leaves six edges, and it contains no four-clique, so it meets every required
bound. This tests the density clause only.

## Checklist

- **Quantifiers and scope.** Match to the modified Statement's negation.
  The unrestricted version has a different, vacuous premise.
- **Circularity.** None in the comparison. The elementary clique recurrence
  proves finiteness independently of any size-linear estimate.
- **Model and convention changes.** Match for finite simple graphs, ordinary
  copies, induced edge counts and nonnegative host orders, as checked above.
- **Finite and statistical overreach.** None. The examples distinguish
  interpretations. The equivalences use no sampling or finite extrapolation.
- **Uniformity.** Match. One $G$ defeats every positive constant. The graph
  $H$ may depend on the constant. No rate is specified.
- **Extremal conclusions.** Match. The infimum is attained in host vertices.
  Unbounded ratios concern edges of $H$ and cannot arise from division by zero.
- **Consequences and composition.** The library statement and full negative
  answer to the modified question follow. The quantitative implication goes
  from the stronger claim to the target. Its extra clauses are unverified.
- **Computation.** Inapplicable. The inequalities and examples are exact
  mathematical deductions.
- **Reproduction.** Inapplicable. No computational evidence or rerun claim
  enters this review.
- **Source and verdict fidelity.** Match to the supplied library statement.
  The distinction between the two questions is essential. No historical
  attribution, external quotation or prior ruling is certified here.

## Premises

No local claim, pending dependency or batch order is needed. I read the
supplied statements and definitions in full. I assume classical logic and
the standard Mathlib meanings of simple graphs, induced subgraphs, edges,
degrees, complements, containment and natural infimum. I did not inspect
the imports, toolchain or a solution. The external literature mentioned
in the extracts was unread. Its historical and theorem claims, including
the proposed sharp threshold, are unnecessary for this comparison. The
quantitative lower bound was used only as a hypothesis when checking its
stated consequence.

## Verdict and grading

**refutation-failed** for fidelity to the library statement and sufficiency
for the full modified Problem 566. The target does not disprove the literal
unrestricted Statement or formalize the stronger quantitative claim in full.
This verdict concerns the proposition alone. Proof validity and grading are
separate.
