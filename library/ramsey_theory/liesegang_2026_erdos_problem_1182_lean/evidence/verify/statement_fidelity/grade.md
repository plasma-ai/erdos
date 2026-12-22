---
name: ramsey_theory/liesegang_2026_erdos_problem_1182_lean/evidence/verify/statement_fidelity/grade
title: "Problem 1182 — grade of the statement fidelity report"
desc: |
  Grade for Problem 1182. The three parts concern orders of magnitude and
  divergence. The comparisons account for the cap on the number of edges.
created: 2026-12-22T02:33:45Z
updated: 2026-12-22T02:33:45Z
---

# Problem 1182 — grade of the statement fidelity report

***

**PASS** for the accompanying `report.md`. I accept the reviewer's
**refutation-failed** verdict on statement fidelity. The three main targets
cover both orders of magnitude and the negative answer to the divergence
question. The cap on the universal threshold agrees with Part ii and makes
no difference to any requested asymptotic conclusion.

## Subject and independence

I graded this report on 2026-12-22 at 02:31 UTC as an independent mathematical
grader (GPT-6). I worked in a fresh context and took no part in authorship
or review. The independent reviewer (GPT-6) records a separate fresh context,
the unchanged freeze of 2026-12-22 02:23 UTC and the materials examined.
The allowed and actual reading for this joint grading comprised only
`verification.md`, `subject.md`, `Challenge.lean` and `report.md` for each of
Problems 1182 and 1139. Neither problem supplies evidence for the other.

The reviewer disclosed a wider file pattern for a line count with output
restricted to the assigned problems. I judge it immaterial. No other counts
or text reached the reviewer. The choices of counterexamples and the
conclusions follow from the assigned definitions and questions, with no
indication of outside guidance or prior judgments.

For registry entry `PALOMAR-2026-11-28-000021-v1` I compared the Statement,
Formulation, Claim and Parts i–iii with the supplied archive member
`Challenge.lean`. I checked `SimpleGraph.graphRamsey`, `Erdos1182.IsTriangleGood`,
`Erdos1182.f`, `Erdos1182.F`, the two answer functions and all eight
registered types (lines 62–172). The target names below have prefix
`Erdos1182.erdos_1182.`. The five variants have local descriptions only.

## Independent checks

**Colorings and the minimum.** Every simple graph on `Fin N` selects the
red unordered pairs of a labeled complete graph. Its complement supplies
exactly the blue pairs. Relabeling preserves connectivity and edge counts.
The full graph on three vertices is a triangle. An injective edge-preserving
map allows extra edges, as required for a blue copy. In particular the
all-blue triangle contains a three-vertex path. Requiring an induced path
would fail in every all-blue complete graph of order at least three.

For a target of positive order $n$, the forcing set in the natural
infimum is nonempty. Start at $r_1=1$ and take $r_n=r_{n-1}+n$. With
no red triangle, a vertex with $n$ red neighbors yields a blue $K_n$ on
those neighbors. Otherwise the vertex has at least $r_{n-1}$ blue
neighbors, enough by induction for a blue $K_{n-1}$ extending with it.
This gives the required minimum independently of the registered results.
The empty target embeds at order zero.

**The two maxima and the cap.** The existential definition of $f$ requires
an exact edge count for one connected good graph. The universal definition
of $F$ tests every connected graph with edge count at most the candidate
threshold. The cardinality counts each unordered edge once. Connectivity
is imposed by both definitions separately from the Ramsey equality.

- `variants.ramsey_ge` covers all connected graphs. At $2n-2$ vertices
  the red complete bipartite graph with equal parts of size $n-1$ has
  no red triangle, and no blue component has order $n$. This gives the
  lower bound $2n-1$ even for $n=1$.
- At $2n-1$ vertices without a red triangle, either some red neighborhood
  gives a blue $K_n$ or every vertex has at least $n-1$ blue neighbors.
  Either case supplies the star of order $n$. Thus for $n\ge1$ the
  candidates for $f$ are nonempty and bounded by $\binom n2$. For $F$,
  zero qualifies, the cap bounds the candidates, and lowering a valid
  threshold preserves validity. Both suprema are genuine maxima here.
- I tried removing the cap. At $n=1,2$ all connected graphs are good,
  so the uncapped threshold has no largest integer. The capped values
  are $0,1$ respectively. At order zero there is no connected graph
  and both natural definitions give zero. For each $n\ge3$, a red
  cycle on $2n-1$ vertices is triangle-free. In a blue clique each
  chosen vertex has a distinct unchosen successor around the cycle,
  so its size is at most $n-1$. Thus $K_n$ fails at $2n-1$, and the
  uncapped and capped maxima both equal the least bad edge count minus
  one. This resolves the only discrepancy with the opening wording.
- `variants.chvatal` states equality for every tree. A connected graph
  with at most $n-1$ edges must coincide with any spanning tree, which
  already has $n-1$ edges. Hence that variant would give
  `variants.F_ge_pred` for its stated range $n\ge2$, where
  $n-1\le\binom n2$. The report uses this implication only to assess
  scope.

**Orders of magnitude and the limit.** On the natural tail $n\ge2$ the
real comparison functions are positive and both edge counts are
nonnegative. The two eventual norm bounds in each $\Theta$ relation
therefore give positive lower and upper constants on a common tail.
The constants can differ and are fixed before $n$ varies.

- `parts.i` uses $g(n)=n^{3/2}\sqrt{\log n}$ with a real exponent.
  `variants.f_lower` gives $Ag(n)<f(n)$ eventually for some $A>0$.
  `variants.f_upper` gives $f(n)<Bn^{5/3}(\log n)^{2/3}$ eventually
  for some $B>0$. The latter comparison function exceeds $g(n)$ by
  the unbounded factor $(n\log n)^{1/6}$, so the sharp upper order
  must come from Part i itself. It does.
- `parts.ii` asserts $an\le F(n)\le bn$ for positive constants on
  the full tail. Its upper bound rules out the eventual threshold
  $b+1$ for $F(n)/n$.
- `parts.iii` negates convergence to positive infinity for this real
  quotient. Equivalently, some real threshold is missed strictly at
  arbitrarily large indices. The value at zero disappears on the tail.
  As a test of the converse, hypothetical counts $n-1$ at even indices
  and $\binom n2-1$ at odd indices $n\ge3$ miss threshold $2$ arbitrarily
  late but have unbounded ratios. The report correctly avoids deriving
  the linear upper bound from Part iii alone.

## Limits

The report meets the separate-formalization statement review requirement
of `verification.md`. Its full-coverage verdict reads “estimate” as order
of magnitude, exactly as the supplied parts specify. It leaves leading
constants and exact equivalents open. I used the ordinary imported meanings
of graph containment, edges, extrema, filters and real asymptotics. No
computation, outside theorem, proof or replay served as evidence. I did
not inspect imported source. This grade establishes no proof acceptance
or tier.
