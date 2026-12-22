---
name: discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/evidence/verify/statement_fidelity_3/report
title: "Problem 104 statement review"
desc: |
  Review for Problem 104. The limit concerns distinct unit circles through at
  least three points. The check covers the shortened proof.
created: 2026-12-22T04:09:28Z
updated: 2026-12-22T04:09:28Z
---

# Problem 104 statement review

***

## Subject and independence

An independent mathematical reviewer (GPT-6) examined the extraction frozen
2026-12-22 03:15:41 UTC on 2026-12-22 at 03:18:37 UTC. I had a fresh review
context, no involvement in the construction or preparation of the subject
and no previous work relying on this result. The allowed material for this
problem comprised `subject.md`, `Challenge.lean`, `comparator.json`,
`verification.md` and license notices. I used the four supplied files and
the license heading. The frozen material remained unchanged. I saw no
private rationale, prior verdict, solution proof or external search result.
The independent checks are recorded below.

I examined whether `OMA.solution` expresses the entire unit-circle
assertion. It is the sole selection of
`library/discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/evidence/assets/comparator/104/comparator.json`.
I read `Challenge.lean` in that directory, module `Checks.Challenge104`,
especially lines 35, 46–53 and 59–61. The solution module named is
`Proofs.Erdos104`. The supplied extraction identifies the external versions
of `Proofs/Erdos104.lean` and `FormalConjectures/ErdosProblems/104.lean`.
I compared the following exact excerpts in `subject.md`.

- `wiki/problems/discrete_geometry/E0104/_index.md` lines 24–25
- `wiki/problems/discrete_geometry/E0104/claims/2026_12_12_erdos_104_research_project.md` lines 34–37
- `library/discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/erdos_104.md` lines 24–31

## Restatement

For each positive real ε there is a natural N such that for every natural
n ≥ N, the maximum number of distinct radius-one circles through at least
three points of a single n-element set in the real plane is at most ε n².
All n-element sets enter that maximum. N depends on ε alone. This is the
uniform assertion over configurations, with no general-position hypothesis.

## Attacks

**Boundary and multiplicity.** The notation for the plane expands to real
Euclidean space on two coordinates. Under the usual Mathlib interpretation,
membership in a Euclidean sphere means distance to its center equals its
radius. Radius one in this space gives the circumference. The three
collinear points (−1/2,0), (0,0), (1/2,0) are all inside the unit disk
centered at the origin, yet no circle passes through all three. The
membership test gives zero qualifying circles here, as required. The
intersection with the coerced finset counts distinct input points. At
the four axial points (±1,0), (0,±1) the origin-centered circle qualifies
once, although it supplies four different triples. The weak inequality
also counts the circle when one point is removed. There is no constraint
on whether the center is itself in the input set.

**Strongest attack on the extremum.** The outer `Set.ncard` would lose
an infinite family of spheres, and a natural `sSup` need not encode an
unbounded family correctly. Either problem could produce a spurious small
count. For distinct centers, subtracting the squared unit-distance
equations gives a nontrivial linear equation in the common point. A line
meets a circle in at most two points, since substituting a line with
nonzero direction gives a quadratic with positive leading coefficient.
Equal centers at radius one give the same sphere. Thus equal geometric
circles cannot occur as separate records, and different counted spheres
cannot share a three-point subset. Each qualifying sphere contributes
at least one such subset from P. Their collections of triples are
nonempty and pairwise disjoint, so there are at most n choose 3 spheres.
The inner cardinality also counts a finite set because it is a subset
of P.

Consequently `possibleUnitCircleCounts n` is a bounded set of natural
numbers. The first n nonnegative integer points on the horizontal axis
realize zero for every n, including n = 0. The set of possible counts is
therefore nonempty and finite, so its supremum is a realized maximum.
For n below three it is zero. This argument ensures that the maximum is
meaningful. The cubic bound gives no little-o conclusion.

**Limit and uniformity.** Both functions in the little-o expression are
real-valued. Their norms equal their values by nonnegativity. At the
natural-number filter `atTop` the estimate for each positive ε must hold
on the entire tail. Applying it with ε/2 and taking n ≥ 1 yields the
strict ε bound on the ratio. Conversely convergence of that ratio to zero
implies the displayed little-o estimate after multiplying by n² on this
tail. The denominator at n = 0 does not matter. Even a sparse unbounded
sequence of sizes admitting a fixed positive fraction of n² circles
would violate the target. Taking the maximum before passing to the tail
excludes that possibility exactly as the uniform problem statement does.

## Verdict and limits

**`OMA.solution` is faithful to Problem 104 in full**, including the
maximum formulation in both the claim and result excerpts. This judgment
assumes standard imported Mathlib semantics on the supplied Lean 4.33.1
reading. It uses no other local claims, literature proofs, statistical
assumptions or computational evidence. The examples distinguish readings
of the definitions. They do not establish the asymptotic result. The
original source modules, toolchain files, upstream type identity, solution
proof, builds and replay were outside this focused assessment. It confers
no grade or tier.
