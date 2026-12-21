---
name: distance_problems/mehta_2026_number_rare_distances_grows_without_bound/erdos_132_parts_ii
title: "Erdos132.erdos_132.parts.ii on the minimum number of rare distances"
desc: |
  Mehta's Lean theorem states divergence of the infimum of the count
  of rare distances over planar sets of size $n$.
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

***

**Source.**
[[distance_problems/mehta_2026_number_rare_distances_grows_without_bound/_index|Dwij Mehta]],
[part-2/lean/Solution.lean](https://github.com/dwijm12/erdos-132/blob/83ad87b6d1ca47cb606b9518ca75f7042833d17f/part-2/lean/Solution.lean),
`Erdos132.erdos_132.parts.ii`, Lean 4.35.0, Palomar
PALOMAR-2026-12-06-000034, version 1.

**Statement.** In a finite set $P$ in the Euclidean plane let $m_P(d)$
be half the number of ordered pairs of distinct points at distance $d$.
Let $r(n)$ be the infimum over all such sets of cardinality $n$ of the
number of real $d$ with $0<m_P(d)\le n$. The theorem states that $r(n)$
tends to infinity as $n$ tends to infinity.

**Proof.** The declaration invokes
`RareDistances.FC.tendsto_minLowMultiplicityDistances`. The development
transfers the divergence result in `RareDistances/Main.lean` to the
definitions of the challenge in `RareDistances/Erdos132.lean`.

**Read status.** Claims checked in `Solution.lean` and `Challenge.lean`.
The proof structure was read in the README. No build or replay was
performed here.

**Bears on.**

- [[../wiki/problems/distance_problems/E0132/_index|#132]]
  asks for this limit. The corresponding
  written result is
  [[distance_problems/mehta_2026_number_rare_distances_grows_without_bound/theorem_1|Theorem 1]].
