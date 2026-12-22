---
name: distance_problems/xu_2026_higher_dimensional_erdos_distinct_distances_bound_lean_4/evidence/verify/statement_fidelity/report
title: "Problem 1083 — statement fidelity"
desc: |
  Review for Problem 1083. For each fixed dimension at least three, the target
  gives a two-sided order bound on the minimum number of distinct Euclidean
  distances among sets of each size at least two. Its constants may depend on
  dimension. The lower bound applies to every set. The upper bound asserts
  existence at each size. The review covers Theorem 1.1 and both bounds in
  JSP-000900 under the problem's explicit Formulation. The literal least
  nonnegative universal threshold would be zero. No optimal leading constant
  or limiting ratio follows.
created: 2026-12-22T04:19:04Z
updated: 2026-12-22T04:19:04Z
---

# Problem 1083 — statement fidelity

***

## Subject and independence

I reviewed the statement independently (GPT-6) on 2026-12-22 at 03:19 UTC.
The extraction was frozen on 2026-12-22 at 03:12:55 UTC. The question is
whether `DistinctDistances.jsp_000900` gives both distance bounds in
the supplied result pages and answers the intended extremal question,
including the exponent convention.

The subject is the theorem with `distanceSet` and `distinctDistances` in
`Challenge.lean`. The selection in `Challenge.json` names that theorem in
`Challenge` and `DistinctDistances.Main`. The extraction identifies the
files as members of `erdos_1083_formalization.tar.gz` from
`cadamcat/distinct-distances-lean4` at
`0e56d4c94cd6af4292479c961eb3dff10421ef56` (Lean 4.34.1).
I compared the following excerpts.

- `wiki/problems/distance_problems/E1083/_index.md`, lines 24–36.
- `wiki/problems/distance_problems/E1083/claims/2026_10_06_openai.md`,
  lines 46–57 and 79–83.
- `library/distance_problems/openai_2026_higher_dimensional_erdos_distinct_distances_conjecture/theorem_1_1.md`,
  lines 17–25.
- `library/distance_problems/xu_2026_higher_dimensional_erdos_distinct_distances_bound_lean_4/jsp_000900.md`,
  lines 19–26.

I had a fresh context, had no role in constructing the subject, and had
neither worked from it nor seen the author's argument or a prior verdict.
The permitted material for each assigned problem was the frozen
`subject.md`, `Challenge.lean`, `Challenge.json`, `verification.md` and license
notices. I read those four files and `NOTICE` for this problem. The extraction
stayed unchanged. No excluded material, search result or substantive
communication reached the review. The independent reasoning is below.

## Restatement

For each natural $d\ge3$ there are positive reals $c,C$ such that both
of the following hold in Euclidean $d$-space.

- Every finite set $P$ with at least two points has at least
  $c|P|^{2/d}$ different distances between distinct points.
- For every natural $n\ge2$ there is a finite set of exactly $n$ points
  having at most $Cn^{2/d}$ such distances.

## Strongest attack — the direction of the extremum

The literal least nonnegative threshold met by every configuration is
zero. Already with two points every set gives one distance, while zero
is the least such threshold. The positive lower bound could never describe
that function. The supplied Formulation explicitly fixes the convention.

For the intended function, fix $d,n$ in range and form the set of actual
distance counts over all $n$-point configurations. This is nonempty since
one can put $n$ different points on the first coordinate axis. Its values
are integers between 1 and $n(n-1)/2$. The least value is attained and
equals the **greatest** lower threshold met by every configuration. The
first Lean clause bounds this minimum below. The second gives a member
at most the proposed upper bound for each $n$, bounding the minimum above.
Conversely bounds on the minimum give the universal lower clause and, by
attainment, the exact-size existential upper clause. The quantifiers
therefore express the corrected extremum in both directions.

## Other attacks and weakest points

1. **Pair counts and the metric.** A finite set cannot encode repeated
   points. `offDiag` removes self-pairs and retains both orders of every
   unequal pair. Metric separation excludes distance zero. The finite
   image under `dist` identifies equal real values, whether from reversal
   or from unrelated pairs. Cardinality is taken after that image.
   `EuclideanSpace ℝ (Fin d)` uses the Euclidean metric. For the origin
   and the first two unit vectors, six ordered pairs and three unordered
   pairs give exactly two distances, $1$ and $\sqrt 2$. A coordinate
   maximum metric would give only one, and including the diagonal would
   add zero. The two-point case gives one positive value. There is no
   spacing, position, full-span or density restriction.
2. **Upper witnesses and dependence.** Both constants follow $d$ and
   precede $P,n$. The upper witness may vary with $n$ and is required
   for every size. To test the grid comparison at sizes between perfect
   powers, take $t=\lceil n^{1/d}\rceil$ and select exactly $n$ points
   from $\{1,\ldots,t\}^d$. Squared distances are positive integers
   at most $d(t-1)^2$, and squaring is injective on nonnegative distances.
   Deleting points adds no values. Since $t-1<n^{1/d}$, the grid works
   with $C=d$. The declaration asks only for some constant and witnesses.
   No particular construction or leading constant is specified.
3. **Exponent and endpoints.** The base cardinalities, the numerator 2
   and the denominator $d$ are real in the power expressions. Integer
   division would make the exponent zero for all these dimensions. The
   written casts exclude that reading. The size restriction avoids the
   false positive lower bound for a singleton. For $n=2$ the clauses
   require $c\,2^{2/d}\le1\le C\,2^{2/d}$, consistent with dimension-only
   constants. No limit uniform in dimension is asserted.

## Checklist and premises

- **Quantifiers, scope, uniformity and model changes.** The checks above
  give exactly the Euclidean finite-set model and both all-size bounds.
  No exceptional set of configurations or sizes is allowed.
- **Circularity and extrema.** Existence and attainment of the minimum
  use only an axis configuration and finite integer counts. They do not
  assume the lower bound under review.
- **Consequences and composition.** For fixed $d$, the ratio
  $f_d(n)/n^{2/d}$ lies in $[c,C]$. Thus
  $\delta_n=-\log(f_d(n)/n^{2/d})/\log n$ tends to zero, and
  $f_d(n)=n^{2/d-\delta_n}$. This gives the usual exponent reading of
  $n^{2/d-o(1)}$ and in particular the eventual lower bound
  $n^{2/d-\varepsilon}$ for every $\varepsilon>0$. The error may be
  signed. A requirement that $\delta_n$ be nonnegative would impose the
  additional upper bound $f_d(n)\le n^{2/d}$, which the unspecified
  constant alone does not give. The excerpt adopts the order-of-growth
  reading. Neither a limiting ratio nor an optimal constant follows.
- **Finite or statistical overreach, computation and reproduction.**
  Small configurations test the definitions only. No sampled inference,
  numerical enclosure, executable check or reproduction claim is used.
- **Source and verdict fidelity.** The lower clause matches the supplied
  Theorem 1.1. Both clauses match the supplied JSP statement. I assume
  ordinary Mathlib meanings for the imported Euclidean metric, finite
  image, off-diagonal pairs, casts and real powers. I checked only the
  excerpts and supplied definitions. No local claim, external theorem
  or other review is assumed as mathematical evidence.

## Verdict

**Full match for Problem 1083 under its explicit Formulation.** The target
gives the stronger two-sided order estimate for every fixed $d\ge3$. It
does not express the degenerate literal minimum-threshold wording. This is
a statement assessment only. It does not evaluate the placeholder, solution,
source proofs, equality of solution definitions, build, axioms or replay.
It assigns no grade, acceptance or tier.
