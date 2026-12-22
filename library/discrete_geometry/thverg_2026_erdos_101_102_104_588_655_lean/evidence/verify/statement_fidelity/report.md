---
name: discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/evidence/verify/statement_fidelity/report
title: "Problem 98 statement review"
desc: |
  Review for Problem 98. The limit uses the minimum number of distances. The
  separate existence theorem supplies configurations of every size.
created: 2026-12-22T04:09:28Z
updated: 2026-12-22T04:09:28Z
---

# Problem 98 statement review

***

## Subject and independence

An independent mathematical reviewer (GPT-6) examined the extraction frozen
2026-12-22 03:15:41 UTC on 2026-12-22 at 03:17:12 UTC. I had a fresh review
context, no part in authorship or preparation, and no prior work relying on
these targets. I read the supplied `subject.md`, `Challenge.lean`,
`comparator.json`, the review contract in `verification.md` and the license
heading. Only those materials and license notices were allowed for this
problem. I used the frozen files unchanged. I saw no private rationale, prior
verdicts, proof text beyond the challenge placeholders or outside search
results. All mathematical checks are below.

The exact question is whether both declarations selected in
`library/discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/evidence/assets/comparator/98/comparator.json`
in module `Checks.Challenge98` match the supplied texts. I read
`Challenge.lean` in that directory, definitions at lines 39–92 and targets at
98–106. The configuration names `Proofs.Erdos98` as the solution module.
The supplied source identifiers are `Proofs/Erdos98.lean` and
`FormalConjectures/ErdosProblems/98.lean` at the versions in `subject.md`.
The mathematical references are the following frozen excerpts.

- `wiki/problems/distance_problems/E0098/_index.md` lines 25–27
- `wiki/problems/distance_problems/E0098/claims/2026_12_15_thverg.md` lines 29–34
- `library/discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/erdos_98.md` lines 22–34

## Restatement and attacks

### `NY.Lnd.G6`

For every natural number n, including zero, some finite set of exactly n
points of the real Euclidean plane has neither three points on one line nor
four on one circle. The witness can depend on n. No separation bound,
extension of earlier sets or minimum distance count is demanded.

I attacked the general-position test by allowing repeated points, degenerate
circles and larger forbidden subsets. A finset has no repeated elements.
`Set.Triplewise` tests membership of all three points and all three pairwise
inequalities, so it excludes exactly collinear triples of distinct points.
Without the last inequality even two points could fail the test by taking
the first and last equal. The second test examines every subset of the
coerced set, hence only finite subsets. Its `ncard = 4` counts four different
points. In `EuclideanSpace ℝ (Fin 2)`, a common center at a common distance
gives a circle for such a subset. Zero radius cannot contain four distinct
points and negative distance is impossible. Any larger concyclic set has a
four-point subset. A square passes the triple test but fails the second
test, and three distinct points on a line fail the first even when the
second is vacuous. At sizes zero through two both tests are vacuous.

**Verdict.** Faithful to the claim's all-size existence clause. This
auxiliary declaration alone says nothing about growth.

### `OMA.solution`

For every real B there is a natural N such that every natural n at least N
has h(n)/n at least B, with both operands converted to reals. Here h(n)
is the natural infimum of the distinct distance counts actually realized by
admissible n-point sets. This is the two-`atTop` reading of `Tendsto`.
Replacing B by B + 1 gives the strict threshold version. A sequence large
only on even n and bounded on odd n fails this test. Neither the threshold
nor N may depend on a chosen configuration.

I tested whether ordered pairs, ties or self-distances could inflate the
count. `offDiag` excludes exactly the self-pairs. In the Euclidean metric
the other distances are positive and equal the norms of the differences.
The finset image collapses both reversals and unrelated equal lengths.
The admissible triangle with vertices (0,0), (1,0), (0,1) therefore yields
two values, 1 and √2, from six ordered pairs. At sizes zero and one there
are no such pairs. Lean's real division at zero changes no tail condition.

The weakest link is identifying the natural infimum with an attained
minimum. For each n, the witness in `NY.Lnd.G6` supplies a count in exactly
the set defining h, since `#P` is its card and the general-position
predicates agree. A nonempty subset of the naturals has a least element,
which itself has a realizing configuration by the existential defining
the set. No compactness or rounding of real distances is involved. The
limit alone would not certify existence for every small n. The additional
target supplies that entire clause.

**Strongest attack.** The problem's isolated phrase “at least h(n)” allows
the bound h(n) = 0 for every n. That reading would make a universal assertion
about arbitrary lower bounds false. Both the claim and the result explicitly
choose the least realized count, equivalently the largest valid lower
bound. Under this convention the quantified tail estimate for the minimum
holds exactly when the same tail estimate holds for every admissible set
of each such size, by attainment. This resolves the ambiguity without
silently quantifying over arbitrary lower bounds.

**Verdict.** Faithful to the full growth question under the minimum
convention. Together the targets cover the entire stated claim. Identification
with an upstream declaration by literal type equality is outside this reading.

## Assumptions and limits

I assume the standard meanings of the imported Mathlib definitions on the
supplied Lean 4.33.1 reading. I checked the explicit definitions and target
selection in the extraction. The existence assertion enters the minimum
interpretation as a second selected proposition. I assume no other local
claim, proof or literature result. The examples test meaning only. No
inference uses finite extrapolation, averages, induction, computation or a
relaxed geometry. This focused verdict covers statement fidelity alone.
The original modules, toolchain files, solution, comparator run, axioms and
replay were outside the examination. It gives no proof, grade or tier.
