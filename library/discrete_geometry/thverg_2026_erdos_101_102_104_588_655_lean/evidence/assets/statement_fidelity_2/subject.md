# Mathematical subject for Problem 102

Frozen 2026-12-22T03:15:41Z. Lean 4.33.1.

`ThVerg/erdos-98-101-102-104-588-655-lean` at `00f18792b3c6700af903d51ef5d4102b4d655fd7`,
`Proofs/Erdos102.lean`. Targets `OMA.solution`.

`google-deepmind/formal-conjectures` at `9097e2f90e66d2f6244209cb1c07f7120d17ec53`,
`FormalConjectures/ErdosProblems/102.lean`.

The statement and configuration are
`library/discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/evidence/assets/comparator/102/Challenge.lean`
and `comparator.json` in the same folder. The challenge module is
`Checks.Challenge102`. The solution module is `Proofs.Erdos102`.
The supplied Apache-2.0 license is identical for both sources.

Source wiki/problems/discrete_geometry/E0102/_index.md lines 25–28

**Statement.** Let $c>0$ and $h_c(n)$ be such that for any $n$ points in
$\mathbb{R}^2$ such that there are $\geq cn^2$ lines each containing more than
three points, there must be some line containing $h_c(n)$ many points. Estimate
$h_c(n)$. Is it true that, for fixed $c>0$, we have $h_c(n)\to \infty$?

Source wiki/problems/discrete_geometry/E0102/claims/2026_12_12_planar_incidence_project.md lines 31–37

**Claim.** Fix $c>0$ and an integer $K\ge4$. The Planar incidence project
claims that for all sufficiently large $n$, any $n$ points of the real
projective plane with at most $K$ on each line determine fewer than
$cn^2$ lines containing at least four points. Thus in the affine plane
the hypotheses of [[problems/discrete_geometry/E0102/_index|Problem 102]]
eventually force more than $K$ points on a line. The draft asserts this
for every $K$, without a quantitative rate.

Source library/discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/erdos_102.md lines 22–31

**Statement.** `OMA.solution` takes the type of
[`Erdos102.erdos_102`](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/102.lean).
For each real $c>0$ and natural number $M$, the claim is that for all
sufficiently large $n$, every set of $n$ points of the Euclidean plane
with at least $cn^2$ lines each containing more than three of them has
at least $M$ points on one line. This is the divergence in
[[../wiki/problems/discrete_geometry/E0102/_index|Problem 102]]. The
infimum `h c n` of the maximum collinearity over all qualifying sets is
taken in the extended natural numbers, so it is infinite for an empty
family.

Source library/discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/theorem_1_1.md lines 21–24

**Statement.** Fix an integer $K\ge4$. For every $\delta>0$ the draft
claims there is an $N$ such that any $n\ge N$ distinct points in the real
projective plane, at most $K$ on any line, determine fewer than $\delta n^2$
lines containing at least four of them.
