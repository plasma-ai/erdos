---
name: distance_problems/liu_2026_uniform_bound_planar_rational_distance_sets/evidence/verify/statement_fidelity/report
title: "Problem 213 statement fidelity"
desc: |
  Review for Problem 213. The selected statements give a uniform strict size
  bound for finite rational-distance sets in the plane with no three collinear
  or four concyclic. With the same exclusions, integer distances are
  impossible for all sufficiently large sizes. This answers the universal
  question for sizes from four onward in the negative. No numerical threshold
  is given. The review compares the eventual statement with the claim excerpt.
  There was no separate result excerpt for it. `Erdos213.integral_bound` was
  not a separate target.
created: 2026-12-22T03:45:04Z
updated: 2026-12-22T03:45:04Z
---

# Problem 213 statement fidelity

***

## Subject and independence

An independent statement reviewer (GPT-6) examined the extraction frozen
2026-12-22 03:12:16 UTC on 2026-12-22 at 03:14 UTC. The question is whether
the three selected types express the rational bound, the eventual integer
obstruction and the negative answer under the problem's universal reading.

The working set was limited to the supplied blind extracts for the three
assigned problems and their review guidance and license notices. For this
comparison I read only the unchanged mathematical extracts in `subject.md`,
`Challenge.lean`, `comparator.json` and the supplied `docs/verification.md`
guidance. I had a fresh context separate from authorship and grading, had
no part in constructing or using this result, and saw no private argument,
earlier verdict, outside search result or excluded communication. All checks
below are mathematical readings of the supplied text.

The source card directory is
`library/distance_problems/liu_2026_uniform_bound_planar_rational_distance_sets/`.
The inputs relative to it are `evidence/assets/comparator/Challenge.lean`
(lines 31–66), `evidence/assets/comparator/comparator.json`,
`rational_bound.md` (19–24) and `erdos_213.md` (19–25).
The other excerpts are `wiki/problems/distance_problems/E0213/_index.md`
(24–40, Statement and Formulation) and
`wiki/problems/distance_problems/E0213/claims/2026_12_12_liu.md` (34–38).
The configuration pairs module `Challenge` with `JSP197.Plane`. The supplied
source locators in `JSP197/Plane.lean` are 61–64, 104 and 111, respectively.
I examined the challenge types, without inspecting the solution module.

## Definitions and attacks

- `JSP197.Plane` is the real Euclidean space on two coordinates. Its metric
  measures ordinary length. `Erdos213.NonTrilinear` tests membership of all
  three points and all three inequalities before excluding real collinearity.
  Repetition cannot disqualify a two-point set. Three distinct points on
  one line fail even when all distances are integers.
- The quantified set $Q$ must be contained in $S$ and have natural cardinality
  four. Finiteness of $S$ rules out any infinite-cardinality convention for
  $Q$. A common distance to one center in this plane is the circle condition.
  Four distinct points exclude a zero radius. A $3$ by $4$ rectangle has
  integral distances, no collinear triple and four points equidistant from
  its center. Taking $Q$ to be its vertices excludes it even inside a larger
  candidate set. The test requires neither a maximal circle intersection
  nor a center belonging to $S$.
- `Set.Pairwise` ranges over distinct members. The ranges of the casts into
  the real distance type enforce actual integer or rational lengths. For
  instance the triangle with legs $3/2,2$ and hypotenuse $5/2$ qualifies
  only for the rational predicate. No common denominator is assumed.

## Verdicts by target

### `Erdos213.rational_bound` (54–58)

**Faithful to the rational result.** A single natural $N$ precedes every
finite planar $S$ and all three geometric and arithmetic conditions above,
with rational lengths. The conclusion is $|S|<N$, strictly. The budget
cannot depend on $S$ or on its denominators. Even the empty set qualifies,
so $N=0$ cannot give a vacuous bound. The statement supplies no numerical
value.

The strongest possible mismatch is that the claim speaks of every
integral-distance set, while this type bounds finite rational-distance sets.
Every integer is rational. Any set with at least $N$ points, even an infinite
one, would admit a finite $N$-point subset inheriting both exclusions and
all distances. This contradicts the bound. Conversely, for finite rational
data a positive common multiple of the finitely many denominators scales
the set to integer distances. That dilation preserves size, lines and
circles in both directions. Thus the finite uniform bounds agree in
strength despite the different predicates. No common scale for infinitely
many sets is required.

### `Erdos213.eventually_impossible` (60–61)

**Faithful to the eventual conclusion of the claim.** The predicate
`Erdos213.Erdos213For` (49–52) requires a finite set of exactly $n$ points
with both exclusions and integer distances. The theorem asserts that
there exists one natural $N$ such that for every natural $n\ge N$ this
existence predicate fails. The rational bound would supply that same $N$.
The lower endpoint is included. The absence of an extra $n\ge4$ guard
causes no change to eventual failure, since one can raise the threshold
to $\max(N,4)$. There is no separate result-page excerpt for this target.

### `Erdos213.erdos_213` (63–64)

**Faithful to the result page and a full negative answer to the universal
question.** The unconditional negation encloses the entire assertion
that every natural $n\ge4$ has such a configuration. Eventual failure
gives a missing size at $\max(N,4)$. Conversely, classically the negation
gives some missing $m\ge4$. Any larger configuration would contain an
$m$-point subset with the same properties. Hence this weaker-looking
form also entails eventual failure. It neither rules out every small
instance nor identifies the first missing size.

## Scope and assumptions

The comparison assumes the standard Mathlib meanings of the imported
geometry, cardinality, casts and quantifiers. There are no additional
theorem hypotheses or local proof premises used in this reading. The
implications above compare statements only. The challenge has placeholder
proofs. This assessment covers no solution proof, elaboration, toolchain,
build, replay, agreement with upstream code, grading or tier.
