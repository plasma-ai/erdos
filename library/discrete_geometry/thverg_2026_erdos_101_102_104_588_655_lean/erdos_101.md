---
name: discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/erdos_101
title: "Erdos101.erdos_101 on the number of four-point lines"
desc: |
  ThVerg's Lean submission claims the uniform subquadratic bound on
  four-point lines as the case of maximum collinearity four.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

**Source.** ThVerg,
[open-math-agents submission 275917](https://github.com/lefttosolve2/open-math-agents/pull/275917),
12 December 2026. The version read is the shortened file merged on
13 December, also in
[[discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/_index|ThVerg's collection]]
under the path
[`Proofs/Erdos101.lean`](https://github.com/ThVerg/erdos-98-101-102-104-588-655-lean/blob/00f18792b3c6700af903d51ef5d4102b4d655fd7/Proofs/Erdos101.lean),
`OMA.solution`, line 5777. The repository gives Apache 2.0 in its README
and `LICENSE` (read 20 December 2026). The Lean file has no byline. The
companion draft names the Planar incidence project.

**Statement.** The type is that of
[`Erdos101.erdos_101`](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/101.lean).
Over all finite $n$-point subsets of the Euclidean plane with no five
collinear, take the maximum number of distinct lines meeting the set in
exactly four points. The claimed bound for this maximum is $o(n^2)$.

**Proof pointer.** The predicate `Sparse` at line 4410 requires that for
any fixed collinearity bound $K$ and $\delta>0$, every sufficiently large
set of $n$ points under that bound has fewer than $\delta n^2$ lines
containing at least four points. The counts `IU` and `xC` are defined at
lines 4383–4384. At line 4555, `Sparse.problem101` takes $K=4$ and bounds
the supremum defining the formal-conjectures maximum. The final theorem
applies that lemma to `FL.FR.sparse`. The companion
[[discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/theorem_1_1|Theorem 1.1]]
states the more general bound in the real projective plane.

**Read status.** Claims checked on 20 December 2026 against the shortened
Lean file, its final reduction and the pinned definitions. The original
37,684-line file was not inspected. The proof of `Sparse` was not
verified here and no Lean build or replay was made.

**Bears on.** This is precisely
[[../wiki/problems/discrete_geometry/E0101/_index|Problem 101]].
