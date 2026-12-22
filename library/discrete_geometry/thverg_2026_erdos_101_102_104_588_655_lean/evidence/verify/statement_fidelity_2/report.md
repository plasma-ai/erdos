---
name: discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/evidence/verify/statement_fidelity_2/report
title: "Problem 102 statement review"
desc: |
  Review for Problem 102. The Lean theorem is affine and qualitative. It gives
  no rate. The review addresses the projective comparison separately.
created: 2026-12-22T04:09:28Z
updated: 2026-12-22T04:09:28Z
---

# Problem 102 statement review

***

## Subject and independence

An independent mathematical reviewer (GPT-6) examined the supplied extraction
frozen 2026-12-22 03:15:41 UTC on 2026-12-22 at 03:17:54 UTC. This was a
fresh assignment. I neither prepared nor helped construct the subject and had
no previous work relying on the target. My allowed materials for this problem
were the unchanged `subject.md`, `Challenge.lean`, `comparator.json`,
`verification.md` and license notices. I read those four files and the license
heading. There was no exposure to outside searches, private advocacy, sibling
verdicts or solution proofs. All checks are mathematical and recorded here.

I checked whether `OMA.solution`, the sole selection of
`library/discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/evidence/assets/comparator/102/comparator.json`,
expresses the stated incidence result and which parts of the problem it
answers. I read `Challenge.lean` in that folder, lines 35–66 and 72–74,
module `Checks.Challenge102`. The selected solution module is
`Proofs.Erdos102`. The extraction identifies `Proofs/Erdos102.lean` and
`FormalConjectures/ErdosProblems/102.lean` by their external versions in
`subject.md`. The comparison texts are the following supplied excerpts.

- `wiki/problems/discrete_geometry/E0102/_index.md` lines 25–28
- `wiki/problems/discrete_geometry/E0102/claims/2026_12_12_planar_incidence_project.md` lines 31–37
- `library/discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/erdos_102.md` lines 22–31
- `library/discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/theorem_1_1.md` lines 21–24

## Restatement

For every positive real c and every natural M there exists a natural
N(c,M) such that for every natural n ≥ N and every set of n distinct points
in the Euclidean plane, if at least c n² distinct lines contain four or more
of the points each, then one line contains at least M of the points. The
threshold is independent of the point set. The line can depend on the set.
The target requires neither a single N for all c or M nor an explicit bound
on N. It does not assert that qualifying sets exist at arbitrarily large sizes.

## Attacks on the definitions and quantifiers

**Lines and multiplicity.** The ambient space has two real Euclidean
coordinates. `IsLine` requires an affine subspace with one-dimensional
direction. The empty subspace and a singleton have zero direction, and
the whole plane has dimension two. Vertical lines are included. A finset
counts each point once, and filtering by membership gives the actual
incidence count. A line with five points contributes once to
`richLineCount`, independent of the number of quadruples it contains.
Three points on it fail the strict test. The real threshold compares
c times the square of the real cast of n to the count, with equality
allowed. At n = 4 and c = 1/16, four collinear points meet that threshold
exactly.

**Potential loss of infinite sets.** The use of natural `ncard` would be
dangerous for an infinite line family. Every counted line is determined
by a pair of distinct points from the finite set. Distinct lines have
disjoint collections of such pairs. In fact each uses at least six pairs,
so the count is at most n(n−1)/12. This rules out the infinite case and
also shows why c = 1/12 gives no admissible sets at any positive n.

**Extrema and empty families.** For every P there is at least one affine
line, and all possible line counts belong to the finite interval from zero
to the cardinality of P. The natural `sSup` is a realized maximum, even
for the empty set where the only count is zero. The inner infimum in
`h` is over proofs of admissibility. It contributes top if none exists
and the same finite maximum for every proof if P qualifies. Consequently
M ≤ h is equivalent to M ≤ the maximum for every qualifying P. For a
nonempty family the infimum is the smallest of the realized maxima. For
an empty family it is infinity, giving the intended vacuous implication.
At n = 0 the empty set itself qualifies, with h = 0, which has no bearing
on any eventual assertion.

**Strongest attack.** In the extended naturals the order filter `atTop`
on the *codomain* would demand eventual equality to infinity. A sequence
of finite values n would fail that condition while exceeding every fixed
finite threshold eventually. Here `atTop` occurs on the natural input n
only, and M ranges over finite naturals. Thus the target captures precisely
the finite-threshold divergence in the result excerpt. It does not force
eventual emptiness. Likewise “containing h” must mean at least that many,
since an upper line count need not realize all smaller counts. Four
collinear points, for example, have no line containing exactly three.

## Scope and consequence

Taking c = δ and M = K + 1 excludes a rich-line count ≥ δ n² whenever
every line has at most K points. The complementary inequality is strictly
less, including when the threshold is integral. Conversely for each M use
K = max(4,M) in that exclusion. Meeting the rich-line threshold then forces
more than K points on a line, hence at least M. Interchanging the two outer
universal quantifiers changes no parameter dependence.

The target is written in affine coordinates. To test whether it loses
projective configurations, choose homogeneous representatives for the
finitely many projective points. A form with coefficients (1,t,t²) evaluates
on each representative as a nonzero polynomial in t. Avoiding their
finitely many roots gives a projective line missing the set. Taking this
line as the line at infinity places every point in an affine chart.
All other projective lines correspond bijectively to affine lines with
incidences preserved. The omitted line has no selected points. Conversely
an affine set embeds in a projective chart with that same property.
Thus the projective statement in the draft excerpt is mathematically
equivalent via this transfer. The configuration selects no separate Lean
declaration for the transfer or the projective formulation.

## Verdict and limits

**`OMA.solution` is faithful to the full qualitative divergence assertion**
in `erdos_102.md` and the affine consequence of the supplied claim. It
answers only the divergence part of Problem 102. Its quantifiers give no
quantitative estimate of h or rate of divergence. This uses the optimal
guaranteed lower bound convention with infinity for an empty family.
An arbitrary smaller guarantee, such as zero, need not diverge.

I assume standard Mathlib meanings on the supplied Lean 4.33.1 reading.
The comparison uses no other local claim, source proof, sample inference
or computation. I used the projective draft only for comparison.
I did not inspect the original modules or
toolchain files, test upstream type identity, build, run Comparator,
review a proof or certify a replay. This focused finding assigns no grade
or tier.
