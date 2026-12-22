---
name: extremal_graph_theory/leung_2026_formal_conjectures_proofs/evidence/verify/statement_fidelity/erdos_911/report
title: "Problem 911 statement fidelity"
desc: Independent statement review for Problem 911. The affirmative answer requires positive order.
created: 2026-12-21T22:16:12Z
updated: 2026-12-21T22:16:12Z
---

# Problem 911 statement fidelity

***

## Subject and independence

Independent statement reviewer (GPT-6), in a fresh context with no role in
constructing the result, claim or formalization. Frozen 2026-12-21 UTC and
examined 2026-12-21 at 22:07 UTC. The question is whether the diagonal size
Ramsey theorem gives the entire proposed bound for finite simple graphs of
positive order, with arbitrary two-colorings and ordinary subgraph copies.

I read only the assigned extraction of the following material. Paths for the
first two items are relative to
`library/extremal_graph_theory/leung_2026_formal_conjectures_proofs/`.

- `evidence/assets/erdos_60_formalization.tar.gz member erdos-911/Challenge.lean`, supplied as
  `Challenge.lean`, declarations `SimpleGraph.sizeRamsey` and
  `Erdos911.erdos_911`.
- `erdos_911.md`, Statement.
- `wiki/problems/ramsey_theory/E0911/claims/2026_11_06_howe_et_al.md`, Claim.
- `wiki/problems/ramsey_theory/E0911/_index.md`, Statement and Formulation.
- `docs/verification.md`, review contract, and the assignment identifying the
  extracts and external target.

The supplied texts stayed unchanged. I relied on the extraction for provenance.
No excluded communication, search, prior verdict, proof argument or author
rationale entered the review. I ignored source comments as evidence. There was
no separate Notes field. All independent checks are mathematical and appear
below. No computational input or code is needed.

## Restatement

One function $f$ from the reals to the reals satisfies both conditions below.

1. For each real $B$ there is a real $X$ such that $f(x)/x ≥ B$ for every real
  $x ≥ X$.
2. There is a single real threshold $C_0$. For every real $C ≥ C_0$, natural $n$
  and simple graph $G$ on the first $n$ labels, suppose $n>0$ and $Cn ≤ e$,
  where $e$ counts unordered edges of $G$. Then $f(C)e$ is strictly below the
  least natural edge count of a finite simple host in which every subset of
  edges either contains a copy of $G$ or leaves a copy of $G$ in the remaining
  edges.

The two copies may use different injections. Each injection must send all
vertices of $G$ to distinct host vertices and preserve every adjacency. Extra
edges are allowed. There is no restriction on host order.

## Weakest steps and independent derivation

### Colorings and copies

In `sizeRamsey` the existential host order is local to the set of candidate
counts. A host $F$ is fixed before quantifying over $R ≤ F$. On those same
labels, marking precisely the edges of $R$ red and the edges of $F$ outside $R$
blue gives a coloring. Conversely each coloring defines just such an $R$. The
difference removes red edges only from the host. For example, taking $R=F$
leaves no blue edges even if many pairs are missing from $F$. Allowing $R$ empty
or full tests both constant colorings.

`IsContained` asks for an injective graph homomorphism. A path of length two in
an all-red triangle counts despite the chord. In contrast, an edge with an
isolated vertex cannot fit in a two-vertex red edge. Thus neither induced
containment nor omission of isolates describes this test. Both slots receive
$G$, so the disjunction is precisely success in either color. Relabeling target
and host by bijections preserves edge counts and transports colorings and
injections both ways by composition with the bijections or their inverses. This
removes both apparent label restrictions.

### Existence and edge units

An empty feasible set could invalidate a natural infimum as a minimum. To
exclude this, define $N(1,b)=N(a,1)=1$ for positive integers and otherwise take
$N(a,b)=N(a-1,b)+N(a,b-1)$.
Every red-blue complete graph of this order contains a red clique of order $a$
or a blue one of order $b$. Induct on $a+b$. A singleton works in either
required base case. From one vertex there are at least $N(a-1,b)$ red neighbors
or at least $N(a,b-1)$ blue neighbors, since otherwise the total falls short by
one. On the first set induction gives a blue success or a red clique extendible
by the vertex. On the second it gives a red success or an extendible blue
clique. At $a=b=n$ the resulting clique admits any $G$ of order $n$.

Thus the set has a least element by well-ordering. Each `edgeSet.ncard` counts
finite unordered pairs once. The equality with the candidate $m$ minimizes
edges, even if minimizing hosts have different orders. Every successful host
contains $G$ under a constant coloring, so its edge count is at least $e$. Even
allowing infinitely many vertices with finitely many edges would give the same
minimum. Retain all endpoints and up to $n$ extra isolates. Every coloring
extends unchanged and a resulting copy uses at most $n$ isolates, which can be
reassigned to retained ones.

### Uniformity and the two density formulations

The real limit in the target is condition 1 by the upper-ray definition of both
filters. Increasing $B$ by one gives the strict version. Values at zero or
negative arguments are irrelevant. Increase $C_0$ to at least one to guarantee
$e>0$. The real casts preserve counts exactly, including equality at $Cn=e$.
There is no rounding, and equality in the conclusion would fail. The order of
quantifiers prevents choosing a different function or threshold for each graph.
Complete graphs of order $n ≥ 2C+1$ meet the hypothesis for arbitrarily large
$C$.

These clauses give both the result Statement and the Claim verbatim in
mathematical content. Conversely either text supplies the same witnesses on
labeled graphs by the coloring and minimum arguments. Taking $C=e/n$ yields the
printed density version in the problem Formulation. In reverse, let $h$ be a
witness there. On a sufficiently large positive tail $h(y) ≥ y$. Set $g(x)$
equal to the infimum of $h(y)$ over $y ≥ x$ on that tail and to zero below it.
The tail set of values is nonempty and bounded below, and shrinking it makes $g$
nondecreasing. For every $B>0$, eventually all $y ≥ x$ satisfy $h(y) ≥ By ≥ Bx$.
Thus $g(x)/x ≥ B$ eventually. With $e/n ≥ C$ large, $g(C) ≤ h(e/n)$ preserves
the strict bound after multiplying by $e$. This argument needs no attainment and
avoids assuming boundedness below on early tails.

For average degree $d=2e/n$, substitution gives a ratio exceeding $f(d/2)$,
which eventually beats any fixed linear function of $d$. Conversely, if the
ratio uniformly beats every such function, choose increasing thresholds $D_k ≥
k$ beyond which it beats $kd$ for each positive integer $k$. Take $f(C)=2Ck$ for
the greatest $k$ with $D_k ≤ 2C$, or zero if none exists. Then eventually $d ≥
2C$ implies the desired strict bound, and $k$ tends to infinity. This comparison
uses a threshold depending on the chosen slope.

## Strongest attack

The bare problem Statement does not explicitly exclude order zero. At $n=e=0$
every $C$ qualifies, the empty host forces the empty graph, and the proposed
inequality becomes $0>0$. This refutes the extension to all orders. The
accompanying Formulation uses $e/n$ and average degree, both requiring positive
order. That reading supports the explicit restriction in both filed texts and
the target. For positive order even a graph with isolates must pass the same
density test, and edgeless graphs cannot pass once $C>0$. The attack therefore
fails for the intended problem.

## Checklist

- Quantifiers and scope pass. Every qualifying graph is covered, with no
  almost-all exception or dropped density boundary.
- Circularity passes for the translation. The host construction decreases a
  positive integer sum to its base cases and assumes no size lower bound.
- Model and convention changes pass. The two-way transports above give
  entailment for the actual graphs. No relaxed limit, averaged model or axiom
  extension is used.
- Finite and statistical overreach is absent. The small graphs test
  interpretations only. No probabilistic inference, sampling or finite
  extrapolation enters.
- Uniformity passes. Only the limit cutoff depends on the requested lower level.
  The graph bound uses a common threshold across all orders.
- Extremal conclusions pass in edge units. Host existence and attainment follow
  above. The auxiliary real infimum needs only a tail lower bound.
- Consequences and composition pass under positive order. Both density
  translations and the average-degree comparison retain all required hypotheses.
  No stronger rate or explicit witness is inferred.
- Computation is inapplicable. No certified brackets, numerical caps, periodic
  windows or test harness with failure cases are used.
- Reproduction is inapplicable. There are no rerun claims, cached gates or
  computational legs underlying this review.
- Source and verdict fidelity pass for the supplied texts. No verifier quotation
  is in scope. The grader retains that check. Verdict words are written in full.

## Premises and limits

No local claims, ledger rows, batch dependencies or external theorem citations
are consumed. The standard Mathlib meanings of simple graph order, difference,
containment, edge cardinality, natural infimum and real filters are the
definitional interfaces used above. Imported library sources and version pins
were outside the extraction. I did not independently inspect them. The external
`erdos-911/Solution.lean` was identified only by locator and remains unread. The
challenge ends in a placeholder. No proof, build, axiom check, replay, source
equivalence check between modules or separate manuscript is certified here.

## Verdict and grading

**refutation-failed** for statement fidelity. The target alone, if established,
answers the full problem affirmatively under its positive-order formulation and
matches both filed mathematical statements. It excludes the false zero-order
extension. A distinct grader must assess independence and this report. Proof
validation remains separate. This review awards no tier or acceptance.
