---
name: discrete_geometry/heugh_2026_quantitative_bound_three_rich_unit_circles/erdos104_extended
title: Panel5.erdos104_extended
desc: |
  Heugh claims an eventual upper bound of
  $n^2\exp(-c\log\log n/\log\log\log n)$ for an absolute $c>0$.
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

***

**Source.** Aydin Heugh,
[`Erdos104-Named.zip`](https://files.isitsolved.com/files/4b8486524ae8bc8520adbc0f00c407362fb6049bab429727befd9f1926dbe7e0/Erdos104-Named.zip),
`FurtherResults.lean`, lines 18391–18395, with `Goal104.lean` and
`Match104.lean`. See the
[[discrete_geometry/heugh_2026_quantitative_bound_three_rich_unit_circles/_index|source card]].

**Statement.** Write $U(n)$ for the maximum number of distinct unit
circles through three or more points of a set of $n$ points in the
Euclidean plane. Heugh claims there exist a real $c>0$ and an integer
$N$ such that for every integer $n\ge N$,

$$
U(n)\le n^2\exp\left(-c\frac{\log\log n}{\log\log\log n}\right).
$$

The ratio in the exponent tends to infinity, giving the assertion of
[[../wiki/problems/discrete_geometry/E0104/_index|Problem 104]].

**Proof pointer.** `Goal104.lean` defines `ExactRate104` using
`Erdos104.maxUnitCircleCount` from Formal Conjectures. `VerifiedRate104`
in `Match104.lean` supplies `Panel5.erdos104_extended` at this type. In
`FurtherResults.lean`, `from_jets` (line 17593) combines a velocity
estimate with an input on jets. The last step supplies `jets_closed`.

**Read status.** Claims checked against the indicated declarations and
the [19 December receipt](https://isitsolved.com/lean/receipts/9973b85029fb)
on 2026-12-20. The velocity and jet arguments were not checked. Nothing
was built or replayed here.
