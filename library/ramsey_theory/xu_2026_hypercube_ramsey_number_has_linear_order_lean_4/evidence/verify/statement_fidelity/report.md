---
name: ramsey_theory/xu_2026_hypercube_ramsey_number_has_linear_order_lean_4/evidence/verify/statement_fidelity/report
title: "Problem 181 — statement fidelity"
desc: |
  Review for Problem 181. The target gives one positive real constant bounding
  the ordinary two-color Ramsey number of the cube by that constant times its
  vertex count in every natural dimension, including zero. Copies need only
  preserve edges. This covers the question and the upper bound of Theorem 1.1.
  The two-block lower bound and the consequences for subgraphs are separate.
  The target supplies no numerical value or convergence claim.
created: 2026-12-22T04:25:30Z
updated: 2026-12-22T04:25:30Z
---

# Problem 181 — statement fidelity

***

## Subject and independence

I reviewed the statement independently (GPT-6) on 2026-12-22 at 03:18 UTC.
The extraction was frozen on 2026-12-22 at 03:12:54 UTC. The question is
whether `Erdos181.erdos_181` expresses the bound on the ordinary two-color
Ramsey number of the cube for all dimensions, including zero.

The subject is the theorem and the definitions of `SimpleGraph.hypercube`,
`SimpleGraph.graphRamsey` and `SimpleGraph.diagonalGraphRamsey` in
`Challenge.lean`. The selection in `Challenge.json` names that theorem in
`Challenge` and `HypercubeRamsey.Main`. The extraction identifies the files
as members of `erdos_181_formalization.tar.gz` from
`cadamcat/hypercube-ramsey-lean4` at
`ad206e1bf8240c28b538dfe72f10364cbc1591da` (Lean 4.34.1). I compared the
following excerpts.

- `wiki/problems/ramsey_theory/E0181/_index.md`, lines 25–37.
- `wiki/problems/ramsey_theory/E0181/claims/2026_10_06_openai.md`,
  lines 40–49 and 56–59.
- `library/ramsey_theory/openai_2026_hypercube_ramsey_number_has_linear_order/theorem_1_1.md`,
  lines 17–39.

I had a fresh context, had no role in constructing the subject, and had
neither worked from it nor seen the author's argument or a prior verdict.
The permitted material for each assigned problem was the frozen
`subject.md`, `Challenge.lean`, `Challenge.json`, `verification.md` and license
notices. I read those four files and `NOTICE` for this problem. The extraction
stayed unchanged. No excluded material, search result or substantive
communication reached the review. The independent reasoning is below.

## Restatement

A single positive real $C$ works for every natural $n$. Form the graph on
all functions from the $n$ coordinates to two Boolean values, with an edge
exactly when the disagreement set has size one. Call a natural host size
$M$ good if for every simple graph on `Fin M`, either that graph or its
complement contains a copy of the cube. The natural infimum of the good
sizes, viewed as a real number, is at most $C\,2^n$.

## Strongest attack — an empty infimum

A natural-number `sInf` can be zero on the empty set. If no good host size
existed, this formula could return a vacuous upper bound. Nonemptiness must
be justified independently of the very linear bound under review.

For positive integers $a,b$, set $T(1,b)=T(a,1)=1$ and, for $a,b>1$, set
$T(a,b)=T(a-1,b)+T(a,b-1)$. The sum of the arguments decreases in each
recursive call. In a two-colored complete graph of that size, a fixed
vertex has at least $T(a-1,b)$ red neighbors or at least $T(a,b-1)$ blue
neighbors. Otherwise the total degree is at most $T(a,b)-2$. In the red
case, the smaller instance gives a red clique of size $a-1$ that extends
by this vertex, or a blue clique of size $b$ already. In the blue case it
gives a red clique of size $a$ already, or a blue clique of size $b-1$
that extends. The singleton cases have no edge requirements.

Taking $a=b=2^n$ supplies some good host, since a one-color clique on the
cube's vertex count contains all its required edges. Thus the set has a
least member by well-ordering and `sInf` takes that member. Restricting a
larger coloring to that many vertices shows the property persists. This
argument establishes that the definition denotes the intended minimum.
It makes no estimate of linear order.

## Other attacks and weakest points

1. **Cube and coloring.** Each of the $n$ coordinates has exactly two
   choices. Flipping any one produces a different neighbor and exhausts
   them. This gives $2^n$ vertices and, for $n\ge1$, $n2^{n-1}$ edges by
   counting both ends. Parity of the number of true coordinates changes
   on an edge. Flipping the first coordinate pairs the two classes for
   $n\ge1$. A loopless symmetric graph specifies precisely the red
   unordered pairs of distinct vertices. Its simple-graph complement
   specifies all remaining such pairs, including the all-one-color cases.
   Relabeling a host by `Fin M` loses no coloring.
2. **Meaning of containment.** The decisive imported convention is that
   Mathlib's `SimpleGraph.IsContained` asks for an injective edge-preserving
   copy. A mere homomorphism would collapse the square onto one edge by
   parity. Injectivity rules this out. Conversely an all-red $K_4$ contains
   a red square even with both diagonals red. Requiring induced containment
   would reject it. The copy condition places no restriction on these
   diagonals. Both arguments of `graphRamsey` are the same cube, so the
   two alternatives really test the same graph in opposite colors.
3. **Small hosts and uniformity.** The empty coordinate type admits one
   Boolean word. Its cube is one isolated vertex. It cannot inject into
   the empty host and it fits every one-vertex host. Hence $R(Q_0)=1$,
   forcing $C\ge1$. For $n=1$ a single edge requires two vertices and
   always occurs in one color on two vertices. The constant precedes all
   $n$, is positive and real, and the power has base 2 and natural
   exponent. The cast of the minimum is exact. There is no threshold or
   dimension-dependent constant.

## Checklist and premises

- **Quantifiers, scope, uniformity and model changes.** They match the
  problem and Theorem 1.1 by the graph, copy and constant checks above.
- **Circularity and extrema.** The finite clique argument rules out an
  empty infimum without using any bound on cube Ramsey numbers. An
  injection also forces every good host to have at least $2^n$ vertices.
- **Consequences and composition.** The last lower bound already yields
  order $\Theta(2^n)$ together with the target. The stronger lower bound
  in the excerpt is a separate observation. For $n\ge1$ take blocks of
  sizes $2^n-1$ and $2^{n-1}-1$, red within and blue across. The cube is
  connected by successive bit flips, so a red copy cannot fit. Its two
  parity classes must go to opposite blocks in blue, and the smaller
  block is short. This accounts for the stated threshold
  $3\cdot2^{n-1}-1$. Restricting a cube copy gives the cited subgraph
  bound when $2^d\le A|V(H)|$. Concatenating $k$ words embeds the stated
  Cartesian power in $Q_{dk}$, and spanning gives $2^{dk}=|V(F)|^k$.
  These are implications or separate observations. The declaration
  supplies only the upper bound, with no specified value or limit.
- **Finite or statistical overreach, computation and reproduction.**
  Small graphs distinguish definitions. No bound is inferred from
  sampling. There is no computational or rerun claim in this assessment.
- **Source and verdict fidelity.** Only the stated excerpts were checked.
  I assume the ordinary imported Mathlib semantics of copies, complement,
  finite cardinality and the natural infimum. Imported implementations
  were outside the extraction. No local claim, external theorem or other
  review is assumed as mathematical evidence.

## Verdict

**Full match for Problem 181 and the stated Theorem 1.1.** The challenge
expresses the non-induced, two-color upper bound in every dimension.
This is a statement assessment only. It does not evaluate the placeholder,
solution, source proofs, equality of solution definitions, build, axioms
or replay. It assigns no grade, acceptance or tier.
