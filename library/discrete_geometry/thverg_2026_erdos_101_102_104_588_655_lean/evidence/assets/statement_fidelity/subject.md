# Mathematical subject for Problem 98

Frozen 2026-12-22T03:15:41Z. Lean 4.33.1.

`ThVerg/erdos-98-101-102-104-588-655-lean` at `00f18792b3c6700af903d51ef5d4102b4d655fd7`,
`Proofs/Erdos98.lean`. Targets `OMA.solution`, `NY.Lnd.G6`.

`google-deepmind/formal-conjectures` at `9097e2f90e66d2f6244209cb1c07f7120d17ec53`,
`FormalConjectures/ErdosProblems/98.lean`.

The statement and configuration are
`library/discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/evidence/assets/comparator/98/Challenge.lean`
and `comparator.json` in the same folder. The challenge module is
`Checks.Challenge98`. The solution module is `Proofs.Erdos98`.
The supplied Apache-2.0 license is identical for both sources.

Source wiki/problems/distance_problems/E0098/_index.md lines 25–27

**Statement.** Let $h(n)$ be such that any $n$ points in $\mathbb{R}^2$, with no
three on a line and no four on a circle, determine at least $h(n)$ distinct
distances. Does $h(n)/n\to \infty$?

Source wiki/problems/distance_problems/E0098/claims/2026_12_15_thverg.md lines 29–34

**Claim.** ThVerg claims that $h(n)/n\to\infty$ in
[[problems/distance_problems/E0098/_index|Problem 98]]. Here $h(n)$ is the
minimum number of distinct positive distances among $n$ points in the real
plane with no three collinear and no four concyclic. The Lean proof takes
the type of `Erdos98.erdos_98` and includes the existence of admissible
configurations of every size.

Source library/discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/erdos_98.md lines 22–34

**Statement.** For each $n$ take the least cardinality $h(n)$ of

$$
\{\,\|x-y\|:x,y\in P,\ x\ne y\,\}
$$

over all $P\subset\mathbb R^2$ of size $n$ containing neither a collinear
triple nor a concyclic quadruple. The claim is that $h(n)/n\to\infty$.
The type is that of
[`Erdos98.erdos_98`](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/98.lean).
There `h` is a natural-number infimum. The set of distances is an image of
the off-diagonal pairs, so repetitions and the order of a pair do not
affect its size.
