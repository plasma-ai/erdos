---
name: extremal_graph_theory/tokengrinder_2026_weaker_case_liu_meng_disproof_erdos_1111/evidence/verify/statement_fidelity/report
title: "Problem 1111 — fidelity of the negated anticomplete pair assertion"
desc: |
  Review for Problem 1111. The theorem gives a disproof. It does not certify
  the separate stronger assertion about girth.
created: 2026-12-22T00:57:28Z
updated: 2026-12-22T00:57:28Z
---

# Problem 1111 — fidelity of the negated anticomplete pair assertion

***

**Verdict — refutation-failed** for the result page and the full negative
answer to Problem 1111. The separate claim about arbitrarily large girth
and the constant six is stronger than the registered type. The type does
not state that claim or specify a witness pair of parameters.

## Subject and independence

The independent mathematical statement reviewer (GPT-6) examined the extraction
on 2026-12-22 at 00:52 UTC. It was frozen on 2026-12-22 at 00:48 UTC. The
external subject is registry PALOMAR-2026-12-19-000086-v1, archive member
`Challenge.lean` of `tokengr1nder/Erdos1111` at
`326ab9ea0594146bf470437eff01ef0959742175`, declaration
`Erdos1111.erdos_1111` and definition `Erdos1111.Anticomplete`.
The sections reproduced in `subject.md` are

- `library/extremal_graph_theory/tokengrinder_2026_weaker_case_liu_meng_disproof_erdos_1111/erdos_1111.md`, Statement
- `wiki/problems/extremal_graph_theory/E1111/claims/2026_11_18_liu_meng.md`, Claim
- `wiki/problems/extremal_graph_theory/E1111/_index.md`, Statement and Formulation.

The reviewer worked in a fresh context without any role in constructing the
subject. The permitted and actual reading was the unchanged `subject.md`,
`Challenge.lean` and `verification.md` for each of Problems 662, 738 and 1111.
The comparisons are independent. The challenge includes a comment about
specific parameters, distinguished below from its type. No solution, private
argument, prior assessment, replay result, external search or outside
mathematical communication entered the review.

## Restatement

Classically, the declaration says there exist fixed positive integers $t,c$
such that for every positive integer $d$ some finite simple graph $G$ has
$\chi(G)\ge d$, has no clique of size $t$, and satisfies
$$
\min\{\chi(G[A]),\chi(G[B])\}<c
$$
for every pair of disjoint vertex sets $A,B$ with no edge between them.
This is the exact negation on the result page. The negation permits a different
graph for each $d$. It requires failure for every candidate pair of sets in
that graph.

## Weakest steps

1. **Order and polarity.** The outer negation covers both universal
   parameters, their positivity implications and the entire existential
   threshold clause. Failure requires one positive pair $t,c$. For each
   proposed $d$, failure of the conjunction allows $d=0$ to be discarded.
   Every positive $d$ requires an actual finite graph satisfying both graph
   hypotheses and having no successful pair. One graph at a single $d$,
   or parameters changing with $d$, would be insufficient. Conversely
   the family in the restatement defeats any proposed threshold for the
   fixed pair, giving the displayed negation in the challenge.

2. **Graphs and thresholds.** Every finite vertex set can be relabeled on
   a finite type in the universe in question. `SimpleGraph` supplies an
   undirected loopless graph. A larger clique contains one of size $t$,
   so `CliqueFree t` expresses $\omega(G)<t$, including the strict endpoint.
   On a finite graph and on each induced subgraph a distinct color per
   vertex suffices. Thus the extended natural chromatic numbers are finite,
   and casting $d,c$ into the extended naturals preserves exactly the
   intended weak lower bounds. The empty graph has chromatic number zero.
   It cannot witness a positive $d$. An empty side cannot reach positive
   $c$. At $t=1$ only the empty graph is eligible, and at $t=2$ an eligible
   graph is edgeless. Neither gives unbounded chromatic number. At $c=1$
   the cutoff $d=t$ works since a graph with at least $t$ vertices and
   no $t$-clique must have two nonadjacent vertices whenever such a graph
   exists. Their singleton sets suffice. These endpoint tests rule out
   vacuous witnesses.

3. **Order of the sets.** `Anticomplete` separately requires disjointness
   and prohibits adjacency for every cross pair. Disjointness matters
   since a singleton has no self-loop and otherwise could serve as both
   sets. The induced graphs keep all edges within their respective sets.
   Two lower bounds are equivalent for this existence assertion to the
   ordered inequalities in the problem. If the second chromatic number
   is larger, swap the sets. Disjointness and nonadjacency are symmetric,
   and the lower bound on the smaller number remains. Conversely the
   ordered inequalities imply both lower bounds by transitivity. Negating
   these equivalent assertions preserves equivalence.

## Strongest attack — the scope of the stronger claim

The frozen Claim attributes to Liu and Meng, Theorem 1 of arXiv:2611.24735v1,
a graph for every integer $d\ge1$ and every integer $g\ge4$ with chromatic
number at least $d$, girth at least $g$, and smaller chromatic number at
most six on every anticomplete pair. If assumed, take $g=4$. A triangle
would be a cycle of length three, so these graphs have no three-clique,
hence no four-clique either. Since $6<7$, they defeat every $d$ for
$t=3,c=7$ and also for $t=4,c=7$.

The reverse reading fails as a description of the type. Its outer negation
does not fix $t=4,c=7$, even though the comment mentions these values.
The resulting bound on the smaller side is $c-1$ for the unknown witness
$c$. No girth parameter occurs. Even an assumed absence of four-cliques
permits a triangle, as the graph on three mutually adjacent vertices shows.
Even triangle-freeness permits a four-cycle and gives no arbitrary girth
requirement. These examples test the missing implications between graph
conditions. They do not disprove the stronger theorem. The challenge
suffices to negate the entire problem because the problem requires a
threshold for **every** positive pair. It cannot serve as a statement of
the stronger Claim.

## Checklist

- **Quantifiers and scope — pass for the result and problem.** The same
  $t,c$ defeat every positive $d$. The stronger Claim exceeds this scope.
- **Circularity — pass.** Unfolding the negation in both directions uses
  no assumption that the requisite family exists.
- **Model and convention changes — pass.** The graph, induced subgraphs,
  clique exclusion and anticomplete relation match the Formulation.
- **Finite and statistical overreach — pass.** The small graphs test the
  meaning of constraints only.
- **Uniformity — pass.** Only the graph may depend on the cutoff once the
  parameters are fixed. No uniform girth bound is inferred.
- **Extremal conclusions — pass.** The strict minimum bound is equivalent
  to at most $c-1$ in integer units. The value six needs $c=7$ for this
  identity.
- **Consequences and composition — pass in the stated direction.** The
  stronger claim would imply the target. The target alone gives the
  requested disproof without that extra assertion.
- **Computation — inapplicable.** All tests are deductive.
- **Reproduction — inapplicable.** No executable evidence is relied upon.
- **Source and verdict fidelity — limited to the extraction.** The
  parameter comment and the supplied Claim are distinguished from the
  formal proposition. No prior verdict was used.

## Premises and verdict limits

This comparison uses classical logic and the usual mathematical meanings
of the Lean graph and extended natural definitions. The paper's statement
was read only as reproduced in the Claim. Its attribution, original text
and proof were not checked. Its conditional specialization above is a
comparison, with no reliance on the paper as an established premise.
No local claim or other problem is consumed, so no dependency standing or
batch ordering is needed. The proof position in the challenge contains
`sorry`. The verdict concerns statement fidelity only and supplies no
proof, build or replay finding, grade or tier.
