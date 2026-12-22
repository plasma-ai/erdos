# Mathematical subject for Problem 104

Frozen 2026-12-22T03:15:41Z. Lean 4.33.1.

`ThVerg/erdos-98-101-102-104-588-655-lean` at `00f18792b3c6700af903d51ef5d4102b4d655fd7`,
`Proofs/Erdos104.lean`. Targets `OMA.solution`.

`google-deepmind/formal-conjectures` at `9097e2f90e66d2f6244209cb1c07f7120d17ec53`,
`FormalConjectures/ErdosProblems/104.lean`.

The statement and configuration are
`library/discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/evidence/assets/comparator/104/Challenge.lean`
and `comparator.json` in the same folder. The challenge module is
`Checks.Challenge104`. The solution module is `Proofs.Erdos104`.
The supplied Apache-2.0 license is identical for both sources.

Source wiki/problems/discrete_geometry/E0104/_index.md lines 24–25

**Statement.** Given $n$ points in $\mathbb{R}^2$ the number of distinct unit
circles containing at least three points is $o(n^2)$.

Source wiki/problems/discrete_geometry/E0104/claims/2026_12_12_erdos_104_research_project.md lines 34–37

**Claim.** The Erdős 104 research project claims that the largest possible
number of distinct unit circles through three or more points of an
$n$-point set in the real plane is $o(n^2)$. This answers
[[problems/discrete_geometry/E0104/_index|Problem 104]] in full.

Source library/discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/erdos_104.md lines 24–31

**Statement.** Let $M(n)$ be the maximum, over sets of $n$ distinct
points in the real plane, of the number of unit circles containing at
least three of them. The draft claims $M(n)/n^2\to0$, the full assertion
of [[../wiki/problems/discrete_geometry/E0104/_index|Problem 104]]. The last
theorem
`OMA.solution` has the type of
[`Erdos104.erdos_104`](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/104.lean),
which takes the supremum over all such point sets.
